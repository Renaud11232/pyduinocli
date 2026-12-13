from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument


class LibUpgradeCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("upgrade"), **flags)

    def __call__(
        self,
        *libraries: str
    ):
        """
        Calls the :code:`lib upgrade` command

        :param upgrades: A list of libraries to upgrade, if None, all libraries will be upgraded
        :type upgrades: list or NoneType
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            *(StrArgument(l) for l in libraries)
        )
