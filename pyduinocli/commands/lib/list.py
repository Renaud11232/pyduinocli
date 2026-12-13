from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument, BoolFlag, CommaSeparatedStrStrDictFlag, StrFlag


class LibListCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("list"), **flags)

    def __call__(
        self,
        library: str | None = None,
        /,
        all: bool | None = None,
        board_options: dict[str, str] | None = None,
        fqbn: str | None = None,
        updatable: bool | None = None
    ):
        """
        Calls the :code:`lib list` command

        :param all: Includes built-in libraries
        :type all: bool or NoneType
        :param updatable: Only shows libraries that are not up to date
        :type updatable: bool or NoneType
        :param fqbn: Shows libraries for the specified board
        :type fqbn: str or NoneType
        :param board_options: Board options
        :type board_options: dict or NoneTYpe
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            StrArgument(library),
            all=BoolFlag(all),
            board_options=CommaSeparatedStrStrDictFlag(board_options),
            fqbn=StrFlag(fqbn),
            updatable=BoolFlag(updatable)
        )