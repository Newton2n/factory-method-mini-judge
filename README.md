# MiniJudge

A lightweight online judge implemented in Python to demonstrate the **Factory Method** design pattern.

MiniJudge evaluates source code against a set of test cases and reports a per-case verdict (`Accepted`, `Wrong Answer`, `Runtime Error`, or `Time Limit Exceeded`). It supports **Python** and **JavaScript**, and is designed to be easily extended with additional languages.

---

## Table of Contents

- [Overview](#overview)
- [Design Pattern](#design-pattern)
- [Features](#features)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
  - [Command-Line Interface](#command-line-interface)
  - [Python API](#python-api)
  - [Demo Script](#demo-script)
- [Test Case Format](#test-case-format)
- [Verdicts](#verdicts)
- [Extending MiniJudge](#extending-minijudge)
- [Running Tests](#running-tests)
- [Limitations](#limitations)

---

## Overview

MiniJudge executes a submitted program in an isolated temporary file for each test case, feeds the test input through standard input, and compares the program's standard output with the expected output. Execution is bounded by a configurable timeout to prevent infinite loops and excessive runtime.

Two core abstractions drive the implementation:

- **`Language`** — encapsulates how a source file is written to disk and executed (e.g., file extension and runtime command).
- **`Judge`** — defines the evaluation workflow. The abstract `create_language()` factory method lets each concrete judge decide which `Language` instance to produce.

## Design Pattern

MiniJudge uses the **Factory Method** pattern:

```text
Judge (abstract)
 ├── create_language() -> Language   # factory method
 └── submit(code, cases)             # template workflow
        │
        ├── PythonJudge      ──▶ creates Python
        └── JavaScriptJudge  ──▶ creates JavaScript

Language (abstract)
 ├── command(path) -> list[str]      # abstract operation
 ├── run(code, stdin, timeout)       # shared execution logic
 ├── Python
 └── JavaScript
```

- `Judge.submit()` implements the invariant judging algorithm and delegates language instantiation to `create_language()`.
- Concrete judges (`PythonJudge`, `JavaScriptJudge`) override only the factory method.
- `get_judge(language, **kwargs)` resolves a language name to its corresponding judge.
- Adding a new language requires a new `Language` subclass and a matching `Judge` subclass, without modifying the judging workflow.

## Features

- Factory Method–based, extensible architecture
- Per-case verdicts with execution time in milliseconds
- Configurable per-test timeout (default: `2.0` seconds)
- Detailed failure diagnostics for wrong answers and runtime errors
- CLI and programmatic Python APIs
- Automated test suite with `pytest`

## Project Structure

```text
mini-judge/
├── main.py                      # Runnable demo
├── pyproject.toml               # Package configuration
├── examples/
│   ├── sum.py                   # Sample Python solution
│   ├── sum.js                   # Sample JavaScript solution
│   └── test.json                # Sample test cases
├── src/minijudge/
│   ├── __init__.py              # Public API
│   ├── __main__.py              # CLI entry point
│   ├── models.py                # Case, Verdict, RunOutput, CaseResult
│   ├── judges/
│   │   ├── __init__.py          # Registry and get_judge()
│   │   ├── base.py              # Abstract Judge
│   │   ├── python.py            # PythonJudge
│   │   └── javascript.py        # JavaScriptJudge
│   └── languages/
│       ├── __init__.py
│       ├── base.py              # Abstract Language
│       ├── python.py            # Python runtime
│       └── javascript.py        # JavaScript runtime
└── tests/
    └── test_judges.py           # Test suite
```

## Requirements

- Python **3.10** or newer
- [Node.js](https://nodejs.org/) available on `PATH` (only required for JavaScript submissions)

## Installation

Clone the repository and install the package in editable mode from the `mini-judge` directory:

```bash
cd mini-judge
pip install -e ".[dev]"
```

This installs the `minijudge` command-line script and the development dependencies (`pytest`).

## Usage

### Command-Line Interface

```bash
minijudge --lang <language> --code <source-file> --tests <tests.json> [--timeout <seconds>]
```

Example:

```bash
minijudge --lang python --code examples/sum.py --tests examples/test.json
```

Output:

```text
Test 1: Accepted [30ms]
Test 2: Accepted [31ms]
Final: ACCEPTED
```

The CLI exits with code `0` when all test cases are accepted and `1` otherwise.

| Option      | Required | Default | Description                                  |
| ----------- | -------- | ------- | -------------------------------------------- |
| `--lang`    | Yes      | —       | Submission language (`python`, `javascript`) |
| `--code`    | Yes      | —       | Path to the source file                      |
| `--tests`   | Yes      | —       | Path to the test cases JSON file             |
| `--timeout` | No       | `2.0`   | Per-test time limit in seconds               |

### Python API

```python
from minijudge import get_judge, supported_languages
from minijudge.models import Case, Verdict

cases = [
    Case(input="2 3\n", expected="5"),
    Case(input="10 20\n", expected="30"),
]

judge = get_judge("python", timeout=2.0)
results = judge.submit("a, b = map(int, input().split())\nprint(a + b)", cases)

for result in results:
    print(result.verdict, result.time_ms, result.detail)

assert all(r.verdict is Verdict.ACCEPTED for r in results)
```

### Demo Script

A self-contained demonstration that judges both sample solutions:

```bash
python main.py
```

You can also run the package as a module:

```bash
python -m minijudge --lang javascript --code examples/sum.js --tests examples/test.json
```

## Test Case Format

Test cases are provided as a JSON array of objects, each containing an `input` string and an `expected` string:

```json
[
  { "input": "2 3\n", "expected": "5" },
  { "input": "10 20\n", "expected": "30" }
]
```

Input is passed to the program via standard input. Output comparison trims leading and trailing whitespace from both the produced output and the expected output before checking for an exact match.

## Verdicts

| Verdict               | Meaning                                                        |
| --------------------- | -------------------------------------------------------------- |
| `Accepted`            | The program exited successfully and produced the expected output |
| `Wrong Answer`        | The output did not match the expected output                   |
| `Runtime Error`       | The program exited with a non-zero status code                 |
| `Time Limit Exceeded` | The program did not finish within the configured timeout       |

## Extending MiniJudge

To add support for a new language, implement a `Language` subclass and a `Judge` subclass, then register the judge.

1. Create `src/minijudge/languages/ruby.py`:

```python
from .base import Language


class Ruby(Language):
    suffix = ".rb"

    def command(self, path: str) -> list[str]:
        return ["ruby", path]
```

2. Create `src/minijudge/judges/ruby.py`:

```python
from ..languages import Language, Ruby
from .base import Judge


class RubyJudge(Judge):
    def create_language(self) -> Language:
        return Ruby()
```

3. Export the classes from `languages/__init__.py` and register the judge in `judges/__init__.py`:

```python
_JUDGES: dict[str, type[Judge]] = {
    "python": PythonJudge,
    "javascript": JavaScriptJudge,
    "ruby": RubyJudge,
}
```

No changes to the judging workflow are required.

## Running Tests

```bash
python -m pytest
```

JavaScript tests are automatically skipped when `node` is not available on `PATH`.

## Limitations

- Code execution is local and unsandboxed; MiniJudge is intended for educational and demonstration purposes, not for untrusted production workloads.
- Output matching is exact (after trimming whitespace); special judges for floating-point tolerance or multiple valid outputs are not implemented.
- Each test case launches a new process, so startup overhead is included in the measured execution time.
