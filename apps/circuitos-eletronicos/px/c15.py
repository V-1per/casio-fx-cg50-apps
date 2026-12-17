# c15: TP15 Revisoes (condutor, R(T), potencia, ponte, estrela, nos, Thevenin/Norton).
from gint import *
from cel import *
from celdraw import *
from math import sqrt, pi


# ------------------------------------------------------------ ajudas
def circx(spec, ox, oy, g):
    """circ() + tipos "t" (terminal, nome a direita), "u" (nome em cima),
    "L" (texto: ponto, desvio (dx, dy) em px, texto) e fonte V horizontal
    desenhada aqui (+ do lado do 2o ponto)."""
    K = "tuL"
    circ([t for t in spec if t[0] not in K and not (t[0] == "V" and t[1][1] == t[2][1])], ox, oy, g)
    for t in spec:
        x, y = ox + t[1][0] * g, oy + t[1][1] * g
        if t[0] == "V" and t[1][1] == t[2][1]:
            x2 = ox + t[2][0] * g
            m = (x + x2) // 2
            wire(min(x, x2), y, m - 11, y)
            wire(m + 11, y, max(x, x2), y)
            dcircle(m, y, 11, C_WHITE, VERM)
            p = m - 1 if x2 > x else m - 10
            dtext(p, y - 5, VERM, "+")
            dtext(2 * m - 11 - p, y - 5, VERM, "-")
            label(m, y - 20, t[3], VERM)
        elif t[0] == "L":
            dtext(x + t[2][0], y + t[2][1], CINZAE, t[3])
        elif t[0] in "tu":
            term(x, y, "")
            if t[0] == "t":
                dtext(x + 7, y - 5, CINZAE, t[3])
            else:
                dtext(x - 3, y - 16, CINZAE, t[3])


# ------------------------------------------------------------ desenhos
def rod(x1, x2, y, r):
    dellipse(x1 - 8, y - r, x1 + 8, y + r, C_RGB(28, 18, 10), RES)
    drect(x1, y - r, x2, y + r, C_RGB(28, 18, 10))
    dline(x1, y - r, x2, y - r, RES)
    dline(x1, y + r, x2, y + r, RES)
    dellipse(x2 - 8, y - r, x2 + 8, y + r, C_RGB(30, 22, 14), RES)


@sized(66)
def d_rod(x, y, w, h):
    rod(70, 300, y + 24, 14)
    arrow(180, y + 50, 70, y + 50, AZUL)
    arrow(190, y + 50, 300, y + 50, AZUL)
    label(185, y + 51, "L", AZUL)
    dtext(316, y + 18, AZUL, "A (d)")
    dtext(6, y + 18, CINZAE, "rho")


@sized(80)
def d_rt(x, y, w, h):
    x0, yb = 60, y + 66
    arrow(30, yb, 330, yb, C_BLACK)
    arrow(x0, y + 72, x0, y + 4, C_BLACK)
    dtext(x0 + 6, y + 2, CINZAE, "R")
    dtext(334, yb - 6, CINZAE, "T")
    dline(30, yb - 12, 320, yb - 60, VERM)
    x20 = 200
    y20 = yb - 12 - (x20 - 30) * 48 // 290
    dot(x20, y20)
    for k in range(y20, yb, 6):
        dline(x20, k, x20, k + 3, CINZAE)
    dtext(x20 - 8, yb + 2, CINZAE, "20")
    dtext(x20 + 8, y20 - 16, AZUL, "R20")
    dtext(220, yb - 30, VERM, "declive R20.alpha")


@sized(74)
def d_pw(x, y, w, h):
    vsrc_v(130, y + 8, 60, "V")
    wire(130, y + 8, 260, y + 8)
    res_v(260, y + 8, 60, "R")
    wire(130, y + 68, 260, y + 68)
    arrow(180, y + 8, 210, y + 8)
    label(195, y + 20, "I", LAR)
    dtext(290, y + 34, VERM, "P = V I")


@sized(50)
def d_serie(x, y, w, h):
    yy = y + 28
    term(40, yy, "")
    res_h(43, yy, 100, "R1")
    res_h(143, yy, 100, "R2")
    res_h(243, yy, 100, "R3")
    term(346, yy, "")


@sized(82)
def d_par(x, y, w, h):
    l, r = 110, 290
    wire(73, y + 44, l, y + 44)
    wire(r, y + 44, 323, y + 44)
    term(70, y + 44, "")
    term(326, y + 44, "")
    wire(l, y + 16, l, y + 72)
    wire(r, y + 16, r, y + 72)
    for i in range(3):
        yy = y + 16 + i * 28
        res_h(l, yy, r - l, "R%d" % (i + 1))
        dot(l, yy)
        dot(r, yy)


def br_spec(r1, r2, r3, r4, r5, v, rp):
    s = [("W", (1, 0), (17, 0)), ("W", (1, 6), (17, 6)), ("R", (10, 0), (10, 3), r1),
         ("R", (10, 3), (10, 6), r2), ("R", (17, 0), (17, 3), r3), ("R", (17, 3), (17, 6), r4),
         ("R", (10, 3), (17, 3), r5), ("N", (10, 3), (10, 3)), ("N", (17, 3), (17, 3)),
         ("L", (10, 3), (-14, -5), "c"), ("L", (17, 3), (-12, 4), "n"),
         ("N", (10, 0), (10, 0)), ("N", (10, 6), (10, 6))]
    if v:
        s += [("V", (1, 6), (1, 0), v), ("N", (1, 0), (1, 0), "a"), ("N", (1, 6), (1, 6), "b")]
    else:
        s += [("u", (1, 0), (1, 0), "a"), ("u", (1, 6), (1, 6), "b")]
    if rp:
        s += [("R", (5, 0), (5, 6), rp), ("N", (5, 0), (5, 0)), ("N", (5, 6), (5, 6))]
    return s


