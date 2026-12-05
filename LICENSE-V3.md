# Papier for Watchy V3

Copyright © 2026 Norulab. The original C++ watch face and build and verification scripts in this Watchy V3 edition are available under the GNU General Public License, version 3. You may redistribute and modify them under its terms. The software is provided without warranty. [GNU GPL version 3](COPYING)

The digit masks in `src/headline.h` retain the accompanying Bitstream Vera and DejaVu notices. Include these notices when redistributing the digits. [Digit licence](licence-chiffres.txt)

The project uses the SQFMI Watchy library, GxEPD2 and the Espressif Arduino platform. Their respective upstream licences and notices continue to apply. The PlatformIO configuration identifies the Watchy and RTC source revisions and the platform release used to build the V3 port. [Build configuration](platformio.ini)

The installable offline edition includes an adaptation of SQFMI Watchy and builds the ESP-IDF sleep component from the source identified in its build script. Third-party notices and version pins are listed in the [offline edition guide](offline/README.md).
