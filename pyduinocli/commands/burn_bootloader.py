from .abc import ExecutableCommand
from ..parameters import Argument, Flag, StrArgument, CommaSeparatedStrStrDictFlag, StrFlag, BoolFlag


class BurnBootloaderCommand(ExecutableCommand):
    """
    This class wraps the call to the :code:`burn-bootloader` command of :code:`arduino-cli`
    """

    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("burn-bootloader"), **flags)

    def __call__(self,
                 /,
                 board_options: dict[str, str] | None = None,
                 discovery_timeout: str | None = None,
                 fqbn: str | None = None,
                 port: str | None = None,
                 programmer: str | None = None,
                 protocol: str | None = None,
                 verbose: bool | None = None,
                 verify: bool | None = None):
        """
        Calls the :code:`burn-bootloader` command

        :param fqbn: The fqbn of the board to burn
        :type fqbn: str or NoneType
        :param port: The port to use to burl the bootloader
        :type port: str or NoneTYpe
        :param programmer: The programmer to use for the burning process
        :type programmer: str or NoneTYpe
        :param verify: Verifies that the bootloader was successfully burnt
        :type verify: bool or NoneTYpe
        :param discovery_timeout: Max time to wait for port discovery, e.g.: 30s, 1m (default 5s)
        :type discovery_timeout: str or NoneType
        :param protocol: Upload port protocol, e.g: serial
        :type protocol: str or NoneType
        :param board_options: Board options
        :type board_options: dict or NoneTYpe
        :param verbose: Turns on verbose mode
        :type verbose: bool or NoneTYpe
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            board_options=CommaSeparatedStrStrDictFlag(board_options),
            discovery_timeout=StrFlag(discovery_timeout),
            fqbn=StrFlag(fqbn),
            port=StrFlag(port),
            programmer=StrFlag(programmer),
            protocol=StrFlag(protocol),
            verbose=BoolFlag(verbose),
            verify=BoolFlag(verify)
        )
