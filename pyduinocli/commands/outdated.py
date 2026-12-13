from .abc import ExecutableCommand
from ..parameters import Argument, Flag, StrArgument


class OutdatedCommand(ExecutableCommand):
    """
    This class wraps the call to the :code:`outdated` command of :code:`arduino-cli`.
    """

    def __init__(
        self,
        *args: Argument,
        **flags: Flag
    ):
        super().__init__(*args, StrArgument("outdated"), **flags)

    def __call__(self):
        """
        Calls the :code:`outdated` command

        :return: The output of the related command
        :rtype: dict
        """
        return self._execute()
