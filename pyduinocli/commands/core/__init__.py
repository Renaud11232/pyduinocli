from ..abc import Command
from .download import CoreDownloadCommand
from .install import CoreInstallCommand
from .list import CoreListCommand
from .search import CoreSearchCommand
from .uninstall import CoreUninstallCommand
from .update_index import CoreUpdateIndexCommand
from .upgrade import CoreUpgradeCommand
from ...parameters import Argument, Flag, StrArgument


class CoreCommand(Command):
    """
    This class wraps the call to the :code:`core` command of :code:`arduino-cli`.
    """

    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("core"), **flags)
        self.__download = CoreDownloadCommand(*self._base_args, **self._base_flags)
        self.__install = CoreInstallCommand(*self._base_args, **self._base_flags)
        self.__list = CoreListCommand(*self._base_args, **self._base_flags)
        self.__search = CoreSearchCommand(*self._base_args, **self._base_flags)
        self.__uninstall = CoreUninstallCommand(*self._base_args, **self._base_flags)
        self.__update_index = CoreUpdateIndexCommand(*self._base_args, **self._base_flags)
        self.__upgrade = CoreUpgradeCommand(*self._base_args, **self._base_flags)

    @property
    def download(self):
        return self.__download

    @property
    def install(self):
        return self.__install

    @property
    def list(self):
        return self.__list

    @property
    def search(self):
        return self.__search

    @property
    def uninstall(self):
        return self.__uninstall

    @property
    def update_index(self):
        return self.__update_index

    @property
    def upgrade(self):
        return self.__upgrade
