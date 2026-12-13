from .abc import ExecutableCommand
from ..parameters import Argument, Flag, StrArgument, BoolFlag


class UpdateCommand(ExecutableCommand):
    """
    This class wraps the call to the :code:`update` command of :code:`arduino-cli`.
    """

    def __init__(
        self,
        *args: Argument,
        **flags: Flag
    ):
        super().__init__(*args, StrArgument("update"), **flags)

    def __call__(
        self,
        /,
        show_outdated: bool | None = None
    ):
        """
        Calls the :code:`update` command

        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            show_outdated=BoolFlag(show_outdated)
        )
