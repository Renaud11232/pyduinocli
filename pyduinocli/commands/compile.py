from parameters import BoolFlag
from .abc import ExecutableCommand
from ..parameters import Argument, Flag, StrArgument, CommaSeparatedStrStrDictFlag, StrFlag, IntFlag, CommaSeparatedStrListFlag, StrEnumEqualFlag, StrEnumFlag
from ..options import ShowProperties, Warnings


class CompileCommand(ExecutableCommand):
    """
    This class wraps the call to the :code:`compile` command of :code:`arduino-cli`.
    """

    def __init__(self,
                 *args: Argument,
                 **flags: Flag):
        super().__init__(*args, StrArgument("compile"), **flags)

    def __call__(self,
                 sketch: str | None = None,
                 /,
                 board_options: dict[str, str] | None = None,
                 build_cache_path: str | None = None,
                 build_path: str | None = None,
                 build_property: dict[str, str] | None = None,
                 clean: bool | None = None,
                 discovery_timeout: str | None = None,
                 dump_profile: bool | None = None,
                 encrypt_key: str | None = None,
                 export_binaries: bool | None = None,
                 fqbn: str | None = None,
                 jobs: int | None = None,
                 keys_keychain: str | None = None,
                 libraries: list[str] | None = None,
                 library: list[str] | None = None,
                 only_compilation_database: bool | None = None,
                 optimize_for_debug: bool | None = None,
                 output_dir: str | None = None,
                 port: str | None = None,
                 preprocess: bool | None = None,
                 profile: str | None = None,
                 programmer: str | None = None,
                 protocol: str | None = None,
                 quiet: bool | None = None,
                 show_properties: ShowProperties | None = None,
                 sign_key: str | None = None,
                 upload: bool | None = None,
                 verbose: bool | None = None,
                 verify: bool | None = None,
                 warnings: Warnings | None = None):
        """
        Calls the :code:`compile` command

        :param sketch: The sketch to compile, can also be a path to a sketch
        :type sketch: str
        :param build_cache_path: Builds of 'core.a' are saved into this path to be cached and reused.
        :type build_cache_path: str or NoneType
        :param build_path: Path where to save compiled files. If omitted, a directory will be created in the default temporary path of your OS.
        :type build_path: str or NoneType
        :param build_property: Override build properties with custom values.
        :type build_property: list or NoneType
        :param fqbn: Fully Qualified Board Name, e.g.: arduino:avr:uno
        :type fqbn: str or NoneType
        :param output_dir: Save build artifacts in this directory.
        :type output_dir: str or NoneType
        :param port: Upload port, e.g.: COM10 or /dev/ttyACM0
        :type port: str or NoneType
        :param preprocess: Print preprocessed code to stdout instead of compiling.
        :type preprocess: bool or NoneType
        :param show_properties: Show build properties. The properties are expanded, use show_properties="unexpanded" if you want them exactly as they are defined. (default "disabled")
        :type show_properties: str, bool or NoneType
        :param upload: Upload the binary after the compilation.
        :type upload: bool or NoneType
        :param verify: Verify uploaded binary after the upload.
        :type verify: bool or NoneType
        :param warnings: Optional, can be "none", "default", "more" and "all". Defaults to "none". Used to tell gcc which warning level to use (-W flag). (default "none")
        :type warnings: str or NoneType
        :param libraries: List of custom libraries dir paths separated by commas. Or can be used multiple times for multiple libraries dir paths.
        :type libraries: list or NoneType
        :param library: List of paths to libraries root folders. Libraries set this way have top priority in case of conflicts. Can be used multiple times for different libraries.
        :type library: list or NoneType
        :param optimize_for_debug: Optional, optimize compile output for debugging, rather than for release.
        :type optimize_for_debug: bool or NoneType
        :param export_binaries: If set built binaries will be exported to the sketch folder.
        :type export_binaries: bool or NoneType
        :param programmer: Optional, use the specified programmer to upload.
        :type programmer: str or NoneType
        :param clean: Optional, cleanup the build folder and do not use any cached build.
        :type clean: bool or NoneType
        :param only_compilation_database: Just produce the compilation database, without actually compiling.
        :type only_compilation_database: bool or NoneType
        :param discovery_timeout: Max time to wait for port discovery, e.g.: 30s, 1m (default 5s)
        :type discovery_timeout: str or NoneType
        :param protocol: Upload port protocol, e.g: serial
        :type protocol: str or NoneType
        :param board_options: Board options
        :type board_options: dict or NoneType
        :param encrypt_key: The name of the custom encryption key to use to encrypt a binary during the compile process. Used only by the platforms that support it.
        :type encrypt_key: str or NoneType
        :param keys_keychain: The path of the dir to search for the custom keys to sign and encrypt a binary. Used only by the platforms that support it.
        :type keys_keychain: str or NoneType
        :param sign_key: The name of the custom signing key to use to sign a binary during the compile process. Used only by the platforms that support it.
        :type sign_key: str or NoneType
        :param dump_profile: Create and print a profile configuration from the build.
        :type dump_profile: bool or NoneType
        :param profile: Sketch profile to use
        :type profile: str or NoneType
        :param verbose: Optional, turns on verbose mode
        :type verbose: bool or NoneType
        :return: The output of the related command
        :rtype: dict
        """
        return self._execute(
            StrArgument(sketch),
            board_options=CommaSeparatedStrStrDictFlag(board_options),
            build_cache_path=StrFlag(build_cache_path),
            build_path=StrFlag(build_path),
            build_property=CommaSeparatedStrStrDictFlag(build_property),
            clean=BoolFlag(clean),
            discovery_timeout=StrFlag(discovery_timeout),
            dump_profile=BoolFlag(dump_profile),
            encrypt_key=StrFlag(encrypt_key),
            export_binaries=BoolFlag(export_binaries),
            fqbn=StrFlag(fqbn),
            jobs=IntFlag(jobs),
            keys_keychain=StrFlag(keys_keychain),
            libraries=CommaSeparatedStrListFlag(libraries),
            library=CommaSeparatedStrListFlag(library),
            only_compilation_database=BoolFlag(only_compilation_database),
            optimize_for_debug=BoolFlag(optimize_for_debug),
            output_dir=StrFlag(output_dir),
            port=StrFlag(port),
            preprocess=BoolFlag(preprocess),
            profile=StrFlag(profile),
            programmer=StrFlag(programmer),
            protocol=StrFlag(protocol),
            quiet=BoolFlag(quiet),
            show_properties=StrEnumEqualFlag(show_properties),
            sign_key=StrFlag(sign_key),
            upload=BoolFlag(upload),
            verbose=BoolFlag(verbose),
            verify=BoolFlag(verify),
            warnings=StrEnumFlag(warnings)
        )
