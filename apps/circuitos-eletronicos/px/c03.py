# c03: TP3 Bobina, topologia, lei de Ohm, codigo de cores, temperatura, potencia.
from gint import *
from cel import *
from celdraw import *
from math import pi, sqrt, sin, cos

MU0 = 4e-7 * pi
COBRE = C_RGB(24, 12, 2)
CN = ("preto", "castanho", "vermelho", "laranja", "amarelo", "verde", "azul", "violeta",
      "cinzento", "branco")
CC = (C_BLACK, C_RGB(13, 6, 2), C_RGB(28, 2, 2), C_RGB(31, 16, 0), C_RGB(31, 29, 0),
      C_RGB(2, 20, 4), C_RGB(2, 6, 28), C_RGB(18, 4, 24), C_RGB(16, 16, 16), C_WHITE)
OURO = C_RGB(26, 20, 4)
PRATA = C_RGB(22, 22, 24)


# ------------------------------------------------------------ ajudas
def _dash(x1, y1, x2, y2, c=CINZAE):
    if y1 == y2:
        for a in range(min(x1, x2), max(x1, x2), 8):
            dline(a, y1, min(a + 4, max(x1, x2)), y1, c)
    else:
        for a in range(min(y1, y2), max(y1, y2), 8):
            dline(x1, a, x1, min(a + 4, max(y1, y2)), c)


def _darr(x1, y1, x2, y2, c=LAR):
    mx, my = (x1 + x2) // 2, (y1 + y2) // 2
    arrow(mx, my, x1, y1, c)
    arrow(mx, my, x2, y2, c)


def _axes(x0, y0, x1, yt, xl, yl):
    arrow(x0, y0, x1, y0, C_BLACK)
    dline(x0, y0, x0, yt, C_BLACK)
    dline(x0, yt, x0 - 3, yt + 4, C_BLACK)
    dline(x0, yt, x0 + 3, yt + 4, C_BLACK)
    dtext(x1 - CW * len(xl), y0 + 3, CINZAE, xl)
    dtext(x0 + 5, yt - 3, CINZAE, yl)


def _coil(y, ln, nn, an):
    cy = y + 32
    drect(110, cy - 12, 290, cy + 12, CINZA)
    for k in range(9):
        dellipse(114 + k * 20, cy - 20, 126 + k * 20, cy + 20, C_NONE, COBRE)
    wire(60, cy - 20, 120, cy - 20)
    wire(280, cy + 20, 340, cy + 20)
    arrow(66, cy - 20, 96, cy - 20)
    dtext(70, cy - 34, LAR, "I")
    _darr(110, cy + 30, 290, cy + 30)
    label(200, cy + 40, ln, LAR)
    dtext(150, y, COBRE, nn)
    dtext(300, cy - 5, AZUL, an)


def _lsym(cx, yy):
    wire(cx - 110, yy, cx - 48, yy)
    wire(cx + 48, yy, cx + 110, yy)
    for k in range(4):
        c0 = cx - 36 + k * 24
        px, py = c0 - 12, yy
        for s in range(1, 9):
            a = pi - pi * s / 8
            qx, qy = c0 + int(12 * cos(a)), yy - int(12 * sin(a))
            dline(px, py, qx, qy, COBRE)
            dline(px, py + 1, qx, qy + 1, COBRE)
            px, py = qx, qy


def _topo(y, marks):
    ox, oy = 70, y + 16
    S = [("R", (0, 0), (2, 0), "R1"), ("R", (2, 0), (4, 0), "R2"), ("R", (0, 0), (0, 1), "R3"),
         ("R", (2, 0), (2, 1), "R4"), ("R", (4, 0), (4, 1), "R5"), ("W", (0, 1), (4, 1))]
    if marks:
        S += [("N", (0, 0), (0, 0)), ("N", (2, 0), (2, 0)), ("N", (4, 0), (4, 0)), ("N", (2, 1), (2, 1))]
    circ(S, ox, oy, 60)
    if marks:
        dtext(ox - 30, oy - 10, VERM, "TL")
        dtext(ox + 106, oy - 18, VERM, "TM")
        dtext(ox + 250, oy - 10, VERM, "TR")
        dtext(ox + 106, oy + 64, VERM, "B")


def _band(x, yy, c):
    drect(x, yy - 11, x + 6, yy + 11, c)


def _resist(cx, yy, cols):
    wire(cx - 110, yy, cx - 60, yy)
    wire(cx + 60, yy, cx + 110, yy)
    bg = C_RGB(30, 26, 18)
    dellipse(cx - 66, yy - 13, cx - 40, yy + 13, bg, C_BLACK)
    dellipse(cx + 40, yy - 13, cx + 66, yy + 13, bg, C_BLACK)
    drect(cx - 50, yy - 11, cx + 50, yy + 11, bg)
    dline(cx - 50, yy - 11, cx + 50, yy - 11, C_BLACK)
    dline(cx - 50, yy + 11, cx + 50, yy + 11, C_BLACK)
    n = len(cols)
    for i in range(n - 1):
        _band(cx - 44 + i * 14, yy, cols[i])
    _band(cx + 38, yy, cols[-1])


