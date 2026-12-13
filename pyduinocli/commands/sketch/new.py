from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument, BoolFlag


class SketchNewCommand(ExecutableCommand):
    def __init__(
        self,
        *args: Argument,
        **flags: Flag
    ):
        super().__init__(*args, StrArgument("new"), **flags)

    def __call__(
        self,
        sketch: str,
        /,
        overwrite: bool | None = None):
        """
        Calls the :code:`sketch new` command

        :param sketch: The name of the sketch to create
        :type sketch: str
        :param overwrite: Overwrites an existing .ino sketch.
        :type overwrite: bool or NoneType
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            StrArgument(sketch),
            overwrite=BoolFlag(overwrite)
        )
