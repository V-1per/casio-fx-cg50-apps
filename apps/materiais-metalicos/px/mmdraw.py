# mmdraw: desenhos de Materiais (eixos, curvas TTT a partir das tabelas, diagrama Fe-C).
from gint import *
from math import log

AZ = C_RGB(3, 10, 22)
VM = C_RGB(26, 4, 4)
VD = C_RGB(2, 18, 6)
LJ = C_RGB(31, 20, 4)
CZ = C_RGB(14, 14, 14)
CL = C_RGB(26, 26, 26)


def lbl(x, y, s, c=C_BLACK):
    dtext(int(x), int(y), c, s)


def _lg(t):
    return log(t) / log(10)


class Eixo:
    """Eixos tempo (log) x temperatura numa caixa (x0,y0)-(x1,y1)."""
    def __init__(self, x0, y0, x1, y1, d0, d1, t0, t1):
        self.x0, self.y0, self.x1, self.y1 = x0, y0, x1, y1
        self.d0, self.d1, self.t0, self.t1 = d0, d1, t0, t1

    def px(self, t):
        return int(self.x0 + (self.x1 - self.x0) * (_lg(t) - self.d0) / (self.d1 - self.d0))

    def py(self, T):
        return int(self.y1 - (self.y1 - self.y0) * (T - self.t0) / (self.t1 - self.t0))

    def frame(self, tstep=200):
        drect_border(self.x0, self.y0, self.x1, self.y1, C_WHITE, 1, C_BLACK)
        for d in range(self.d0, self.d1 + 1):
            xx = self.px(10 ** d)
            dline(xx, self.y0 + 1, xx, self.y1 - 1, CL)
            if (d - self.d0) % 2 == 0:
                lbl(xx - 6, self.y1 + 2, "1e%d" % d, CZ)
        T = self.t0
        while T <= self.t1:
            yy = self.py(T)
            dline(self.x0 + 1, yy, self.x1 - 1, yy, CL)
            lbl(self.x0 - 26, yy - 6, str(int(T)), CZ)
            T = T + tstep

    def curve(self, tab, col, c):
        prev = None
        for r in tab:
            t = r[col]
            if t:
                p = (self.px(t), self.py(r[0]))
                if prev:
                    dline(prev[0], prev[1], p[0], p[1], c)
                prev = p
            else:
                prev = None

    def hline(self, T, c, s=""):
        yy = self.py(T)
        dline(self.x0 + 1, yy, self.x1 - 1, yy, c)
        if s:
            lbl(self.x1 - 4 - 9 * len(s), yy - 12, s, c)


def ttt_eut(x, y, w, h, tac=False):
    from mmdata import TTT_EUT, MS, TE
    e = Eixo(40, y + 4, 386, y + h - 14, -1, 5, 100, 800)
    e.frame()
    e.hline(TE, CZ, "727")
    e.curve(TTT_EUT, 1, VM)
    e.curve(TTT_EUT, 2, AZ)
    e.curve(TTT_EUT, 3, VD)
    e.hline(MS, LJ, "Ms")
    lbl(e.px(300), e.py(620), "P", VD)
    lbl(e.px(3000), e.py(400), "B", VD)
    lbl(e.px(0.2), e.py(450), "A", AZ)
    if tac:
        # duas taxas criticas tipicas (140 e 35 C/s), desenhadas como no slide 48
        for r, c in ((140.0, VM), (35.0, AZ)):
            prev = None
            T = 720
            while T >= 120:
                t = (760 - T) / r + 0.1
                p = (e.px(t), e.py(T))
                if prev:
                    dline(prev[0], prev[1], p[0], p[1], c)
                prev = p
                T = T - 20


def fec(x, y, w, h):
    """Diagrama Fe-Fe3C esquematico (0 a 6.7 %C, 400 a 1600 C)."""
    x0, x1, y0, y1 = 44, 386, y + 4, y + h - 14

    def X(c):
        return int(x0 + (x1 - x0) * c / 6.7)

    def Y(T):
        return int(y1 - (y1 - y0) * (T - 400) / 1200.0)

    drect_border(x0, y0, x1, y1, C_WHITE, 1, C_BLACK)
    seg = ((0, 1538, 4.30, 1147), (4.30, 1147, 6.7, 1250), (0.17, 1493, 2.14, 1147),
           (0, 912, 0.76, 727), (0.76, 727, 2.14, 1147), (0, 912, 0.022, 727),
           (2.14, 1147, 6.7, 1147), (0.022, 727, 6.7, 727), (0.022, 727, 0.008, 400))
    for a, b, c, d in seg:
        dline(X(a), Y(b), X(c), Y(d), VM)
    for c, t in ((0.76, "0.76"), (2.14, "2.14"), (4.30, "4.30"), (6.7, "6.7")):
        lbl(X(c) - 8, y1 + 2, t, CZ)
    lbl(X(0.4), Y(1050), "gama", AZ)
    lbl(X(3.0), Y(1350), "L", AZ)
    lbl(X(1.6), Y(1250), "g+L", AZ)
    lbl(X(3.3), Y(950), "gama + Fe3C", AZ)
    lbl(X(3.3), Y(560), "alfa + Fe3C", AZ)
    lbl(X(1.5), Y(735) - 12, "727", CZ)
    lbl(X(4.5), Y(1147) - 12, "1147", CZ)
    lbl(x0 - 30, Y(1538) - 6, "1538", CZ)
    lbl(x0 - 26, Y(912) - 6, "912", CZ)
    lbl(X(0.15), Y(800), "a+g", AZ)
