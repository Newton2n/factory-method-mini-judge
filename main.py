import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from minijudge import get_judge, supported_languages  # noqa: E402
from minijudge.models import Case, Verdict  # noqa: E402

DEMOS = {
    "python": ROOT / "examples" / "sum.py",
    "javascript": ROOT / "examples" / "sum.js",
}
TESTS = ROOT / "examples" / "test.json"


def run_demo(language: str, code_path: Path, cases: list[Case]) -> bool:
    print(f"=== {language.upper()} ({code_path.name}) ===")
    code = code_path.read_text(encoding="utf-8")
    results = get_judge(language, timeout=2.0).submit(code, cases)

    for i, r in enumerate(results, 1):
        extra = f" ({r.detail})" if r.detail else ""
        print(f"Test {i}: {r.verdict.value} [{r.time_ms}ms]{extra}")

    ok = all(r.verdict is Verdict.ACCEPTED for r in results)
    print("Final:", "ACCEPTED" if ok else "FAILED")
    print()
    return ok


def main() -> int:
    cases = [
        Case(**c) for c in json.loads(TESTS.read_text(encoding="utf-8"))
    ]

    all_ok = True
    for language, code_path in DEMOS.items():
        if language not in supported_languages():
            continue
        all_ok = run_demo(language, code_path, cases) and all_ok

    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
