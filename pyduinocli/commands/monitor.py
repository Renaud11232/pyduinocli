from .abc import ExecutableCommand
from ..parameters import Argument, Flag, StrArgument, CommaSeparatedStrStrDictFlag, BoolFlag, StrFlag


class MonitorCommand(ExecutableCommand):
    """
    This class wraps the call to the :code:`monitor` command of :code:`arduino-cli`.
    """

    def __init__(
        self,
        *args: Argument,
        **flags: Flag
    ):
        super().__init__(*args, StrArgument("monitor"), **flags)

    def __call__(
        self,
        /,
        board_options: dict[str, str] | None = None,
        config: dict[str, str] | None = None,
        describe: bool | None = None,
        discovery_timeout: str | None = None,
        fqbn: str | None = None,
        port: str | None = None,
        profile: str | None = None,
        protocol: str | None = None,
        quiet: bool | None = None,
        raw: bool | None = None,
        timestamp: bool | None = None
    ):
        """
        Calls the :code:`monitor` command

        :param config: Configuration of the port.
        :type config: str or NoneType
        :param describe: Show all the settings of the communication port.
        :type describe: bool or NoneType
        :param discovery_timeout: Max time to wait for port discovery, e.g.: 30s, 1m (default 5s)
        :type discovery_timeout: str or NoneType
        :param fqbn: Fully Qualified Board Name, e.g.: arduino:avr:uno
        :type fqbn: str or NoneType
        :param port: Upload port address, e.g.: COM3 or /dev/ttyACM2
        :type port: str or NoneType
        :param protocol: Upload port protocol, e.g: serial
        :type protocol: str or NoneType
        :param quiet: Run in silent mode, show only monitor input and output.
        :type quiet: bool or NoneType
        :param board_options: Board options
        :type board_options: dict or NoneTYpe
        :param raw: Set terminal in raw mode (unbuffered).
        :type raw: bool or NoneType
        :param timestamp: Timestamp each incoming line.
        :type timestamp: bool or NoneType
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            board_options=CommaSeparatedStrStrDictFlag(board_options),
            config=CommaSeparatedStrStrDictFlag(config),
            describe=BoolFlag(describe),
            discovery_timeout=StrFlag(discovery_timeout),
            fqbn=StrFlag(fqbn),
            port=StrFlag(port),
            profile=StrFlag(profile),
            protocol=StrFlag(protocol),
            quiet=BoolFlag(quiet),
            raw=BoolFlag(raw),
            timestamp=BoolFlag(timestamp)
        )