def _cil(y, l1, an):
    a, b, cy = 110, 320, y + 26
    drect(a, cy - 18, b, cy + 18, C_RGB(28, 28, 28))
    dline(a, cy - 18, b, cy - 18, C_BLACK)
    dline(a, cy + 18, b, cy + 18, C_BLACK)
    dellipse(b - 9, cy - 18, b + 9, cy + 18, C_RGB(28, 28, 28), C_BLACK)
    dellipse(a - 9, cy - 18, a + 9, cy + 18, C_RGB(31, 26, 18), C_BLACK)
    label(215, cy, "rho", RES)
    _darr(a, cy + 28, b, cy + 28)
    label(215, cy + 38, l1, LAR)
    dtext(8, cy - 5, AZUL, an)


def _vi(y, pts):
    cx, cy = 198, y + 44
    arrow(60, cy, 336, cy, C_BLACK)
    arrow(cx, y + 86, cx, y + 2, C_BLACK)
    dtext(340, cy - 5, CINZAE, "I")
    dtext(cx + 6, y, CINZAE, "V")
    dline(cx - 100, cy + 40, cx + 100, cy - 40, VERM)
    for p in pts:
        dcircle(cx + p * 10, cy - p * 4, 3, AZUL, AZUL)


# ------------------------------------------------------------ desenhos
@sized(78)
def d_coil(x, y, w, h):
    _coil(y, "l", "N espiras", "A")


@sized(78)
def d_p1(x, y, w, h):
    _coil(y, "l = 10 cm", "N = 3000", "3x3 cm")
    dtext(8, y + 54, AZUL, "muR=300")


@sized(48)
def d_lsym(x, y, w, h):
    _lsym(198, y + 26)
    dtext(80, y + 2, VERM, "+")
    dtext(308, y + 2, VERM, "-")
    label(198, y + 4, "L", AZUL)
    arrow(100, y + 34, 130, y + 34)
    dtext(108, y + 36, LAR, "i")
    dtext(240, y + 32, VERM, "v")


@sized(92)
def d_topo(x, y, w, h):
    _topo(y, True)


@sized(92)
def d_malhas(x, y, w, h):
    _topo(y, False)
    for cx, n in ((130, "M1"), (250, "M2")):
        dcircle(cx, y + 46, 17, C_NONE, VERDE)
        arrow(cx + 17, y + 40, cx + 17, y + 48, VERDE)
        label(cx, y + 46, n, VERDE)
    dtext(352, y + 40, VERDE, "M3")


@sized(92)
def d_p2(x, y, w, h):
    _topo(y, False)


@sized(56)
def d_sw(x, y, w, h):
    for i in range(2):
        a = 40 + i * 190
        yy = y + 28
        wire(a, yy, a + 30, yy)
        wire(a + 90, yy, a + 120, yy)
        dot(a + 30, yy)
        dot(a + 90, yy)
        if i == 0:
            dline(a + 30, yy - 1, a + 90, yy - 1, C_BLACK)
        else:
            dline(a + 30, yy, a + 84, yy - 22, C_BLACK)
        label(a + 60, yy + 18, ("ON: R=0", "OFF: R=inf")[i], CINZAE)


@sized(90)
def d_vi(x, y, w, h):
    _vi(y, ())
    dtext(236, y + 62, VERM, "declive = R")


@sized(90)
def d_p3(x, y, w, h):
    _vi(y, (-10, -5, 0, 5, 10))
    dtext(306, y, AZUL, "40V,10A")
    dtext(20, y + 78, AZUL, "-40V,-10A")


@sized(66)
def d_rho(x, y, w, h):
    _cil(y, "l", "A=pi d^2/4")


@sized(66)
def d_p5(x, y, w, h):
    _cil(y, "l = 0.5 m", "d = 0.1 mm")


@sized(78)
def d_cores(x, y, w, h):
    yy = y + 18
    _resist(198, yy, (CC[1], CC[0], CC[3], OURO))
    for bx, t in ((154, "1"), (168, "0"), (182, "x10^3"), (236, "5%")):
        dtext(bx - 1, yy + 16, AZUL, t)
    label(198, y + 54, "castanho preto laranja dourado", CINZAE)
    label(198, y + 70, "= 10 x 10^3 = 10 kOhm +-5%", AZUL)


