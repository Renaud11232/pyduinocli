from .abc import Argument, Parameter


class StrArgument(Argument[str]):
    def _convert(self, value: str) -> str:
        return Parameter._strip(value)