from ..abc import Command
from ...parameters import Argument, Flag, StrArgument
from .attach import BoardAttachCommand
from .details import BoardDetailsCommand
from .list import BoardListCommand
from .listall import BoardListallCommand
from .search import BoardSearchCommand


class BoardCommand(Command):
    """
    This class wraps the call to the :code:`board` command of :code:`arduino-cli`
    """

    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("board"), **flags)
        self.__attach = BoardAttachCommand(*self._base_args, **self._base_flags)
        self.__details = BoardDetailsCommand(*self._base_args, **self._base_flags)
        self.__list = BoardListCommand(*self._base_args, **self._base_flags)
        self.__listall = BoardListallCommand(*self._base_args, **self._base_flags)
        self.__search = BoardSearchCommand(*self._base_args, **self._base_flags)

    @property
    def attach(self):
        return self.__attach

    @property
    def details(self):
        return self.__details

    @property
    def list(self):
        return self.__list

    @property
    def listall(self):
        return self.__listall

    @property
    def search(self):
        return self.__search