BR = br_spec("R1", "R2", "R3", "R4", "R5", "", "")
P2 = br_spec("12.5", "15", "10", "20", "5", "120V", "30")


@sized(114)
def d_ponte(x, y, w, h):
    circx(BR, 50, y + 16, 16)


@sized(114)
def d_p2(x, y, w, h):
    circx(P2, 50, y + 14, 16)


def _tri(ox, y):
    a, b, c = (ox, y + 8), (ox - 50, y + 80), (ox + 50, y + 80)
    for p, q in ((a, b), (a, c), (b, c)):
        dline(p[0], p[1], q[0], q[1], RES)
    for p in (a, b, c):
        dot(p[0], p[1])
    dtext(ox - 4, y - 4, CINZAE, "a")
    dtext(ox - 64, y + 76, CINZAE, "b")
    dtext(ox + 56, y + 76, CINZAE, "c")
    dtext(ox - 52, y + 36, AZUL, "Rab")
    dtext(ox + 24, y + 36, AZUL, "Rca")
    dtext(ox - 12, y + 84, AZUL, "Rbc")


def _star(ox, y):
    m = (ox, y + 52)
    for p in ((ox, y + 8), (ox - 50, y + 80), (ox + 50, y + 80)):
        dline(m[0], m[1], p[0], p[1], RES)
        dot(p[0], p[1])
    dot(m[0], m[1])
    dtext(ox + 4, y + 22, AZUL, "Ra")
    dtext(ox - 44, y + 56, AZUL, "Rb")
    dtext(ox + 22, y + 56, AZUL, "Rc")
    dtext(ox - 4, y - 4, CINZAE, "a")
    dtext(ox - 64, y + 76, CINZAE, "b")
    dtext(ox + 56, y + 76, CINZAE, "c")


@sized(98)
def d_delta(x, y, w, h):
    _tri(100, y + 4)
    arrow(170, y + 54, 226, y + 54)
    _star(296, y + 4)


@sized(98)
def d_star(x, y, w, h):
    _star(100, y + 4)
    arrow(170, y + 54, 226, y + 54)
    _tri(296, y + 4)


FR = [("V", (3, 0), (1, 0), "Vs"), ("R", (3, 0), (6, 0), "r"), ("N", (1, 0), (1, 0), "a"),
      ("N", (6, 0), (6, 0), "b")]


@sized(52)
def d_fr(x, y, w, h):
    circx(FR, 30, y + 26, 48)
    arrow(200, y + 44, 250, y + 44)
    dtext(256, y + 38, LAR, "I")


@sized(88)
def d_tn(x, y, w, h):
    vsrc_v(70, y + 14, 56, "Vth")
    res_h(70, y + 14, 60, "Rth")
    wire(130, y + 14, 150, y + 14)
    wire(70, y + 70, 150, y + 70)
    term(153, y + 14, "a")
    term(153, y + 70, "b")
    dtext(172, y + 36, LAR, "<->")
    isrc_v(250, y + 14, 56, "IN")
    wire(250, y + 14, 356, y + 14)
    wire(250, y + 70, 356, y + 70)
    res_v(310, y + 14, 56, "RN")
    term(359, y + 14, "a")
    term(359, y + 70, "b")


@sized(74)
def d_zero(x, y, w, h):
    vsrc_v(50, y + 8, 56, "V")
    arrow(72, y + 36, 102, y + 36)
    wire(130, y + 8, 130, y + 64)
    dtext(140, y + 30, AZUL, "curto")
    isrc_v(232, y + 8, 56, "I")
    arrow(254, y + 36, 284, y + 36)
    wire(310, y + 8, 310, y + 26)
    wire(310, y + 46, 310, y + 64)
    term(310, y + 29, "")
    term(310, y + 43, "")
    dtext(320, y + 30, AZUL, "aberto")


P3 = [("W", (1, 2), (1, 0)), ("R", (1, 0), (17, 0), "1"), ("W", (17, 0), (17, 2)),
      ("V", (5, 2), (1, 2), "6V"), ("R", (5, 2), (9, 2), "0.8"), ("V", (13, 2), (9, 2), "11V"),
      ("R", (13, 2), (17, 2), "1"), ("R", (1, 2), (1, 6), "3"), ("R", (9, 2), (9, 4), "0.4"),
      ("V", (9, 4), (9, 6), "8V"), ("R", (17, 2), (17, 6), "2"), ("W", (1, 6), (17, 6)),
      ("N", (1, 2), (1, 2), "B"), ("N", (9, 2), (9, 2), "D"), ("N", (17, 2), (17, 2), "C"),
      ("N", (9, 6), (9, 6)), ("N", (5, 6), (5, 6), "A")]


@sized(116)
def d_p3(x, y, w, h):
    circx(P3, 40, y + 18, 16)


