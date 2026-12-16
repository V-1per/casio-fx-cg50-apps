# celdraw: simbolos de circuitos para desenhar no ecra (gint).
from gint import *
from cel import CW, AZUL, VERM, VERDE, LAR, CINZAE, tw

FIO = C_BLACK
RES = C_RGB(20, 8, 2)     # cor das resistencias


def wire(x1, y1, x2, y2):
    dline(x1, y1, x2, y2, FIO)


def dot(x, y):
    dcircle(x, y, 2, FIO, FIO)


def label(x, y, s, c=AZUL):
    # texto centrado em (x, y)
    dtext(x - tw(s) // 2, y - 5, c, s)


def res_h(x, y, l, nome=""):
    """Resistencia horizontal de x a x+l (zig-zag no meio)."""
    a = x + l // 2 - 15
    wire(x, y, a, y)
    pts = [(a, y)]
    for i in range(6):
        pts.append((a + 2 + i * 5, y - 5 if i % 2 == 0 else y + 5))
    pts.append((a + 30, y))
    for i in range(len(pts) - 1):
        dline(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], RES)
        dline(pts[i][0], pts[i][1] + 1, pts[i + 1][0], pts[i + 1][1] + 1, RES)
    wire(a + 30, y, x + l, y)
    if nome:
        label(x + l // 2, y - 13, nome)


def res_v(x, y, l, nome=""):
    """Resistencia vertical de y a y+l."""
    a = y + l // 2 - 15
    wire(x, y, x, a)
    pts = [(x, a)]
    for i in range(6):
        pts.append((x - 5 if i % 2 == 0 else x + 5, a + 2 + i * 5))
    pts.append((x, a + 30))
    for i in range(len(pts) - 1):
        dline(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], RES)
        dline(pts[i][0] + 1, pts[i][1], pts[i + 1][0] + 1, pts[i + 1][1], RES)
    wire(x, a + 30, x, y + l)
    if nome:
        dtext(x + 9, y + l // 2 - 5, AZUL, nome)


def vsrc_v(x, y, l, nome="", c=VERM):
    """Fonte de tensao vertical (circulo com + em cima)."""
    m = y + l // 2
    wire(x, y, x, m - 11)
    wire(x, m + 11, x, y + l)
    dcircle(x, m, 11, C_WHITE, c)
    dtext(x - 3, m - 10, c, "+")
    dtext(x - 3, m + 1, c, "-")
    if nome:
        dtext(x - 14 - len(nome) * CW, m - 5, c, nome)


def isrc_v(x, y, l, nome="", up=True, c=VERDE):
    """Fonte de corrente vertical (circulo com seta)."""
    m = y + l // 2
    wire(x, y, x, m - 11)
    wire(x, m + 11, x, y + l)
    dcircle(x, m, 11, C_WHITE, c)
    arrow(x, m + 6, x, m - 6, c) if up else arrow(x, m - 6, x, m + 6, c)
    if nome:
        dtext(x - 14 - len(nome) * CW, m - 5, c, nome)


def arrow(x1, y1, x2, y2, c=LAR):
    dline(x1, y1, x2, y2, c)
    if x1 == x2:
        s = 1 if y2 > y1 else -1
        dline(x2, y2, x2 - 3, y2 - 4 * s, c)
        dline(x2, y2, x2 + 3, y2 - 4 * s, c)
    else:
        s = 1 if x2 > x1 else -1
        dline(x2, y2, x2 - 4 * s, y2 - 3, c)
        dline(x2, y2, x2 - 4 * s, y2 + 3, c)


def term(x, y, nome):
    dcircle(x, y, 3, C_WHITE, FIO)
    dtext(x - 4, y + 5, CINZAE, nome)


def circ(spec, ox=20, oy=0, g=56):
    """Desenha um circuito descrito numa grelha (g px por casa).

    spec: lista de tuplos (tipo, (c1, l1), (c2, l2), nome)
      tipo: "W" fio, "R" resistencia, "V" fonte de tensao (+ no 2o ponto),
            "I" fonte de corrente (seta do 1o para o 2o ponto),
            "N" no (so o 1o ponto; nome = etiqueta), "T" terminal,
            "A" seta de corrente ao longo do fio (do 1o para o 2o ponto).
    Os dois pontos tem de estar na mesma linha ou na mesma coluna.
    """
    for t in spec:
        k, a, b = t[0], t[1], t[2]
        nm = t[3] if len(t) > 3 else ""
        x1, y1 = ox + a[0] * g, oy + a[1] * g
        x2, y2 = ox + b[0] * g, oy + b[1] * g
        hor = y1 == y2
        if k == "W":
            wire(x1, y1, x2, y2)
        elif k == "R":
            if hor:
                res_h(min(x1, x2), y1, abs(x2 - x1), nm)
            else:
                res_v(x1, min(y1, y2), abs(y2 - y1), nm)
        elif k == "V":
            if hor:
                # fonte horizontal: + do lado do 2o ponto
                m = (x1 + x2) // 2
                wire(min(x1, x2), y1, m - 11, y1)
                wire(m + 11, y1, max(x1, x2), y1)
                dcircle(m, y1, 11, C_WHITE, VERM)
                # + do lado do 2o ponto (direita se x2 > x1, esquerda se x2 < x1)
                right_plus = x2 > x1
                dtext(m - 8, y1 - 5, VERM, "-" if right_plus else "+")
                dtext(m + 2, y1 - 5, VERM, "+" if right_plus else "-")
                if nm:
                    label(m, y1 - 20, nm, VERM)
            else:
                top, bot = min(y1, y2), max(y1, y2)
                vsrc_v(x1, top, bot - top, nm)
                if y2 > y1:   # + em baixo: redesenha os sinais
                    m = (top + bot) // 2
                    dcircle(x1, m, 11, C_WHITE, VERM)
                    dtext(x1 - 3, m - 10, VERM, "-")
                    dtext(x1 - 3, m + 1, VERM, "+")
        elif k == "I":
            if hor:
                m = (x1 + x2) // 2
                wire(min(x1, x2), y1, m - 11, y1)
                wire(m + 11, y1, max(x1, x2), y1)
                dcircle(m, y1, 11, C_WHITE, VERDE)
                s = 1 if x2 > x1 else -1
                arrow(m - 6 * s, y1, m + 6 * s, y1, VERDE)
                if nm:
                    label(m, y1 - 20, nm, VERDE)
            else:
                top, bot = min(y1, y2), max(y1, y2)
                isrc_v(x1, top, bot - top, nm, up=y2 < y1)
        elif k == "N":
            dot(x1, y1)
            if nm:
                dtext(x1 + 4, y1 - 13, CINZAE, nm)
        elif k == "T":
            term(x1, y1, nm)
        elif k == "A":
            arrow(x1, y1, x2, y2)
            if nm:
                if hor:
                    label((x1 + x2) // 2, y1 + 10, nm, LAR)
                else:
                    dtext(x1 + 5, (y1 + y2) // 2 - 5, LAR, nm)
