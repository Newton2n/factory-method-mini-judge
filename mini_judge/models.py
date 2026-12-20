from dataclasses import dataclass
from enum import Enum


class Verdict(str, Enum):
    ACCEPTED = "Accepted"
    WRONG_ANSWER = "Wrong Answer"
    RUNTIME_ERROR = "Runtime Error"
    TIME_LIMIT = "Time Limit Exceeded"


@dataclass(frozen=True)
class Case:
    input: str
    expected: str


@dataclass
class RunOutput:
    stdout: str
    stderr: str
    return_code: int
    timed_out: bool
    time_ms: int


@dataclass
class CaseResult:
    verdict: Verdict
    time_ms: int
    detail: str = ""