P4 = [("V", (0, 2), (0, 0), "12V"), ("R", (0, 0), (1, 0), "3"), ("N", (1, 0), (1, 0), "X"),
      ("R", (1, 0), (1, 2), "6"), ("R", (1, 0), (3, 0), "2"), ("N", (3, 0), (3, 0), "Y"),
      ("I", (3, 2), (3, 0), "2A"), ("R", (3, 0), (5, 0), "4"), ("N", (5, 0), (5, 0), "Z"),
      ("R", (5, 0), (5, 2), "8"), ("W", (0, 2), (6, 2)), ("W", (5, 0), (6, 0)),
      ("t", (6, 0), (6, 0), "Vo"), ("t", (6, 2), (6, 2), "")]


@sized(118)
def d_p4(x, y, w, h):
    circx(P4, 40, y + 16, 48)


P5 = [("I", (0, 2), (0, 0), "2A"), ("W", (0, 0), (2, 0)), ("R", (2, 0), (2, 1), "4"),
      ("V", (2, 2), (2, 1), "12V"), ("W", (0, 2), (2, 2)), ("R", (2, 0), (4, 0), "8"),
      ("R", (2, 2), (4, 2), "8"), ("R", (4, 0), (4, 2), "5"), ("W", (4, 0), (6, 0)),
      ("W", (4, 2), (6, 2)), ("N", (2, 0), (2, 0)), ("N", (2, 2), (2, 2)), ("N", (0, 0), (0, 0), "T"),
      ("N", (0, 2), (0, 2), "Bt"), ("N", (4, 0), (4, 0)), ("N", (4, 2), (4, 2)),
      ("t", (6, 0), (6, 0), "a"), ("t", (6, 2), (6, 2), "b")]


@sized(118)
def d_p5(x, y, w, h):
    circx(P5, 60, y + 18, 48)


# ------------------------------------------------------------ teoria
TEORIA = [
    ("Resistencia de um condutor", d_rod,
     "=R = rho x L / A\nR (Ohm), rho resistividade (Ohm.m), L comprimento (m), A seccao (m^2).\n"
     "=A = rho x L / R\n=Circular: A = pi x d^2 / 4\n1 mm^2 = 1e-6 m^2."),
    ("R com a temperatura", d_rt,
     "=RT = R20 x [1 + alpha x (T - 20)]\nalpha em 1/C, T em C, R em Ohm.\n"
     "Metais: alpha > 0, R sobe quando aquece.\n!Abaixo de 20 C o (T - 20) e NEGATIVO."),
    ("Potencia", d_pw,
     "=P = V x I = R x I^2 = V^2 / R   (W)\n=V = sqrt(P x R)   I = sqrt(P / R)\n"
     "Com 2 dos 4 (P, V, I, R) tiram-se os outros 2: calculadora 'Potencia'."),
    ("Resistencias em serie", d_serie,
     "=Req = R1 + R2 + R3 + ...\nA mesma corrente em todas; as tensoes somam."),
    ("Resistencias em paralelo", d_par,
     "=1/Req = 1/R1 + 1/R2 + ...\n=Duas: Req = R1 x R2 / (R1 + R2)\n"
     "A mesma tensao em todas; as correntes somam."),
    ("Ponte equilibrada", d_ponte,
     "R1 a-c, R2 c-b, R3 a-n, R4 n-b, R5 c-n.\n=Equilibrada se R1 / R2 = R3 / R4\n"
     "Entao Vc = Vn e I5 = 0: tira-se R5 e fica (R1+R2) // (R3+R4)."),
    ("Ponte nao equilibrada", d_ponte,
     "Se R1/R2 != R3/R4 nao ha serie nem paralelo.\n"
     "1) Nos: b = 0, a = V; incognitas Vc e Vn.\n"
     "2) Ou triangulo a-c-n -> estrela.\nCalculadora 'Ponte' (da Req, I, Vc, Vn)."),
    ("Triangulo -> estrela", d_delta,
     "=S = Rab + Rbc + Rca\n=Ra = Rab x Rca / S\n=Rb = Rab x Rbc / S\n=Rc = Rbc x Rca / S\n"
     "Produto das 2 que tocam o no / soma das 3."),
    ("Estrela -> triangulo", d_star,
     "=N = RaRb + RbRc + RcRa\n=Rab = N / Rc   Rbc = N / Ra\n=Rca = N / Rb\n"
     "Divide pela R da estrela do no OPOSTO."),
    ("Fonte real no metodo dos nos", d_fr,
     "Fonte real = fonte ideal Vs em serie com r interna.\n"
     "=I(a->b) = (Va - Vb - Vs) / r\n(Vs com o + do lado de a)\n"
     "NAO e superno: a corrente escreve-se direto."),
    ("Thevenin e Norton", d_tn,
     "=Vth = Voc (aberto)   IN = Isc (curto)\n=Rth = RN = Voc / Isc\n"
     "Rth = Req vista de a-b com fontes anuladas. Mais em TP12."),
    ("Anular fontes", d_zero,
     "=Fonte de tensao -> curto-circuito\n=Fonte de corrente -> circuito aberto\n"
     "Usa-se para Rth/RN. As resistencias internas ficam."),
]


# ------------------------------------------------------------ calculadoras
def rla(R, rho, L, A):
    """R = rho L / A; o que for None e calculado."""
    if [R, rho, L, A].count(None) != 1:
        raise ValueError("Deixa vazio exatamente 1 de R, rho, L, A")
    if R is None:
        R = rho * L / A
    elif rho is None:
        rho = R * A / L
    elif L is None:
        L = R * A / rho
    else:
        A = rho * L / R
    return R, rho, L, A


