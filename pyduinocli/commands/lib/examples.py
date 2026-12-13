from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument, StrFlag, CommaSeparatedStrStrDictFlag


class LibExamplesCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("examples"), **flags)

    def __call__(
        self,
        library: str | None = None,
        /,
        board_options: dict[str, str] | None = None,
        fqbn: str | None = None
    ):
        """
        Calls the :code:`lib examples` command

        :param library: The name of the library
        :type library: str
        :param fqbn: The board FQBN
        :type fqbn: str or NoneType
        :param board_options: Board options
        :type board_options: dict or NoneTYpe
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            StrArgument(library),
            board_options=CommaSeparatedStrStrDictFlag(board_options),
            fqbn=StrFlag(fqbn)
        )