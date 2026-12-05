"""Build the Watchy V3 gallery image from a completed PlatformIO build."""
import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory


def build_image(build, packages, output, *, sdk_ota=False):
    framework = packages / "framework-arduinoespressif32" / "tools"
    esptool = [sys.executable, packages / "tool-esptoolpy" / "esptool.py", "--chip", "esp32s3"]
    parts = {
        0x0000: build / "bootloader.bin",
        0x8000: build / "partitions.bin",
        0xE000: build / "ota_data_initial.bin" if sdk_ota else framework / "partitions" / "boot_app0.bin",
        0x10000: build / "firmware.bin",
    }
    if sdk_ota and parts[0xE000].read_bytes() != b"\xff" * 8192:
        raise ValueError("Unexpected initial OTA data for the offline image")
    for offset in (0x0000, 0x10000):
        report = subprocess.check_output([*esptool, "image_info", "-v", "2", parts[offset]], text=True)
        if not all(re.search(pattern, report, re.M | re.I) for pattern in (
            r"^Chip ID: 9$", r"^Flash size: 8MB$", r"^Checksum: .+\(valid\)$",
            r"^Validation hash: .+\(valid\)$",
        )):
            raise ValueError(f"{parts[offset].name} is not a verified ESP32-S3 8 MB image")
    if parts[0x10000].stat().st_size > 0x330000:
        raise ValueError("Application exceeds app0 in default_8MB.csv")

    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as temp:
        table = Path(temp) / "expected-partitions.bin"
        subprocess.run([sys.executable, framework / "gen_esp32part.py",
                        framework / "partitions" / "default_8MB.csv", table], check=True)
        if table.read_bytes() != parts[0x8000].read_bytes():
            raise ValueError("Unexpected partition layout for Watchy V3")
        merged = Path(temp) / "merged.bin"
        options = [arg for offset, path in parts.items() for arg in (hex(offset), path)]
        subprocess.run([*esptool, "merge_bin", "-o", merged, *options], check=True)
        data = merged.read_bytes()
        end = 0
        for offset, path in parts.items():
            section = path.read_bytes()
            if data[end:offset] != b"\xff" * (offset - end) or data[offset:offset + len(section)] != section:
                raise ValueError(f"Merged image differs from {path.name} at {offset:#x}")
            end = offset + len(section)
        if len(data) != end:
            raise ValueError("Unexpected trailing data")
        merged.replace(output)
    print(f"{output.name}  {len(data)} bytes  SHA-256 {hashlib.sha256(data).hexdigest()}")


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    core = Path(os.environ.get("PLATFORMIO_CORE_DIR", Path.home() / ".platformio"))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", type=Path, default=root / ".pio/build/watchy-v3")
    parser.add_argument("--packages", type=Path, default=core / "packages")
    parser.add_argument("--output", type=Path, default=root / ".pio/build/watchy-v3/papier-watchy-v3-merged.bin")
    args = parser.parse_args()
    build_image(args.build, args.packages, args.output)