def c_rho(x):
    R, rho, L, A, d = x
    pre = []
    if A is None and d is not None:
        A = pi * d * d / 4
        pre = ["=A = pi x d^2 / 4 = pi x %s^2 / 4" % f4(d), "A = %.4g m^2" % A]
    R2, rho2, L2, A2 = rla(R, rho, L, A)
    if R is None:
        L1 = ["=R = rho x L / A", "= %s x %s / %s" % (f4(rho), f4(L), f4(A)), "R = " + eng(R2, "Ohm")]
    elif rho is None:
        L1 = ["=rho = R x A / L", "= %s x %s / %s" % (f4(R), f4(A), f4(L)), "rho = %.4g Ohm.m" % rho2]
    elif L is None:
        L1 = ["=L = R x A / rho", "= %s x %s / %s" % (f4(R), f4(A), f4(rho)), "L = " + eng(L2, "m")]
    else:
        L1 = ["=A = rho x L / R", "= %s x %s / %s" % (f4(rho), f4(L), f4(R)), "A = %.4g m^2" % A2]
    dd = sqrt(4 * A2 / pi)
    return pre + L1 + ["A = %.4g mm^2" % (A2 * 1e6), "=d = sqrt(4 A / pi)", "d = " + eng(dd, "m")]


def rt(R0, a, T, RT):
    if [R0, a, T, RT].count(None) != 1:
        raise ValueError("Deixa vazio exatamente 1 dos 4")
    if RT is None:
        RT = R0 * (1 + a * (T - 20))
    elif T is None:
        T = 20 + (RT / R0 - 1) / a
    elif R0 is None:
        R0 = RT / (1 + a * (T - 20))
    else:
        a = (RT / R0 - 1) / (T - 20)
    return R0, a, T, RT


def c_rt(x):
    R0, a, T, RT = x
    R0, a2, T2, RT2 = rt(R0, a, T, RT)
    L = ["=RT = R20 x [1 + alpha x (T - 20)]"]
    if T is not None:
        L.append("T - 20 = %s - 20 = %s" % (f4(T), f4(T - 20)))
    if RT is None:
        f = 1 + a * (T - 20)
        L += ["1 + %s x (%s) = %s" % (f4(a), f4(T - 20), f4(f)), "=RT = %s x %s" % (f4(R0), f4(f)),
              "RT = " + eng(RT2, "Ohm")]
    elif T is None:
        L += ["=T = 20 + (RT / R20 - 1) / alpha", "= 20 + (%s / %s - 1) / %s" % (f4(RT), f4(R0), f4(a)),
              "T = %s C" % f4(T2)]
    elif x[0] is None:
        L += ["=R20 = RT / [1 + alpha (T - 20)]", "= %s / %s" % (f4(RT), f4(1 + a * (T - 20))),
              "R20 = " + eng(R0, "Ohm")]
    else:
        L += ["=alpha = (RT / R20 - 1) / (T - 20)", "= (%s / %s - 1) / %s" % (f4(RT), f4(R0), f4(T - 20)),
              "alpha = %.4g /C" % a2]
    return L


def pw(P, V, I, R):
    """2 de 4 -> (P, V, I, R)."""
    if [P, V, I, R].count(None) != 2:
        raise ValueError("Preenche exatamente 2 dos 4")
    if V is None:
        if I is None:
            V = sqrt(P * R)
        elif R is None:
            V = P / I
        else:
            V = I * R
    if I is None:
        I = V / R if R is not None else P / V
    return V * I, V, I, V / I


def c_pw(x):
    P, V, I, R = x
    P2, V2, I2, R2 = pw(P, V, I, R)
    if V is not None and I is not None:
        L = ["=P = V x I = %s x %s" % (f4(V), f4(I)), "=R = V / I = %s / %s" % (f4(V), f4(I))]
    elif V is not None and R is not None:
        L = ["=I = V / R = %s / %s" % (f4(V), f4(R)), "=P = V^2 / R = %s^2 / %s" % (f4(V), f4(R))]
    elif I is not None and R is not None:
        L = ["=V = R x I = %s x %s" % (f4(R), f4(I)), "=P = R x I^2 = %s x %s^2" % (f4(R), f4(I))]
    elif P is not None and V is not None:
        L = ["=I = P / V = %s / %s" % (f4(P), f4(V)), "=R = V^2 / P = %s^2 / %s" % (f4(V), f4(P))]
    elif P is not None and I is not None:
        L = ["=V = P / I = %s / %s" % (f4(P), f4(I)), "=R = P / I^2 = %s / %s^2" % (f4(P), f4(I))]
    else:
        L = ["=V = sqrt(P x R) = sqrt(%s x %s)" % (f4(P), f4(R)),
             "=I = sqrt(P / R) = sqrt(%s / %s)" % (f4(P), f4(R))]
    return L + ["P = " + eng(P2, "W"), "V = " + eng(V2, "V"), "I = " + eng(I2, "A"), "R = " + eng(R2, "Ohm")]


