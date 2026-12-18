from ..languages import JavaScript, Language
from .base import Judge


class JavaScriptJudge(Judge):
    def create_language(self) -> Language:
        return JavaScript()