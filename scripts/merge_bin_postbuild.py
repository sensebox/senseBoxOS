Import("env")

import os

board = env.BoardConfig()
platform = env.PioPlatform()


def after_build(source, target, env):
    build_dir = env.subst("$BUILD_DIR")
    project_dir = env.subst("$PROJECT_DIR")
    framework_dir = platform.get_package_dir("framework-arduinoespressif32")
    esptool_dir = platform.get_package_dir("tool-esptoolpy")
    variant_dir = os.path.join(framework_dir, "variants", board.get("build.variant"))

    def pick(name, fallback):
        root_path = os.path.join(project_dir, name)
        return root_path if os.path.isfile(root_path) else fallback

    bootloader = pick("bootloader.bin", os.path.join(variant_dir, "bootloader-tinyuf2.bin"))
    partitions = pick("partitions.bin", os.path.join(build_dir, "partitions.bin"))
    boot_app0 = pick("boot_app0.bin", os.path.join(framework_dir, "tools", "partitions", "boot_app0.bin"))
    firmware = os.path.join(build_dir, "firmware.bin")

    version = "0.0.0"
    for define in env.get("CPPDEFINES", []):
        name = define[0] if isinstance(define, (list, tuple)) else define
        if name == "SENSEBOX_OS_VERSION":
            version = define[1].strip('\\"') if isinstance(define, (list, tuple)) else version
            break

    out = os.path.join(build_dir, "merged-basic-v%s.bin" % version)

    # Use the exact same values PlatformIO's own elf2image action used to
    # build firmware.bin, instead of re-deriving them from the board
    # manifest (board.get("build.flash_mode") can disagree with what
    # __get_board_flash_mode() actually resolves to, e.g. "qio" vs "dio"
    # on PSRAM boards — mismatching the bootloader header hangs the boot).
    flash_mode = env.subst("${__get_board_flash_mode(__env__)}")
    flash_freq = env.subst("${__get_board_f_image(__env__)}")
    flash_size = board.get("upload.flash_size", "4MB")
    chip = board.get("build.mcu", "esp32")

    cmd = [
        env.subst("$PYTHONEXE"),
        os.path.join(esptool_dir, "esptool.py"),
        "--chip", chip,
        "merge_bin", "-o", out,
        "--flash_mode", flash_mode,
        "--flash_freq", flash_freq,
        "--flash_size", flash_size,
        "0x1000", bootloader,
        "0x8000", partitions,
        "0xe000", boot_app0,
        "0x10000", firmware,
    ]

    for offset, rel_path in board.get("upload.arduino.flash_extra_images", []):
        cmd += [offset, os.path.join(framework_dir, rel_path)]

    env.Execute(" ".join('"%s"' % c if " " in str(c) else str(c) for c in cmd))
    print("Merged image written to %s" % out)


env.AddPostAction("buildprog", after_build)
