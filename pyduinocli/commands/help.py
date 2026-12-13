from .abc import ExecutableCommand
from ..parameters import Argument, Flag, StrArgument


class HelpCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("help"), **flags)

    def __call__(self,
                 command: str):
        return self._execute(StrArgument(command))
