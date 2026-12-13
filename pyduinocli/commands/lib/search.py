from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument, BoolFlag


class LibSearchCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("search"), **flags)

    def __call__(
        self,
        *search_terms: str,
        names: bool | None = None,
        omit_releases_details: bool | None = None
    ):
        """
        Calls the :code:`lib search` command

        :param keywords: A list of keywords to use to search, if None, all libraries will show up
        :type keywords: list or NoneType
        :param omit_releases_details: Omit library details far all versions except the latest (produce a more compact JSON output).
        :type omit_releases_details: bool or NoneType
        :param names: Only shows libraries names
        :type names: bool or NoneType
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            *(StrArgument(st) for st in search_terms),
            names=BoolFlag(names),
            omit_releases_details=BoolFlag(omit_releases_details)
        )