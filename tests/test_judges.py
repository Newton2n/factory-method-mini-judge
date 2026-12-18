import shutil

import pytest

from minijudge import get_judge
from minijudge.models import Case, Verdict

CASES = [Case("2 3\n", "5"), Case("10 20\n", "30")]

PY_OK = "a, b = map(int, input().split())\nprint(a + b)"
JS_OK = (
    "const [a,b]=require('fs').readFileSync(0,'utf8').trim().split(' ').map(Number);"
    "console.log(a+b);"
)


def verdicts(lang, code, **kw):
    return [r.verdict for r in get_judge(lang, **kw).submit(code, CASES)]


def test_python_accepted():
    assert verdicts("python", PY_OK) == [Verdict.ACCEPTED] * 2


def test_python_wrong_answer():
    assert verdicts("python", "print(0)") == [Verdict.WRONG_ANSWER] * 2


def test_python_runtime_error():
    assert verdicts("python", "raise ValueError('boom')") == [Verdict.RUNTIME_ERROR] * 2


def test_python_time_limit():
    assert verdicts("python", "while True: pass", timeout=0.5) == [Verdict.TIME_LIMIT] * 2


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
def test_javascript_accepted():
    assert verdicts("javascript", JS_OK) == [Verdict.ACCEPTED] * 2


def test_unsupported_language():
    with pytest.raises(ValueError):
        get_judge("ruby")