def bridge(R1, R2, R3, R4, R5, Rp, V):
    """Nos com b = 0, a = V. -> (Req, I, Vc, Vn, Iponte)."""
    a11, a12 = 1 / R1 + 1 / R2 + 1 / R5, -1 / R5
    a22 = 1 / R3 + 1 / R4 + 1 / R5
    b1, b2 = V / R1, V / R3
    det = a11 * a22 - a12 * a12
    Vc = (b1 * a22 - a12 * b2) / det
    Vn = (a11 * b2 - a12 * b1) / det
    ip = (V - Vc) / R1 + (V - Vn) / R3
    it = ip + (V / Rp if Rp else 0)
    return V / it, it, Vc, Vn, ip


def c_bridge(x):
    R1, R2, R3, R4, R5, Rp, V = x
    if None in (R1, R2, R3, R4, R5):
        raise ValueError("Preenche R1 a R5")
    L = []
    if V is None:
        V = 1.0
        L.append("(V vazio: uso V = 1 V, so conta a Req)")
    Req, it, Vc, Vn, ip = bridge(R1, R2, R3, R4, R5, Rp, V)
    eq = abs(R1 / R2 - R3 / R4) < 1e-9 * (R1 / R2)
    L += ["R1/R2 = %s   R3/R4 = %s" % (f4(R1 / R2), f4(R3 / R4)),
          "-> equilibrada: I5 = 0" if eq else "!-> NAO equilibrada: nos",
          "Nos: b = 0, a = %s V" % f4(V),
          "=c: (1/R1+1/R2+1/R5)Vc - Vn/R5 = V/R1",
          "%s Vc - %s Vn = %s" % (f4(1 / R1 + 1 / R2 + 1 / R5), f4(1 / R5), f4(V / R1)),
          "=n: -Vc/R5 + (1/R3+1/R4+1/R5)Vn = V/R3",
          "-%s Vc + %s Vn = %s" % (f4(1 / R5), f4(1 / R3 + 1 / R4 + 1 / R5), f4(V / R3)),
          "Vc = " + eng(Vc, "V"), "Vn = " + eng(Vn, "V"),
          "I(R1) = (V - Vc)/R1 = " + eng((V - Vc) / R1, "A"),
          "I(R3) = (V - Vn)/R3 = " + eng((V - Vn) / R3, "A"),
          "I5 (c->n) = (Vc - Vn)/R5 = " + eng((Vc - Vn) / R5, "A"),
          "Iponte = " + eng(ip, "A"), "=Rponte = V / Iponte", "Rponte = " + eng(V / ip, "Ohm")]
    if Rp:
        L += ["Ip = V / Rp = " + eng(V / Rp, "A"), "I = Iponte + Ip = " + eng(it, "A"),
              "=Req = V / I = Rponte // Rp"]
    else:
        L.append("I = " + eng(it, "A"))
    return L + ["Req = " + eng(Req, "Ohm")]


def d2y(ab, bc, ca):
    S = ab + bc + ca
    return ab * ca / S, ab * bc / S, bc * ca / S


def y2d(a, b, c):
    N = a * b + b * c + c * a
    return N / c, N / a, N / b


def c_d2y(x):
    if None in x:
        raise ValueError("Preenche Rab, Rbc e Rca")
    ab, bc, ca = x
    S = ab + bc + ca
    ra, rb, rc = d2y(ab, bc, ca)
    return ["=S = %s + %s + %s = %s" % (f4(ab), f4(bc), f4(ca), f4(S)),
            "=Ra = Rab x Rca / S", "= %s x %s / %s" % (f4(ab), f4(ca), f4(S)), "Ra = " + eng(ra, "Ohm"),
            "=Rb = Rab x Rbc / S", "= %s x %s / %s" % (f4(ab), f4(bc), f4(S)), "Rb = " + eng(rb, "Ohm"),
            "=Rc = Rbc x Rca / S", "= %s x %s / %s" % (f4(bc), f4(ca), f4(S)), "Rc = " + eng(rc, "Ohm")]


def c_y2d(x):
    if None in x:
        raise ValueError("Preenche Ra, Rb e Rc")
    a, b, c = x
    N = a * b + b * c + c * a
    rab, rbc, rca = y2d(a, b, c)
    return ["=N = RaRb + RbRc + RcRa", "N = %s" % f4(N),
            "=Rab = N / Rc = %s / %s" % (f4(N), f4(c)), "Rab = " + eng(rab, "Ohm"),
            "=Rbc = N / Ra = %s / %s" % (f4(N), f4(a)), "Rbc = " + eng(rbc, "Ohm"),
            "=Rca = N / Rb = %s / %s" % (f4(N), f4(b)), "Rca = " + eng(rca, "Ohm")]


@sized(50)
def d_rodf(x, y, w, h):
    rod(70, 300, y + 18, 12)
    arrow(180, y + 40, 70, y + 40, AZUL)
    arrow(190, y + 40, 300, y + 40, AZUL)
    label(185, y + 41, "L", AZUL)
    dtext(316, y + 12, AZUL, "A (d)")


