# mview: desenho automatico de um mecanismo (modelo do solver) com setas de v ou a.
from gint import *
from mal import sized
from madraw import *
from math import sqrt, cos, sin


# ------------------------------------------------------------ desenho
def fazer_desenho(M, vecs=None, h=110):
    P = M["P"]

    def d(x, y, w, hh):
        if not P:
            return
        xs = [p[1] for p in P]
        ys = [p[2] for p in P]
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        sx = (x1 - x0) or 1.0
        sy = (y1 - y0) or 1.0
        k = min((w - 80) / sx, (hh - 30) / sy)
        ox = x + (w - k * sx) / 2
        oy = y + hh - 14 - (hh - 30 - k * sy) / 2

        def T(px, py):
            return (ox + (px - x0) * k, oy - (py - y0) * k)
        for (n, pts) in M["B"]:
            for j in range(1, len(pts)):
                a, b = T(P[pts[j - 1]][1], P[pts[j - 1]][2]), T(P[pts[j]][1], P[pts[j]][2])
                bar(a[0], a[1], b[0], b[1])
        for (i, t, par) in M["J"]:
            q = T(P[i][1], P[i][2])
            if t == "F":
                pin(q[0], q[1])
            elif t == "G":
                a = par * 3.141592653589793 / 180
                guide(q[0] - 24 * cos(a), q[1] + 24 * sin(a), q[0] + 24 * cos(a), q[1] - 24 * sin(a))
                slider(q[0], q[1], par)
            else:
                ground(q[0], q[1] + 2, 30)
        for i in range(len(P)):
            q = T(P[i][1], P[i][2])
            joint(q[0], q[1])
            lbl(q[0] + 4, q[1] + 2, P[i][0])
        if vecs:
            vv, c = vecs
            mx = max([sqrt(a * a + b * b) for (a, b) in vv] + [1e-30])
            for i in range(len(P)):
                q = T(P[i][1], P[i][2])
                a, b = vv[i]
                if sqrt(a * a + b * b) > mx * 1e-6:
                    vec(q[0], q[1], a / mx * 40, -b / mx * 40, c, "")
    return sized(h)(d)


