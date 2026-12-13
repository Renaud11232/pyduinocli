from .abc import Flag, Parameter


class CommaSeparatedStrListFlag(Flag[list[str]]):
    def _convert(self, name: str, value: list[str]) -> list[str]:
        return [Flag._name(name), ",".join(*Parameter._strip(v) for v in value)]
