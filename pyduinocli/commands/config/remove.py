from ..abc import ExecutableCommand
from ...parameters import Argument, Flag, StrArgument


class ConfigRemoveCommand(ExecutableCommand):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("remove"), **flags)

    def __call__(self,
                 setting: str,
                 value: str,
                 *values: str):
        """
        Calls the :code:`config remove` command

        :param setting: The name of the setting from which values will be removed
        :type setting: str
        :param values: The list of values to remove
        :type values: list
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            StrArgument(setting),
            StrArgument(value),
            *(StrArgument(v) for v in values)
        )
