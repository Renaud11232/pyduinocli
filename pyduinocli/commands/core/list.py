from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument, BoolFlag


class CoreListCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("list"), **flags)

    def __call__(self,
                 /,
                 all: bool | None = None,
                 updatable: bool | None = None):
        """
        Calls the :code:`core list` command

        :param updatable: Only shows cores that are not up to date
        :type updatable: bool or NoneType
        :param all: Shows all installed and non installed cores (also shows manually installed cores)
        :type all: bool or NoneType
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            all=BoolFlag(all),
            updatable=BoolFlag(updatable)
        )