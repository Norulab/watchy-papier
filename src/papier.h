#pragma once
#include <stdint.h>
#include "headline.h"

namespace papier {
// Compact lettering for the masthead, weekday and numeric date.
struct Letter { char key; uint8_t rows[7]; };
static const Letter type[] = {
  {'A',{14,17,17,31,17,17,17}}, {'D',{30,17,17,17,17,17,30}},
  {'E',{31,16,16,30,16,16,31}}, {'F',{31,16,16,30,16,16,16}},
  {'H',{17,17,17,31,17,17,17}}, {'I',{14,4,4,4,4,4,14}},
  {'M',{17,27,21,21,17,17,17}}, {'N',{17,25,25,21,19,19,17}},
  {'O',{14,17,17,17,17,17,14}}, {'P',{30,17,17,30,16,16,16}},
  {'R',{30,17,17,30,20,18,17}}, {'S',{15,16,16,14,1,1,30}},
  {'T',{31,4,4,4,4,4,4}}, {'U',{17,17,17,17,17,17,14}},
  {'W',{17,17,17,21,21,27,17}}, {'0',{14,17,19,21,25,17,14}},
  {'1',{4,12,4,4,4,4,14}}, {'2',{14,17,1,2,4,8,31}},
  {'3',{30,1,1,14,1,1,30}}, {'4',{2,6,10,18,31,2,2}},
  {'5',{31,16,16,30,1,1,30}}, {'6',{14,16,16,30,17,17,14}},
  {'7',{31,1,2,4,8,8,8}}, {'8',{14,17,17,14,17,17,14}},
  {'9',{14,17,17,15,1,1,14}}, {'/',{1,1,2,4,8,16,16}}
};

template <typename Ink>
void smallText(Ink ink, const char* text, int length, int y, int spacing) {
  int left = (200 - (length * (5 + spacing) - spacing)) / 2;
  for (int i = 0; i < length; ++i, left += 5 + spacing) {
    for (const Letter &letter : type) {
      if (letter.key != text[i]) continue;
      for (int row = 0; row < 7; ++row)
        for (int col = 0; col < 5; ++col)
          if (letter.rows[row] & (16 >> col)) ink(left + col, y + row, 1, 1);
      break;
    }
  }
}

template <typename Ink>
void draw(Ink ink, int hour, int minute, int weekday, int day, int month) {
  smallText(ink, "PAPIER", 6, 48, 4);
  const int glyphs[] = {hour / 10, hour % 10, 10, minute / 10, minute % 10};
  int advance = 0;
  for (int glyph : glyphs) {
    const int columns = glyph == 10 ? 12 : 27;
    for (int row = 0; row < 33; ++row) {
      const uint32_t bits = HEADLINE[glyph][row];
      for (int col = 0; col < columns;) {
        if (!(bits & (1u << col))) { ++col; continue; }
        const int start = col++;
        while (col < columns && (bits & (1u << col))) ++col;
        const int x = (advance + start) * 4 / 3;
        const int y = row * 4 / 3;
        ink(15 + x, 77 + y, (advance + col) * 4 / 3 - x, (row + 1) * 4 / 3 - y);
      }
    }
    advance += columns + 2;
  }
  ink(43, 134, 114, 2);
  static const char *days[] = {"SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"};
  const char* name = weekday >= 1 && weekday <= 7 ? days[weekday - 1] : "   ";
  const char date[] = {name[0],name[1],name[2],' ',char('0'+day/10),char('0'+day%10),
                       '/',char('0'+month/10),char('0'+month%10)};
  smallText(ink, date, sizeof(date), 148, 2);
}
}
