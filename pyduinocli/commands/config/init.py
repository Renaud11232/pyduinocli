from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument, StrFlag, BoolFlag


class ConfigInitCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("init"), **flags)

    def __call__(self,
                 /,
                 dest_dir: str | None = None,
                 dest_file: str | None = None,
                 overwrite: bool | None = None):
        """
        Calls the :code:`config init` command

        :param dest_dir: The directory where to save the file
        :type dest_dir: str or NoneType
        :param dest_file: A path where the file will be saved
        :type dest_file: str or NoneType
        :param overwrite: Overwrites an existing file
        :type overwrite: bool or NoneType
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            dest_dir=StrFlag(dest_dir),
            dest_file=StrFlag(dest_file),
            overwrite=BoolFlag(overwrite)
        )
