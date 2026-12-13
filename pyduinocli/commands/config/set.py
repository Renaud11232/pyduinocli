from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument


class ConfigSetCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("set"), **flags)

    def __call__(self,
                 setting: str,
                 value: str,
                 *values: str):
        """
        Calls the :code:`config set` command

        :param setting: The name of the setting to set
        :type setting: str
        :param values: The list of values to set
        :type values: list
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            StrArgument(setting),
            StrArgument(value),
            *(StrArgument(v) for v in values)
        )
