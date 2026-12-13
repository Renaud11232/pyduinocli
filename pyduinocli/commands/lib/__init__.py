from ..abc import Command
from .deps import LibDepsCommand
from .download import LibDownloadCommand
from .examples import LibExamplesCommand
from .install import LibInstallCommand
from .list import LibListCommand
from .search import LibSearchCommand
from .uninstall import LibUninstallCommand
from .update_index import LibUpdateIndexCommand
from .upgrade import LibUpgradeCommand
from ...parameters import Argument, Flag, StrArgument

class LibCommand(Command):
    """
    This class wraps the call to the :code:`lib` command of :code:`arduino-cli`.
    """

    def __init__(
        self,
        *args: Argument,
        **flags: Flag
    ):
        super().__init__(*args, StrArgument("lib"), **flags)
        self.__deps = LibDepsCommand(*self._base_args, **self._base_flags)
        self.__download = LibDownloadCommand(*self._base_args, **self._base_flags)
        self.__examples = LibExamplesCommand(*self._base_args, **self._base_flags)
        self.__install = LibInstallCommand(*self._base_args, **self._base_flags)
        self.__list = LibListCommand(*self._base_args, **self._base_flags)
        self.__search = LibSearchCommand(*self._base_args, **self._base_flags)
        self.__uninstall = LibUninstallCommand(*self._base_args, **self._base_flags)
        self.__update_index = LibUpdateIndexCommand(*self._base_args, **self._base_flags)
        self.__upgrade = LibUpgradeCommand(*self._base_args, **self._base_flags)

    @property
    def deps(self):
        return self.__deps

    @property
    def download(self):
        return self.__download

    @property
    def examples(self):
        return self.__examples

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
