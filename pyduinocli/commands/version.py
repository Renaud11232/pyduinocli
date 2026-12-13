from .abc import ExecutableCommand
from ..parameters import Argument, Flag, StrArgument


class VersionCommand(ExecutableCommand):
    """
    This class wraps the call to the :code:`version` command of :code:`arduino-cli`.
    """

    def __init__(self,
                 *args: Argument,
                 **kwargs: Flag):
        super().__init__(*args, StrArgument("version"), **kwargs)

    def __call__(self):
        """
        Calls the :code:`version` command

        :return: The output of the related command
        :rtype: dict
        """
        return self._execute()
