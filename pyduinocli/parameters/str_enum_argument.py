from enum import StrEnum
from .abc import Argument


class StrEnumArgument(Argument[StrEnum]):
    def _convert(self, value: StrEnum) -> str:
        return str(value)