@sized(72)
def d_leg(x, y, w, h):
    for i in range(10):
        bx = 18 + i * 36
        drect_border(bx, y + 2, bx + 30, y + 24, CC[i], 1, C_BLACK)
        label(bx + 15, y + 13, str(i), C_WHITE if i in (0, 1, 2, 6, 7, 8) else C_BLACK)
    for i, c, t in ((0, OURO, "dourado x0.1  5%"), (1, PRATA, "prateado x0.01 10%")):
        yy = y + 32 + i * 20
        drect_border(18, yy, 48, yy + 16, c, 1, C_BLACK)
        dtext(56, yy + 3, C_BLACK, t)
    dtext(220, y + 38, CINZAE, "tol: castanho 1%")
    dtext(220, y + 54, CINZAE, "     vermelho 2%")


@sized(48)
def d_cores5(x, y, w, h):
    _resist(198, y + 22, (CC[1], CC[0], CC[0], CC[2], CC[1]))
    dtext(312, y + 34, AZUL, "100x10^2")


@sized(56)
def d_smd(x, y, w, h):
    drect(140, y + 10, 256, y + 44, C_RGB(4, 4, 4))
    drect(140, y + 10, 152, y + 44, CINZA)
    drect(244, y + 10, 256, y + 44, CINZA)
    label(198, y + 27, "104", C_WHITE)
    dtext(270, y + 22, AZUL, "10 x 10^4")


@sized(90)
def d_temp(x, y, w, h):
    y0 = y + 78
    _axes(60, y0, 360, y + 4, "T (C)", "R (Ohm)")
    dline(60, y0 - 16, 330, y + 14, VERM)
    for t, n in ((120, "1"), (270, "2")):
        r = y0 - 16 - (t - 60) * (y0 - 30 - y) // 270
        _dash(60, r, t, r)
        _dash(t, r, t, y0)
        dot(t, r)
        dtext(36, r - 5, AZUL, "R" + n)
        dtext(t - 8, y0 + 3, AZUL, "T" + n)
    dtext(160, y + 58, VERM, "alpha>0")


@sized(84)
def d_pot(x, y, w, h):
    circ([("V", (0, 1), (0, 0), "V"), ("W", (0, 0), (2, 0)), ("R", (2, 0), (2, 1), "R"),
          ("W", (0, 1), (2, 1)), ("A", (0, 0), (1, 0), "I")], 90, y + 12, 64)
    dtext(250, y + 20, AZUL, "P = V I")
    dtext(250, y + 36, AZUL, "  = R I^2")
    dtext(250, y + 52, AZUL, "  = V^2/R")


@sized(90)
def d_p4(x, y, w, h):
    circ([("V", (0, 1), (0, 0), "vs"), ("R", (0, 0), (2, 0), "R1"), ("R", (2, 0), (4, 0), "Rc"),
          ("W", (5, 0), (5, 0)), ("R", (5, 0), (5, 1), "RL"), ("W", (0, 1), (5, 1)),
          ("A", (3, 1), (2, 1), "i")], 60, y + 18, 54)
    a = 60 + 4 * 54
    wire(a, y + 18, a + 8, y + 18)
    dot(a + 8, y + 18)
    dot(a + 46, y + 18)
    dline(a + 8, y + 18, a + 42, y + 2, C_BLACK)
    wire(a + 46, y + 18, a + 54, y + 18)
    dtext(a + 20, y + 22, CINZAE, "S")


@sized(84)
def d_p6(x, y, w, h):
    d_pot(x, y, w, h)


