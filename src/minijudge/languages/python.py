import sys

from .base import Language


class Python(Language):
    suffix = ".py"

    def command(self, path: str) -> list[str]:
        return [sys.executable, path]