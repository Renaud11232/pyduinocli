from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument, BoolFlag


class BoardListallCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("listall"), **flags)

    def __call__(self,
                 boardname: str | None = None,
                 /,
                 show_hidden: bool | None = None):
        """
        Calls the :code:`board listall` command.

        :param boardname: The name of the board, all board will be returned if left unset (or None)
        :type boardname: str or NoneType
        :param show_hidden: Show also boards marked as 'hidden' in the platform
        :type show_hidden: bool or NoneTYpe
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            StrArgument(boardname),
            show_hidden=BoolFlag(show_hidden)
        )