CALC = [
    ("R = rho x L / A", lambda: form("R = rho x L / A", [
        ("R", "Ohm", "vazio = calcular (so 1 vazio)"), ("rho", "Ohm.m", "cobre: 1.678e-8"),
        ("L", "m", ""), ("A", "m^2", "ou vazio e preenche d"), ("d", "m", "diametro (se A vazio)")], c_rho, d_rodf, E_RHO)),
    ("R(T) temperatura", lambda: form("RT = R20 (1 + alpha (T - 20))", [
        ("R20", "Ohm", "R a 20 C (so 1 vazio)"), ("alpha", "1/C", "cobre: 0.00391"),
        ("T", "C", "negativo com (-)"), ("RT", "Ohm", "")], c_rt, d_rt, E_RT)),
    ("Potencia P, V, I, R", lambda: form("Potencia: 2 de 4", [
        ("P", "W", "preenche 2, deixa 2 vazios"), ("V", "V", ""), ("I", "A", ""), ("R", "Ohm", "")], c_pw, d_pw, E_PW)),
    ("Ponte Req", lambda: form("Ponte: Req e I", [
        ("R1 a-c", "Ohm", ""), ("R2 c-b", "Ohm", ""), ("R3 a-n", "Ohm", ""), ("R4 n-b", "Ohm", ""),
        ("R5 c-n", "Ohm", ""), ("Rp a-b", "Ohm", "em paralelo; vazio = nao ha"),
        ("V", "V", "fonte; vazio = so Req")], c_bridge, None, E_BR)),
    ("Triangulo -> estrela", lambda: form("Triangulo -> estrela", [
        ("Rab", "Ohm", ""), ("Rbc", "Ohm", ""), ("Rca", "Ohm", "")], c_d2y, d_delta, E_D2Y)),
    ("Estrela -> triangulo", lambda: form("Estrela -> triangulo", [
        ("Ra", "Ohm", ""), ("Rb", "Ohm", ""), ("Rc", "Ohm", "")], c_y2d, d_star, E_Y2D)),
]


