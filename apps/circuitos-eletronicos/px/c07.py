# c07: TP7 KCL + KVL, divisores de tensao/corrente, contar equacoes.
from gint import *
from cel import *
from celdraw import *
from math import sin, cos, sqrt, pi


# ------------------------------------------------------------ ajudas de desenho
def darrow(x1, y1, x2, y2, c=LAR):
    dline(x1, y1, x2, y2, c)
    dx, dy = x2 - x1, y2 - y1
    L = sqrt(dx * dx + dy * dy) or 1
    ux, uy = dx / L, dy / L
    for s in (1, -1):
        dline(x2, y2, int(x2 - 6 * ux - s * 3 * uy), int(y2 - 6 * uy + s * 3 * ux), c)


def loop_arrow(cx, cy, r, cw=True, s="", c=LAR):
    """Seta circular de percurso (horario se cw)."""
    a = [t * pi / 180 for t in range(130, 411, 20)]
    if not cw:
        a.reverse()
    p = [(int(cx + r * cos(t)), int(cy + r * sin(t))) for t in a]
    for i in range(len(p) - 2):
        dline(p[i][0], p[i][1], p[i + 1][0], p[i + 1][1], c)
    darrow(p[-2][0], p[-2][1], p[-1][0], p[-1][1], c)
    if s:
        dtext(cx - len(s) * CW // 2, cy - 5, c, s)


def box(x1, y1, x2, y2, nm=""):
    """Elemento generico (retangulo) entre dois pontos alinhados."""
    if y1 == y2:
        m = (x1 + x2) // 2
        wire(min(x1, x2), y1, m - 14, y1)
        wire(m + 14, y1, max(x1, x2), y1)
        drect_border(m - 14, y1 - 6, m + 14, y1 + 6, C_WHITE, 1, RES)
        if nm:
            label(m, y1 - 14, nm)
    else:
        m = (y1 + y2) // 2
        wire(x1, min(y1, y2), x1, m - 14)
        wire(x1, m + 14, x1, max(y1, y2))
        drect_border(x1 - 6, m - 14, x1 + 6, m + 14, C_WHITE, 1, RES)
        if nm:
            dtext(x1 + 10, m - 5, AZUL, nm)


def pm(x1, y1, x2, y2):
    """Sinais + (lado do 1o ponto) e - (lado do 2o) junto a um elemento."""
    if y1 == y2:
        m = (x1 + x2) // 2
        s = 1 if x1 < x2 else -1
        dtext(m - 23 * s - 3, y1 + 3, VERM, "+")
        dtext(m + 23 * s - 3, y1 + 3, VERM, "-")
    else:
        m = (y1 + y2) // 2
        s = 1 if y1 < y2 else -1
        dtext(x1 - 15, m - 22 * s - 5, VERM, "+")
        dtext(x1 - 15, m + 22 * s - 5, VERM, "-")


def cdx(h, ox, g, spec=(), el=(), sg=(), lp=(), tx=(), top=20):
    """Desenho em grelha: spec (circ), el caixas (p1, p2, nome), sg sinais (p1=+, p2=-),
    lp setas de malha (col, lin, raio, horario, nome), tx textos (col, lin, dx, dy, s)."""
    @sized(h)
    def d(x, y, w, hh):
        oy = y + top
        P = lambda q: (ox + int(q[0] * g), oy + int(q[1] * g))
        for a, b, nm in el:
            (x1, y1), (x2, y2) = P(a), P(b)
            box(x1, y1, x2, y2, nm)
        circ(spec, ox, oy, g)
        for a, b in sg:
            (x1, y1), (x2, y2) = P(a), P(b)
            pm(x1, y1, x2, y2)
        for c, l, r, cw, s in lp:
            loop_arrow(ox + int(c * g), oy + int(l * g), r, cw, s)
        for c, l, dx, dy, s in tx:
            dtext(ox + int(c * g) + dx, oy + int(l * g) + dy, CINZAE, s)
    return d


# ------------------------------------------------------------ desenhos
@sized(76)
def d_conv(x, y, w, h):
    yy = y + 34
    box(110, yy, 290, yy, "")
    pm(110, yy, 290, yy)
    arrow(60, yy, 104, yy)
    dtext(70, yy + 4, LAR, "I")
    dtext(150, yy - 30, AZUL, "U (+ por onde I entra)")
    dtext(120, yy + 18, AZUL, "P = U x I > 0 absorve")


SE = [("R", (0, 0), (2, 0), "R1"), ("R", (2, 0), (4, 0), "R2"), ("R", (4, 0), (6, 0), "R3"),
      ("A", (0, 0), (1, 0), ""), ("T", (0, 0), (0, 0)), ("T", (6, 0), (6, 0))]
d_serie = cdx(56, 60, 44, SE, (), (((0, 0), (2, 0)), ((2, 0), (4, 0)), ((4, 0), (6, 0))), (),
              ((0, 0, 8, -16, "i"), (0, 0, -16, -5, "v")), 24)

PA = [("I", (0, 2), (0, 0), "i"), ("W", (0, 0), (4, 0)), ("W", (0, 2), (4, 2)), ("R", (2, 0), (2, 2), "R1"),
      ("R", (4, 0), (4, 2), "R2"), ("N", (2, 0), (2, 0)), ("N", (2, 2), (2, 2))]
d_par = cdx(112, 120, 44, PA, (), (((4, 0), (4, 2)),), (), ((2, 0, -30, 26, "i1"), (4, 0, -30, 26, "i2"), (4, 1, 36, -5, "v")))

d_isrc0 = cdx(100, 150, 36, [("I", (0, 2), (0, 0), "3A"), ("W", (0, 0), (2, 0)), ("W", (0, 2), (2, 2)),
                              ("T", (2, 0), (2, 0)), ("T", (2, 2), (2, 2))],
              (), (((2, 0), (2, 2)),), (), ((2, 1, -6, -12, "U = 0 V"), (2, 1, -6, 4, "P = U x I = 0")))

# E1: nos A, B, C, D em cima (linha 1); G em baixo
E1E = [((0, 1), (2, 1), "8V"), ((2, 1), (4, 1), "2V"), ((4, 1), (6, 1), "u5"), ((2, 0), (6, 0), "u4"),
       ((0, 1), (0, 2), "u1"), ((4, 1), (4, 2), "4V"), ((6, 1), (6, 2), "-6V"), ((7, 1), (7, 2), "u8")]
E1W = [("W", (2, 1), (2, 0)), ("W", (6, 0), (6, 1)), ("W", (6, 1), (7, 1)), ("W", (0, 2), (7, 2))] + \
      [("N", p, p) for p in ((0, 1), (2, 1), (4, 1), (6, 1), (4, 2), (6, 2), (0, 2))]
d_e1 = cdx(116, 40, 44, E1W, E1E, tuple([(a, b) for a, b, n in E1E]), (),
           ((0, 1, -16, -17, "A"), (2, 1, -12, 2, "B"), (4, 1, -12, -14, "C"), (6, 1, 4, -14, "D"),
            (3, 2, -4, -14, "G")))

E2E = [((0, 0), (3, 0), "1"), ((3, 0), (6, 0), "2"), ((0, 0), (0, 2), "3"), ((3, 0), (3, 2), "4"), ((6, 0), (6, 2), "5")]
d_e2 = cdx(112, 70, 44, [("W", (0, 2), (6, 2))] + [("N", p, p) for p in ((0, 0), (3, 0), (6, 0), (3, 2))], E2E)

E3 = [("R", (0, 0), (3, 0), "3"), ("R", (3, 0), (6, 0), "8"), ("V", (6, 2), (6, 0), "Vs"), ("R", (3, 2), (6, 2), "6"),
      ("R", (0, 2), (3, 2), "2"), ("V", (0, 2), (0, 0), "18V"), ("I", (3, 2), (3, 0), "3A")] + \
     [("N", p, p) for p in ((0, 0), (3, 0), (6, 0), (0, 2), (3, 2), (6, 2))]
d_e3 = cdx(116, 50, 44, E3, (), (), ((1.5, 1, 13, True, "I1"), (4.6, 1, 13, True, "I2")),
           ((0, 0, -4, -18, "a"), (3, 0, 4, -14, "b"), (6, 0, 4, -14, "c"), (6, 2, 4, -14, "d"),
            (3, 2, 4, -14, "e"), (0, 2, 4, -14, "f")))

E4 = [("V", (0, 2), (0, 0), "100V"), ("R", (0, 0), (2, 0), "R1"), ("R", (2, 0), (4, 0), "R2"),
      ("R", (4, 0), (6, 0), "R3"), ("R", (6, 0), (6, 2), "R4?"), ("W", (0, 2), (6, 2))] + \
     [("N", p, p) for p in ((2, 0), (4, 0), (6, 0))]
d_e4 = cdx(112, 60, 44, E4, (), (), (),
           ((2, 0, -20, 8, "a=10V"), (4, 0, -16, 8, "b=1V"), (6, 0, -52, 8, "c=0.1V"), (3, 2, -20, -14, "massa")))

E5 = [("I", (0, 2), (0, 0), "0.9mA"), ("W", (0, 0), (2, 0)), ("R", (2, 0), (2, 2), "60k"), ("R", (2, 0), (4, 0), "40k"),
      ("R", (4, 0), (4, 2), "80k"), ("W", (0, 2), (4, 2)), ("N", (2, 0), (2, 0)), ("N", (2, 2), (2, 2))]
d_e5 = cdx(112, 80, 44, E5, (), (((2, 0), (2, 2)), ((4, 0), (4, 2))), (),
           ((2, 0, -28, 4, "I1"), (3, 0, -8, 9, "I2"), (2, 1, 9, 8, "V1"), (4, 1, 9, 8, "U0")))


# ------------------------------------------------------------ teoria
TEORIA = [
    ("Quantas equacoes?", d_e2,
     "r ramos (elementos), n nos:\n"
     "=KCL: n - 1 equacoes\n=KVL: r - (n - 1) equacoes\n"
     "Total topologicas = r. Aqui n = 4, r = 5: 3 KCL + 2 KVL."),
    ("Incognitas e eq. caracteristicas", d_e2,
     "Cada ramo tem 2 incognitas: U e I -> 2r incognitas.\n"
     "KCL + KVL dao r equacoes; faltam r:\n"
     "as equacoes caracteristicas, ex:\n=U = R x I\n"
     "Uma por elemento."),
    ("Metodo basico", d_conv,
     "1) Em cada ramo escolhe o sentido de I e de U (iguais = convencao passiva).\n"
     "2) KCL e KVL -> equacoes topologicas.\n"
     "3) Equacoes caracteristicas (u = R x i).\n"
     "4) Resolve o sistema."),
    ("Serie: mesma corrente", d_serie,
     "Elementos em serie tem a MESMA corrente i.\n"
     "=v = v1 + v2 + ... + vn\n=Rt = R1 + R2 + ... + Rn"),
    ("Divisor de tensao", d_serie,
     "=vj = v x Rj / (R1 + ... + Rn)\n"
     "Proporcao DIRETA a R: a maior R fica com a maior tensao.\n"
     "Calc. 'Divisor de tensao'."),
    ("Paralelo: mesma tensao", d_par,
     "Elementos em paralelo tem a MESMA tensao v.\n"
     "=i = i1 + i2 + ... + in\n=G = 1/R (S) ; Gt = G1 + ... + Gn\n"
     "=2 R: Rt = R1 x R2 / (R1 + R2)"),
    ("Divisor de corrente", d_par,
     "=ij = i x Gj / (G1 + ... + Gn)\n=v = i / Gt\n"
     "=2 R: i1 = i x R2 / (R1 + R2)\n=     i2 = i x R1 / (R1 + R2)\n"
     "Proporcao INVERSA a R: a menor R leva a maior corrente."),
    ("Potencia (conv. passiva)", d_conv,
     "Convencao passiva: I entra pelo + de U.\n"
     "=P = U x I\n"
     "P > 0: absorve ; P < 0: fornece. P em watt (W)."),
    ("Fonte de corrente com P = 0", d_isrc0,
     "Se uma fonte de corrente tem P = 0 com I diferente de 0:\n"
     "=P = U x I = 0 -> U = 0 V\n"
     "A tensao aos seus terminais e zero (usado no E3)."),
]


# ------------------------------------------------------------ problemas
PR = [
    ("E1 Completar U e I", d_e1,
     "A-B 8V (+A), i2 A->B; B-C 2V (+B), i3; C-D u5 (+C), i5; B-D u4 (+B), 16 A; A-G u1, -10 A p/ baixo; "
     "C-G 4V, -20 A; D-G -6V, i7; D-G u8, 20 A (+ em cima). i2, i3, i5, i7, u1, u4, u5, u8?",
     "Correntes: KCL em cada no (A, B, C, D).\n"
     "Tensoes: KVL nas malhas, ou potenciais de no com VG = 0 (cada elemento liga dois potenciais).",
     "=A: i2 - 10 = 0 -> i2 = 10 A\n=B: i2 = i3 + 16 -> i3 = -6 A\n=C: i3 = i5 - 20 -> i5 = 14 A\n"
     "=D: i5 + 16 = i7 + 20 -> i7 = 10 A\nverif G: -10 - 20 + 10 + 20 = 0\n"
     "VC = 4, VB = 6, VA = 14, VD = -6 V\n=u1 = 14 V ; u4 = VB - VD = 12 V\n=u5 = VC - VD = 10 V ; u8 = -6 V"),
    ("E2 Contar equacoes", d_e2,
     "5 elementos: 1 e 2 no ramo de cima; 3, 4 e 5 verticais para o no de baixo. Quantas equacoes?",
     "Conta nos e ramos: n = 4, r = 5 (calc. 'Contar equacoes').",
     "10 incognitas (5 U + 5 I)\n=KCL: n - 1 = 3\n=KVL: r - n + 1 = 2\n5 equacoes topologicas + 5 caracteristicas."),
    ("E3 Vs com P(3 A) = 0", d_e3,
     "a-b 3 Ohm, b-c 8 Ohm, c-d fonte Vs (+ em c), d-e 6 Ohm, e-f 2 Ohm, f-a 18 V (+ em a); "
     "e-b fonte 3 A para cima. P na fonte de 3 A = 0 W. Vs?",
     "P = U x I = 0 com I = 3 A -> Ube = 0. KVL na malha esq. da I1, KCL em b da I2, KVL na malha dir. da Vs.",
     "=18 = 3 I1 + 0 + 2 I1 -> I1 = 3.6 A\n=KCL b: I2 = I1 + 3 = 6.6 A\n=8 I2 + Vs + 6 I2 = Ube = 0\n"
     "=Vs = -14 x 6.6 = -92.4 V\n(92.4 V com o + em baixo)"),
    ("E4 Projeto de divisor", d_e4,
     "Fonte 100 V, cadeia R1-R2-R3 para a massa. a = 10 V, b = 1 V, c = 100 mV, I = 0.05 A. R1, R2, R3?",
     "Serie -> mesma I: Rk = (V antes - V depois) / I (calc. 'Projeto divisor').\n"
     "!Hipotese: c = 100 mV com I = 0.05 A\n!so e possivel com uma R4 de c a massa\n!(se c fosse a massa, c = 0 V).",
     "=R1 = (100 - 10) / 0.05 = 1800 Ohm\n=R2 = (10 - 1) / 0.05 = 180 Ohm\n=R3 = (1 - 0.1) / 0.05 = 18 Ohm\n"
     "=R4 = 0.1 / 0.05 = 2 Ohm\nRtotal = 100 / 0.05 = 2000 Ohm"),
    ("E5 Divisor de corrente", d_e5,
     "Fonte de corrente 0.9 mA em paralelo com 60 kOhm (I1, V1) e com o ramo 40 kOhm + 80 kOhm (I2). "
     "U0 nos 80 kOhm. I1, I2, U0?",
     "40k + 80k = 120k em serie; divisor de corrente 60k // 120k (calc. 'Divisor de corrente'); U0 = 80k x I2.",
     "=I1 = 0.9m x 120 / (60 + 120) = 0.6 mA\n=I2 = 0.9m x 60 / 180 = 0.3 mA\n=U0 = 80k x 0.3m = 24 V\n"
     "(V1 = 60k x 0.6m = 36 V = 40k x 0.3m + 24)"),
]


# ------------------------------------------------------------ matematica
def rser(rs):
    return sum(rs)


def rpar(rs):
    return 1 / sum([1 / r for r in rs])


def idiv(I, rs):
    G = sum([1 / r for r in rs])
    v = I / G
    return v, [v / r for r in rs]


def vdiv(U, rs):
    I = U / sum(rs)
    return I, [r * I for r in rs]


def vdesign(V, vs, I):
    """V fonte, vs = tensoes dos nos de saida (decrescentes), I -> R de cada troco e Rtotal."""
    pts = [V] + vs + [0]
    return [(pts[k] - pts[k + 1]) / I for k in range(len(pts) - 1)], V / I


def neq(n, r):
    return n - 1, r - n + 1, r, 2 * r


def _g(x):
    return eng(x).replace(" ", "")


def _rs(v):
    r = [a for a in v if a is not None]
    if not r:
        raise ValueError("Preenche pelo menos R1.")
    return r


# ------------------------------------------------------------ calculadoras
def c_sp(v):
    r = _rs(v)
    s, p = rser(r), rpar(r)
    return ["SERIE:", "=Rt = " + " + ".join([_g(a) for a in r]), "Rt = " + eng(s, "Ohm"),
            "PARALELO:", "=Gt = " + " + ".join(["1/" + _g(a) for a in r]), "Gt = " + eng(1 / p, "S"),
            "=Rt = 1 / Gt = " + eng(p, "Ohm")]


def c_idiv(v):
    I, r = v[0], _rs(v[1:])
    if I is None:
        raise ValueError("Preenche I total.")
    u, i = idiv(I, r)
    G = sum([1 / a for a in r])
    L = ["=Gt = " + " + ".join(["1/" + _g(a) for a in r]) + " = " + eng(G, "S"),
         "=v = I / Gt = %s / %s = %s" % (_g(I), _g(G), eng(u, "V")), "=Ik = v / Rk = I x Gk / Gt"]
    L += ["I%d = %s / %s = %s" % (k + 1, _g(u), _g(r[k]), eng(i[k], "A")) for k in range(len(r))]
    if len(r) == 2:
        L += ["Atalho 2 R: I1 = I x R2/(R1+R2)", "= %s x %s / %s = %s" % (_g(I), _g(r[1]), _g(r[0] + r[1]), eng(i[0], "A"))]
    return L


def c_vdesign(v):
    V, I = v[0], v[-1]
    vs = [a for a in v[1:-1] if a is not None]
    if V is None or I is None or not vs:
        raise ValueError("Preenche V, pelo menos 1 saida e I.")
    rs, Rt = vdesign(V, vs, I)
    pts = [V] + vs + [0]
    L = ["Serie: a mesma I em todas", "=Rk = (V antes - V depois) / I"]
    L += ["R%d = (%s - %s) / %s = %s" % (k + 1, _g(pts[k]), _g(pts[k + 1]), _g(I), eng(rs[k], "Ohm"))
          for k in range(len(rs))]
    L += ["(a ultima R vai ate a massa, 0 V)", "=Rtotal = V / I = " + eng(Rt, "Ohm")]
    return L


def c_vdiv(v):
    U, r = v[0], _rs(v[1:])
    if U is None:
        raise ValueError("Preenche U.")
    I, us = vdiv(U, r)
    Rt = sum(r)
    L = ["=Rt = " + " + ".join([_g(a) for a in r]) + " = " + eng(Rt, "Ohm"),
         "=I = U / Rt = " + eng(I, "A"), "=Uk = U x Rk / Rt"]
    L += ["U%d = %s x %s / %s = %s" % (k + 1, _g(U), _g(r[k]), _g(Rt), eng(us[k], "V")) for k in range(len(r))]
    return L


def c_neq(v):
    if None in v:
        raise ValueError("Preenche n e r.")
    n, r = int(v[0]), int(v[1])
    a, b, c, d = neq(n, r)
    return ["=KCL: n - 1 = %d - 1 = %d" % (n, a), "=KVL: r - (n - 1) = %d - %d = %d" % (r, a, b),
            "Topologicas: %d" % c, "Incognitas: 2r = %d (U e I)" % d, "Caracteristicas: %d" % r]


def c_pow(v):
    U, I = v
    p = U * I
    return ["Conv. passiva: I entra pelo +", "=P = U x I = %s x %s" % (_g(U), _g(I)), "P = " + eng(p, "W"),
            "-> absorve" if p > 0 else ("-> fornece" if p < 0 else "P = 0 (com I<>0: U = 0)")]


R5 = [("R1", "Ohm", "vazio = nao existe"), ("R2", "Ohm", ""), ("R3", "Ohm", ""), ("R4", "Ohm", ""), ("R5", "Ohm", "")]
EX_SP = [ex_pr(PR, 4, ["40k", "80k"]),
         ("TP4 Ex4", "c-b 12, b-a 10, c-a 6, c-d 4 Ohm; a, b, d ligados por fio -> 4, 6, 12 em paralelo. Req c-d?",
          ["4", "6", "12"]),
         ("TP6 E8", "Malha unica com R 20, 40, 5 e 15 Ohm. Req (serie)?", ["20", "40", "5", "15"])]
EX_ID = [ex_pr(PR, 4, ["0.9m", "60k", "120k"]),
         ("TP10 P1", "3 V; 6 Ohm ate X; 9 Ohm X-massa (ix desce); 2 A de X p/ massa. So a fonte 2 A "
          "(3 V em curto): ix''? (I = -2 A: puxa de X)", ["-2", "6", "9"]),
         ("TP12 P1", "Norton IN = 2 A, RN = 4.5 Ohm, carga RL = 1.5 Ohm. IL?", ["2", "4.5", "1.5"])]
EX_VD = [ex_pr(PR, 3, ["100", "1800", "180", "18", "2"]), ex_pr(PR, 4, ["36", "40k", "80k"]),
         ("TP12 P3", "30 V; 12 Ohm ate X; 6 Ohm X-massa; 4 Ohm X-A; carga 2 Ohm. Vth = U no 6 (aberto)?",
          ["30", "12", "6"])]
EX_PW = [("TP2 Ex1 (a)", "+ em cima, U = 2 V, I = 3 A a entrar pelo +. P absorvida?", ["2", "3"]),
         ("TP2 Ex1 (b)", "+ em baixo, U = -2 V, I = -3 A a entrar pelo +. P absorvida?", ["-2", "-3"]),
         ("TP2 Ex1 (c)", "+ em cima, U = 4 V, I = -5 A a entrar pelo +. P absorvida?", ["4", "-5"]),
         ("TP6 E8", "Fonte de 10 V com I = 0.5 A a entrar pelo +. P?", ["10", "0.5"]),
         ("TP3 Ex6 a)", "V = 1 kV aplicado a R, I = 5 mA. P na R (= P fornecida pela fonte)?", ["1k", "5m"])]
CALC = [
    ("Serie e paralelo", lambda: form("Serie e paralelo", R5 + [("R6", "Ohm", "")], c_sp, None, EX_SP)),
    ("Divisor de corrente", lambda: form("Divisor de corrente", [("I total", "A", "")] + R5, c_idiv, None, EX_ID)),
    ("Projeto divisor de tensao", lambda: form("Projeto divisor de tensao", [
        ("V fonte", "V", ""), ("Vsaida1", "V", "tensoes dos nos, a descer"), ("Vsaida2", "V", "vazio = nao existe"),
        ("Vsaida3", "V", ""), ("Vsaida4", "V", ""), ("I", "A", "corrente na cadeia")], c_vdesign, None,
        [ex_pr(PR, 3, ["100", "10", "1", "0.1", "", "0.05"])])),
    ("Divisor de tensao", lambda: form("Divisor de tensao", [("U", "V", "")] + R5, c_vdiv, None, EX_VD)),
    ("Contar equacoes", lambda: form("Contar equacoes", [("n nos", "", ""), ("r ramos", "", "")], c_neq, d_e2,
        [ex_pr(PR, 1, ["4", "5"]), ("TP3 Ex2", "TL -R1- TM -R2- TR em cima; 3 R verticais para um fio comum. "
                                    "Nos, ramos, malhas?", ["4", "5"])])),
    ("Potencia U x I", lambda: form("Potencia (conv. passiva)", [("U", "V", "+ por onde I entra"), ("I", "A", "")],
                                    c_pow, d_conv, EX_PW)),
]


AJUDA = {
    "Serie e paralelo": ((3, 5),
        "1. Escreve as resistencias (as que nao ha ficam vazias).\n"
        "2. EXE: da o resultado das duas formas: todas em serie (soma) e todas em paralelo (soma das condutancias).\n"
        "Usa a que corresponde ao teu circuito."),
    "Divisor de corrente": ((6, 5),
        "Resistencias em PARALELO com uma corrente total.\n"
        "1. Escreve a corrente total e as resistencias.\n"
        "2. EXE: v = I / Gt e a corrente em cada uma, Ik = v / Rk."),
    "Projeto divisor de tensao": ((4, 3),
        "Para escolher as R de um divisor que de certas tensoes.\n"
        "1. Escreve a tensao da fonte e as tensoes que queres nos nos, de cima para baixo.\n"
        "2. Escreve a corrente I que queres na cadeia.\n"
        "3. EXE: cada R = (tensao antes - tensao depois) / I; a ultima vai ate a massa (0 V)."),
    "Divisor de tensao": ((4, 3),
        "Para resistencias em SERIE com uma tensao total U.\n"
        "1. Escreve U e as resistencias (as que nao ha ficam vazias).\n"
        "2. EXE: I = U / Rt e a tensao em cada uma.\n"
        "=Uk = U Rk / Rt"),
    "Contar equacoes": ((0, 1),
        "1. Conta os nos n e os ramos r do circuito.\n"
        "2. EXE: n - 1 equacoes de KCL e r - (n - 1) de KVL, mais as equacoes caracteristicas."),
    "Potencia U x I": ((7, 8),
        "1. Escreve U e I com a convencao passiva: + de U por onde a corrente entra.\n"
        "2. EXE: P = U I. Positiva: absorve. Negativa: fornece."),
}


def main():
    chapter("TP7 KCL+KVL e divisores", TEORIA, PR, CALC, AJUDA)


if __name__ == "__main__":
    main()
