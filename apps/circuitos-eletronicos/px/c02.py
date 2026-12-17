# c02: TP2 Potencia, fontes, resistencia, condensador.
from gint import *
from cel import *
from celdraw import *
from math import pi, sqrt

E0 = 8.854e-12
CLARO = C_RGB(28, 28, 28)


# ------------------------------------------------------------ ajudas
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


def _box(x, y, s1, s2, txt="", a=0):
    """Caixa 56x24, terminais 1 (esq) e 2 (dir), sinais dentro.
    a: seta I 1=entra em 1, 2=sai de 1, 3=entra em 2, 4=sai de 2."""
    drect_border(x, y, x + 56, y + 24, C_WHITE, 1, C_BLACK)
    wire(x - 20, y + 12, x, y + 12)
    wire(x + 56, y + 12, x + 76, y + 12)
    term(x - 23, y + 12, "1")
    term(x + 79, y + 12, "2")
    dtext(x + 4, y + 7, VERM, s1)
    dtext(x + 44, y + 7, VERM, s2)
    if txt:
        label(x + 28, y + 12, txt, AZUL)
    if a == 1:
        arrow(x - 18, y + 5, x - 4, y + 5)
    elif a == 2:
        arrow(x - 4, y + 5, x - 18, y + 5)
    elif a == 3:
        arrow(x + 74, y + 5, x + 60, y + 5)
    elif a == 4:
        arrow(x + 60, y + 5, x + 74, y + 5)


def _diam(cx, cy, c):
    r = 14
    dline(cx - r, cy, cx, cy - r, c)
    dline(cx, cy - r, cx + r, cy, c)
    dline(cx + r, cy, cx, cy + r, c)
    dline(cx, cy + r, cx - r, cy, c)


def _bat(x, yy, inv=False):
    # pilha: placa longa (+) e curta (-), 8 px de largura
    a, b = (x + 7, x) if inv else (x, x + 7)
    dline(a, yy - 11, a, yy + 11, C_BLACK)
    drect(b - 1, yy - 5, b + 1, yy + 5, C_BLACK)


# ------------------------------------------------------------ desenhos
@sized(62)
def d_sinais(x, y, w, h):
    _box(170, y + 10, "+", "-", "U", 1)
    dtext(150, y + 1, LAR, "I")
    label(198, y + 54, "U>0: cai de 1 p/ 2   I>0: + de 1 p/ 2", CINZAE)


@sized(62)
def d_passiva(x, y, w, h):
    _box(56, y + 10, "+", "-", "", 1)
    _box(270, y + 10, "+", "-", "", 2)
    label(98, y + 54, "P = +U I", AZUL)
    label(312, y + 54, "P = -U I", AZUL)
    label(198, y + 22, "|", CINZAE)


