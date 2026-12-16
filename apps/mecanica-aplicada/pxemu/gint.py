"""PC emulator of PythonExtra's `gint` module (fx-CG50 subset).

Draws into a 396x224 image with Pillow. Every dupdate() can be saved as a
PNG (for previews), and getkey() replays a scripted list of keys so programs
can be tested automatically. Only what our programs use is implemented.

Font metrics (CHAR_W/CHAR_H) are calibrated from PXTESTE run on the real
calculator; the PC font only approximates the look of gint's font.
"""
from PIL import Image, ImageDraw, ImageFont

DWIDTH, DHEIGHT = 396, 224
CHAR_W, CHAR_H = 8, 11   # calibrated later from PXTESTE

# --- colours: RGB565 integers like on the calculator ----------------------
def C_RGB(r, g, b):
    return ((r & 31) << 11) | ((g & 31) << 6) | (b & 31)

C_WHITE = 0xFFFF
C_BLACK = 0x0000
C_LIGHT = C_RGB(21, 21, 21)
C_DARK = C_RGB(10, 10, 10)
C_RED = C_RGB(31, 0, 0)
C_GREEN = C_RGB(0, 31, 0)
C_BLUE = C_RGB(0, 0, 31)
C_NONE = -1
C_INVERT = -2


def _rgb(c):
    r = (c >> 11) & 31
    g = (c >> 6) & 31   # 6-bit green stored as 5-bit<<1 in our C_RGB
    b = c & 31
    return (r * 255 // 31, g * 255 // 31, b * 255 // 31)


# --- framebuffer ------------------------------------------------------------
_img = Image.new("RGB", (DWIDTH, DHEIGHT), (255, 255, 255))
_drw = ImageDraw.Draw(_img)
try:
    _font = ImageFont.truetype("consola.ttf", 12)
except OSError:
    _font = ImageFont.load_default()

frames = []          # PIL images captured at each dupdate()
capture = True


def dclear(c):
    _drw.rectangle([0, 0, DWIDTH - 1, DHEIGHT - 1], fill=_rgb(c))


def dpixel(x, y, c):
    if 0 <= x < DWIDTH and 0 <= y < DHEIGHT and c >= 0:
        _img.putpixel((x, y), _rgb(c))


def dgetpixel(x, y):
    r, g, b = _img.getpixel((x, y))
    return C_RGB(r * 31 // 255, g * 31 // 255, b * 31 // 255)


def drect(x1, y1, x2, y2, c):
    if c >= 0:
        _drw.rectangle([min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2)], fill=_rgb(c))


def drect_border(x1, y1, x2, y2, fill, bw, bc):
    x1, x2 = min(x1, x2), max(x1, x2)
    y1, y2 = min(y1, y2), max(y1, y2)
    if bc >= 0 and bw > 0:
        _drw.rectangle([x1, y1, x2, y2], fill=_rgb(bc))
    if fill >= 0:
        _drw.rectangle([x1 + bw, y1 + bw, x2 - bw, y2 - bw], fill=_rgb(fill))


def dline(x1, y1, x2, y2, c):
    if c >= 0:
        _drw.line([x1, y1, x2, y2], fill=_rgb(c))


def dhline(y, c):
    dline(0, y, DWIDTH - 1, y, c)


def dvline(x, c):
    dline(x, 0, x, DHEIGHT - 1, c)


def dcircle(x, y, r, fill, border):
    _drw.ellipse([x - r, y - r, x + r, y + r],
                 fill=_rgb(fill) if fill >= 0 else None,
                 outline=_rgb(border) if border >= 0 else None)


def dellipse(x1, y1, x2, y2, fill, border):
    _drw.ellipse([x1, y1, x2, y2],
                 fill=_rgb(fill) if fill >= 0 else None,
                 outline=_rgb(border) if border >= 0 else None)


# Advance width of each ASCII char 32..126, measured on the real fx-CG50 (PXFONT).
FONT_W = (6, 3, 7, 8, 9, 7, 9, 4, 5, 5, 9, 9, 4, 8, 3, 6, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 3, 4, 6, 8, 6, 7,
          9, 8, 8, 8, 8, 8, 8, 8, 8, 7, 8, 8, 8, 9, 8, 9, 8, 9, 8, 8, 9, 8, 9, 9, 9, 9, 7, 5, 6, 5, 8,
          8, 5, 8, 8, 8, 9, 9, 8, 8, 8, 5, 7, 8, 5, 9, 8, 9, 8, 8, 9, 8, 9, 8, 9, 9, 8, 8, 7, 5, 3, 5, 8)


def dtext(x, y, c, s):
    # Each char advances by its real width on the calculator.
    for ch in str(s):
        _drw.text((x, y - 1), ch, fill=_rgb(c), font=_font)
        o = ord(ch) - 32
        x += FONT_W[o] if 0 <= o < 95 else 9


def dfont(f):
    pass


def dupdate():
    if capture:
        frames.append(_img.copy())


# --- keyboard ---------------------------------------------------------------
_names = ("F1 F2 F3 F4 F5 F6 SHIFT OPTN VARS MENU LEFT UP ALPHA SQUARE POWER EXIT "
          "DOWN RIGHT XOT LOG LN SIN COS TAN FRAC FD LEFTP RIGHTP COMMA ARROW "
          "7 8 9 DEL ACON 4 5 6 MUL DIV 1 2 3 ADD SUB 0 DOT EXP NEG EXE").split()
for _i, _n in enumerate(_names):
    globals()["KEY_" + _n] = 100 + _i
KEY_NAMES = {100 + i: n for i, n in enumerate(_names)}

KEYEV_NONE, KEYEV_DOWN, KEYEV_UP, KEYEV_HOLD = 0, 1, 2, 3
GETKEY_DEFAULT = 0


class KeyEvent:
    def __init__(self, key, shift=False, alpha=False):
        self.key, self.shift, self.alpha = key, shift, alpha
        self.type = KEYEV_DOWN if key is not None else KEYEV_NONE
        self.time = 0
        self.mod = shift or alpha

    def __repr__(self):
        return "<key %s>" % KEY_NAMES.get(self.key, self.key)


class OutOfKeys(Exception):
    """Raised when the scripted key list is exhausted (ends a test run)."""


_keys = []


def feed(*names):
    """Queue keys by name: feed('DOWN', 'DOWN', 'EXE', 'shift+UP', '4', '7')."""
    for n in names:
        shift = n.startswith("shift+")
        alpha = n.startswith("alpha+")
        n = n.split("+")[-1]
        _keys.append(KeyEvent(globals()["KEY_" + n.upper()], shift, alpha))


def getkey():
    if not _keys:
        raise OutOfKeys()
    return _keys.pop(0)


def keycode_digit(k):
    n = KEY_NAMES.get(k, "")
    return int(n) if n.isdigit() else -1


def keycode_function(k):
    n = KEY_NAMES.get(k, "")
    return int(n[1:]) if n[:1] == "F" and n[1:].isdigit() else -1


def getkey_opt(opts, timeout):
    return getkey()


def clearevents():
    pass


def reset():
    """Clear screen, frames and key queue (between tests)."""
    del frames[:]
    del _keys[:]
    dclear(C_WHITE)


def save(path, frame=-1, scale=2):
    img = frames[frame] if frames else _img
    img.resize((DWIDTH * scale, DHEIGHT * scale), Image.NEAREST).save(path)
