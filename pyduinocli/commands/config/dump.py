from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument


class ConfigDumpCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("dump"), **flags)

    def __call__(self):
        """
        Calls the :code:`config dump` command

        :return: The output of the related command
        :rtype: dict
        """
        return self._execute()