@sized(76)
def d_4casos(x, y, w, h):
    D = (("(a)", "+", "-", 1, "P=UI"), ("(b)", "+", "-", 2, "P=-UI"),
         ("(c)", "-", "+", 1, "P=-UI"), ("(d)", "-", "+", 3, "P=UI"))
    for i in range(4):
        n, a, b, k, p = D[i]
        cx = (i % 2) * 198
        cy = y + 6 + (i // 2) * 38
        dtext(cx + 2, cy + 7, CINZAE, n)
        _box(cx + 58, cy, a, b, "", k)
        dtext(cx + 145, cy + 7, AZUL, p)


@sized(84)
def d_absfor(x, y, w, h):
    circ([("V", (0, 1), (0, 0)), ("W", (0, 0), (3, 0)), ("R", (3, 0), (3, 1)),
          ("W", (0, 1), (3, 1)), ("A", (1, 0), (2, 0), "I")], 110, y + 12, 60)
    dtext(4, y + 30, VERM, "fornece")
    dtext(4, y + 44, VERM, "P < 0")
    dtext(310, y + 30, VERDE, "absorve")
    dtext(310, y + 44, VERDE, "P > 0")


@sized(84)
def d_energia(x, y, w, h):
    y0 = y + 72
    drect(61, y + 22, 170, y0 - 1, C_RGB(31, 26, 18))
    drect(171, y + 46, 280, y0 - 1, C_RGB(31, 26, 18))
    dline(60, y + 22, 170, y + 22, VERM)
    dline(170, y + 22, 170, y + 46, VERM)
    dline(170, y + 46, 280, y + 46, VERM)
    dline(280, y + 46, 280, y0, VERM)
    _axes(60, y0, 350, y + 4, "t", "P (W)")
    dtext(28, y + 17, VERM, "P1")
    dtext(28, y + 41, VERM, "P2")
    label(115, y + 50, "P1 t1", AZUL)
    label(225, y + 60, "P2 t2", AZUL)
    dtext(290, y + 24, AZUL, "E=area")


@sized(84)
def d_fv(x, y, w, h):
    vsrc_v(90, y + 16, 60, "u1")
    wire(90, y + 16, 150, y + 16)
    wire(90, y + 76, 150, y + 76)
    term(153, y + 16, "")
    term(153, y + 76, "")
    vsrc_v(250, y + 16, 60, "u1")
    res_h(250, y + 16, 80, "Ri")
    wire(250, y + 76, 330, y + 76)
    term(333, y + 16, "")
    term(333, y + 76, "")
    dtext(162, y + 40, CINZAE, "ideal")
    dtext(342, y + 40, CINZAE, "real")


@sized(84)
def d_fi(x, y, w, h):
    isrc_v(90, y + 10, 60, "i1")
    wire(90, y + 10, 150, y + 10)
    wire(90, y + 70, 150, y + 70)
    term(153, y + 10, "")
    term(153, y + 70, "")
    isrc_v(240, y + 10, 60, "i1")
    res_v(290, y + 10, 60, "Ri")
    wire(240, y + 10, 340, y + 10)
    wire(240, y + 70, 340, y + 70)
    dot(290, y + 10)
    dot(290, y + 70)
    term(343, y + 10, "")
    term(343, y + 70, "")
    dtext(162, y + 36, CINZAE, "ideal")
    dtext(352, y + 36, CINZAE, "real")


@sized(70)
def d_dep(x, y, w, h):
    D = (("VCVS", "kVx", "adim"), ("CCVS", "kIa", "Ohm"), ("VCCS", "kVx", "S"), ("CCCS", "kIy", "adim"))
    for i in range(4):
        cx = 52 + i * 97
        n, e, u = D[i]
        c = VERM if i < 2 else VERDE
        wire(cx, y + 2, cx, y + 6)
        wire(cx, y + 34, cx, y + 38)
        _diam(cx, y + 20, c)
        if i < 2:
            dtext(cx - 3, y + 9, c, "+")
            dtext(cx - 3, y + 21, c, "-")
        else:
            arrow(cx, y + 28, cx, y + 12, c)
        label(cx, y + 48, n + " " + e, c)
        label(cx, y + 62, "k: " + u, CINZAE)


def _row(y, inv, v):
    circ([("V", (0, 0), (1, 0), "v1"), ("V", (1, 0) if not inv else (2, 0),
                                         (2, 0) if not inv else (1, 0), "v2")], 30, y, 60)
    if inv:   # + do lado esquerdo (2o ponto)
        dcircle(120, y, 11, C_WHITE, VERM)
        dtext(111, y - 5, VERM, "+")
        dtext(122, y - 5, VERM, "-")
    term(27, y, "")
    term(153, y, "")
    dtext(180, y - 5, AZUL, v)


@sized(80)
def d_vserie(x, y, w, h):
    _row(y + 26, False, "Veq = v1 + v2")
    _row(y + 66, True, "Veq = v1 - v2 (opostas)")


@sized(84)
def d_vpar(x, y, w, h):
    circ([("V", (0, 1), (0, 0), "v1"), ("V", (1, 1), (1, 0), "v2"), ("W", (0, 0), (2, 0)),
          ("W", (0, 1), (2, 1)), ("T", (2, 0), (2, 0)), ("T", (2, 1), (2, 1))], 70, y + 10, 70)
    dtext(232, y + 28, VERM, "so se")
    dtext(232, y + 42, VERM, "v1 = v2")


@sized(84)
def d_ipar(x, y, w, h):
    circ([("I", (0, 1), (0, 0), "i1"), ("I", (1, 1), (1, 0), "i2"), ("W", (0, 0), (2, 0)),
          ("W", (0, 1), (2, 1)), ("T", (2, 0), (2, 0)), ("T", (2, 1), (2, 1)),
          ("A", (1, 0), (2, 0), "Ieq")], 70, y + 10, 70)
    dtext(232, y + 36, AZUL, "Ieq = i1 + i2")


@sized(56)
def d_res(x, y, w, h):
    yy = y + 22
    res_h(16, yy, 110, "R")
    wire(150, yy, 250, yy)
    term(147, yy, "")
    term(253, yy, "")
    term(290, yy, "")
    term(360, yy, "")
    dtext(30, yy + 16, CINZAE, "u = R i")
    dtext(150, yy + 16, CINZAE, "curto R=0")
    dtext(276, yy + 16, CINZAE, "aberto R=inf")


def _cil(y, l1):
    a, b, cy = 90, 300, y + 30
    drect(a, cy - 22, b, cy + 22, CLARO)
    dline(a, cy - 22, b, cy - 22, C_BLACK)
    dline(a, cy + 22, b, cy + 22, C_BLACK)
    dellipse(b - 10, cy - 22, b + 10, cy + 22, CLARO, C_BLACK)
    dellipse(a - 10, cy - 22, a + 10, cy + 22, C_RGB(31, 26, 18), C_BLACK)
    label(a, cy, "A", AZUL)
    label(195, cy, "rho", RES)
    _darr(a, cy + 32, b, cy + 32)
    label(195, cy + 42, l1, LAR)


@sized(78)
def d_rho(x, y, w, h):
    _cil(y, "l")
    dtext(320, y + 26, CINZAE, "A=pi r^2")


@sized(56)
def d_smd(x, y, w, h):
    drect(140, y + 10, 256, y + 44, C_RGB(4, 4, 4))
    drect(140, y + 10, 152, y + 44, CINZA)
    drect(244, y + 10, 256, y + 44, CINZA)
    label(198, y + 27, "103", C_WHITE)
    dtext(270, y + 22, AZUL, "10 x 10^3")


def _capsym(cx, yy):
    wire(cx - 100, yy, cx - 6, yy)
    wire(cx + 6, yy, cx + 100, yy)
    drect(cx - 7, yy - 18, cx - 5, yy + 18, C_BLACK)
    drect(cx + 5, yy - 18, cx + 7, yy + 18, C_BLACK)


@sized(60)
def d_cap(x, y, w, h):
    yy = y + 30
    _capsym(198, yy)
    term(95, yy, "")
    term(301, yy, "")
    dtext(176, y + 1, VERM, "+q")
    dtext(206, y + 1, AZUL, "-q")
    arrow(120, yy - 8, 160, yy - 8)
    dtext(126, yy - 22, LAR, "i")
    label(198, yy + 26, "C", AZUL)
    dtext(100, yy + 8, VERM, "+")
    dtext(288, yy + 8, VERM, "-")
    dtext(240, yy + 8, VERM, "v")


@sized(84)
def d_plate(x, y, w, h):
    drect(120, y + 18, 280, y + 60, C_RGB(31, 28, 20))
    drect(120, y + 13, 280, y + 17, CINZAE)
    drect(120, y + 61, 280, y + 65, CINZAE)
    wire(200, y + 2, 200, y + 13)
    wire(200, y + 65, 200, y + 78)
    label(200, y + 39, "dieletrico eR", RES)
    _darr(294, y + 18, 294, y + 60)
    dtext(300, y + 34, LAR, "d")
    dtext(30, y + 9, AZUL, "area A")
    arrow(82, y + 15, 118, y + 15, AZUL)
    dtext(220, y + 0, VERM, "+q")
    dtext(220, y + 68, AZUL, "-q")


# --- problemas
def _vbox(cx, y, top, u, i):
    drect_border(cx - 16, y + 18, cx + 16, y + 54, C_WHITE, 1, C_BLACK)
    wire(cx, y + 4, cx, y + 18)
    wire(cx, y + 54, cx, y + 70)
    dtext(cx - 28, y + 18, VERM, "+" if top else "-")
    dtext(cx - 28, y + 44, VERM, "-" if top else "+")
    label(cx, y + 36, u, AZUL)
    if top:
        arrow(cx + 6, y + 4, cx + 6, y + 16)
        dtext(cx + 12, y + 2, LAR, i)
    else:
        arrow(cx + 6, y + 70, cx + 6, y + 58)
        dtext(cx + 12, y + 60, LAR, i)


@sized(78)
def d_p1(x, y, w, h):
    D = (("(a)", True, "2V", "3A"), ("(b)", False, "-2V", "-3A"), ("(c)", True, "4V", "-5A"))
    for k in range(3):
        cx = 80 + k * 120
        n, t, u, i = D[k]
        dtext(cx - 60, y + 4, CINZAE, n)
        _vbox(cx, y, t, u, i)


@sized(70)
def d_p2(x, y, w, h):
    for r in range(2):
        yy = y + 16 + r * 36
        dtext(4, yy - 5, CINZAE, ("(i)", "(ii)")[r])
        wire(48, yy, 280, yy)
        for k in range(6):
            bx = 56 + k * 38
            drect(bx - 2, yy - 1, bx + 9, yy + 1, C_WHITE)
            _bat(bx, yy, r == 1 and k == 5)
        term(45, yy, "")
        term(283, yy, "")
        dtext(300, yy - 5, AZUL, ("9 V", "6 V")[r])


@sized(84)
def d_p3(x, y, w, h):
    dellipse(130, y + 56, 270, y + 78, CINZA, C_BLACK)
    dline(130, y + 22, 130, y + 67, CINZAE)
    dline(270, y + 22, 270, y + 67, CINZAE)
    dellipse(130, y + 11, 270, y + 33, CINZA, C_BLACK)
    dline(200, y + 22, 270, y + 22, VERM)
    dtext(220, y + 9, VERM, "r")
    label(200, y + 46, "eR = 5.5", RES)
    _darr(290, y + 22, 290, y + 67)
    dtext(298, y + 38, LAR, "d = ?")
    dtext(8, y + 20, AZUL, "r = 1.31 cm")
    dtext(8, y + 50, AZUL, "C = 4 pF")


# ------------------------------------------------------------ teoria
TEORIA = [
    ("Referencias de U e I", d_sinais,
     "+ no terminal 1 e seta de I a entrar em 1.\n"
     "U>0: a tensao cai do terminal 1 para o 2.\n"
     "I>0: cargas + vao de 1 para 2 (sentido da seta)."),
    ("Convencao passiva", d_passiva,
     "Se I entra pelo terminal + -> sinal +:\n=u = R i      P = U I\n"
     "Se I entra pelo terminal - -> sinal -:\n=u = -R i     P = -U I"),
    ("Potencia: os 4 casos", d_4casos,
     "=P = dE/dt = U x I   (W)\n"
     "(a) + em 1, I entra em 1: P = U I\n(b) + em 1, I sai de 1: P = -U I\n"
     "(c) + em 2, I entra em 1: P = -U I\n(d) + em 2, I entra em 2: P = U I"),
    ("Absorve ou fornece?", d_absfor,
     "Com P calculada pela convencao passiva:\n"
     "=P > 0: absorve (carga)\n=P < 0: fornece (fonte)\n"
     "Num circuito a soma das potencias e 0: o que as fontes fornecem, as cargas absorvem."),
    ("Energia", d_energia,
     "=E = integral de P dt  (area sob P(t))\n=P constante: E = P x t   (J)\n"
     "=1 kWh = 3.6e6 J\nCusto = E (kWh) x preco (~0.20 EUR/kWh)."),
    ("Fonte de tensao", d_fv,
     "Ideal: u = u1 para qualquer corrente (Ri = 0).\n"
     "Real: fonte ideal com Ri em SERIE (Ri pequeno). A tensao nos terminais desce com a corrente."),
    ("Fonte de corrente", d_fi,
     "Ideal: i = i1 para qualquer tensao (Ri = inf).\n"
     "Real: fonte ideal com Ri em PARALELO (Ri grande)."),
    ("Fontes dependentes", d_dep,
     "Losango: o valor depende de outra grandeza do circuito.\n"
     "VCVS: u = k Vx (k adim.)\nCCVS: u = k Ia (k em Ohm)\n"
     "VCCS: i = k Vx (k em S)\nCCCS: i = k Iy (k adim.)"),
    ("Fontes de tensao em serie", d_vserie,
     "=Veq = v1 + v2   (mesmo sentido)\n=Veq = v1 - v2   (opostas)\n"
     "Soma algebrica: + no sentido da referencia, - ao contrario."),
    ("Fontes de tensao em paralelo", d_vpar,
     "!So e permitido se v1 = v2 (senao viola Kirchhoff).\n"
     "A tensao e a mesma; as correntes somam."),
    ("Fontes de corrente", d_ipar,
     "=Paralelo: Ieq = i1 + i2   (opostas: i1 - i2)\n"
     "!Serie: so e permitido se i1 = i2."),
    ("Resistencia (lei de Ohm)", d_res,
     "=u = R x i     G = 1 / R\n"
     "R em Ohm, G condutancia em siemens (S). Elemento passivo: so absorve.\n"
     "Curto-circuito: R = 0, u = 0.\nCircuito aberto: R = inf, i = 0."),
    ("Resistividade", d_rho,
     "=R = rho x l / A\n=A = pi r^2 = pi D^2 / 4\n"
     "rho resistividade (Ohm m), l comprimento (m), A seccao (m2), D diametro (m)."),
    ("Tabela: resistividade", None,
     "rho (Ohm m) a 20 C\nCondutores:\n=Prata 1.6e-8   Cobre 1.7e-8\n=Ouro 2.5e-8    Alum. 2.8e-8\n"
     "Semicondutores:\n=Carbono 4.1e-5   Germanio 47e-2\n=Silicio 6.4e2\n"
     "Isolantes:\n=Papel 1e10   Mica 5e11\n=Vidro 1e12   Teflon 3e12"),
    ("Codigo SMD", d_smd,
     "3 algarismos: 2 digitos + expoente.\n=\"103\" = 10 x 10^3 = 10 kOhm\n=\"472\" = 47 x 10^2 = 4.7 kOhm"),
    ("Condensador", d_cap,
     "=q = C x v      i = C dv/dt\n"
     "C capacidade (F), q carga (C), v tensao (V). Convencao passiva.\n"
     "Em DC (v constante) i = 0: comporta-se como aberto."),
    ("Condensador plano", d_plate,
     "=C = e0 x eR x A / d\n=e0 = 8.854e-12 F/m  (slide: 8.84e-12)\n"
     "eR = e/e0 constante dieletrica (adim.), A area das placas (m2), d distancia (m)."),
    ("Energia no condensador", d_cap,
     "=Ec = C V^2 / 2 = q^2 / (2C)   (J)\n"
     "Energia guardada no campo eletrico entre as placas."),
    ("Tabela: constante dieletrica", None,
     "eR (adimensional):\n=Ar 1        Mica 5-7.8\n=Vidro 5-10  Porcelana 5.1-5.5\n"
     "=PVC 2.6-6.5   EPR 2.6\n=Oleo transf. 2.5\n=Papel encerado 3.1\n=Ebonite 2-2.8"),
]


# ------------------------------------------------------------ calculo
def _s(n, f, sub, v, u):
    r = f4(v) + " " + u if u in ("m2", "Ohm m") else eng(v, u)
    return ["=%s = %s" % (n, f), "= " + sub, "%s = %s" % (n, r)]


def one(x):
    n = [i for i in range(len(x)) if x[i] is None]
    if len(n) != 1:
        raise ValueError("Deixa exatamente 1 campo vazio.")
    return n[0]


def passive(U, I, enters):
    return U * I if enters else -U * I


def c_pass(x):
    U, I, e = x
    if e is None:
        e = 1
    P = passive(U, I, e != 0)
    L = (["I entra pelo +: sinal +", "=P = U x I", "= %s x %s" % (f4(U), f4(I))] if e else
         ["I entra pelo -: sinal -", "=P = -U x I", "= -%s x %s" % (f4(U), f4(I))])
    L.append("P = " + eng(P, "W"))
    L.append("P >= 0: absorve (carga)" if P >= 0 else "!P < 0: FORNECE " + eng(-P, "W") + " (fonte)")
    return L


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


def c_puir(x, vn="U"):
    if len([v for v in x if v is not None]) != 2:
        raise ValueError("Preenche exatamente 2 campos.")
    P0, U0, I0, R0 = x
    P, U, I, R = puir(*x)
    L = []
    if U0 is None and I0 is None:
        L += _s(vn, "sqrt(P x R)", "sqrt(%s x %s)" % (f4(P), f4(R)), U, "V")
        L += _s("I", "sqrt(P / R)", "sqrt(%s / %s)" % (f4(P), f4(R)), I, "A")
    elif I0 is None:
        if R0 is not None:
            L += _s("I", vn + " / R", "%s / %s" % (f4(U), f4(R)), I, "A")
        else:
            L += _s("I", "P / " + vn, "%s / %s" % (f4(P), f4(U)), I, "A")
    elif U0 is None:
        if R0 is not None:
            L += _s(vn, "R x I", "%s x %s" % (f4(R), f4(I)), U, "V")
        else:
            L += _s(vn, "P / I", "%s / %s" % (f4(P), f4(I)), U, "V")
    if R0 is None:
        L += _s("R", vn + " / I", "%s / %s" % (f4(U), f4(I)), R, "Ohm")
    if P0 is None:
        L += _s("P", vn + " x I", "%s x %s" % (f4(U), f4(I)), P, "W")
    L.append("G = 1/R = " + eng(1 / R, "S"))
    return L


def energy(steps, price):
    kwh = sum([p * t for p, t in steps]) / 1000
    return kwh * 3.6e6, kwh, kwh * price


def c_energy(x):
    st = [(x[i], x[i + 1]) for i in (0, 2, 4) if x[i] is not None and x[i + 1] is not None]
    if not st:
        raise ValueError("Preenche pelo menos P1 e t1.")
    pr = 0.2 if x[6] is None else x[6]
    E, kwh, c = energy(st, pr)
    return ["=E = P1 t1 + P2 t2 + ...", "= " + " + ".join(["%s x %s" % (f4(p), f4(t)) for p, t in st]) + " Wh",
            "E = %s kWh" % f4(kwh), "=E (J) = kWh x 3.6e6", "E = " + eng(E, "J"),
            "=custo = kWh x preco", "= %s x %s" % (f4(kwh), f4(pr)), "custo = %s EUR" % f4(c)]


def wire_r(R, rho, l, D):
    j = one([R, rho, l, D])
    if j == 3:
        A = rho * l / R
        return R, rho, l, sqrt(4 * A / pi), A
    A = pi * D * D / 4
    if j == 0:
        R = rho * l / A
    elif j == 1:
        rho = R * A / l
    else:
        l = R * A / rho
    return R, rho, l, D, A


def c_wire(x):
    j = one(x)
    R, rho, l, D, A = wire_r(*x)
    if j == 3:
        return (_s("A", "rho x l / R", "%s x %s / %s" % (f4(rho), f4(l), f4(R)), A, "m2") +
                _s("D", "sqrt(4 A / pi)", "sqrt(4 x %s / pi)" % f4(A), D, "m"))
    L = _s("A", "pi D^2 / 4", "pi x %s^2 / 4" % f4(D), A, "m2")
    if j == 0:
        return L + _s("R", "rho x l / A", "%s x %s / %s" % (f4(rho), f4(l), f4(A)), R, "Ohm")
    if j == 1:
        return L + _s("rho", "R x A / l", "%s x %s / %s" % (f4(R), f4(A), f4(l)), rho, "Ohm m")
    return L + _s("l", "R x A / rho", "%s x %s / %s" % (f4(R), f4(A), f4(rho)), l, "m")


def plate(C, eR, r, d):
    j = one([C, eR, r, d])
    if j == 2:
        A = C * d / (E0 * eR)
        return C, eR, sqrt(A / pi), d, A
    A = pi * r * r
    if j == 0:
        C = E0 * eR * A / d
    elif j == 1:
        eR = C * d / (E0 * A)
    else:
        d = E0 * eR * A / C
    return C, eR, r, d, A


def c_plate(x):
    j = one(x)
    C, eR, r, d, A = plate(*x)
    if j == 2:
        return (_s("A", "C d / (e0 eR)", "%s x %s / (8.854e-12 x %s)" % (f4(C), f4(d), f4(eR)), A, "m2") +
                _s("r", "sqrt(A / pi)", "sqrt(%s / pi)" % f4(A), r, "m"))
    L = _s("A", "pi r^2", "pi x %s^2" % f4(r), A, "m2")
    if j == 0:
        return L + _s("C", "e0 eR A / d", "8.854e-12 x %s x %s / %s" % (f4(eR), f4(A), f4(d)), C, "F")
    if j == 1:
        return L + ["=eR = C d / (e0 A)", "= %s x %s / (8.854e-12 x %s)" % (f4(C), f4(d), f4(A)), "eR = " + f4(eR)]
    return L + _s("d", "e0 eR A / C", "8.854e-12 x %s x %s / %s" % (f4(eR), f4(A), f4(C)), d, "m")


def capq(C, V, q, E):
    if C is None or V is None:
        if C is not None:
            V = q / C if q is not None else sqrt(2 * E / C)
        elif V is not None:
            C = q / V if q is not None else 2 * E / V ** 2
        else:
            V = 2 * E / q
            C = q / V
    return C, V, C * V, C * V * V / 2


def c_capq(x):
    if len([v for v in x[:4] if v is not None]) != 2:
        raise ValueError("Preenche exatamente 2 de C, V, q, Ec.")
    C0, V0, q0, E0_ = x[:4]
    C, V, q, E = capq(*x[:4])
    L = []
    if C0 is None and V0 is None:
        L += _s("V", "2 Ec / q", "2 x %s / %s" % (f4(E), f4(q)), V, "V")
        L += _s("C", "q / V", "%s / %s" % (f4(q), f4(V)), C, "F")
    elif V0 is None:
        L += (_s("V", "q / C", "%s / %s" % (f4(q), f4(C)), V, "V") if q0 is not None else
              _s("V", "sqrt(2 Ec / C)", "sqrt(2 x %s / %s)" % (f4(E), f4(C)), V, "V"))
    elif C0 is None:
        L += (_s("C", "q / V", "%s / %s" % (f4(q), f4(V)), C, "F") if q0 is not None else
              _s("C", "2 Ec / V^2", "2 x %s / %s^2" % (f4(E), f4(V)), C, "F"))
    if q0 is None:
        L += _s("q", "C x V", "%s x %s" % (f4(C), f4(V)), q, "C")
    if E0_ is None:
        L += _s("Ec", "C V^2 / 2", "%s x %s^2 / 2" % (f4(C), f4(V)), E, "J")
    if x[4] is not None:
        L += _s("i", "C dv/dt", "%s x %s" % (f4(C), f4(x[4])), C * x[4], "A")
    return L


def c_assoc(x):
    v = [a for a in x if a is not None]
    if not v:
        raise ValueError("Preenche pelo menos 1 fonte.")
    s = sum(v)
    return ["Soma algebrica (- se oposta):", "=Veq (serie) ou Ieq (paralelo)",
            "= " + " + ".join([f4(a) for a in v]).replace("+ -", "- "), "Soma = " + f4(s)]


# ------------------------------------------------------------ problemas
PR = [
    ("Ex1 Potencia absorvida", d_p1,
     "Potencia absorvida por cada caixa:\n(a) + em cima, U = 2 V, I = 3 A a entrar pelo +.\n"
     "(b) + em baixo, U=-2 V, I=-3 A a entrar pelo +.\n(c) + em cima, U=4 V, I=-5 A a entrar pelo +.",
     "Convencao passiva: I entra pelo + -> P = U x I.\nP > 0 absorve; P < 0 fornece.\n"
     "Calculadora: 'P conv. passiva' (entra = 1).",
     "=(a) P = 2 x 3 = 6 W  -> absorve\n=(b) P = (-2) x (-3) = 6 W  -> absorve\n"
     "=(c) P = 4 x (-5) = -20 W\n!(c) fornece 20 W: e uma fonte."),
    ("Ex2 Pilhas", d_p2,
     "6 pilhas de 1.5 V em serie:\n(i) todas no mesmo sentido;\n(ii) uma invertida.\n"
     "3 pilhas de 1.5 V / 1 A em paralelo: tensao e corrente?",
     "Serie: soma algebrica das tensoes (- para a invertida).\n"
     "Paralelo de fontes IGUAIS: mesma tensao, correntes somam.\nCalculadora: 'Associacao de fontes'.",
     "=(i) 6 x 1.5 = 9 V\n=(ii) 5 x 1.5 - 1.5 = 6 V\n=Paralelo: 1.5 V, 1 + 1 + 1 = 3 A"),
    ("Ex3 Distancia das placas", d_p3,
     "Condensador de placas circulares com r = 1.31 cm, C = 4 pF e dieletrico de porcelana eR = 5.5.\n"
     "Qual a distancia d entre as placas?",
     "Condensador plano: C = e0 eR A / d\n=d = e0 eR A / C,  A = pi r^2\n"
     "SI: r = 0.0131 m, C = 4e-12 F.\nCalculadora: 'Condensador plano' (d vazio).",
     "=A = pi x 0.0131^2 = 5.391e-4 m2\n=d = 8.854e-12 x 5.5 x 5.391e-4 / 4e-12\nd = 6.56e-3 m = 6.56 mm\n"
     "(com e0 = 8.84e-12 do slide: 6.55 mm)"),
]


# ------------------------------------------------------------ calculadoras
CALC = [
    ("P conv. passiva", lambda: form("P (convencao passiva)",
        [("U", "V", ""), ("I", "A", ""), ("entra no +?", "1/0", "1 = I entra pelo +, 0 = sai")], c_pass, d_passiva,
        [("Ex1 (a)", PR[0][2], ["2", "3", "1"]), ("Ex1 (b)", PR[0][2], ["-2", "-3", "1"]),
         ("Ex1 (c)", PR[0][2], ["4", "-5", "1"]),
         ("TP6 E8", "Malha unica: I = 0.5 A (ja calculada) entra pelo + da fonte de 10 V. Potencia dessa fonte?",
          ["10", "0.5", "1"])])),
    ("P = UI = RI^2 = U^2/R", lambda: form("P, U, I, R (2 de 4)",
        [("P", "W", "preenche 2 campos"), ("U", "V", ""), ("I", "A", ""), ("R", "Ohm", "")], c_puir, d_res,
        [("TP3 Ex6 a)", "Fonte V em serie com R. V = 1 kV, I = 5 mA: R e P?", ["", "1k", "5m", ""]),
         ("TP3 Ex6 b)", "Fonte V em serie com R. I = 75 mA, P fornecida = 3 W: V e R?", ["3", "", "75m", ""]),
         ("TP3 Ex6 c)", "Fonte V em serie com R. R = 300 Ohm, P = 480 mW: I e V?", ["480m", "", "", "300"]),
         ("TP15 P1 c)", "Varao de cobre com R = 12 Ohm a 20 C. Tensao para dissipar P = 1 W?", ["1", "", "", "12"]),
         ("TP6 E7", "Malha unica, R1 = 4 Ohm dissipa 16 W. Corrente I? (depois R3 por KVL)", ["16", "", "", "4"])])),
    ("Energia e custo", lambda: form("Energia e custo",
        [("P1", "W", "patamar 1"), ("t1", "h", "horas"), ("P2", "W", "vazio = nao existe"), ("t2", "h", ""),
         ("P3", "W", "vazio = nao existe"), ("t3", "h", ""), ("preco", "EUR/kWh", "vazio = 0.20")], c_energy)),
    ("Fio R = rho l / A", lambda: form("Fio R = rho l / A (vazio = ?)",
        [("R", "Ohm", "deixa 1 campo vazio"), ("rho", "Ohm m", "ex: cobre 1.7e-8"), ("l", "m", ""),
         ("D", "m", "diametro")], c_wire, d_rho,
        [("TP3 Ex5", "Filamento l = 0.5 m, d = 0.1 mm, rho0 = 5.3e-8 Ohm m. R a 0 C?", ["", "5.3e-8", "0.5", "0.1m"]),
         ("TP15 P1 a)", "Varao de cobre rho = 1.678e-8 Ohm m, L = 12 m, R = 12 Ohm. Seccao A?",
          ["12", "1.678e-8", "12", ""])])),
    ("Condensador plano", lambda: form("C = e0 eR A / d (vazio = ?)",
        [("C", "F", "deixa 1 campo vazio"), ("eR", "-", "ar 1, porcelana 5.5"), ("r", "m", "raio das placas"),
         ("d", "m", "distancia")], c_plate, None,
        [ex_pr(PR, 2, ["4p", "5.5", "0.0131", ""])])),
    ("Condensador q, V, Ec, i", lambda: form("Condensador q, V, Ec",
        [("C", "F", "preenche 2 de C, V, q, Ec"), ("V", "V", ""), ("q", "C", ""), ("Ec", "J", ""),
         ("dv/dt", "V/s", "opcional: i = C dv/dt")], c_capq, d_cap)),
    ("Associacao de fontes", lambda: form("Associacao de fontes",
        [("v/i 1", "", "negativo (-) se oposta"), ("v/i 2", "", ""), ("v/i 3", "", "vazio = nao existe"),
         ("v/i 4", "", ""), ("v/i 5", "", ""), ("v/i 6", "", "")], c_assoc, None,
        [("Ex2 (i)", PR[1][2], ["1.5"] * 6), ("Ex2 (ii)", PR[1][2], ["1.5"] * 5 + ["-1.5"]),
         ("Ex2 paralelo", PR[1][2], ["1", "1", "1"]),
         ("TP6 E8", "Malha unica com fontes 30 V e 20 V a favor e 10 V contra I. Fonte equivalente?",
          ["30", "20", "-10"])])),
]


AJUDA = {
    "P conv. passiva": ((1, 2, 3),
        "1. Escreve a tensao U e a corrente I do elemento, com os sinais das referencias do enunciado.\n"
        "2. Ve por que terminal entra a seta da corrente: 1 se entra pelo +, 0 se entra pelo -.\n"
        "3. EXE: P = U I (entra pelo +) ou P = -U I.\n"
        "4. P positivo: absorve (carga). P negativo: fornece (fonte)."),
    "P = UI = RI^2 = U^2/R": ((2, 11),
        "1. Preenche exatamente 2 dos 4 campos (P, U, I, R) e deixa os outros vazios.\n"
        "2. EXE: calcula os outros 2 com P = U I, U = R I.\n"
        "=P = U I = R I^2 = U^2 / R"),
    "Energia e custo": ((4,),
        "1. Para cada patamar escreve a potencia P (W) e o tempo t (horas). Patamares que nao ha: vazios.\n"
        "2. Escreve o preco do kWh (vazio = 0.20 EUR).\n"
        "3. EXE: E = soma de P t em kWh, em J (x 3.6e6) e o custo."),
    "Fio R = rho l / A": ((12, 13),
        "1. Deixa VAZIO o campo que queres calcular e preenche os outros.\n"
        "2. rho e a resistividade do material (cobre 1.7e-8 Ohm m; ve a tabela na teoria).\n"
        "3. D e o diametro do fio em m (2 mm = 2m: usa F3).\n"
        "4. EXE: A = pi D^2 / 4 e resolve R = rho l / A."),
    "Condensador plano": ((16, 18),
        "1. Deixa VAZIO o campo que queres calcular e preenche os outros.\n"
        "2. eR: constante dieletrica (ar 1; ve a tabela na teoria). r: raio das placas; d: distancia entre elas (m).\n"
        "3. EXE: A = pi r^2 e resolve C = e0 eR A / d (e0 = 8.854e-12)."),
    "Condensador q, V, Ec, i": ((15, 17),
        "1. Preenche exatamente 2 de C, V, q e Ec.\n"
        "2. Opcional: dv/dt para a corrente i = C dv/dt.\n"
        "3. EXE: calcula os outros.\n"
        "=q = C V ; Ec = C V^2 / 2"),
    "Associacao de fontes": ((8, 9, 10),
        "Fontes de tensao em serie ou de corrente em paralelo.\n"
        "1. Escreve o valor de cada fonte. Escolhe um sentido: as fontes no sentido oposto levam sinal -.\n"
        "2. Fontes que nao ha: campos vazios.\n"
        "3. EXE: a fonte equivalente e a soma algebrica.\n"
        "!So se juntam fontes de tensao em paralelo (ou de corrente em serie) se forem iguais."),
}


def main():
    chapter("TP2 Potencia, fontes, R, C", TEORIA, PR, CALC, AJUDA)


if __name__ == "__main__":
    main()
