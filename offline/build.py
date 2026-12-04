"""Build and check Papier for Watchy V3 from the pinned SDK sources."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from check_link import check_link

ROOT = Path(__file__).absolute().parent
sys.path.insert(0, str(ROOT.parent / "qa"))
from gallery_v3 import build_image

UPSTREAM_SLEEP = "491ba0093eca43908bda63f9de7df40ab56194b8455b91b1a453b28f9251adb9"
OFFLINE_SLEEP = "c7b97d266d4187a00e80b9f821a88a8eeee3a00ea8a505a9127d9ff1b9b74f5f"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def prepare_sleep_component(packages):
    original = packages / "framework-espidf/components/esp_hw_support"
    if digest(original / "sleep_modes.c") != UPSTREAM_SLEEP:
        raise ValueError("ESP-IDF sleep support differs from the pinned release")
    components = ROOT / "components"
    components.mkdir(exist_ok=True)
    target = components / "esp_hw_support"
    if not target.exists():
        with tempfile.TemporaryDirectory(dir=components) as temp:
            copy = Path(temp) / "esp_hw_support"
            shutil.copytree(original, copy)
            subprocess.run(["patch", "-p1", "-i", ROOT / "esp-idf-sleep.patch"], cwd=copy, check=True)
            if digest(copy / "sleep_modes.c") != OFFLINE_SLEEP:
                raise ValueError("Unexpected result from the offline sleep patch")
            copy.rename(target)
    if digest(target / "sleep_modes.c") != OFFLINE_SLEEP:
        raise ValueError("Unexpected local SDK sleep configuration")
    return target / "sleep_modes.c"


def verify(build, packages, output, sleep_source):
    config = json.loads((build / "config/sdkconfig.json").read_text())
    for key, expected in {
        "IDF_TARGET": "esp32s3", "ARDUINO_VARIANT": "esp32s3", "BT_ENABLED": False,
        "ESP32_WIFI_SW_COEXIST_ENABLE": False, "PARTITION_TABLE_CUSTOM": True,
        "PARTITION_TABLE_CUSTOM_FILENAME": "default_8MB.csv",
    }.items():
        if config.get(key, False) != expected:
            raise ValueError(f"Unexpected {key}: {config.get(key)}")
    commands = json.loads((build / "compile_commands.json").read_text())
    sleep_files = {Path(entry["file"]).resolve() for entry in commands
                   if Path(entry["file"]).name == "sleep_modes.c"}
    if sleep_files != {sleep_source.resolve()}:
        raise ValueError(f"Unexpected SDK sleep inputs: {sleep_files}")
    tool = packages / "toolchain-xtensa-esp32s3/bin/xtensa-esp32s3-elf-objdump"
    maps = list(build.glob("*.map"))
    if len(maps) != 1:
        raise ValueError("Expected one application link map")
    check_link(build / "firmware.elf", maps[0], tool)
    check_link(build / "bootloader.elf", build / "bootloader/bootloader.map", tool, bootloader=True)
    build_image(build, packages, output, sdk_ota=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-only", action="store_true", help="check an existing build")
    build = ROOT / ".pio/build/watchy-v3"
    parser.add_argument("--output", type=Path, default=build / "Papier-V3-Offline-1.0.1.bin")
    options = parser.parse_args()
    packages = Path(os.environ.get("PLATFORMIO_CORE_DIR", Path.home() / ".platformio")) / "packages"
    pio = [sys.executable, "-m", "platformio"]
    if not options.check_only:
        subprocess.run([*pio, "pkg", "install", "-e", "watchy-v3"], cwd=ROOT, check=True)
    sleep_source = prepare_sleep_component(packages)
    if not options.check_only:
        subprocess.run([*pio, "run", "-e", "watchy-v3"], cwd=ROOT, check=True)
    verify(build, packages, options.output, sleep_source)


if __name__ == "__main__":
    main()
