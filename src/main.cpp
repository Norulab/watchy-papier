#include <Watchy.h>
#include "papier.h"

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
  face.settings.ntpServer = "pool.ntp.org";
  face.init();
}
void loop() {}
