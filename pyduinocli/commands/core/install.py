from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument, BoolFlag


class CoreInstallCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("install"), **flags)

    def __call__(self,
                 core: str,
                 *cores: str,
                 no_overwrite: bool | None = None,
                 run_post_install: bool | None = None,
                 run_pre_uninstall: bool | None = None,
                 skip_post_install: bool | None = None,
                 skip_pre_uninstall: bool | None = None):
        """
        Calls the :code:`core install` command

        :param installs: A list of cores to install
        :type installs: list
        :param run_post_install: Force run of post-install scripts
        :type run_post_install: bool or NoneType
        :param skip_post_install: Force skip of post-install scripts
        :type skip_post_install: bool or NoneType
        :param no_overwrite: Do not overwrite already installed platforms
        :type no_overwrite: bool or NoneType
        :param run_pre_uninstall: Force run of pre-uninstall scripts (if the CLI is not running interactively)
        :type run_pre_uninstall: bool or NoneType
        :param skip_pre_uninstall: Force skip of pre-uninstall scripts (if the CLI is running interactively).
        :type skip_pre_uninstall: bool or NoneType
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            StrArgument(core),
            *(StrArgument(c) for c in cores),
            no_overwrite=BoolFlag(no_overwrite),
            run_post_install=BoolFlag(run_post_install),
            run_pre_uninstall=BoolFlag(run_pre_uninstall),
            skip_post_install=BoolFlag(skip_post_install),
            skip_pre_uninstall=BoolFlag(skip_pre_uninstall)
        )