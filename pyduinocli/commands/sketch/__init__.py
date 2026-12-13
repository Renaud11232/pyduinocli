from ..abc import Command
from .archive import SketchArchiveCommand
from .new import SketchNewCommand
from ...parameters import Argument, Flag, StrArgument


class SketchCommand(Command):
    """
    This class wraps the call to the :code:`sketch` command of :code:`arduino-cli`.
    """

    def __init__(
        self,
        *args: Argument,
        **flags: Flag
    ):
        super().__init__(*args, StrArgument("sketch"), **flags)
        self.__archive = SketchArchiveCommand(*self._base_args, **self._base_flags)
        self.__new = SketchNewCommand(*self._base_args, **self._base_flags)

    @property
    def archive(self):
        return self.__archive

    @property
    def new(self):
        return self.__new
