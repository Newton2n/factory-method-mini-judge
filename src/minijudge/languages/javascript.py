from .base import Language


class JavaScript(Language):
    suffix = ".js"

    def command(self, path: str) -> list[str]:
        return ["node", path]