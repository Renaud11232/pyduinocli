from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument, BoolFlag


class CoreUpgradeCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("upgrade"), **flags)

    def __call__(self,
                 *cores: str,
                 run_post_install: bool | None = None,
                 run_pre_uninstall: bool | None = None,
                 skip_post_install: bool | None = None,
                 skip_pre_uninstall: bool | None = None):
        """
        Calls the :code:`core upgrade` command

        :param upgrades: A list of cores to upgrade, if None, all cores will be upgraded
        :type upgrades: list or NoneType
        :param run_post_install: Force run of post-install scripts
        :type run_post_install: bool or NoneType
        :param skip_post_install: Force skip of post-install scripts
        :type skip_post_install: bool or NoneType
        :param run_pre_uninstall: Force run of pre-uninstall scripts (if the CLI is not running interactively).
        :type run_pre_uninstall: bool or NoneType
        :param skip_pre_uninstall: Force skip of pre-uninstall scripts (if the CLI is running interactively).
        :type skip_pre_uninstall: bool or NoneType
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            *(StrArgument(c) for c in cores),
            run_post_install=BoolFlag(run_post_install),
            run_pre_uninstall=BoolFlag(run_pre_uninstall),
            skip_post_install=BoolFlag(skip_post_install),
            skip_pre_uninstall=BoolFlag(skip_pre_uninstall)
        )