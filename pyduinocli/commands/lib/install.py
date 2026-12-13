from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument, BoolFlag


class LibInstallCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("install"), **flags)

    def __call__(
        self,
        library: str,
        *libraries: str,
        git_url: bool | None = None,
        install_in_builtin_dir: bool | None = None,
        no_deps: bool | None = None,
        no_overwrite: bool | None = None,
        zip_path: bool | None = None
    ):
        """
        Calls the :code:`lib install` command

        :param libraries: A list of libraries to install
        :type libraries: list or NoneType
        :param git_urls: A list of git repositories containing libraries to install
        :type git_urls: list or NoneType
        :param zip_paths: A list of paths to zip files to install
        :type zip_paths: list or NoneType
        :param no_overwrite: Do not overwrite already installed libraries.
        :type no_overwrite: bool or NoneType
        :param install_in_builtin_dir: Install libraries in the IDE-Builtin directory
        :type install_in_builtin_dir: bool or NoneType
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            StrArgument(library),
            *(StrArgument(l) for l in libraries),
            git_url=BoolFlag(git_url),
            install_in_builtin_dir=BoolFlag(install_in_builtin_dir),
            no_deps=BoolFlag(no_deps),
            no_overwrite=BoolFlag(no_overwrite),
            zip_path=BoolFlag(zip_path)
        )