from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument


class LibUpdateIndexCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("update-index"), **flags)

    def __call__(self):
        """
        Calls the :code:`lib update-index` command

        :return: The output of the related command
        :rtype: dict
        """
        return self._execute()