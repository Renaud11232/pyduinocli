from .abc import ExecutableCommand
from ..parameters import Argument, Flag, StrArgument, BoolFlag, StrFlag, CommaSeparatedStrListFlag


class DaemonCommand(ExecutableCommand):
    """
    This class wraps the call to the :code:`daemon` command of :code:`arduino-cli`.
    """

    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("daemon"), **flags)

    def __call__(self,
                 /,
                 daemonize: bool | None = None,
                 debug: bool | None = None,
                 debug_file: str | None = None,
                 debug_filter: list[str] | None = None,
                 port: str | None = None):
        """
        Calls the :code:`daemon` command

        :param daemonize: Do not terminate daemon process if the parent process dies
        :type daemonize: bool or NoneType
        :param port: The TCP port the daemon will listen to
        :type port: str, integer or NoneType
        :param debug: Enable debug logging of gRPC calls
        :type debug: bool or NoneType
        :param debug_filter: Display only the provided gRPC calls
        :type debug_filter: str or NoneType
        :param debug_file: Append debug logging to the specified file
        :type debug_file: str or NoneType
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            daemonize=BoolFlag(daemonize),
            debug=BoolFlag(debug),
            debug_file=StrFlag(debug_file),
            debug_filter=CommaSeparatedStrListFlag(debug_filter),
            port=StrFlag(port)
        )
