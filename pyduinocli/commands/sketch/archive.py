from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument, BoolFlag


class SketchArchiveCommand(ExecutableCommand):
    def __init__(
        self,
        *args: Argument,
        **flags: Flag
    ):
        super().__init__(*args, StrArgument("archive"), **flags)

    def __call__(self,
        sketch_path: str | None = None,
        archive_path: str | None = None,
        /,
        include_build_dir: bool | None = None,
        overwrite: bool | None = None):
        """
        Calls the :code:`sketch archive` command

        :param sketch_path: The path to the sketch to archive
        :type sketch_path: str
        :param archive_path: The path of the output archive
        :type archive_path: str or NoneType
        :param include_build_dir: Includes the build directory in the archive
        :type include_build_dir: bool or NoneType
        :param overwrite: Overwrites an already existing archive
        :type overwrite: bool or NoneType
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            StrArgument(sketch_path),
            StrArgument(archive_path),
            include_build_dir=BoolFlag(include_build_dir),
            overwrite=BoolFlag(overwrite)
        )