# ------------------------------------------------------------ problemas
PR = [
    ("P1 Varao de cobre", d_rod,
     "Cobre: rho20 = 1.678e-8 Ohm.m, alpha20 = 0.00391 /C. Varao com L = 12 m e R = 12 Ohm a 20 C.\n"
     "a) Seccao A.\nb) R a -2 C.\nc) Tensao para dissipar P = 1 W a 20 C.",
     "a) R = rho L / A -> A = rho L / R (calc. 'R = rho x L / A', A vazio).\n"
     "b) RT = R20 (1 + alpha (T - 20)) (calc. 'R(T)').\n"
     "c) P = V^2 / R -> V = sqrt(P R) (calc. 'Potencia': P = 1, R = 12).",
     "a)\n=A = rho x L / R\n= 1.678e-8 x 12 / 12\nA = 1.678e-8 m^2 = 0.01678 mm^2\n(d = 0.146 mm)\n"
     "b) T - 20 = -2 - 20 = -22\n=R = 12 x (1 + 0.00391 x (-22))\n= 12 x (1 - 0.08602)\nR(-2 C) = 10.968 Ohm\n"
     "c)\n=V = sqrt(P x R) = sqrt(1 x 12)\nV = 3.464 V   (I = 0.2887 A)"),
    ("P2 Ponte: Req e I", d_p2,
     "Fonte 120 V (+ em cima) entre a e b. Ponte: 12.5 Ohm a-c, 15 Ohm c-b, 10 Ohm a-n, 20 Ohm n-b, "
     "5 Ohm c-n; e 30 Ohm direto a-b.\nCalcula Req e a corrente total I.",
     "12.5/15 != 10/20 -> ponte NAO equilibrada: nao ha serie/paralelo.\n"
     "Nos com b = 0 e a = 120 V (2 incognitas) ou triangulo a-c-n -> estrela. No fim // 30 Ohm.\n"
     "Calc. 'Ponte': R1=12.5 R2=15 R3=10 R4=20 R5=5 Rp=30 V=120.\n"
     "Calc. 'Triangulo -> estrela': Rab=12.5 Rbc=5 Rca=10 (a, c, n).",
     "Nos (x75 e x20):\n=c: 26Vc - 15Vn = 720\n=n: -4Vc + 7Vn = 240\nVc = 8640/122 = 70.82 V\nVn = 9120/122 = 74.75 V\n"
     "Iponte = (120-70.82)/12.5 + (120-74.75)/10\n= 3.934 + 4.525 = 8.459 A\nRponte = 120 / 8.459 = 14.19 Ohm\n"
     "I30 = 120 / 30 = 4 A\nI = 12.46 A\n=Req = 120 / 12.459 = 14.19 // 30\nReq = 9.632 Ohm\n"
     "Por estrela (S = 27.5): Ra = 4.545, Rc = 2.273, Rn = 1.818 Ohm\n"
     "Rponte = 4.545 + (2.273+15)//(1.818+20) = 4.545 + 9.641 = 14.19 Ohm"),
    ("P3 Nos com fontes reais", d_p3,
     "Nos A (massa), B, C, D. B-C: 1 Ohm (i2 B->C). B-D: 6 V (+ em B), r = 0.8 Ohm (i6 B->D). "
     "D-C: 11 V (+ em D), r = 1 Ohm (i5 D->C). A-D: 8 V (+ em A), r = 0.4 Ohm (i4 A->D). "
     "A-B: 3 Ohm (i1 A->B). A-C: 2 Ohm (i3 A->C).\nTensao em cada ramo e corrente no 3 Ohm?",
     "Metodo dos nos, VA = 0, 3 incognitas (VB, VC, VD).\n"
     "Fontes com r interna -> cada corrente escreve-se direto, sem superno:\n=I = (Va - Vb - Vs) / r\n"
     "Sistema 3x3: modo EQUA (F1 SIMUL).\n"
     "Editor de circuitos: 1=B, 2=C, 3=D, 0=A. R 1-2 1; R 1-3 0.8 c/ 6V; R 3-2 1 c/ 11V; "
     "R 0-3 0.4 c/ 8V; R 0-1 3; R 0-2 2.",
     "i6 = (VB - VD - 6)/0.8   i5 = VD - VC - 11\ni4 = (-8 - VD)/0.4   i1 = -VB/3\ni3 = -VC/2   i2 = VB - VC\n"
     "B: i1 = i2 + i6; D: i6 + i4 = i5; C: i2 + i5 + i3 = 0\n"
     "=31VB - 12VC - 15VD = 90\n=5VB + 4VC - 19VD = 66\n=2VB - 5VC + 2VD = 22\n(det = -1626)\n"
     "VB = -3.100 V  VC = -8.032 V  VD = -5.980 V\n"
     "VBA = -3.100 V (3 Ohm); VCA = -8.032 V (2 Ohm); VDA = -5.980 V (ramo 8V); VBC = 4.932 V (1 Ohm); "
     "VBD = 2.881 V (ramo 6V); VDC = 2.052 V (ramo 11V)\n"
     "i1 = 1.033 A (3 Ohm, A->B)\ni2 = 4.932 A   i3 = 4.016 A\ni4 = -5.049 A (D->A)\ni5 = -8.948 A (C->D)\n"
     "i6 = -3.899 A (D->B)\n!Negativo = sentido contrario ao desenhado."),
    ("P4 Thevenin em Vo", d_p4,
     "Fonte 12 V (+ em cima); 3 Ohm ate X; 6 Ohm de X a massa; 2 Ohm de X a Y; fonte 2 A (sobe) da massa "
     "para Y; 4 Ohm de Y a Z; 8 Ohm de Z a massa.\nThevenin nos terminais de Vo (Z e massa).",
     "Rth: fontes anuladas (12 V curto, 2 A aberto) -> serie/paralelo.\n"
     "Vth: transformacoes sucessivas de fontes (ou nos, 3 incognitas).\n"
     "Editor de circuitos: 1=X, 2=Y, 3=Z: R 1-0 3 c/ 12V; R 1-0 6; R 1-2 2; I 0->2 2A; R 2-3 4; R 3-0 8; a=3, b=0.\n"
     "Calc. TP12 'Thevenin <-> Norton' para a carga.",
     "=Rth = (((3//6) + 2) + 4) // 8\n= ((2 + 2) + 4) // 8 = 8 // 8\nRth = 4 Ohm\n"
     "Vth por fontes:\n12V+3 -> 4A//3; //6 -> 4A//2 -> 8V+2\n+2 -> 8V+4 -> 2A//4; +2A -> 4A//4\n"
     "-> 16V+4; +4 -> 16V+8\nem aberto com 8 Ohm: Vo = 16 x 8/16\nVth = 8 V\n(nos: VX = 10 V, VY = 12 V, VZ = 8 V)"),
    ("P5 Norton em a-b", d_p5,
     "Nos T (sup. esq.) e Bt (inf. esq.). Entre T e Bt: fonte 2 A (sobe, entra em T) e, em paralelo, "
     "4 Ohm em serie com 12 V (+ em cima). 8 Ohm de T ate a; 8 Ohm de Bt ate b; 5 Ohm entre a e b.\n"
     "Equivalente de Norton em a-b?",
     "RN: fontes anuladas (2 A aberto, 12 V curto) -> serie/paralelo.\n"
     "IN: a-b em curto (o 5 Ohm fica curto-circuitado); no em T.\n"
     "Editor de circuitos: 1=T, 2=a, 3=b: I 0->1 2A; R 1-0 4 c/ 12V; R 1-2 8; R 0-3 8; R 2-3 5; a=2, b=3.",
     "=RN = (8 + 4 + 8) // 5 = 20 // 5\nRN = 4 Ohm\nCurto a-b (Bt = 0):\n=VT/16 + (VT - 12)/4 = 2\nVT = 16 V\n"
     "=IN = 16 / 16\nIN = 1 A (a->b pelo curto)\n(Vth = IN x RN = 4 V)"),
]


# ------------------------------------------------------------ exercicios das calculadoras
A1 = ("Aula13 P1", "Igual ao TP15 P1: varao de cobre, rho = 1.678e-8 Ohm.m, L = 12 m, R = 12 Ohm a 20 C.")
F5 = "Filamento: l = 0.5 m, d = 0.1 mm, rho0 = 5.3e-8 Ohm.m, alpha0 = 0.0036 /C (ref. 0 C). R a 0 C e a 1000 C?"
E_RHO = [ex_pr(PR, 0, ["12", "1.678e-8", "12", "", ""]), A1 + (["12", "1.678e-8", "12", "", ""],),
         ("TP3 Ex5", F5 + "\nAqui: R0 (A vazio, d = 0.1 mm).", ["", "5.3e-8", "0.5", "", "0.1m"])]
E_RT = [ex_pr(PR, 0, ["12", "0.00391", "-2", ""]), A1 + (["12", "0.00391", "-2", ""],),
        ("TP3 Ex5", F5 + "\nR0 = 3.374 Ohm. A calc. usa ref. 20 C: com ref. 0 C escreve R20 = R0 e "
         "T = 1000 + 20.", ["3.374", "0.0036", "1000+20", ""])]
