from .abc import Command
from .board import BoardCommand
from .burn_bootloader import BurnBootloaderCommand
from .cache import CacheCommand
from .compile import CompileCommand
from .completion import CompletionCommand
from .config import ConfigCommand
from .core import CoreCommand
from .daemon import DaemonCommand
from .debug import DebugCommand
from .help import HelpCommand
from .lib import LibCommand
from .monitor import MonitorCommand
from .outdated import OutdatedCommand
from .sketch import SketchCommand
from .update import UpdateCommand
from .upgrade import UpgradeCommand
from .upload import UploadCommand
from .version import VersionCommand
from ..parameters import StrArgument, BoolFlag, CommaSeparatedStrListFlag, StrFlag, StrEnumFlag
from ..options import LogFormat, LogLevel


class ArduinoCliCommand(Command):
    """
    This is the main class of pyduinocli. This class wraps all calls to :code:`arduino-cli`.

    This is the only class that a user should create instances of.
    """

    def __init__(self,
        executable: str = "arduino-cli",
        /,
        additional_urls: list[str] | None = None,
        config_file: str | None = None,
        log: bool | None = None,
        log_file: str | None = None,
        log_format: LogFormat | None = None,
        log_level: LogLevel | None = None,
        no_color: bool | None = None):
        """
        :param executable: The :code:`arduino-cli` command name if available in :code:`$PATH`. Can also be a direct path to the executable
        :type executable: str
        :param additional_urls: A list of URLs to custom board definitions files
        :type additional_urls: list or NoneType
        :param config_file: The path to the :code:`arduino-cli` configuration file to be used
        :type config_file: str or NoneType
        :param log_file: A path to a file where logs will be stored
        :type log_file: str or NoneType
        :param log_format: The format the logs will use
        :type log_format: str or NoneType
        :param log_level: The log level for the log file
        :type log_level: str or NoneType
        :param no_color: Disable colored output
        :type no_color: bool or NoneType
        """
        super().__init__(
            StrArgument(executable),
            additional_urls=CommaSeparatedStrListFlag(additional_urls),
            config_file=StrFlag(config_file),
            json=BoolFlag(True),
            log=BoolFlag(log),
            log_file=StrFlag(log_file),
            log_format=StrEnumFlag(log_format),
            log_level=StrEnumFlag(log_level),
            no_color=BoolFlag(no_color)
        )
        self.__board = BoardCommand(*self._base_args, **self._base_flags)
        self.__burn_bootloader = BurnBootloaderCommand(*self._base_args, **self._base_flags)
        self.__cache = CacheCommand(*self._base_args, **self._base_flags)
        self.__compile = CompileCommand(*self._base_args, **self._base_flags)
        self.__completion = CompletionCommand(*self._base_args, **self._base_flags)
        self.__config = ConfigCommand(*self._base_args, **self._base_flags)
        self.__core = CoreCommand(*self._base_args, **self._base_flags)
        self.__daemon = DaemonCommand(*self._base_args, **self._base_flags)
        self.__debug = DebugCommand(*self._base_args, **self._base_flags)
        self.__help = HelpCommand(*self._base_args, **self._base_flags)
        self.__lib = LibCommand(*self._base_args, **self._base_flags)
        self.__monitor = MonitorCommand(*self._base_args, **self._base_flags)
        self.__outdated = OutdatedCommand(*self._base_args, **self._base_flags)
        self.__sketch = SketchCommand(*self._base_args, **self._base_flags)
        self.__update = UpdateCommand(*self._base_args, **self._base_flags)
        self.__upgrade = UpgradeCommand(*self._base_args, **self._base_flags)
        self.__upload = UploadCommand(*self._base_args, **self._base_flags)
        self.__version = VersionCommand(*self._base_args, **self._base_flags)

    @property
    def board(self):
        """
        The board command wrapper for this :code:`arduino-cli` wrapper

        :type: :class:`pyduinocli.commands.board.BoardCommand`
        """
        return self.__board

    @property
    def burn_bootloader(self):
        """
        The burn-bootloader command wrapper for this :code:`arduino-cli` wrapper

        :type: :class:`pyduinocli.commands.burn_bootloader.BurnBootloaderCommand`
        """
        return self.__burn_bootloader

    @property
    def cache(self):
        """
        The cache command wrapper for this :code:`arduino-cli` wrapper

        :type: :class:`pyduinocli.commands.cache.CacheCommand`
        """
        return self.__cache

    @property
    def compile(self):
        """
        The compile command wrapper for this :code:`arduino-cli` wrapper

        :type: :class:`pyduinocli.commands.compile.CompileCommand`
        """
        return self.__compile

    @property
    def completion(self):
        """
        The completion command wrapper for this :code:`arduino-cli` wrapper

        :type: :class:`pyduinocli.commands.completion.CompletionCommand`
        """
        return self.__completion

    @property
    def config(self):
        """
        The config command wrapper for this :code:`arduino-cli` wrapper

        :type: :class:`pyduinocli.commands.config.ConfigCommand`
        """
        return self.__config

    @property
    def core(self):
        """
        The core command wrapper for this :code:`arduino-cli` wrapper

        :type: :class:`pyduinocli.commands.core.CoreCommand`
        """
        return self.__core

    @property
    def daemon(self):
        """
        The daemon command wrapper for this :code:`arduino-cli` wrapper

        :type: :class:`pyduinocli.commands.daemon.DaemonCommand`
        """
        return self.__daemon

    @property
    def debug(self):
        """
        The debug command wrapper for this :code:`arduino-cli` wrapper

        :type: :class:`pyduinocli.commands.debug.DebugCommand`
        """
        return self.__debug

    @property
    def help(self):
        return self.__help

    @property
    def lib(self):
        """
        The lib command wrapper for this :code:`arduino-cli` wrapper

        :type: :class:`pyduinocli.commands.lib.LibCommand`
        """
        return self.__lib

    @property
    def monitor(self):
        """
        The monitor command wrapper for this :code:`arduino-cli` wrapper

        :type: :class:`pyduinocli.commands.monitor.MonitorCommand`
        """
        return self.__monitor

    @property
    def outdated(self):
        """
        The outdated command wrapper for this :code:`arduino-cli` wrapper

        :type: :class:`pyduinocli.commands.outdated.OutdatedCommand`
        """
        return self.__outdated

    @property
    def sketch(self):
        """
        The sketch command wrapper for this :code:`arduino-cli` wrapper

        :type: :class:`pyduinocli.commands.sketch.SketchCommand`
        """
        return self.__sketch

    @property
    def update(self):
        """
        The update command wrapper for this :code:`arduino-cli` wrapper

        :type: :class:`pyduinocli.commands.update.UpdateCommand`
        """
        return self.__update

    @property
    def upgrade(self):
        """
        The upgrade command wrapper for this :code:`arduino-cli` wrapper

        :type: :class:`pyduinocli.commands.upgrade.UpgradeCommand`
        """
        return self.__upgrade

    @property
    def upload(self):
        """
        The upload command wrapper for this :code:`arduino-cli` wrapper

        :type: :class:`pyduinocli.commands.upload.UploadCommand`
        """
        return self.__upload

    @property
    def version(self):
        """
        The version command wrapper for this :code:`arduino-cli` wrapper

        :type: :class:`pyduinocli.commands.version.VersionCommand`
        """
        return self.__version
