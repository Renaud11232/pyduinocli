from .abc import Flag, Parameter


class CommaSeparatedStrStrDictFlag(Flag[dict[str, str]]):
    def _convert(self, name: str, value: dict[str, str]) -> list[str]:
        return [Flag._name(name), ",".join(*f"{Parameter._strip(k)}={Parameter._strip(v)}" for k, v in value.values())]

class RepeatedStrStrDictFlag(Flag[dict[str, str]]):
    def _convert(self, name: str, value: dict[str, str]) -> list[str]:
        flag = Flag._name(name)
        result = []
        for k, v in value.items():
            result.extend([flag, f"{Parameter._strip(k)}={Parameter._strip(v)}"])
        return result