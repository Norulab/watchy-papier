"""Exercise the actual Watchy button editor and drawing code with a host C++ compiler."""
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
driver = (ROOT / "lib/WatchyOffline/src/Watchy.cpp").read_text()
editor = driver[driver.index("static uint8_t daysInMonth"):driver.index("void Watchy::showAccelerometer")]
harness = r"""
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <ctime>
#include <initializer_list>
#include <set>
#include <string>
#include <vector>
#if defined(__APPLE__) && !defined(__time_t_defined)
#define __time_t_defined
#endif
#include "TimeLib.h"
#include "papier.h"
using std::min;
enum { MENU_BTN_PIN, BACK_BTN_PIN, DOWN_BTN_PIN, UP_BTN_PIN };
enum { SET_HOUR, SET_MINUTE, SET_YEAR, SET_MONTH, SET_DAY };
enum { INPUT=0, ACTIVE_LOW=0, APP_STATE=1, GxEPD_BLACK=0, GxEPD_WHITE=1 };
int DSEG7_Classic_Bold_53, FreeMonoBold9pt7b, guiState, menuIndex;
std::vector<int> keys;
size_t next_key;
void pinMode(int,int) {}
int digitalRead(int key) {
    if (key == MENU_BTN_PIN) ++next_key;
    assert(next_key <= keys.size());
    return keys.at(next_key-1) == key ? ACTIVE_LOW : 1;
}
struct Clock {
    tmElements_t value{};
    void read(tmElements_t &t) { t=value; }
    void set(const tmElements_t &t) { value=t; }
} RTC;
struct Screen {
    void setFullWindow() {}
    void fillScreen(int) {}
    void setTextColor(int) {}
    void setFont(int*) {}
    void setCursor(int,int) {}
    template<class T> void print(T) {}
    void display(bool) {}
} display;
class Watchy {
    tmElements_t currentTime{};
    void showMenu(int,bool) {}
public:
    void setTime();
};
"""
cases = r"""
void initial(int year,int month,int day,int hour,int minute) {
    RTC.value={}; RTC.value.Year=y2kYearToTm(year-2000); RTC.value.Month=month;
    RTC.value.Day=day; RTC.value.Hour=hour; RTC.value.Minute=minute;
}
void press(std::initializer_list<int> sequence) {
    keys=sequence; next_key=0; Watchy watch; watch.setTime(); assert(next_key==keys.size());
}
int main() {
    const int M=MENU_BTN_PIN, B=BACK_BTN_PIN, U=UP_BTN_PIN, D=DOWN_BTN_PIN;
    initial(2024,2,29,23,59); press({D,M,D,M,M,M,M});
    assert(RTC.value.Hour==0 && RTC.value.Minute==0 && RTC.value.Day==29);
    initial(2024,2,29,10,8); press({M,M,D,M,M,M});
    assert(tmYearToY2k(RTC.value.Year)==25 && RTC.value.Day==28);
    initial(2026,1,31,10,8); press({M,M,M,D,M,M});
    assert(RTC.value.Month==2 && RTC.value.Day==28);
    initial(2026,1,1,0,0); press({M,B,U,M,U,M,M,M,U,M});
    assert(RTC.value.Hour==23 && RTC.value.Minute==59 && RTC.value.Day==31);
    std::set<std::string> frames;
    for (int minute=0; minute<1440; ++minute) {
        std::string pixels(200*200,0);
        papier::draw([&](int x,int y,int w,int h) {
            assert(w>0 && h>0 && x>=0 && y>=0 && x+w<=200 && y+h<=200);
            for (int j=y;j<y+h;++j) for(int i=x;i<x+w;++i) pixels[j*200+i]=1;
        }, minute/60, minute%60, 5, 3, 12);
        assert(frames.insert(pixels).second);
    }
}
"""
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)
    (path / "test.cpp").write_text(harness + editor + cases)
    compiler = shutil.which("c++") or "g++"
    subprocess.run([compiler, "-std=c++14", "-O2", "-I", ROOT.parent / "src", "-iquote",
                    ROOT / ".pio/libdeps/watchy-v3/Time", path / "test.cpp", "-o", path / "test"], check=True)
    subprocess.run([path / "test"], check=True)
print("1,440 unique 200 x 200 frames and four manual clock-editing sequences passed.")
