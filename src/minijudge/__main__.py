import argparse
import json
import sys
from pathlib import Path

from .judges import get_judge, supported_languages
from .models import Case, Verdict


def main() -> int:
    parser = argparse.ArgumentParser(prog="minijudge")
    parser.add_argument("--lang", required=True, choices=supported_languages())
    parser.add_argument("--code", required=True, type=Path, help="source file")
    parser.add_argument("--tests", required=True, type=Path, help="tests.json")
    parser.add_argument("--timeout", type=float, default=2.0)
    args = parser.parse_args()

    code = args.code.read_text(encoding="utf-8")
    cases = [Case(**c) for c in json.loads(args.tests.read_text(encoding="utf-8"))]

    results = get_judge(args.lang, timeout=args.timeout).submit(code, cases)

    for i, r in enumerate(results, 1):
        extra = f" ({r.detail})" if r.detail else ""
        print(f"Test {i}: {r.verdict.value} [{r.time_ms}ms]{extra}")

    ok = all(r.verdict is Verdict.ACCEPTED for r in results)
    print("Final:", "ACCEPTED" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())