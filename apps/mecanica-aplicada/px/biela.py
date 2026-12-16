# biela: formulas fechadas (com passos) para biela-manivela e barra com 2 guias.
from math import sqrt, sin, cos, atan2

PI = 3.141592653589793


def f(x):
    if abs(x) < 1e-9:
        x = 0.0
    return "%.4g" % x


def vf(v):
    return "(" + f(v[0]) + ", " + f(v[1]) + ")"


def sent(w):
    if abs(w) < 1e-12:
        return ""
    return " anti-horario" if w > 0 else " horario"


def crank(tipo, rr, l, h, th, w, al=0.0):
    """tipo 'H': colar D em guia horizontal a altura h, theta a partir da horizontal.
    tipo 'V': pistao D na vertical de A (motor), theta a partir da vertical (B a direita).
    w, al da manivela (anti-horario +). Devolve (dict, passos)."""
    t = th * PI / 180
    L = []
    if tipo == "H":
        B = (rr * cos(t), rr * sin(t))
        q = l * l - (h - B[1]) ** 2
        if q < 0:
            raise ValueError("Geometria impossivel (l curta demais).")
        D = (B[0] + sqrt(q), h)
        L.append("Geometria: B = r(cos th, sin th) = " + vf(B))
        L.append("D a altura h: D = (Bx + sqrt(l^2 - (h-By)^2), h) = " + vf(D))
        k = 1          # componente livre de D: x (guia horizontal); restricao em y
    else:
        B = (rr * sin(t), rr * cos(t))
        q = l * l - B[0] ** 2
        if q < 0:
            raise ValueError("Geometria impossivel (l curta demais).")
        D = (0.0, B[1] + sqrt(q))
        L.append("Geometria: B = r(sin th, cos th) = " + vf(B))
        L.append("D na vertical de A: D = (0, By + sqrt(l^2 - Bx^2)) = " + vf(D))
        k = 0
    r = (D[0] - B[0], D[1] - B[1])
    vB = (-w * B[1], w * B[0])
    L.append("=vB = w x rAB = (-w By, w Bx) = " + vf(vB) + "   |vB| = w r = " + f(abs(w) * rr))
    L.append("rBD = D - B = " + vf(r))
    L.append("=vD = vB + wBD x rBD = (vBx - wBD ry, vBy + wBD rx)")
    if k == 1:
        wb = -vB[1] / r[0]
        L.append("D so se move na horizontal: vDy = 0 -> vBy + wBD rx = 0")
        L.append("=wBD = -vBy/rx = " + f(-vB[1]) + "/" + f(r[0]) + " = " + f(wb) + " rad/s" + sent(wb))
        vD = (vB[0] - wb * r[1], 0.0)
        L.append("=vD = vBx - wBD ry = " + f(vD[0]))
    else:
        wb = vB[0] / r[1]
        L.append("D so se move na vertical: vDx = 0 -> vBx - wBD ry = 0")
        L.append("=wBD = vBx/ry = " + f(vB[0]) + "/" + f(r[1]) + " = " + f(wb) + " rad/s" + sent(wb))
        vD = (0.0, vB[1] + wb * r[0])
        L.append("=vD = vBy + wBD rx = " + f(vD[1]))
    aB = (-al * B[1] - w * w * B[0], al * B[0] - w * w * B[1])
    L.append("ACELERACOES:")
    L.append("=aB = alfa x rAB - w^2 rAB = " + vf(aB))
    L.append("=aD = aB + alfaBD x rBD - wBD^2 rBD")
    c = (aB[0] - wb * wb * r[0], aB[1] - wb * wb * r[1])
    L.append("=aB - wBD^2 rBD = " + vf(c))
    if k == 1:
        ab = -c[1] / r[0]
        aD = (c[0] - ab * r[1], 0.0)
        L.append("aDy = 0 -> alfaBD = -" + f(c[1]) + "/" + f(r[0]) + " = " + f(ab) + " rad/s^2")
        L.append("=aD = " + f(c[0]) + " - alfaBD ry = " + f(aD[0]))
    else:
        ab = c[0] / r[1]
        aD = (0.0, c[1] + ab * r[0])
        L.append("aDx = 0 -> alfaBD = " + f(c[0]) + "/" + f(r[1]) + " = " + f(ab) + " rad/s^2")
        L.append("=aD = " + f(c[1]) + " + alfaBD rx = " + f(aD[1]))
    G = ((B[0] + D[0]) / 2, (B[1] + D[1]) / 2)
    vG = ((vB[0] + vD[0]) / 2, (vB[1] + vD[1]) / 2)
    aG = ((aB[0] + aD[0]) / 2, (aB[1] + aD[1]) / 2)
    L.append("Ponto medio G de BD: vG = (vB+vD)/2 = " + vf(vG) + ", aG = (aB+aD)/2 = " + vf(aG))
    L.append("|aG| = " + f(sqrt(aG[0] ** 2 + aG[1] ** 2)))
    return {"B": B, "D": D, "vB": vB, "wBD": wb, "vD": vD, "aB": aB, "alBD": ab, "aD": aD,
            "vG": vG, "aG": aG}, L