# ------------------------------------------------------------ teoria
TEORIA = [
    ("Bobina (indutancia)", d_coil,
     "=L = mu0 muR N^2 A / l\n=mu0 = 4 pi 1e-7 H/m\n"
     "L indutancia (H), muR = mu/mu0 (adim.), N espiras, A seccao do nucleo (m2), l comprimento (m)."),
    ("Tensao e energia na bobina", d_lsym,
     "=v = L di/dt\n=EB = 0.5 L I^2   (J)\n"
     "Convencao passiva. Em DC (i constante) v = 0: comporta-se como curto."),
    ("Tabela: permeabilidade", None,
     "mu (H/m) e muR:\n=Vacuo 4pi e-7, 1\n=Ar 1.25663753e-6, 1.00000037\n=Cobre 1.256629e-6, 0.999994\n"
     "=Alum. 1.256665e-6, 1.000022\n=Aco carbono 1.26e-4, 100\n=Ferro 99.8% 6.3e-3, 5000\n=Permalloy 1.25e-1, 100000"),
    ("No e ramo", d_topo,
     "No: ponto onde ligam 2 ou mais elementos (TL, TM, TR, B).\n"
     "Ramo: ligacao entre dois nos (aqui 5: R1..R5).\nO fio de baixo e todo o mesmo no B."),
    ("Malhas", d_malhas,
     "Malha: caminho fechado (M1, M2 e a exterior M3).\nMalha elementar: sem ramos no interior (M1, M2).\n"
     "=Malhas elem. = Ramos - Nos + 1\n=5 - 4 + 1 = 2"),
    ("Interruptor", d_sw,
     "ON (fechado): R = 0, curto-circuito.\nOFF (aberto): R = inf, circuito aberto.\n"
     "So a lei de Ohm nao chega para resolver circuitos: e preciso Kirchhoff."),
    ("Lei de Ohm", d_vi,
     "=v = R i   (I entra no +)\n=v = -R i  (I entra no -)\n"
     "Medicoes V/I constantes = reta pela origem -> resistencia, R = declive."),
    ("Resistividade", d_rho,
     "=R = rho l / A\n=fio: A = pi d^2 / 4\n"
     "rho resistividade (Ohm m), l comprimento (m), A seccao (m2), d diametro (m)."),
    ("Tabela: resistividade", None,
     "rho (Ohm m) a 20 C\n=Prata 1.6e-8   Cobre 1.7e-8\n=Ouro 2.5e-8    Alum. 2.8e-8\n"
     "=Carbono 4.1e-5   Germanio 47e-2\n=Silicio 6.4e2\n=Papel 1e10   Mica 5e11\n=Vidro 1e12   Teflon 3e12"),
    ("Codigo de cores", d_cores,
     "4 bandas: 2 digitos + multiplicador + tolerancia.\n"
     "=R = (d1 d2) x 10^mult\nA banda da tolerancia fica afastada (lado direito)."),
    ("Cores: tabela", d_leg,
     "0 preto, 1 castanho, 2 vermelho, 3 laranja, 4 amarelo, 5 verde, 6 azul, 7 violeta, 8 cinzento, 9 branco.\n"
     "Mult: 10^(digito); dourado x0.1, prateado x0.01."),
    ("5 e 6 bandas", d_cores5,
     "5 bandas: 3 digitos + mult + tol.\n=ca pr pr vm ca = 100 x 10^2 = 10 kOhm 1%\n"
     "6 bandas: + coeficiente de temperatura (ppm/C)."),
    ("Codigo SMD", d_smd,
     "3 algarismos: 2 digitos + expoente.\n=\"104\" = 10 x 10^4 = 100 kOhm\n=\"103\" = 10 x 10^3 = 10 kOhm"),
    ("R e temperatura", d_temp,
     "=R2 = R1 (1 + alpha1 (T2 - T1))\n=R = R20 (1 + alpha20 (T - 20))\n"
     "alpha (1/K ou 1/C). Condutores alpha > 0; semicondutores e isolantes alpha < 0."),
    ("Tabela: alpha a 20 C", None,
     "alpha20 (1/K):\n=prata 3.8e-3    cobre 3.93e-3\n=ouro 3.4e-3     alum. 3.91e-3\n"
     "=tungstenio 5e-3  niquel 6e-3\n=ferro 5.5e-3\n=Ni-cromio 4.4e-4\n=constantan 8e-6"),
    ("Potencia", d_pot,
     "=P = V x I   (W)\nNa resistencia (efeito Joule):\n=P = R I^2 = V^2 / R\n"
     "I = sqrt(P/R), V = sqrt(P R), V = P/I, R = V/I."),
]


# ------------------------------------------------------------ calculo
def _s(n, f, sub, v, u):
    r = f4(v) + " " + u if u in ("m2", "Ohm m", "1/C", "C", "") else eng(v, u)
    return ["=%s = %s" % (n, f), "= " + sub, "%s = %s" % (n, r)]


def one(x):
    n = [i for i in range(len(x)) if x[i] is None]
    if len(n) != 1:
        raise ValueError("Deixa exatamente 1 campo vazio.")
    return n[0]


def coil(L, muR, N, A, l):
    j = one([L, muR, N, A, l])
    if j == 0:
        L = MU0 * muR * N * N * A / l
    elif j == 1:
        muR = L * l / (MU0 * N * N * A)
    elif j == 2:
        N = sqrt(L * l / (MU0 * muR * A))
    elif j == 3:
        A = L * l / (MU0 * muR * N * N)
    else:
        l = MU0 * muR * N * N * A / L
    return L, muR, N, A, l


def c_coil(x):
    j = one(x[:5])
    L, muR, N, A, l = coil(*x[:5])
    m = "4pi e-7"
    if j == 0:
        R = _s("L", "mu0 muR N^2 A / l", "%s x %s x %s^2 x %s / %s" % (m, f4(muR), f4(N), f4(A), f4(l)), L, "H")
    elif j == 1:
        R = _s("muR", "L l / (mu0 N^2 A)", "%s x %s / (%s x %s^2 x %s)" % (f4(L), f4(l), m, f4(N), f4(A)), muR, "")
    elif j == 2:
        R = _s("N", "sqrt(L l / (mu0 muR A))", "sqrt(%s x %s / (%s x %s x %s))" % (f4(L), f4(l), m, f4(muR), f4(A)), N, "")
    elif j == 3:
        R = _s("A", "L l / (mu0 muR N^2)", "%s x %s / (%s x %s x %s^2)" % (f4(L), f4(l), m, f4(muR), f4(N)), A, "m2")
    else:
        R = _s("l", "mu0 muR N^2 A / L", "%s x %s x %s^2 x %s / %s" % (m, f4(muR), f4(N), f4(A), f4(L)), l, "m")
    if x[5] is not None:
        R += _s("EB", "0.5 L I^2", "0.5 x %s x %s^2" % (f4(L), f4(x[5])), 0.5 * L * x[5] ** 2, "J")
    return R


