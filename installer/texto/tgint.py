# tgint: substituto do modulo gint do PythonExtra para o Python da Casio (versao de texto).
# So existe para os capitulos poderem ser importados: os desenhos nao sao mostrados.
# Gerado a partir de pxemu/gint.py.

def _nada(*a):
    return 0

def C_RGB(r, g, b):
    return 0

def keycode_digit(k):
    return -1

C_BLACK = 0
C_BLUE = 31
C_DARK = 21130
C_GREEN = 1984
C_INVERT = -2
C_LIGHT = 44373
C_NONE = -1
C_RED = 63488
C_WHITE = 65535
DHEIGHT = 224
DWIDTH = 396
GETKEY_DEFAULT = 0
KEYEV_DOWN = 1
KEYEV_HOLD = 3
KEYEV_NONE = 0
KEYEV_UP = 2
KEY_0 = 145
KEY_1 = 140
KEY_2 = 141
KEY_3 = 142
KEY_4 = 135
KEY_5 = 136
KEY_6 = 137
KEY_7 = 130
KEY_8 = 131
KEY_9 = 132
KEY_ACON = 134
KEY_ADD = 143
KEY_ALPHA = 112
KEY_ARROW = 129
KEY_COMMA = 128
KEY_COS = 122
KEY_DEL = 133
KEY_DIV = 139
KEY_DOT = 146
KEY_DOWN = 116
KEY_EXE = 149
KEY_EXIT = 115
KEY_EXP = 147
KEY_F1 = 100
KEY_F2 = 101
KEY_F3 = 102
KEY_F4 = 103
KEY_F5 = 104
KEY_F6 = 105
KEY_FD = 125
KEY_FRAC = 124
KEY_LEFT = 110
KEY_LEFTP = 126
KEY_LN = 120
KEY_LOG = 119
KEY_MENU = 109
KEY_MUL = 138
KEY_NEG = 148
KEY_OPTN = 107
KEY_POWER = 114
KEY_RIGHT = 117
KEY_RIGHTP = 127
KEY_SHIFT = 106
KEY_SIN = 121
KEY_SQUARE = 113
KEY_SUB = 144
KEY_TAN = 123
KEY_UP = 111
KEY_VARS = 108
KEY_XOT = 118

clearevents = _nada
dcircle = _nada
dclear = _nada
dellipse = _nada
dfont = _nada
dgetpixel = _nada
dhline = _nada
dline = _nada
dpixel = _nada
drect = _nada
drect_border = _nada
dtext = _nada
dupdate = _nada
dvline = _nada
getkey = _nada
getkey_opt = _nada
keycode_function = _nada
