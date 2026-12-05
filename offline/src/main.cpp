#include <Watchy.h>
#include "../../src/papier.h"

class Papier : public Watchy {
public:
  using Watchy::Watchy;
  void drawWatchFace() override {
    display.fillScreen(GxEPD_WHITE);
    papier::draw([](int x, int y, int width, int height) {
      display.fillRect(x, y, width, height, GxEPD_BLACK);
    }, currentTime.Hour, currentTime.Minute, currentTime.Wday,
       currentTime.Day, currentTime.Month);
  }
};

watchySettings settings{};
Papier face(settings);

void setup() {
  puts("Papier Watchy V3 offline: starting watch");
  face.init(__DATE__ " " __TIME__);
}
void loop() {}
