# Papier on Watchy V3

This offline edition is for the ESP32-S3 Watchy V3 with 8 MB flash. It shows a 24-hour clock, weekday and date. Set the watch to local time using **Menu → Set Time**. Down increases a value, Up decreases it, Back returns to the previous field and Menu advances. Press Menu on the day field to save. The watch retains its clock in normal deep sleep. After a loss of power, check the time.

## Install over USB

Download `Papier-V3-Offline-1.0.1.bin` from the release. Installation replaces the firmware and may overwrite settings. Check the revision printed on your watch. Enter the V3 download mode described by SQFMI, then identify the correct USB port. Run this command in an environment with esptool 4.5.1 and replace `PORT` with that port. Press Reset after flashing. The image contains its own bootloader and is written at address zero. [SQFMI USB instructions](https://watchy.sqfmi.com/docs/getting-started/)

```sh
python -m esptool --chip esp32s3 --port PORT write_flash 0x0 Papier-V3-Offline-1.0.1.bin
```

Hardware testing is pending. The release checks cover compilation, the ESP32-S3 image and its partitions, the clock editor with simulated buttons, and the drawing code on a host computer.

## Build from this source

Install Python 3.11, Git, the `patch` command, and a C++14 host compiler. From the repository root, run the following in a Python virtual environment. PlatformIO downloads the frameworks and toolchain on the first run.

```sh
python -m pip install platformio==6.2.0
python offline/build.py
python offline/test_ui.py
```

The build produces `offline/.pio/build/watchy-v3/Papier-V3-Offline-1.0.1.bin`. The script copies the pinned ESP-IDF sleep component into the project and applies the supplied patch. The V3 clock does not initialize the radio subsystem. The patch removes the SDK deep-sleep calls that would otherwise pull the RF driver into this image. The remaining USB, wake-up and deep-sleep code comes from ESP-IDF. The shared SDK installation retains its original files.

Before merging, the script checks the actual SDK configuration, the selected sleep source, and the application and bootloader ELF/link maps against 14 radio archives. It verifies both ESP32-S3 image hashes and flash sizes, checks the partition table, and compares bootloader, partitions, initial OTA data and application with the merged bytes. The SDK generates 8 KiB of erased OTA selection data for a fresh installation. The app builds its first clock value from the build date and time. Set the correct local time after installation.

## Source and notices

Norulab adapted the Watchy V3 driver from SQFMI Watchy 1.4.15 at `d1d233c43b36cac23bccc6abeae998aa3e27724e`. Its display, button, vibration, accelerometer and clock code lives in `lib/WatchyOffline`. SQFMI's licence and the DSEG menu font licence are in that directory. The digits on the watch face use the separate Bitstream/DejaVu notices. The build pins the ESP-IDF 4.4.7 and Arduino-ESP32 2.0.17 packages, GxEPD2 and the remaining Arduino libraries. The release includes the framework and library source snapshot with its notices. [V3 licence](../LICENSE-V3.md) · [Watch-face digits](../licence-chiffres.txt) · [Build configuration](platformio.ini) · [Upstream Watchy](https://github.com/sqfmi/Watchy/tree/d1d233c43b36cac23bccc6abeae998aa3e27724e)
