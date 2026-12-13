from abc import ABC, abstractmethod
from typing import TypeVar, Generic

ValueType = TypeVar('ValueType')

class Parameter(Generic[ValueType], ABC):
    def __init__(self, value: ValueType | None):
        self._value = value

    @staticmethod
    def _strip(value: str) -> str:
        return value.strip().lstrip('-')

class Argument(Generic[ValueType], Parameter[ValueType], ABC):
    @abstractmethod
    def _convert(self, value: ValueType) -> str:
        pass

    def convert(self) -> str | None:
        return None if self._value is None else self._convert(self._value)

class Flag(Generic[ValueType], Parameter[ValueType], ABC):
    @staticmethod
    def _name(flag_name: str) -> str:
        return f"--{flag_name.replace('_', '-')}"

    @abstractmethod
    def _convert(self, name: str, value: ValueType) -> list[str]:
        pass

    def convert(self, name: str) -> list[str]:
        return [] if self._value is None else self._convert(name, self._value)