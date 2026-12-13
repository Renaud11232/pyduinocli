from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument


class LibUninstallCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("uninstall"), **flags)

    def __call__(
        self,
        library: str,
        *libraries: str
    ):
        """
        Calls the :code:`lib uninstall` command

        :param uninstalls: A list of libraries to uninstall
        :type uninstalls: list
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            StrArgument(library),
            *(StrArgument(l) for l in libraries)
        )