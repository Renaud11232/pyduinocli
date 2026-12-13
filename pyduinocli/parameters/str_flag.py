from .abc import Flag, Parameter


class StrFlag(Flag[str]):
    def _convert(self, name: str, value: str) -> list[str]:
        return [Flag._name(name), Parameter._strip(value)]