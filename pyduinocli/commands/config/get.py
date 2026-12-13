from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument


class ConfigGetCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("get"), **flags)

    def __call__(self,
                 setting: str):
        return self._execute(StrArgument(setting))