def eb(E, L, I):
    j = one([E, L, I])
    if j == 0:
        E = 0.5 * L * I * I
    elif j == 1:
        L = 2 * E / (I * I)
    else:
        I = sqrt(2 * E / L)
    return E, L, I


def c_eb(x):
    j = one(x)
    E, L, I = eb(*x)
    if j == 0:
        return _s("EB", "0.5 L I^2", "0.5 x %s x %s^2" % (f4(L), f4(I)), E, "J")
    if j == 1:
        return _s("L", "2 EB / I^2", "2 x %s / %s^2" % (f4(E), f4(I)), L, "H")
    return _s("I", "sqrt(2 EB / L)", "sqrt(2 x %s / %s)" % (f4(E), f4(L)), I, "A")


def puir(P, U, I, R):
    if U is None or I is None:
        if U is not None:
            I = U / R if R is not None else P / U
        elif I is not None:
            U = I * R if R is not None else P / I
        else:
            U = sqrt(P * R)
            I = sqrt(P / R)
    return U * I, U, I, U / I


def c_puir(x):
    if len([v for v in x if v is not None]) != 2:
        raise ValueError("Preenche exatamente 2 campos.")
    P0, U0, I0, R0 = x
    P, U, I, R = puir(*x)
    L = []
    if U0 is None and I0 is None:
        L += _s("V", "sqrt(P R)", "sqrt(%s x %s)" % (f4(P), f4(R)), U, "V")
        L += _s("I", "sqrt(P / R)", "sqrt(%s / %s)" % (f4(P), f4(R)), I, "A")
    elif I0 is None:
        L += (_s("I", "V / R", "%s / %s" % (f4(U), f4(R)), I, "A") if R0 is not None else
              _s("I", "P / V", "%s / %s" % (f4(P), f4(U)), I, "A"))
    elif U0 is None:
        L += (_s("V", "R I", "%s x %s" % (f4(R), f4(I)), U, "V") if R0 is not None else
              _s("V", "P / I", "%s / %s" % (f4(P), f4(I)), U, "V"))
    if R0 is None:
        L += _s("R", "V / I", "%s / %s" % (f4(U), f4(I)), R, "Ohm")
    if P0 is None:
        L += _s("P", "V I", "%s x %s" % (f4(U), f4(I)), P, "W")
    return L


def wire_r(R, rho, l, d):
    j = one([R, rho, l, d])
    if j == 3:
        A = rho * l / R
        return R, rho, l, sqrt(4 * A / pi), A
    A = pi * d * d / 4
    if j == 0:
        R = rho * l / A
    elif j == 1:
        rho = R * A / l
    else:
        l = R * A / rho
    return R, rho, l, d, A


def c_wire(x):
    j = one(x)
    R, rho, l, d, A = wire_r(*x)
    if j == 3:
        return (_s("A", "rho l / R", "%s x %s / %s" % (f4(rho), f4(l), f4(R)), A, "m2") +
                _s("d", "sqrt(4 A / pi)", "sqrt(4 x %s / pi)" % f4(A), d, "m"))
    L = _s("A", "pi d^2 / 4", "pi x %s^2 / 4" % f4(d), A, "m2")
    if j == 0:
        return L + _s("R", "rho l / A", "%s x %s / %s" % (f4(rho), f4(l), f4(A)), R, "Ohm")
    if j == 1:
        return L + _s("rho", "R A / l", "%s x %s / %s" % (f4(R), f4(A), f4(l)), rho, "Ohm m")
    return L + _s("l", "R A / rho", "%s x %s / %s" % (f4(R), f4(A), f4(rho)), l, "m")


def temp(R1, R2, a, T1, T2):
    if R2 is None:
        R2 = R1 * (1 + a * (T2 - T1))
    elif R1 is None:
        R1 = R2 / (1 + a * (T2 - T1))
    elif a is None:
        a = (R2 / R1 - 1) / (T2 - T1)
    elif T2 is None:
        T2 = T1 + (R2 / R1 - 1) / a
    elif T1 is None:
        T1 = T2 - (R2 / R1 - 1) / a
    return R1, R2, a, T1, T2


