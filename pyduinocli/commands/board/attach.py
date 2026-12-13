from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument, CommaSeparatedStrStrDictFlag, StrFlag


class BoardAttachCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("attach"), **flags)

    def __call__(self,
                 sketch: str | None = None,
                 /,
                 board_options: dict[str, str] | None = None,
                 discovery_timeout: str | None = None,
                 fqbn: str | None = None,
                 port: str | None = None,
                 programmer: str | None = None,
                 protocol: str | None = None):

        """
        Calls the :code:`board attach` command.

        :param port: Upload port address, e.g.: COM3 or /dev/ttyACM2
        :type port: str or NoneTYpe
        :param fqbn: Fully Qualified Board Name, e.g.: arduino:avr:uno
        :type fqbn: str or NoneTYpe
        :param sketch: The path of the sketch to attach to the board
        :type sketch: str or NoneTYpe
        :param discovery_timeout: Max time to wait for port discovery, e.g.: 30s, 1m (default 5s)
        :type discovery_timeout: str or NoneTYpe
        :param protocol: Upload port protocol, e.g: serial
        :type protocol: str or NoneTYpe
        :param board_options: Board options
        :type board_options: dict or NoneTYpe
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            StrArgument(sketch),
            board_options=CommaSeparatedStrStrDictFlag(board_options),
            discovery_timeout=StrFlag(discovery_timeout),
            fqbn=StrFlag(fqbn),
            port=StrFlag(port),
            programmer=StrFlag(programmer),
            protocol=StrFlag(protocol)
        )