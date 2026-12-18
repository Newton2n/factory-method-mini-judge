import os
import subprocess
import tempfile
import time
from abc import ABC, abstractmethod

from ..models import RunOutput


class Language(ABC):
    suffix: str = ""

    @abstractmethod
    def command(self, path: str) -> list[str]:
        """Command to execute the source file."""

    def run(self, code: str, stdin: str, timeout: float) -> RunOutput:
        with tempfile.NamedTemporaryFile("w", suffix=self.suffix, delete=False) as f:
            f.write(code)
            path = f.name

        start = time.perf_counter()
        try:
            p = subprocess.run(
                self.command(path),
                input=stdin,
                capture_output=True,
                text=True,
                timeout=timeout,
            )
            ms = int((time.perf_counter() - start) * 1000)
            return RunOutput(p.stdout, p.stderr, p.returncode, False, ms)
        except subprocess.TimeoutExpired:
            return RunOutput("", "", -1, True, int(timeout * 1000))
        except FileNotFoundError as e:
            return RunOutput("", f"Runtime not installed: {e}", 127, False, 0)
        finally:
            os.remove(path)