def c_temp(x):
    j = one(x)
    R1, R2, a, T1, T2 = temp(*x)
    if j == 0:
        return _s("R1", "R2 / (1 + a (T2 - T1))", "%s / (1 + %s x (%s - %s))" % (f4(R2), f4(a), f4(T2), f4(T1)), R1, "Ohm")
    if j == 1:
        return _s("R2", "R1 (1 + a (T2 - T1))", "%s x (1 + %s x (%s - %s))" % (f4(R1), f4(a), f4(T2), f4(T1)), R2, "Ohm")
    k = "(%s / %s - 1)" % (f4(R2), f4(R1))
    if j == 2:
        return _s("alpha", "(R2/R1 - 1) / (T2 - T1)", "%s / (%s - %s)" % (k, f4(T2), f4(T1)), a, "1/C")
    if j == 3:
        return _s("T1", "T2 - (R2/R1 - 1) / a", "%s - %s / %s" % (f4(T2), k, f4(a)), T1, "C")
    return _s("T2", "T1 + (R2/R1 - 1) / a", "%s + %s / %s" % (f4(T1), k, f4(a)), T2, "C")


def bands(d, m, t):
    """d: lista de digitos, m: expoente (-1 dourado, -2 prateado), t: tol %."""
    v = 0
    for k in d:
        v = v * 10 + k
    R = v * 10.0 ** m
    return R, R * (1 - t / 100.0), R * (1 + t / 100.0)


def _cn(m):
    return {-1: "dourado", -2: "prateado"}.get(m) or CN[m]


def c_cores(x):
    b1, b2, b3, m, t = x
    if b1 is None or b2 is None or m is None:
        raise ValueError("Faltam bandas (1a, 2a, mult).")
    d = [int(b1), int(b2)] + ([] if b3 is None else [int(b3)])
    m = int(m)
    t = 5 if t is None else t
    for k in d:
        if not 0 <= k <= 9:
            raise ValueError("Digitos de 0 a 9.")
    if not -2 <= m <= 9:
        raise ValueError("Mult de -2 a 9.")
    R, lo, hi = bands(d, m, t)
    s = "".join([str(k) for k in d])
    return [" ".join([CN[k] for k in d]) + " " + _cn(m), "=R = " + s + " x 10^" + str(m),
            "R = " + eng(R, "Ohm") + "  +-" + f4(t) + "%", "Min: " + eng(lo, "Ohm"), "Max: " + eng(hi, "Ohm")]


def tocores(R):
    """R -> (d1, d2, mult) para 4 bandas."""
    if R <= 0:
        raise ValueError("R > 0.")
    m = -2
    while R / 10.0 ** m >= 99.5:
        m += 1
    v = int(R / 10.0 ** m + 0.5)
    return v // 10, v % 10, m


def c_tocores(x):
    d1, d2, m = tocores(x[0])
    return ["=R = %d%d x 10^%d" % (d1, d2, m), "1a banda: %d %s" % (d1, CN[d1]), "2a banda: %d %s" % (d2, CN[d2]),
            "mult: %s" % _cn(m), "tol: dourado 5% (ou outra)"]


def smd(n):
    s = str(int(n))
    return int(s[:-1]) * 10.0 ** int(s[-1])


def c_smd(x):
    s = str(int(x[0]))
    if len(s) < 2:
        raise ValueError("Codigo com 3 ou 4 algarismos.")
    return ["=\"%s\" = %s x 10^%s" % (s, s[:-1], s[-1]), "R = " + eng(smd(x[0]), "Ohm")]


def c_topo(x):
    n, b = x
    return ["=Malhas elem. = Ramos - Nos + 1", "= %d - %d + 1" % (b, n), "Malhas elementares = %d" % (b - n + 1)]