E_PW = [ex_pr(PR, 0, ["1", "", "", "12"]), A1 + (["1", "", "", "12"],),
        ("TP3 Ex6 a)", "Fonte V em serie com R. a) V = 1 kV, I = 5 mA: R e P?", ["", "1k", "5m", ""]),
        ("TP3 Ex6 b)", "Fonte V em serie com R. b) I = 75 mA, P fornecida 3 W: V e R?", ["3", "", "75m", ""]),
        ("TP3 Ex6 c)", "Fonte V em serie com R. c) R = 300 Ohm, P = 480 mW: I e V?", ["480m", "", "", "300"]),
        ("TP6 E7", "Malha unica: U = 50 V, R3 = ?, R2 = 11 Ohm, R1 = 4 Ohm; P em R1 = 16 W. R3? "
         "Aqui: I em R1 (depois R3 = 50/I - 15).", ["16", "", "", "4"])]
VB = ["12.5", "15", "10", "20", "5", "30", "120"]
E_BR = [ex_pr(PR, 1, VB),
        ("Aula13 P2", "Igual ao TP15 P2: ponte com 120 V e 30 Ohm a-b. Req e I?", VB),
        ("TP5 Ex3", "Bateria 25 V entre T e Bt. T-L 10, T-R 20, L-R 50, L-Bt 25, R-Bt 30; 15 Ohm T-Bt. IT? "
         "(a=T, c=L, n=R, b=Bt)", ["10", "25", "20", "30", "50", "15", "25"]),
        ("TP5 Ex1", "9 Ohm em serie ate a. a-c 10, a-b 5, c-b 10, c-baixo 8, b-baixo 4 (Ohm). Req? "
         "(c=c, n=b, b=baixo; soma os 9 Ohm no fim)", ["10", "8", "5", "4", "10", "", ""])]
E_D2Y = [ex_pr(PR, 1, ["12.5", "5", "10"]),
         ("Aula13 P2", "Igual ao TP15 P2. Triangulo a-c-n: a=a, b=c, c=n.", ["12.5", "5", "10"]),
         ("TP5 Ex1", "9 Ohm em serie ate a. Triangulo: a-c 10, a-b 5, c-b 10. c-baixo 8, b-baixo 4 (Ohm). "
          "Req vista pela fonte?", ["5", "10", "10"]),
         ("TP5 Ex3", "Bateria 25 V entre T e Bt. T-L 10, T-R 20, L-R 50, L-Bt 25, R-Bt 30; 15 Ohm T-Bt. IT? "
          "Triangulo T-L-R: a=T, b=L, c=R.", ["10", "50", "20"])]
E_Y2D = [("TP5 Ex2", "9 Ohm em serie ate a; a-c 10, a-b 5, c-b 10, c-baixo 8, b-baixo 4 (Ohm). Estrela com "
          "centro em b: 5 ate a, 4 ate baixo, 10 ate c. Req? (a=a, b=baixo, c=c)", ["5", "4", "10"])]


AJUDA = {
    "R = rho x L / A": ((0,),
        "1. Deixa VAZIO o que queres calcular (R, rho, L ou A).\n"
        "2. A seccao: escreve A em m2, ou deixa A vazio e escreve o diametro d.\n"
        "3. rho: resistividade (cobre 1.678e-8 Ohm m).\n"
        "4. EXE: resolve R = rho L / A e da tambem A em mm2 e o diametro."),
    "R(T) temperatura": ((1,),
        "1. Deixa VAZIO um de R20, alpha, T, RT.\n"
        "2. R20: resistencia a 20 C. alpha: coeficiente de temperatura (cobre 0.00391).\n"
        "3. Temperaturas negativas: com a tecla (-).\n"
        "4. EXE: resolve RT = R20 (1 + alpha (T - 20))."),
    "Potencia P, V, I, R": ((2,),
        "1. Preenche 2 dos 4 campos e deixa os outros 2 vazios.\n"
        "2. EXE: calcula os outros.\n"
        "=P = V I = R I^2 = V^2 / R"),
    "Ponte Req": ((5, 6),
        "Ponte com nos a (em cima), b (em baixo), c e n (os do meio).\n"
        "1. Escreve R1 (a-c), R2 (c-b), R3 (a-n), R4 (n-b) e R5 (c-n, a do meio).\n"
        "2. Opcional: Rp em paralelo entre a e b, e a fonte V.\n"
        "3. EXE: ve se a ponte esta equilibrada (R1/R2 = R3/R4: I5 = 0); se nao, resolve pelos nos.\n"
        "Da Vc, Vn, as correntes e Req."),
    "Triangulo -> estrela": ((7,),
        "1. Escreve as 3 resistencias do triangulo, cada uma entre dois nos (a, b, c).\n"
        "2. EXE: cada R da estrela = produto das 2 ligadas a esse no / soma das 3.\n"
        "!Da nome aos nos no desenho antes de comecar."),
    "Estrela -> triangulo": ((8,),
        "1. Escreve as 3 resistencias da estrela (de cada no ao centro).\n"
        "2. EXE: N = RaRb + RbRc + RcRa e cada R do triangulo = N / R do no oposto."),
}


def main():
    chapter("TP15 Revisoes", TEORIA, PR, CALC, AJUDA)


if __name__ == "__main__":
    main()
