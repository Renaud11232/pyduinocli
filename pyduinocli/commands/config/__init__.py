from ..abc import Command
from ...parameters import Argument, Flag, StrArgument
from .add import ConfigAddCommand
from .delete import ConfigDeleteCommand
from .dump import ConfigDumpCommand
from .get import ConfigGetCommand
from .init import ConfigInitCommand
from .remove import ConfigRemoveCommand
from .set import ConfigSetCommand


class ConfigCommand(Command):
    """
    This class wraps the call to the :code:`config` command of :code:`arduino-cli`.
    """

    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("config"), **flags)
        self.__add = ConfigAddCommand(*self._base_args, **self._base_flags)
        self.__delete = ConfigDeleteCommand(*self._base_args, **self._base_flags)
        self.__dump = ConfigDumpCommand(*self._base_args, **self._base_flags)
        self.__get = ConfigGetCommand(*self._base_args, **self._base_flags)
        self.__init = ConfigInitCommand(*self._base_args, **self._base_flags)
        self.__remove = ConfigRemoveCommand(*self._base_args, **self._base_flags)
        self.__set = ConfigSetCommand(*self._base_args, **self._base_flags)

    @property
    def add(self):
        return self.__add

    @property
    def delete(self):
        return self.__delete

    @property
    def dump(self):
        return self.__dump

    @property
    def get(self):
        return self.__get

    @property
    def init(self):
        return self.__init

    @property
    def remove(self):
        return self.__remove

    @property
    def set(self):
        return self.__set
