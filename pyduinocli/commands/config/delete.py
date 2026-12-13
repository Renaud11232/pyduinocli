from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument


class ConfigDeleteCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("delete"), **flags)

    def __call__(self,
                 setting: str):
        """
        Calls the :code:`config delete` command

        :param setting: The name of the setting to delete
        :type setting: str
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(StrArgument(setting))
