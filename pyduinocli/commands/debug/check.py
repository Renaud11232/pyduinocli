from ..abc import ExecutableCommand
from ...parameters import (
    Argument,
    Flag,
    StrArgument,
    CommaSeparatedStrStrDictFlag,
    StrFlag,
)


class DebugCheckCommand(ExecutableCommand):
    def __init__(
        self,
        *args: Argument,
        **flags: Flag,
    ):
        super().__init__(*args, StrArgument("check"), **flags)

    def __call__(
        self,
        /,
        board_options: dict[str, str] | None = None,
        discovery_timeout: str | None = None,
        fqbn: str | None = None,
        interpreter: str | None = None,
        port: str | None = None,
        programmer: str | None = None,
        protocol: str | None = None,
    ):
        """
        Calls the :code:`debug check` command

        :param fqbn: Fully Qualified Board Name, e.g.: arduino:avr:uno
        :type fqbn: str or NoneType
        :param port: Debug port, e.g.: COM10 or /dev/ttyACM0
        :type port: str or NoneType
        :param interpreter: Debug interpreter e.g.: console, mi, mi1, mi2,
        mi3 (default "console")
        :type interpreter: str or NoneType
        :param programmer: Programmer to use for debugging
        :type programmer: str or NoneType
        :param discovery_timeout: Max time to wait for port discovery, e.g.: 30s,
        1m (default 5s)
        :type discovery_timeout: str or NoneType
        :param protocol: Upload port protocol, e.g: serial
        :type protocol: str or NoneType
        :param board_options: Board options
        :type board_options: dict or NoneTYpe
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            board_options=CommaSeparatedStrStrDictFlag(board_options),
            discovery_timeout=StrFlag(discovery_timeout),
            fqbn=StrFlag(fqbn),
            interpreter=StrFlag(interpreter),
            port=StrFlag(port),
            programmer=StrFlag(programmer),
            protocol=StrFlag(protocol),
        )
