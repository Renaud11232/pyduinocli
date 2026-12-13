from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument, CommaSeparatedStrStrDictFlag, StrFlag, BoolFlag


class BoardListCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("list"), **flags)

    def __call__(self,
                 /,
                 board_options: dict[str, str] | None = None,
                 discovery_timeout: str | None = None,
                 fqbn: str | None = None,
                 watch: bool | None = None):
        """
        Calls the :code:`board list` command.

        :param discovery_timeout: Max time to wait for port discovery, e.g.: 30s, 1m (default 1s)
        :type discovery_timeout: str or NoneType
        :param watch: Command keeps running and prints list of connected boards whenever there is a change. Added to pyduinocli for completion but won't actually return, use a loop instead
        :type watch: bool or NoneTYpe
        :param fqbn: Fully Qualified Board Name, e.g.: arduino:avr:uno
        :type fqbn: str or NoneType
        :param board_options: Dict of board options (option_name:value)
        :type board_options: dict or NoneType
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            board_options=CommaSeparatedStrStrDictFlag(board_options),
            discovery_timeout=StrFlag(discovery_timeout),
            fqbn=StrFlag(fqbn),
            watch=BoolFlag(watch)
        )