# madraw: desenhos de mecanica (barras, articulacoes, guias, rodas, vetores).
from gint import *
from math import sqrt, sin, cos, atan2

AZ = C_RGB(3, 10, 22)
VM = C_RGB(26, 4, 4)
VD = C_RGB(2, 18, 6)
LJ = C_RGB(31, 20, 4)
CZ = C_RGB(14, 14, 14)


def lbl(x, y, s, c=C_BLACK):
    dtext(int(x), int(y), c, s)


def bar(x1, y1, x2, y2, c=AZ):
    x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
    dline(x1, y1, x2, y2, c)
    dx, dy = x2 - x1, y2 - y1
    if abs(dx) > abs(dy):
        dline(x1, y1 - 1, x2, y2 - 1, c)
        dline(x1, y1 + 1, x2, y2 + 1, c)
    else:
        dline(x1 - 1, y1, x2 - 1, y2, c)
        dline(x1 + 1, y1, x2 + 1, y2, c)


def joint(x, y):
    dcircle(int(x), int(y), 3, C_WHITE, C_BLACK)


def ground(x, y, w=24):
    x, y = int(x), int(y)
    dline(x - w // 2, y, x + w // 2, y, C_BLACK)
    i = -w // 2
    while i < w // 2:
        dline(x + i, y + 5, x + i + 5, y, C_BLACK)
        i = i + 5


def pin(x, y):
    x, y = int(x), int(y)
    dline(x, y, x - 6, y + 9, C_BLACK)
    dline(x, y, x + 6, y + 9, C_BLACK)
    ground(x, y + 9, 20)
    joint(x, y)


def guide(x1, y1, x2, y2):
    x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
    dx, dy = x2 - x1, y2 - y1
    L = sqrt(dx * dx + dy * dy) or 1
    nx, ny = -dy / L * 4, dx / L * 4
    dline(int(x1 + nx), int(y1 + ny), int(x2 + nx), int(y2 + ny), CZ)
    dline(int(x1 - nx), int(y1 - ny), int(x2 - nx), int(y2 - ny), CZ)


def slider(x, y, ang=0):
    """Bloco (colar/pistao) centrado em x,y, alinhado com o angulo (graus)."""
    a = ang * 3.141592653589793 / 180
    c, s = cos(a), -sin(a)
    pts = [(-9, -6), (9, -6), (9, 6), (-9, 6)]
    q = [(int(x + px * c - py * s), int(y + px * s + py * c)) for px, py in pts]
    for i in range(4):
        dline(q[i][0], q[i][1], q[(i + 1) % 4][0], q[(i + 1) % 4][1], VD)
    joint(x, y)


def wheel(x, y, r, c=AZ):
    dcircle(int(x), int(y), int(r), C_NONE, c)
    dcircle(int(x), int(y), 2, c, c)


def vec(x, y, dx, dy, c=VM, lab=""):
    """Seta de (x,y) ate (x+dx, y+dy) com etiqueta na ponta."""
    x2, y2 = x + dx, y + dy
    dline(int(x), int(y), int(x2), int(y2), c)
    L = sqrt(dx * dx + dy * dy)
    if L > 1:
        ux, uy = dx / L, dy / L
        for s in (1, -1):
            dline(int(x2), int(y2), int(x2 - 7 * ux + 4 * s * uy), int(y2 - 7 * uy - 4 * s * ux), c)
    if lab:
        dtext(int(x2 + 3), int(y2 - 5), c, lab)


def spring(x1, y1, x2, y2, n=8):
    dx, dy = x2 - x1, y2 - y1
    L = sqrt(dx * dx + dy * dy) or 1
    nx, ny = -dy / L * 5, dx / L * 5
    px, py = x1, y1
    for i in range(1, n + 1):
        f = i / (n + 1)
        s = 1 if i % 2 else -1
        qx, qy = x1 + dx * f + s * nx, y1 + dy * f + s * ny
        dline(int(px), int(py), int(qx), int(qy), C_BLACK)
        px, py = qx, qy
    dline(int(px), int(py), int(x2), int(y2), C_BLACK)


def arc_w(x, y, r, ccw=True, c=VM, lab="w"):
    """Seta curva de rotacao (anti-horario se ccw)."""
    a0, a1 = 0.3, 2.6
    n = 10
    px, py = x + r * cos(a0), y - r * sin(a0)
    for i in range(1, n + 1):
        a = a0 + (a1 - a0) * i / n
        qx, qy = x + r * cos(a), y - r * sin(a)
        dline(int(px), int(py), int(qx), int(qy), c)
        px, py = qx, qy
    if ccw:
        tx, ty = px, py
        ta = a1
        d = 1
    else:
        tx, ty = x + r * cos(a0), y - r * sin(a0)
        ta = a0
        d = -1
    ux, uy = -sin(ta) * d, -cos(ta) * d
    for s in (1, -1):
        dline(int(tx), int(ty), int(tx - 6 * ux + 3 * s * uy), int(ty - 6 * uy - 3 * s * ux), c)
    if lab:
        dtext(int(x + r * 0.7), int(y - r - 10), c, lab)


def ang_mark(x, y, r, a0, a1, lab=""):
    """Arco de angulo entre a0 e a1 (graus, anti-horario a partir do eixo x)."""
    n = 8
    p = None
    for i in range(n + 1):
        a = (a0 + (a1 - a0) * i / n) * 3.141592653589793 / 180
        q = (int(x + r * cos(a)), int(y - r * sin(a)))
        if p:
            dline(p[0], p[1], q[0], q[1], CZ)
        p = q
    if lab:
        am = (a0 + a1) / 2 * 3.141592653589793 / 180
        dtext(int(x + (r + 6) * cos(am)), int(y - (r + 6) * sin(am) - 5), CZ, lab)
