from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument


class CacheCleanCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("clean"), **flags)

    def __call__(self):
        return self._execute()