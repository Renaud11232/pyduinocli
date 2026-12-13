from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument


class ConfigAddCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("add"), **flags)

    def __call__(self,
                 setting: str,
                 value: str,
                 *values: str):
        """
        Calls the :code:`config add` command

        :param setting_name: The name of the setting to add
        :type setting_name: str
        :param values: The values to add to the setting
        :type values: list
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            StrArgument(setting),
            StrArgument(value),
            *(StrArgument(v) for v in values)
        )