# ------------------------------------------------------------ problemas
PR = [
    ("Ex1 Bobina: energia", d_p1,
     "Bobina com N = 3000 espiras, I = 1 A, nucleo com muR = 300, l = 10 cm e seccao quadrada de 3 cm de lado. "
     "Energia armazenada?",
     "L pela geometria e depois a energia:\n=L = mu0 muR N^2 A / l\n=EB = 0.5 L I^2\n"
     "SI: l = 0.1 m, A = 0.03^2 = 9e-4 m2.\nCalculadora: 'Bobina L (+EB)' com I = 1.",
     "=L = 4pi e-7 x 300 x 3000^2 x 9e-4 / 0.1\nL = 30.54 H\n=EB = 0.5 x 30.54 x 1^2\nEB = 15.27 J"),
    ("Ex2 Topologia", d_p2,
     "Em cima: no TL -R1- TM -R2- TR. Resistencias verticais de TL, TM e TR para um fio inferior comum.\n"
     "Quantos nos, ramos e malhas?",
     "Usa as definicoes (ver Teoria 'No e ramo' e 'Malhas').\n=Malhas elem. = Ramos - Nos + 1\n"
     "Calculadora: 'Topologia (malhas)'.",
     "Nos = 4 (TL, TM, TR e o fio inferior).\nRamos = 5.\n=Malhas elem. = 5 - 4 + 1 = 2 (esq., dir.)\n"
     "Malhas = 3 (esq., dir. e a exterior)."),
    ("Ex3 Modelo das medicoes", d_p3,
     "Medicoes (V, I) no dispositivo D:\n(-40,-10) (-20,-5) (0,0) (20,5) (40,10)  [V, A].\nQue modelo?",
     "Se V(I) for uma reta pela origem -> lei de Ohm, R = declive = V / I.",
     "=V / I = 40/10 = 20/5 = 4 (sempre)\nV = 4 I -> resistencia de 4 Ohm."),
    ("Ex4 Lanterna", d_p4,
     "Lanterna: fonte vs em serie com R1 (bateria/mola), Rc (chassi), interruptor S e RL (lampada).\n"
     "v1 = i1 R1, vc = ic Rc, vL = iL RL. Da para resolver?",
     "So com a lei de Ohm ha mais incognitas que equacoes. Faltam as leis de Kirchhoff.",
     "Em serie (S fechado):\n=is = i1 = ic = iL\n=vs = v1 + vc + vL\n(Sem valores numericos.)"),
    ("Ex5 Filamento R(T)", d_p5,
     "Filamento com l = 0.5 m, d = 0.1 mm, alpha0 = 0.0036 /C, rho0 = 5.3e-8 Ohm m (errata do slide: 0.053).\n"
     "R a 0 C e a 1000 C?",
     "1) R0 = rho0 l / A, A = pi d^2 / 4 (calc. 'Fio').\n2) R = R0 (1 + alpha0 (T - 0)) (calc. 'R vs temperatura').\n"
     "SI: d = 1e-4 m.",
     "=A = pi x (1e-4)^2 / 4 = 7.854e-9 m2\n=R0 = 5.3e-8 x 0.5 / 7.854e-9\nR(0 C) = 3.374 Ohm\n"
     "=R = 3.374 x (1 + 0.0036 x 1000)\nR(1000 C) = 15.52 Ohm"),
    ("Ex6 Potencia V, I, R", d_p6,
     "Fonte V em serie com R, corrente I.\na) V = 1 kV, I = 5 mA: R e P?\nb) I = 75 mA, P fornecida 3 W: V e R?\n"
     "c) R = 300 Ohm, P = 480 mW: I e V?",
     "Lei de Ohm + P = V I = R I^2 = V^2 / R.\nCom 2 dados tira-se o resto.\nCalculadora: 'Roda V, I, R, P'.",
     "=a) R = 1000 / 0.005 = 200 kOhm\n=   P = 1000 x 0.005 = 5 W\n=b) V = 3 / 0.075 = 40 V\n"
     "=   R = 40 / 0.075 = 533.3 Ohm\n=c) I = sqrt(0.48/300) = 40 mA\n=   V = sqrt(0.48 x 300) = 12 V"),
]


# ------------------------------------------------------------ calculadoras
CALC = [
    ("Bobina L (+EB)", lambda: form("L = mu0 muR N^2 A / l",
        [("L", "H", "deixa 1 de L..l vazio"), ("muR", "-", ""), ("N", "-", "espiras"), ("A", "m2", "seccao"),
         ("l", "m", "comprimento"), ("I", "A", "opcional: EB = 0.5 L I^2")], c_coil, None,
        [ex_pr(PR, 0, ["", "300", "3000", "0.03^2", "0.1", "1"])])),
    ("EB = 0.5 L I^2", lambda: form("EB = 0.5 L I^2 (vazio = ?)",
        [("EB", "J", "deixa 1 campo vazio"), ("L", "H", ""), ("I", "A", "")], c_eb, d_lsym,
        [("Ex1 (com L = 30.54 H)", PR[0][2], ["", "30.54", "1"])])),
    ("Roda V, I, R, P", lambda: form("V, I, R, P (2 de 4)",
        [("P", "W", "preenche 2 campos"), ("V", "V", ""), ("I", "A", ""), ("R", "Ohm", "")], c_puir, d_pot,
        [("Ex6 a)", PR[5][2], ["", "1k", "5m", ""]), ("Ex6 b)", PR[5][2], ["3", "", "75m", ""]),
         ("Ex6 c)", PR[5][2], ["480m", "", "", "300"]),
         ex_pr(PR, 2, ["", "40", "10", ""]),
         ("TP15 P1 c)", "Varao de cobre com R = 12 Ohm a 20 C. Tensao para dissipar P = 1 W?", ["1", "", "", "12"]),
         ("TP6 E7", "Malha unica, R1 = 4 Ohm dissipa 16 W. Corrente I? (depois R3 por KVL)", ["16", "", "", "4"])])),
    ("Fio R = rho l / A", lambda: form("Fio R = rho l / A (vazio = ?)",
        [("R", "Ohm", "deixa 1 campo vazio"), ("rho", "Ohm m", ""), ("l", "m", ""), ("d", "m", "diametro")],
        c_wire, d_rho, [ex_pr(PR, 4, ["", "5.3e-8", "0.5", "0.1m"]),
                        ("TP15 P1 a)", "Varao de cobre rho = 1.678e-8 Ohm m, L = 12 m, R = 12 Ohm. Seccao A?",
                         ["12", "1.678e-8", "12", ""])])),
    ("R vs temperatura", lambda: form("R2 = R1 (1 + a (T2 - T1))",
        [("R1", "Ohm", "deixa 1 campo vazio"), ("R2", "Ohm", ""), ("alpha", "1/C", "cobre 3.93e-3"),
         ("T1", "C", ""), ("T2", "C", "")], c_temp, None,
        [ex_pr(PR, 4, ["3.374", "", "0.0036", "0", "1000"]),
         ("TP15 P1 b)", "Varao de cobre: R = 12 Ohm a 20 C, alpha20 = 0.00391 /C. R a -2 C?",
          ["12", "", "0.00391", "20", "-2"])])),
    ("Cores -> valor", lambda: form("Codigo de cores",
        [("1a banda", "0-9", "digito da cor"), ("2a banda", "0-9", ""), ("3a banda", "0-9", "vazio = 4 bandas"),
         ("mult", "10^", "dourado -1, prateado -2"), ("tol", "%", "vazio = 5%")], c_cores, d_leg)),
    ("Valor -> cores", lambda: form("Valor -> cores (4 bandas)", [("R", "Ohm", "ex: 4.7 F1")], c_tocores, d_leg)),
    ("SMD", lambda: form("Codigo SMD", [("codigo", "", "ex: 104")], c_smd, d_smd)),
    ("Topologia (malhas)", lambda: form("Topologia", [("Nos", "", ""), ("Ramos", "", "")], c_topo, d_topo,
        [ex_pr(PR, 1, ["4", "5"]),
         ("TP7 E2", "5 elementos: 1 e 2 no ramo de cima; 3, 4 e 5 verticais ate ao no de baixo. Equacoes KVL?",
          ["4", "5"])])),
]


