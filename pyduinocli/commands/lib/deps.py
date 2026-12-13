from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument, BoolFlag


class LibDepsCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("deps"), **flags)

    def __call__(
        self,
        library: str,
        /,
        no_overwrite: bool | None = None
    ):
        """
        Calls the :code:`lib deps` command

        :param library: The name of the library for dependency checking
        :type library: str
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            StrArgument(library),
            no_overwrite=BoolFlag(no_overwrite)
        )