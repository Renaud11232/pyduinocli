from enum import StrEnum
from .abc import Flag


class StrEnumFlag(Flag[StrEnum]):
    def _convert(self, name:str, value: StrEnum) -> list[str]:
        return [Flag._name(name), str(value)]


class StrEnumEqualFlag(Flag[StrEnum]):
    def _convert(self, name:str, value: StrEnum) -> list[str]:
        return [f"{Flag._name(name)}={str(value)}"]