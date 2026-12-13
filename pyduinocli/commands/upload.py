from .abc import ExecutableCommand
from ..parameters import Argument, Flag, StrArgument, CommaSeparatedStrStrDictFlag, StrFlag, RepeatedStrStrDictFlag, BoolFlag


class UploadCommand(ExecutableCommand):
    """
    This class wraps the call to the :code:`upload` command of :code:`arduino-cli`.
    """

    def __init__(
        self,
        *args: Argument,
        **flags: Flag
    ):
        super().__init__(*args, StrArgument("upload"), **flags)

    def __call__(
        self,
        sketch: str | None = None,
        /,
        board_options: dict[str, str] | None = None,
        discovery_timeout: str | None = None,
        fqbn: str | None = None,
        input_dir: str | None = None,
        input_file: str | None = None,
        port: str | None = None,
        profile: str | None = None,
        programmer: str | None = None,
        protocol: str | None = None,
        upload_field: dict[str, str] | None = None,
        verbose: bool | None = None,
        verify: bool | None = None
    ):
        """
        Calls the :code:`upload` command

        :param sketch: The sketch to upload, cap be the full path or just the name
        :type sketch: str or NoneType
        :param fqbn: The fully qualified board name of the target board
        :type fqbn: str or NoneType
        :param input_dir: A path containing the binaries to upload
        :type input_dir: str or NoneType
        :param input_file: A path to the binary file to upload
        :type input_file: str or NoneType
        :param port: The upload port e.g.: COM10 or /dev/ttyACM0
        :type port: str or NoneType
        :param verify: Verify the uploaded binary after the upload
        :type verify: bool or NoneType
        :param programmer: Programmer to use for the upload process
        :type programmer: str or NoneType
        :param discovery_timeout: Max time to wait for port discovery, e.g.: 30s, 1m (default 5s)
        :type discovery_timeout: str or NoneType
        :param protocol: Upload port protocol, e.g: serial
        :type protocol: str or NoneType
        :param board_options: Board options
        :type board_options: dict or NoneTYpe
        :param profile: Sketch profile to use
        :type profile: str or NoneType
        :param verbose: Optional, turns on verbose mode.
        :type verbose: bool or NoneType
        :param upload_fields: Sets values for fields required to upload
        :type upload_fields: dict or NoneType
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            StrArgument(sketch),
            board_options=CommaSeparatedStrStrDictFlag(board_options),
            discovery_timeout=StrFlag(discovery_timeout),
            fqbn=StrFlag(fqbn),
            input_dir=StrFlag(input_dir),
            input_file=StrFlag(input_file),
            port=StrFlag(port),
            profile=StrFlag(profile),
            programmer=StrFlag(programmer),
            protocol=StrFlag(protocol),
            upload_field=RepeatedStrStrDictFlag(upload_field),
            verbose=BoolFlag(verbose),
            verify=BoolFlag(verify)
        )