def guias2(L_, ang, fa, fb, quem, val, d=None):
    """Barra AB de comprimento L_ (angulo ang de A para B), A em guia fa, B em guia fb (graus).
    quem = 1: v de A conhecida (= val ao longo da guia fa); 2: v de B. d: ponto D na barra a
    distancia d de A (opcional). Devolve (dict, passos)."""
    a = ang * PI / 180
    rr = (L_ * cos(a), L_ * sin(a))
    uA = (cos(fa * PI / 180), sin(fa * PI / 180))
    uB = (cos(fb * PI / 180), sin(fb * PI / 180))
    # vB = vA + w k x r:  sB uB = sA uA + w(-ry, rx)
    L = ["rAB = " + vf(rr) + ",  uA = " + vf(uA) + ",  uB = " + vf(uB),
         "=vB = vA + w x rAB  ->  sB uB = sA uA + w (-ry, rx)"]
    if quem == 1:
        sA = val
        # sB uB - w(-ry, rx) = sA uA  -> 2x2 em (sB, w)
        a11, a12, a21, a22 = uB[0], rr[1], uB[1], -rr[0]
        b1, b2 = sA * uA[0], sA * uA[1]
    else:
        sB = val
        # sA uA + w(-ry, rx) = sB uB  -> 2x2 em (sA, w)
        a11, a12, a21, a22 = uA[0], -rr[1], uA[1], rr[0]
        b1, b2 = sB * uB[0], sB * uB[1]
    det = a11 * a22 - a12 * a21
    if abs(det) < 1e-12:
        raise ValueError("Posicao singular (guias e barra incompativeis).")
    x1 = (b1 * a22 - a12 * b2) / det
    w = (a11 * b2 - a21 * b1) / det
    if quem == 1:
        sB = x1
    else:
        sA = x1
    L.append("Sistema 2x2 (componentes x e y) resolvido:")
    L.append("=w = " + f(w) + " rad/s" + sent(w))
    L.append("=vA = " + f(sA) + " ao longo da guia A  -> " + vf((sA * uA[0], sA * uA[1])))
    L.append("=vB = " + f(sB) + " ao longo da guia B  -> " + vf((sB * uB[0], sB * uB[1])))
    res = {"w": w, "sA": sA, "sB": sB}
    if d is not None:
        rd = (d * cos(a), d * sin(a))
        vD = (sA * uA[0] - w * rd[1], sA * uA[1] + w * rd[0])
        m = sqrt(vD[0] ** 2 + vD[1] ** 2)
        L.append("=vD = vA + w x rAD = " + vf(vD) + ",  |vD| = " + f(m) + ",  " +
                 f(atan2(vD[1], vD[0]) * 180 / PI) + " graus")
        res["vD"] = vD
    return res, L
