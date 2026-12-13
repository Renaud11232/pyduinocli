import json
from abc import ABC
from subprocess import Popen, PIPE
from ..parameters import Argument, Flag
from pyduinocli.errors.arduinoerror import ArduinoError


class Command(ABC):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        self._base_args = list(args)
        self._base_flags = dict(flags)


class ExecutableCommand(Command, ABC):
    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, **flags)

    @staticmethod
    def __convert_args(*args: Argument) -> list[str]:
        arguments = []
        for arg in args:
            converted = arg.convert()
            if converted is not None:
                arguments.append(converted)
        return arguments

    @staticmethod
    def __convert_kwargs(**kwargs: Flag) -> list[str]:
        arguments = []
        for key, value in kwargs.items():
            arguments.extend(value.convert(key))
        return arguments

    def _execute(self,
                 *args: Argument,
                 **flags: Flag):
        command = ExecutableCommand.__convert_args(*self._base_args)
        command.extend(ExecutableCommand.__convert_args(*args))
        command.extend(ExecutableCommand.__convert_kwargs(**self._base_flags))
        command.extend(ExecutableCommand.__convert_kwargs(**flags))
        p = Popen(command, stdout=PIPE, stderr=PIPE)
        stdout, stderr = p.communicate()
        stdout = stdout.decode("utf-8").strip()
        stderr = stderr.decode("utf-8").strip()
        result = dict(
            __stdout=stdout,
            __stderr=stderr,
            result=self.__parse_output(stdout)
        )
        if p.returncode != 0:
            raise ArduinoError(result)
        return result

    @staticmethod
    def __parse_output(data):
        try:
            return json.loads(data)
        except ValueError:
            return data
