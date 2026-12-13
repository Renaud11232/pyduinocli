from .abc import Flag


class BoolFlag(Flag[bool]):
    def _convert(self, name: str, value: bool) -> list[str]:
        return [Flag._name(name)] if value is True else []