from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument, StrFlag, CommaSeparatedStrStrDictFlag, BoolFlag, StrEnumEqualFlag
from ...options import ShowProperties


class BoardDetailsCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("details"), **flags)

    def __call__(self,
                 /,
                 fqbn: str,
                 board_options: dict[str, str] | None = None,
                 full: bool | None = None,
                 list_programmers: bool | None = None,
                 show_properties: ShowProperties | None = None):
        """
        Calls the :code:`board details` command.

        :param fqbn: The fqbn of the board
        :type fqbn: str
        :param full: Show full board details
        :type full: bool or NoneTYpe
        :param list_programmers: Show list of available programmers
        :type list_programmers: bool or NoneType
        :param board_options: Board options
        :type board_options: dict or NoneType
        :param show_properties: Show build properties. The properties are expanded, use show_properties=unexpanded" if you want them exactly as they are defined. (default "disabled")
        :type show_properties: str, bool or NoneType
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            fqbn=StrFlag(fqbn),
            board_options=CommaSeparatedStrStrDictFlag(board_options),
            full=BoolFlag(full),
            list_programmers=BoolFlag(list_programmers),
            show_properties=StrEnumEqualFlag(show_properties)
        )