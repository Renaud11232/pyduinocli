from .abc import ExecutableCommand
from ..parameters import Argument, Flag, StrArgument, StrEnumArgument, BoolFlag
from ..options import Shell


class CompletionCommand(ExecutableCommand):
    """
    This class wraps the call to the :code:`completion` command of :code:`arduino-cli`.
    """

    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("completion"), **flags)

    def __call__(self,
                 shell: Shell,
                 /,
                 no_descriptions: bool | None = None):
        """
        Calls the :code:`completion` command

        :param shell: The shell name that will use completion
        :type shell: str
        :param no_descriptions: Disable completion description for shells that support it
        :type no_descriptions: bool or NoneTYpe
        :return: The output of the related command
        :rtype: dict
        """
        #FIXME: available only in text format
        return self._execute(
            StrEnumArgument(shell),
            no_descriptions=BoolFlag(no_descriptions)
        )
