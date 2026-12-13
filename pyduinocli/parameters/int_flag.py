from .abc import Flag, Parameter


class IntFlag(Flag[int]):
    def _convert(self, name: str, value: int) -> list[str]:
        return [Flag._name(name), str(value)]