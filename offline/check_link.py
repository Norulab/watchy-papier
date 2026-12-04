"""Check which SDK radio archives contribute bytes to the Watchy V3 ELF."""
import argparse
import re
import subprocess
from collections import Counter
from pathlib import Path

# Binary-only ESP32-S3 archives in ESP-IDF v4.4.7's Wi-Fi, PHY and BT submodules.
RADIO = {
    "libcoexist.a", "libpp.a", "libmesh.a", "libsmartconfig.a", "libcore.a",
    "libespnow.a", "libnet80211.a", "libwapi.a", "libphy.a", "libbtbb.a",
    "librfate.a", "libbttestmode.a", "librftest.a", "libbtdm_app.a",
}


def check_link(elf, map_file, objdump, *, bootloader=False):
    listing = subprocess.check_output([objdump, "-h", str(elf)], text=True).splitlines()
    allocated = []
    for row, flags in zip(listing, listing[1:]):
        section = re.match(r"\s*\d+\s+\S+\s+([0-9a-f]+)\s+([0-9a-f]+)\s+", row)
        if section and "ALLOC" in flags:
            length, start = [int(value, 16) for value in section.groups()]
            if length:
                allocated.append((start, start + length))
    if not allocated:
        raise ValueError("No allocated ELF sections found")
    text = map_file.read_text().split("Linker script and memory map", 1)[1]
    archive_bytes = Counter()
    for line in text.split("Cross Reference Table", 1)[0].splitlines():
        part = re.search(r"\b0x([0-9a-f]+)\s+0x([0-9a-f]+)\s+(.+\.a)\([^)]+\)", line)
        if not part:
            continue
        address, size = int(part[1], 16), int(part[2], 16)
        if size and any(start <= address < end for start, end in allocated):
            archive_bytes[Path(part[3]).name] += size
    expected = {"libbootloader_support.a"} if bootloader else {"libfreertos.a", "libesp_system.a"}
    if not expected <= archive_bytes.keys():
        raise ValueError("Map and ELF did not identify expected ESP-IDF code")
    present = {name: archive_bytes[name] for name in sorted(RADIO & archive_bytes.keys())}
    if present:
        raise ValueError(f"Radio archive bytes linked into this image: {present}")
    print(f"{len(allocated)} allocated ELF sections checked against {len(RADIO)} radio archives.")


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("elf", type=Path)
    args.add_argument("map_file", type=Path)
    args.add_argument("--objdump", default="xtensa-esp32s3-elf-objdump")
    args.add_argument("--bootloader", action="store_true")
    options = args.parse_args()
    check_link(options.elf, options.map_file, options.objdump, bootloader=options.bootloader)
