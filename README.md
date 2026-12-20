# Mini Online Judge

A simple, beginner-friendly Mini Online Judge built with pure standard-library Python to demonstrate the **Factory Method** design pattern.

## Project Structure

```text
mini-judge/
├── main.py                  # Interactive terminal UI
└── mini_judge/
    ├── __init__.py          # Package exports
    ├── models.py            # Verdict, Case, RunOutput, CaseResult
    ├── languages.py         # Abstract & Concrete Products (Language, Python, JavaScript)
    └── judges.py            # Abstract & Concrete Creators (Judge, PythonJudge, JavaScriptJudge)
```

## How Factory Method Works Here

- **Abstract Product (`Language`)**: Defines `command()` and `run()` in `mini_judge/languages.py`.
- **Concrete Products (`Python`, `JavaScript`)**: Define how each language executes a source file.
- **Abstract Creator (`Judge`)**: Defines the `create_language()` factory method and the common `submit()` workflow in `mini_judge/judges.py`.
- **Concrete Creators (`PythonJudge`, `JavaScriptJudge`)**: Override `create_language()` to return `Python()` or `JavaScript()`.

## How to Run

No virtual environment or external dependencies are required—just Python 3.10+ (and Node.js if you want to run JavaScript submissions):

```bash
python main.py
```

1. Choose a language by number (`1` or `2`) or name (`python` or `javascript`).
2. Enter your code, then press **Enter on an empty line** (or type `END` on a new line) to submit.
3. Type `q` at the language prompt to quit.

## Example Solutions (Sum of Two Integers)

**Python (`1`):**
```python
a, b = map(int, input().split())
print(a + b)
```

**JavaScript (`2`):**
```javascript
const [a, b] = require('fs').readFileSync(0, 'utf8').trim().split(' ').map(Number);
console.log(a + b);
```

> **Note:** Code is executed via `subprocess.run()` with a timeout, which is not a secure OS-level sandbox for untrusted code in production.
