from ..languages import Language, Python
from .base import Judge


class PythonJudge(Judge):
    def create_language(self) -> Language:
        return Python()