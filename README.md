# Papier for Watchy

Papier is a 200 × 200 monochrome watch face by [Norulab](https://norulab.com/). Large serif numerals sit above a fine rule, followed by the weekday and date. The time uses the 24-hour clock. The face reads the watch’s RTC and draws once per normal watch-face refresh.

![Papier at 10:08 on Thursday 3 December](qa/papier.bmp)

## Build for Watchy v2.0

Install PlatformIO Core 6.2.0. In this directory run `pio run -e watchy-v20`. The output is `.pio/build/watchy-v20/firmware.bin`. The build targets the original ESP32 Watchy revision 2.0. Use the board revision printed on your hardware when choosing firmware. [Watchy library](https://github.com/sqfmi/Watchy/tree/d1d233c43b36cac23bccc6abeae998aa3e27724e) · [Watchy documentation](https://watchy.sqfmi.com/docs/create-watchface/)

## Preview

The BMP comes from the same C++ drawing function that paints the e-paper screen. To regenerate it, compile `qa/apercu.cpp` with C++14 and redirect its output to a PBM image. Convert the PBM to a one-bit BMP at its native resolution. The firmware and the preview use the same headline digit masks. The digit font license is included in `licence-chiffres.txt`.

The version 1.0.0 application binary was compiled for ESP32 using the Arduino Watchy pin mapping. Esptool confirmed its internal checksum and hash. Physical operation is unverified. The gallery submission uses the rendered 200 × 200 BMP and the source repository.