AJUDA = {
    "Bobina L (+EB)": ((0, 2),
        "1. Deixa VAZIO um de L, muR, N, A, l e preenche os outros.\n"
        "2. muR: permeabilidade relativa (ar 1; ve a tabela). A: seccao em m2. l: comprimento em m.\n"
        "3. Opcional: a corrente I para a energia EB = 0.5 L I^2.\n"
        "4. EXE: resolve L = mu0 muR N^2 A / l (mu0 = 4 pi e-7)."),
    "EB = 0.5 L I^2": ((1,),
        "1. Deixa VAZIO o campo que queres calcular e preenche os outros.\n"
        "2. EXE: resolve EB = 0.5 L I^2 (EB em J, L em H, I em A)."),
    "Roda V, I, R, P": ((6, 15),
        "1. Preenche exatamente 2 dos 4 campos (P, V, I, R).\n"
        "2. EXE: calcula os outros 2.\n"
        "=V = R I ; P = V I = R I^2 = V^2 / R"),
    "Fio R = rho l / A": ((7, 8),
        "1. Deixa VAZIO o campo que queres calcular e preenche os outros.\n"
        "2. rho: resistividade (ve a tabela na teoria). d: diametro em m.\n"
        "3. EXE: A = pi d^2 / 4 e resolve R = rho l / A."),
    "R vs temperatura": ((13, 14),
        "1. Deixa VAZIO o campo que queres calcular e preenche os outros.\n"
        "2. alpha: coeficiente de temperatura do material (cobre 3.93e-3; ve a tabela).\n"
        "3. EXE: resolve R2 = R1 (1 + alpha (T2 - T1))."),
    "Cores -> valor": ((9, 10, 11),
        "1. Converte cada cor no seu digito (ve a tabela de cores na teoria).\n"
        "2. Escreve a 1a e 2a bandas; a 3a so se a resistencia tem 5 bandas.\n"
        "3. mult: a potencia de 10 da banda multiplicadora (dourado -1, prateado -2).\n"
        "4. tol: tolerancia em % (vazio = 5%).\n"
        "5. EXE: R, o minimo e o maximo."),
    "Valor -> cores": ((9, 10),
        "1. Escreve R em Ohm (4.7k: escreve 4.7 e F1).\n"
        "2. EXE: as cores das 4 bandas."),
    "SMD": ((12,),
        "1. Escreve o codigo que esta na resistencia (ex.: 104).\n"
        "2. EXE: os primeiros algarismos sao o valor e o ultimo e a potencia de 10 (104 = 10 x 10^4 = 100 kOhm)."),
    "Topologia (malhas)": ((3, 4),
        "1. Conta os nos (pontos onde se ligam 2 ou mais elementos) e os ramos (caminhos entre nos).\n"
        "2. EXE: malhas elementares = ramos - nos + 1."),
}


def main():
    chapter("TP3 L, Ohm, cores, T, P", TEORIA, PR, CALC, AJUDA)


if __name__ == "__main__":
    main()
