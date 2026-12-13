from ..abc import Command
from ...parameters import Argument, Flag, StrArgument
from .clean import CacheCleanCommand


class CacheCommand(Command):
    """
    This class wraps the call to the :code:`cache` command of :code:`arduino-cli`.
    """

    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("cache"), **flags)
        self.__clean = CacheCleanCommand(*self._base_args, **self._base_flags)

    @property
    def clean(self):
        return self.__clean
