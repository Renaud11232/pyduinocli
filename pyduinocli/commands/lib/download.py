from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument


class LibDownloadCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("download"), **flags)

    def __call__(
        self,
        library: str,
        *libraries: str
    ):
        """
        Calls the :code:`lib download` command

        :param downloads: A list of libraries to download
        :type downloads: list
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            StrArgument(library),
            *(StrArgument(l) for l in libraries)
        )