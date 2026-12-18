from .base import Judge
from .javascript import JavaScriptJudge
from .python import PythonJudge

_JUDGES: dict[str, type[Judge]] = {
    "python": PythonJudge,
    "javascript": JavaScriptJudge,
}


def get_judge(language: str, **kwargs) -> Judge:
    try:
        return _JUDGES[language.lower()](**kwargs)
    except KeyError:
        raise ValueError(
            f"Unsupported language: {language!r}. Supported: {supported_languages()}"
        ) from None


def supported_languages() -> list[str]:
    return sorted(_JUDGES)


__all__ = ["Judge", "PythonJudge", "JavaScriptJudge", "get_judge", "supported_languages"]