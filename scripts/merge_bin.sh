#!/usr/bin/env bash
# Merges the firmware built from this repo with the standard bootloader,
# partition table, boot_app0 and TinyUF2 stub into one flashable image.
set -euo pipefail

ENV_NAME="${1:-sensebox_mcu_esp32s2}"

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BUILD_DIR="$REPO_DIR/.pio/build/$ENV_NAME"
FRAMEWORK_DIR="$HOME/.platformio/packages/framework-arduinoespressif32"
VARIANT_DIR="$FRAMEWORK_DIR/variants/$ENV_NAME"
ESPTOOL="$HOME/.platformio/packages/tool-esptoolpy/esptool.py"

if [ ! -f "$BUILD_DIR/firmware.bin" ]; then
    echo "No firmware.bin found for env '$ENV_NAME'. Run 'pio run -e $ENV_NAME' first." >&2
    exit 1
fi

for f in bootloader.bin partitions.bin boot_app0.bin; do
    if [ ! -f "$REPO_DIR/$f" ]; then
        echo "Missing $REPO_DIR/$f" >&2
        exit 1
    fi
done

OUT="$BUILD_DIR/mergedOTA.bin"

python3 "$ESPTOOL" --chip esp32s2 merge_bin -o "$OUT" \
    --flash_mode qio --flash_freq 80m --flash_size 4MB \
    0x1000   "$REPO_DIR/bootloader.bin" \
    0x8000   "$REPO_DIR/partitions.bin" \
    0xe000   "$REPO_DIR/boot_app0.bin" \
    0x10000  "$BUILD_DIR/firmware.bin" \
    0x2d0000 "$VARIANT_DIR/tinyuf2.bin"

echo "Merged image written to $OUT"
