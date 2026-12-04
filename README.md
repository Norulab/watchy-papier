# Papier for Watchy

Papier is a 200 × 200 monochrome watch face by [Norulab](https://norulab.com/). Large serif numerals sit above a fine rule, followed by the weekday and date. The time uses the 24-hour clock. The face reads the watch’s RTC and draws once per normal watch-face refresh.

![Papier at 10:08 on Thursday 3 December](qa/papier.bmp)

## Build for Watchy v2.0

Install PlatformIO Core 6.2.0. In this directory run `pio run -e watchy-v20`. The output is `.pio/build/watchy-v20/firmware.bin`. The build targets the original ESP32 Watchy revision 2.0. Use the board revision printed on your hardware when choosing firmware. [Watchy library](https://github.com/sqfmi/Watchy/tree/d1d233c43b36cac23bccc6abeae998aa3e27724e) · [Watchy documentation](https://watchy.sqfmi.com/docs/create-watchface/)

## Install on Watchy v2.0

Connect the ESP32 Watchy v2.0 over USB. From the project directory, `pio device list` shows the connected serial ports. Run `pio run -e watchy-v20 -t upload --upload-port PORT`, replacing `PORT` with the port of that Watchy. PlatformIO builds and uploads the firmware with the settings from this project. The upload replaces the current watch firmware. [SQFMI setup and upload guide](https://watchy.sqfmi.com/docs/getting-started/)

The [Papier 1.0.0 hardware preview](https://github.com/Norulab/watchy-papier/releases/tag/v1.0.0) includes a [direct download of the compiled application](https://github.com/Norulab/watchy-papier/releases/download/v1.0.0/papier-1.0.0-watchy-v20.bin). The file is the application partition for Watchy v2.0. For a first installation, use PlatformIO over USB as described above so it supplies the bootloader and partition table. The binary is 1,133,152 bytes and its SHA-256 is `1869509ce7f083b14beaf34eee249988da50c0195d259ddf7e9d5fd94a38569c`. A physical watch test is pending.

## Watchy V3 offline USB preview

For the **8 MB ESP32-S3 Watchy V3**, download the [Papier 1.0.1 firmware and matching source archive](https://github.com/Norulab/watchy-papier/releases/tag/v1.0.1-watchy-v3-offline). The [USB installation guide](https://norulab.com/en/watch-faces/#papier-watchy-v3) opens ESP Launchpad with the correct image. Flashing replaces the installed firmware and can overwrite watch settings. Set the time with the watch buttons under **Menu → Set Time**. This edition runs offline. Startup was checked in emulation. Testing on a physical V3 is pending. [Offline edition source and build instructions](https://github.com/Norulab/watchy-papier/tree/v1.0.1-watchy-v3-offline)

## Build the original Watchy V3 preview on this branch

The ESP32-S3 edition uses the 8 MB Watchy V3 board profile. The V3 build produces a merged binary containing the bootloader, partition table, OTA selection data and Papier application. Installing it replaces the firmware and overwrites stored watch settings. A test on a physical Watchy V3 is pending. [SQFMI hardware revisions](https://watchy.sqfmi.com/docs/hardware/) · [Assembly, USB and reset instructions](https://watchy.sqfmi.com/docs/getting-started/)

To build from source with PlatformIO Core 6.2.0, use its Python environment and run the following commands at the project root.

```sh
pio run -e watchy-v3
python qa/gallery_v3.py
```

The second command verifies both ESP32-S3 image headers, checks the 8 MB partition table and compares all four components with the merged output at their target offsets. It writes `.pio/build/watchy-v3/papier-watchy-v3-merged.bin`. For a USB installation from the source project, identify the V3 serial port with `pio device list`, enter bootloader mode as described by SQFMI and run `pio run -e watchy-v3 -t upload --upload-port PORT`. Press the Watchy reset button after the upload.

## Preview

The BMP comes from the same C++ drawing function that paints the e-paper screen. To regenerate it, compile `qa/apercu.cpp` with C++14 and redirect its output to a PBM image. Convert the PBM to a one-bit BMP at its native resolution. The firmware and the preview use the same headline digit masks. The digit font license is included in `licence-chiffres.txt`.

The version 1.0.0 application binary was compiled for ESP32 using the Arduino Watchy pin mapping. Esptool confirmed its internal checksum and hash. Physical operation is unverified. The gallery submission uses the rendered 200 × 200 BMP and the source repository.
