#include <cstdio>
#include "../src/papier.h"

int main() {
  unsigned char pixels[200][25] = {};
  papier::draw([&](int left, int top, int width, int height) {
    for (int y = top; y < top + height; ++y)
      for (int x = left; x < left + width; ++x)
        pixels[y][x / 8] |= 0x80 >> (x % 8);
  }, 10, 8, 5, 3, 12);
  std::printf("P4\n200 200\n");
  return std::fwrite(pixels, 1, sizeof(pixels), stdout) == sizeof(pixels) ? 0 : 1;
}
