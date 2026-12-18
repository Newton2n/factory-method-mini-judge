from abc import ABC, abstractmethod

from ..languages import Language
from ..models import Case, CaseResult, Verdict


class Judge(ABC):
    def __init__(self, timeout: float = 2.0):
        self.timeout = timeout

    @abstractmethod
    def create_language(self) -> Language:  # factory method
        """Subclasses decide which Language to create."""

    def submit(self, code: str, cases: list[Case]) -> list[CaseResult]:
        language = self.create_language()
        return [self._judge_case(language, code, c) for c in cases]

    def _judge_case(self, language: Language, code: str, case: Case) -> CaseResult:
        out = language.run(code, case.input, self.timeout)

        if out.timed_out:
            return CaseResult(Verdict.TIME_LIMIT, out.time_ms)

        if out.return_code != 0:
            lines = out.stderr.strip().splitlines()
            return CaseResult(Verdict.RUNTIME_ERROR, out.time_ms, lines[-1] if lines else "")

        got, expected = out.stdout.strip(), case.expected.strip()
        if got == expected:
            return CaseResult(Verdict.ACCEPTED, out.time_ms)
        return CaseResult(
            Verdict.WRONG_ANSWER, out.time_ms, f"got {got!r}, expected {expected!r}"
        )