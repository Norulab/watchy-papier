# Papier for Watchy

[![As seen on Open Source Alternatives](https://www.opensourcealternatives.to/badge-osa.svg)](https://www.opensourcealternatives.to)

[![Papier for Watchy on OSSDrop](https://ossdrop.com/badge/papier-for-watchy)](https://ossdrop.com/tool/papier-for-watchy)

Papier is a 200 × 200 monochrome watch face by [Norulab](https://norulab.com/). Large serif numerals sit above a fine rule, followed by the weekday and date. The time uses the 24-hour clock. The face reads the watch’s RTC and draws once per normal watch-face refresh.

![Papier at 10:08 on Thursday 3 December](qa/papier.bmp)

For a choice of 15 faces on the same watch, explore [Atelier for Watchy](https://norulab.com/en/watch-faces/#atelier-watchy). The [collection firmware](https://github.com/Norulab/watchy-collection/releases/tag/v1.0.0) is a separate installation. Check your board version before flashing.

[Papier for Watchy on OSRTOS](https://osrtos.com/projects/papier-for-watchy/) · Project overview and links to the source code and offline V3 guide.

## Build for Watchy v2.0

Install PlatformIO Core 6.2.0. In this directory run `pio run -e watchy-v20`. The output is `.pio/build/watchy-v20/firmware.bin`. The build targets the original ESP32 Watchy revision 2.0. Use the board revision printed on your hardware when choosing firmware. [Watchy library](https://github.com/sqfmi/Watchy/tree/d1d233c43b36cac23bccc6abeae998aa3e27724e) · [Watchy documentation](https://watchy.sqfmi.com/docs/create-watchface/)

## Install on Watchy v2.0

Connect the ESP32 Watchy v2.0 over USB. From the project directory, `pio device list` shows the connected serial ports. Run `pio run -e watchy-v20 -t upload --upload-port PORT`, replacing `PORT` with the port of that Watchy. PlatformIO builds and uploads the firmware with the settings from this project. The upload replaces the current watch firmware. [SQFMI setup and upload guide](https://watchy.sqfmi.com/docs/getting-started/)

The [Papier 1.0.0 hardware preview](https://github.com/Norulab/watchy-papier/releases/tag/v1.0.0) includes a [direct download of the compiled application](https://github.com/Norulab/watchy-papier/releases/download/v1.0.0/papier-1.0.0-watchy-v20.bin). The file is the application partition for Watchy v2.0. For a first installation, use PlatformIO over USB as described above so it supplies the bootloader and partition table. The binary is 1,133,152 bytes and its SHA-256 is `1869509ce7f083b14beaf34eee249988da50c0195d259ddf7e9d5fd94a38569c`. A physical watch test is pending.

## Watchy V3 offline USB preview 1.0.1

**USB · Phosphore / Papier** · [Español](https://github.com/Norulab/.github/blob/main/profile/instalacion-usb-es.md) · [Français](https://github.com/Norulab/.github/blob/main/profile/instalacion-usb-fr.md) · [Català](https://github.com/Norulab/.github/blob/main/profile/instalacion-usb-ca.md)

On an **8 MB ESP32-S3 Watchy V3**, use the [USB installation guide](https://norulab.com/en/watch-faces/#papier-watchy-v3) or download the [firmware and matching source archive](https://github.com/Norulab/watchy-papier/releases/tag/v1.0.1-watchy-v3-offline). Flashing replaces the installed firmware and can overwrite watch settings. Startup was checked in emulation. Testing on a physical V3 is pending. [SQFMI hardware revisions](https://watchy.sqfmi.com/docs/hardware/)

The offline edition reads the watch clock and displays the time, weekday and date. To set local time, open **Menu → Set Time**. Down increases the selected value and Up decreases it. Menu advances to the next field, Back returns to the previous field, and Menu on the day field saves the changes. [Source and build instructions](offline/README.md)

## Using the drawing code with ESPHome

The standalone firmware above replaces your current installation. If you already use [ESPHome for Watchy](https://github.com/multipolygon/esphome-for-watchy), the [drawing function](src/papier.h) and [digit masks](src/headline.h) can be used in a separate build. Keep the [digit notices](licence-chiffres.txt) with the masks.

Norulab compiled a local ninth-face prototype for v2.0 and V3 with ESPHome 2026.6.5, the Arduino framework and a locally adjusted e-paper driver. The test used placeholder network settings. Hardware testing is pending. The downloads on this page are standalone Watchy builds.

## Testing Papier with CircuitPython on Watchy v2.0

Do you already run [CircuitPython on a Watchy v2.0](https://circuitpython.org/board/sqfmi_watchy/)? [Contact Norulab](mailto:contact@norulab.com?subject=Papier%20Watchy%20v2.0%20CircuitPython%20test) if you can test the local Python prototype on battery. The downloads above are C++ firmware builds. Please keep your current firmware for this test.

The prototype reads the PCF8563 clock and requests deep sleep until the next minute. With CircuitPython 11.0.1, the three modules compiled and the simulated output matched the C++ drawing for 1,440 minutes and 366 calendar dates. Sleep timing was simulated. We need a physical check of the first wake, the next ten minute changes and the battery level before and after the test. Please include the board revision and CircuitPython version. A USB connection can prevent true deep sleep.

## Share a hardware test

If you have tried Papier on a physical Watchy, tell us how the first startup went and whether the time and date stayed correct after waking the watch. Please include the board revision and the installation method. You can [open a public issue](https://github.com/Norulab/watchy-papier/issues/new) or send a private report from the [v2.0 guide](https://norulab.com/en/watch-faces/#papier-watchy-v2) or [V3 guide](https://norulab.com/en/watch-faces/#papier-watchy-v3). Please omit serial numbers and personal information from screenshots.

## Preview

The BMP comes from the same C++ drawing function that paints the e-paper screen. To regenerate it, compile `qa/apercu.cpp` with C++14 and redirect its output to a PBM image. Convert the PBM to a one-bit BMP at its native resolution. The firmware and the preview use the same headline digit masks. The digit font license is included in `licence-chiffres.txt`.

The version 1.0.0 application binary was compiled for ESP32 using the Arduino Watchy pin mapping. Esptool confirmed its internal checksum and hash. Physical operation is unverified. The gallery submission uses the rendered 200 × 200 BMP and the source repository.

<a href="https://norulab.com/en/watch-faces/"><img src="https://norulab.com/assets/portfolio/norulab-studio.png" alt="Norulab" width="56" height="56"></a>

## Papier on other watches

These paid editions install directly from their stores.

[<img src="https://norulab.com/garmin-watch-faces/assets/papier-montres.webp" width="320" alt="Papier on round and rectangular Garmin watches">](https://norulab.com/garmin-watch-faces/papier/)
[<img src="https://norulab.com/assets/portfolio/papier-wear-active.webp" width="145" alt="Wear OS with the cream dial and date">](https://norulab.com/en/watch-faces/papier-wear-os/)
[<img src="https://norulab.com/assets/portfolio/papier-wear-ambient.webp" width="145" alt="Wear OS in always-on mode with only the time and rule">](https://norulab.com/en/watch-faces/papier-wear-os/)

- [Papier for Garmin](https://norulab.com/garmin-watch-faces/papier/) · Compare round and rectangular layouts and check compatibility on Connect IQ.
- [Papier for Wear OS](https://norulab.com/en/watch-faces/papier-wear-os/) · Try four colour palettes and switch between active and always-on views. · [Explore the Wear OS collection](https://norulab.com/en/watch-faces/wear-os/)

[Ask Norulab about a custom watch face for your device](https://norulab.com/en/watch-faces/#watch-face-licensing)
