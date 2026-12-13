from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument


class CoreDownloadCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("download"), **flags)

    def __call__(self,
                 core: str,
                 *cores: str):
        """
        Calls the :code:`core download` command

        :param downloads: A list of cores to download
        :type downloads: list
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            StrArgument(core),
            *(StrArgument(c) for c in cores)
        )