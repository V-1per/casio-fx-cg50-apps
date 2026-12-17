# c05: TP5 Triangulo-estrela, ponte e KCL (lei dos nos).
from gint import *
from cel import *
from celdraw import *
from math import sin, cos, sqrt, pi
import cel


# ------------------------------------------------------------ ajudas de desenho
def darrow(x1, y1, x2, y2, c=LAR):
    """Seta em qualquer direcao (ponta em x2, y2)."""
    dline(x1, y1, x2, y2, c)
    dx, dy = x2 - x1, y2 - y1
    L = sqrt(dx * dx + dy * dy) or 1
    ux, uy = dx / L, dy / L
    for s in (1, -1):
        dline(x2, y2, int(x2 - 6 * ux - s * 3 * uy), int(y2 - 6 * uy + s * 3 * ux), c)


def txt(x, y, s, c=LAR):
    dtext(x - len(s) * CW // 2, y - 5, c, s)


def node(cx, cy, items, r=40):
    """No com fios radiais. items: (angulo graus, entra?, etiqueta)."""
    for a, ent, s in items:
        ca, sa = cos(a * pi / 180), -sin(a * pi / 180)
        wire(cx, cy, int(cx + r * ca), int(cy + r * sa))
        p, q = (r - 4, 16) if ent else (16, r - 4)
        darrow(int(cx + p * ca), int(cy + p * sa), int(cx + q * ca), int(cy + q * sa),
               LAR if ent else VERM)
        txt(int(cx + (r + 12) * ca), int(cy + (r + 9) * sa), s, LAR if ent else VERM)
    dcircle(cx, cy, 4, FIO, FIO)


def cd(spec, h=116, ox=40, g=44, tx=(), extra=None):
    """Circuito em grelha (circ) + textos extra (col, lin, dx, dy, s)."""
    @sized(h)
    def d(x, y, w, hh):
        oy = y + 20
        circ(spec, ox, oy, g)
        for c, l, dx, dy, s in tx:
            dtext(ox + c * g + dx, oy + l * g + dy, AZUL, s)
        if extra:
            extra(ox, oy, g)
    return d


# ------------------------------------------------------------ desenhos
def _ty(ox, y, star, nm):
    a, b, c = (ox, y + 8), (ox - 48, y + 80), (ox + 48, y + 80)
    if star:
        m = (ox, y + 54)
        for p in (a, b, c):
            dline(m[0], m[1], p[0], p[1], RES)
        dot(m[0], m[1])
        pos = ((ox + 4, y + 24), (ox - 42, y + 56), (ox + 20, y + 56))
    else:
        for p, q in ((a, b), (b, c), (c, a)):
            dline(p[0], p[1], q[0], q[1], RES)
        pos = ((ox - 54, y + 36), (ox - 12, y + 84), (ox + 24, y + 36))
    for p in (a, b, c):
        dot(p[0], p[1])
    for (px, py), s in zip(pos, nm):
        dtext(px, py, AZUL, s)
    dtext(ox - 4, y - 4, CINZAE, "a")
    dtext(ox - 62, y + 76, CINZAE, "b")
    dtext(ox + 54, y + 76, CINZAE, "c")


@sized(98)
def d_equiv(x, y, w, h):
    _ty(100, y, False, ("Rab", "Rbc", "Rca"))
    darrow(170, y + 50, 226, y + 50)
    darrow(226, y + 50, 170, y + 50)
    _ty(296, y, True, ("Ra", "Rb", "Rc"))


# Ex1/Ex2: ponte. a em cima; c (esq) e b (dir) no meio; no de baixo.
B1 = [("V", (0, 2), (0, 0), "V"), ("R", (0, 0), (2, 0), "9"), ("W", (2, 0), (5, 0)),
      ("R", (2, 0), (2, 1), "10"), ("R", (2, 1), (2, 2), "8"), ("R", (5, 0), (5, 1), "5"),
      ("R", (5, 1), (5, 2), "4"), ("R", (2, 1), (5, 1), "10"), ("W", (0, 2), (5, 2)),
      ("N", (2, 0), (2, 0), "a"), ("N", (2, 1), (2, 1)), ("N", (5, 1), (5, 1)), ("N", (2, 2), (2, 2))]
BT = ((2, 1, -12, 2, "c"), (5, 1, 8, -1, "b"))


def _tri_hi(ox, oy, g):   # realca o triangulo a-c-b
    dtext(ox + 6 * g - 14, oy + 6, VERM, "triangulo")
    dtext(ox + 6 * g - 14, oy + 20, VERM, "a, b, c")


def _star_hi(ox, oy, g):  # realca a estrela de centro b
    dtext(ox + 6 * g - 14, oy + 6, VERM, "estrela")
    dtext(ox + 6 * g - 14, oy + 20, VERM, "centro b")


d_ex1 = cd(B1, 116, 40, 44, BT)
d_br1 = cd(B1, 116, 40, 44, BT, _tri_hi)
d_br2 = cd(B1, 116, 40, 44, BT, _star_hi)

B3 = [("V", (0, 2), (0, 0), "25V"), ("W", (0, 0), (5, 0)), ("R", (1, 0), (1, 2), "15"),
      ("R", (3, 0), (3, 1), "10"), ("R", (3, 1), (3, 2), "25"), ("R", (5, 0), (5, 1), "20"),
      ("R", (5, 1), (5, 2), "30"), ("R", (3, 1), (5, 1), "50"), ("W", (0, 2), (5, 2)),
      ("A", (0, 0), (1, 0), ""), ("N", (1, 0), (1, 0)), ("N", (3, 0), (3, 0), "T"), ("N", (1, 2), (1, 2)),
      ("N", (3, 2), (3, 2)), ("N", (3, 1), (3, 1)), ("N", (5, 1), (5, 1))]
d_ex3 = cd(B3, 116, 48, 44, ((3, 1, -12, 2, "L"), (5, 1, 8, -1, "R"), (3, 2, -24, -14, "Bt"), (0, 0, 14, -16, "IT")))


@sized(112)
def d_ex4(x, y, w, h):
    node(198, y + 56, ((165, 1, "4A"), (122, 1, "2A"), (80, 1, "6A"), (38, 1, "9A"),
                       (-15, 0, "-1A"), (250, 0, "Ix")), 44)


@sized(100)
def d_kcl(x, y, w, h):
    node(198, y + 50, ((180, 1, "I1"), (90, 1, "I2"), (0, 0, "I3"), (270, 0, "I4")), 36)
    dtext(20, y + 20, LAR, "entram")
    dtext(300, y + 76, VERM, "saem")


@sized(100)
def d_alg(x, y, w, h):
    node(198, y + 50, ((180, 1, "+I1"), (90, 1, "+I2"), (0, 0, "-I3"), (270, 0, "-I4")), 36)


@sized(70)
def d_neg(x, y, w, h):
    wire(30, y + 30, 170, y + 30)
    arrow(70, y + 30, 120, y + 30)
    txt(95, y + 45, "-2 A", LAR)
    txt(198, y + 30, "=", C_BLACK)
    wire(226, y + 30, 366, y + 30)
    arrow(316, y + 30, 266, y + 30)
    txt(291, y + 45, "2 A", LAR)


@sized(104)
def d_surf(x, y, w, h):
    dellipse(110, y + 8, 290, y + 96, C_NONE, VERDE)
    dellipse(111, y + 9, 289, y + 95, C_NONE, VERDE)
    dot(160, y + 52)
    dot(240, y + 52)
    res_h(160, y + 52, 80, "")
    wire(160, y + 52, 160, y + 30)
    wire(160, y + 30, 70, y + 30)
    arrow(70, y + 30, 120, y + 30)
    txt(84, y + 18, "I1")
    wire(160, y + 52, 160, y + 80)
    wire(160, y + 80, 70, y + 80)
    arrow(70, y + 80, 120, y + 80)
    txt(84, y + 68, "I2")
    wire(240, y + 52, 340, y + 52)
    arrow(280, y + 52, 330, y + 52, VERM)
    txt(316, y + 40, "I3", VERM)
    dtext(214, y + 72, VERDE, "S")


@sized(118)
def d_ex5(x, y, w, h):
    n1, n2, j, b = (130, y + 24), (270, y + 24), (200, y + 60), y + 98
    for p, q in ((n1, n2), (n1, (50, n1[1])), ((50, n1[1]), (50, b)), ((50, b), (340, b)),
                 ((340, b), (340, n2[1])), ((340, n2[1]), n2), (n1, (130, j[1])), ((130, j[1]), j),
                 (n2, (270, j[1])), ((270, j[1]), j), (j, (200, b)), (n1, (130, y + 6)), ((300, b), (300, y + 114))):
        wire(p[0], p[1], q[0], q[1])
    for p in (n1, n2, j, (200, b), (300, b)):
        dot(p[0], p[1])
    arrow(215, n1[1], 185, n1[1])
    txt(200, n1[1] - 10, "9A")
    arrow(130, y + 16, 130, y + 6, VERM)
    dtext(136, y + 4, VERM, "2A")
    arrow(50, y + 50, 50, y + 70)
    dtext(18, y + 54, LAR, "12A")
    arrow(130, y + 34, 130, y + 50)
    dtext(108, y + 36, LAR, "Ix")
    arrow(270, y + 34, 270, y + 50)
    dtext(276, y + 36, LAR, "Iy")
    arrow(200, y + 70, 200, y + 88)
    dtext(206, y + 72, LAR, "Iz")
    arrow(340, y + 70, 340, y + 50)
    dtext(346, y + 54, LAR, "6A")
    arrow(300, y + 102, 300, y + 114, VERM)
    dtext(306, y + 104, VERM, "Iw")


@sized(108)
def d_ex6(x, y, w, h):
    dellipse(30, y + 14, 140, y + 96, C_NONE, VERDE)
    dtext(56, y + 48, VERDE, "Sup.1")
    darrow(2, y + 34, 40, y + 40)
    dtext(4, y + 16, LAR, "4A")
    darrow(40, y + 106, 62, y + 86)
    dtext(6, y + 94, LAR, "-2A")
    n1, n2 = (220, y + 56), (320, y + 56)
    wire(140, n1[1], n2[0], n2[1])
    arrow(160, n1[1], 196, n1[1])
    dtext(166, n1[1] - 16, LAR, "IB")
    arrow(256, n1[1], 296, n1[1])
    dtext(266, n1[1] - 16, LAR, "IC")
    wire(n1[0], n1[1], n1[0], y + 14)
    arrow(n1[0], y + 36, n1[0], y + 20, VERM)
    dtext(n1[0] + 6, y + 18, VERM, "2A")
    wire(n2[0], n2[1], n2[0], y + 104)
    arrow(n2[0], y + 100, n2[0], y + 74)
    dtext(n2[0] + 6, y + 84, LAR, "IA")
    wire(n2[0], n2[1], 386, n2[1])
    arrow(344, n2[1], 380, n2[1], VERM)
    dtext(350, n2[1] - 16, VERM, "9A")
    dot(n1[0], n1[1])
    dot(n2[0], n2[1])
    dtext(n1[0] - 14, n1[1] + 6, CINZAE, "No1")
    dtext(n2[0] - 30, n2[1] + 6, CINZAE, "No2")


# ------------------------------------------------------------ teoria
TEORIA = [
    ("Triangulo e estrela", d_equiv,
     "Triangulo: Rab, Rbc, Rca (entre nos). Estrela: Ra, Rb, Rc (de cada no ao centro).\n"
     "Sao equivalentes se, vistos de cada par de nos, dao a mesma R:\n"
     "=Ra + Rb = Rab // (Rbc + Rca)\n"
     "Slide: R2 = Rab, R3 = Rbc, R1 = Rca.\n"
     "Formulas: ver TP4 (Triangulo <-> estrela)."),
    ("Ponte: porque converter", d_br1,
     "Numa ponte nenhuma R esta so em serie ou so em paralelo: a reducao normal para.\n"
     "Converte o triangulo a-b-c em estrela: a ponte desaparece e passa a haver serie/paralelo.\n"
     "Delta->Y:\n=Rx = produto das 2 do no x / soma"),
    ("Ponte: ou estrela -> triangulo", d_br2,
     "Alternativa: o no b tem 3 R (5, 10, 4) -> estrela de centro b.\n"
     "Converte-a em triangulo entre a, c e o no de baixo:\n"
     "=N = Ra.Rb + Rb.Rc + Rc.Ra\n=Rxy = N / R do no oposto\n"
     "Os dois caminhos dao o mesmo Req (Ex1 e Ex2)."),
    ("KCL: lei dos nos", d_kcl,
     "Conservacao da carga: a carga nao se acumula num no.\n"
     "=Soma I que entram = Soma I que saem\n"
     "=I1 + I2 = I3 + I4\n"
     "Usa-se em cada no; o sentido das setas e escolhido por ti."),
    ("KCL: soma algebrica = 0", d_alg,
     "Outra forma (igual): soma com sinal = 0.\n"
     "=Soma(I a entrar) = 0\nentram com +, saem com -\n"
     "=I1 + I2 - I3 - I4 = 0\n"
     "Tambem vale 'soma a sair = 0' (sinais trocados)."),
    ("Corrente negativa", d_neg,
     "Se der I < 0, o sentido REAL e o oposto ao da seta.\n"
     "=-I num sentido = +I no sentido oposto\n"
     "Nao mudes a seta a meio: mantem o sinal ate ao fim das contas."),
    ("KCL numa superficie fechada", d_surf,
     "A KCL vale para QUALQUER superficie fechada S (varios nos e elementos la dentro):\n"
     "=Soma I que entram em S = Soma I que saem\n"
     "=I1 + I2 = I3\n"
     "Serve para saltar partes do circuito que nao conheces."),
    ("Procedimento KCL", d_kcl,
     "1) Escolhe o no (ou a superficie).\n"
     "2) Marca todas as correntes com seta e sinal.\n"
     "3) Entram = saem (ou soma = 0) e resolve.\n"
     "4) Usa superficies para evitar incognitas.\n"
     "Calculadora 'KCL num no'."),
]


# ------------------------------------------------------------ problemas
PR = [
    ("Ex1 Ponte (triang->estrela)", d_ex1,
     "Valores em Ohm. 9 em serie ate a. Triangulo: a-c 10, a-b 5, c-b 10. "
     "c-baixo 8, b-baixo 4. Req vista pela fonte?",
     "A ponte nao reduz por serie/paralelo -> converte o triangulo a-b-c em estrela (calc. Triang->Estrela).\n"
     "Ou tudo de uma vez: calc. 'Ponte' com T-L 10, T-R 5, L-R 10, L-B 8, R-B 4, serie 9.",
     "=S = 10 + 5 + 10 = 25\n=Ra = 10x5/25 = 2 ; Rb = 5x10/25 = 2\n=Rc = 10x10/25 = 4 Ohm\n"
     "Ramos: c: 4+8 = 12 ; b: 2+4 = 6\n=12 // 6 = 4 Ohm\n=Req = 9 + 2 + 4 = 15 Ohm"),
    ("Ex2 Mesma ponte (estrela->tri)", d_ex1,
     "Mesmo circuito. Estrela com centro em b: 5 ate a, 4 ate baixo, 10 ate c. "
     "Ficam 10 (a-c) e 8 (c-baixo). Req?",
     "Estrela -> triangulo (calc. Estrela->Triang): Rxy = N / R do no oposto.\n"
     "Depois aparecem paralelos com o 10 e o 8.",
     "=N = 5x4 + 4x10 + 10x5 = 110\n=a-baixo = 110/10 = 11 Ohm\n=a-c = 110/4 = 27.5 Ohm\n=c-baixo = 110/5 = 22 Ohm\n"
     "10 // 27.5 = 7.333 ; 8 // 22 = 5.867\n7.333 + 5.867 = 13.2 ; 13.2 // 11 = 6\n=Req = 9 + 6 = 15 Ohm (= Ex1)"),
    ("Ex3 Ponte, IT com 25 V", d_ex3,
     "Valores em Ohm. Bateria 25 V entre T e Bt. T-L 10, T-R 20, L-R 50, L-Bt 25, R-Bt 30; "
     "15 entre T e Bt. IT?",
     "Triangulo T-L-R em estrela (S = 80), serie/paralelo e IT = V / Req.\n"
     "Calc. 'Ponte': T-L 10, T-R 20, L-R 50, L-B 25, R-B 30, paralelo 15, V 25.",
     "=RT = 10x20/80 = 2.5\n=RL = 10x50/80 = 6.25\n=RR = 20x50/80 = 12.5 Ohm\n"
     "6.25+25 = 31.25 ; 12.5+30 = 42.5\n=Ponte = 2.5 + 31.25//42.5 = 20.51 Ohm\n=Req = 20.51 // 15 = 8.663 Ohm\n"
     "=IT = 25 / 8.663 = 2.886 A\n(1.667 A no 15 + 1.219 A na ponte)"),
    ("Ex4 KCL: Ix", d_ex4,
     "Num no entram 4, 2, 6 e 9 A; saem -1 A e Ix. Ix?",
     "Lei dos nos: soma das que entram = soma das que saem (calc. 'KCL num no').",
     "=4 + 2 + 6 + 9 = -1 + Ix\n21 = -1 + Ix\n=Ix = 22 A"),
    ("Ex5 KCL: Iw, Ix, Iy, Iz", d_ex5,
     "No esq.: saem 2 A (cima), 12 A (esq.) e Ix; entram 9 A. No dir.: entra 6 A; saem 9 A e Iy. "
     "Ix + Iy = Iz. Fio de baixo: entram 12 A e Iz; saem 6 A e Iw.",
     "KCL em cada no, um de cada vez, comecando onde so ha 1 incognita (calc. 'KCL num no').\n"
     "Verificacao: superficie a volta de tudo -> 2 + Iw = 0.",
     "=No esq: 9 = 2 + 12 + Ix -> Ix = -5 A\n=No dir: 6 = 9 + Iy -> Iy = -3 A\n=Iz = Ix + Iy = -8 A\n"
     "=Baixo: 12 + Iz = 6 + Iw -> Iw = -2 A\nVerif: 2 + (-2) = 0\n(sinais - : sentido real oposto as setas)"),
    ("Ex6 KCL com superficie", d_ex6,
     "Na superficie 1 entram 4 A e -2 A e sai IB para o No1. No1: entra IB, saem 2 A e IC. "
     "No2: entram IC e IA, sai 9 A. IA, IB, IC?",
     "KCL generalizada a superficie fechada (Sup.1) da logo IB sem ver o que esta dentro. Depois KCL nos nos.",
     "=Sup.1: IB = 4 + (-2) = 2 A\n=No1: IB = 2 + IC -> IC = 0 A\n=No2: IC + IA = 9 -> IA = 9 A"),
]


# ------------------------------------------------------------ matematica
def par(a, b):
    return a * b / (a + b) if a + b else 0.0


def dy(ab, bc, ca):
    S = ab + bc + ca
    return ab * ca / S, ab * bc / S, bc * ca / S


def yd(a, b, c):
    N = a * b + b * c + c * a
    return N / c, N / a, N / b


def bridge(TL, TR, LR, LB, RB, Rs, Rp):
    """Ponte topo T, nos L e R, base B; Rs em serie, Rp em paralelo com tudo (None = nao)."""
    t, l, r = dy(TL, LR, TR)
    x = l + LB
    y = r + RB
    Rb = Rs + t + par(x, y)
    Req = Rb if Rp is None else par(Rb, Rp)
    return t, l, r, Rb, Req, y / (x + y), x / (x + y)


def kcl(ins, outs):
    """Incognita a SAIR = soma das que entram - soma das que saem."""
    return sum(ins) - sum(outs)


def _n(v):
    return "(%s)" % f4(v) if v < 0 else f4(v)


# ------------------------------------------------------------ calculadoras
def c_dy(x):
    ab, bc, ca = x
    a, b, c = dy(ab, bc, ca)
    return ["Rx = produto das 2 do no x / S",
            "=S = Rab + Rbc + Rca", "= %s + %s + %s = %s" % (f4(ab), f4(bc), f4(ca), eng(ab + bc + ca, "Ohm")),
            "=Ra = Rab x Rca / S", "= %s x %s / %s = %s" % (f4(ab), f4(ca), f4(ab + bc + ca), eng(a, "Ohm")),
            "=Rb = Rab x Rbc / S", "= %s x %s / %s = %s" % (f4(ab), f4(bc), f4(ab + bc + ca), eng(b, "Ohm")),
            "=Rc = Rbc x Rca / S", "= %s x %s / %s = %s" % (f4(bc), f4(ca), f4(ab + bc + ca), eng(c, "Ohm"))]


def c_yd(x):
    a, b, c = x
    ab, bc, ca = yd(a, b, c)
    n = a * b + b * c + c * a
    return ["Rxy = N / R do no oposto",
            "=N = RaRb + RbRc + RcRa", "= %sx%s + %sx%s + %sx%s = %s" % (f4(a), f4(b), f4(b), f4(c), f4(c), f4(a), f4(n)),
            "=Rab = N / Rc = %s / %s = %s" % (f4(n), f4(c), eng(ab, "Ohm")),
            "=Rbc = N / Ra = %s / %s = %s" % (f4(n), f4(a), eng(bc, "Ohm")),
            "=Rca = N / Rb = %s / %s = %s" % (f4(n), f4(b), eng(ca, "Ohm"))]


def c_bridge(v):
    TL, TR, LR, LB, RB, Rs, Rp, V = v
    if None in (TL, TR, LR, LB, RB):
        raise ValueError("Preenche as 5 R da ponte.")
    Rs = Rs or 0.0
    t, l, r, Rb, Req, fl, fr = bridge(TL, TR, LR, LB, RB, Rs, Rp)
    S = TL + TR + LR
    x, y = l + LB, r + RB
    L = ["1) Triangulo T-L-R -> estrela:", "=S = %s + %s + %s = %s" % (f4(TL), f4(TR), f4(LR), f4(S)),
         "=RT = TLxTR/S = %s" % eng(t, "Ohm"), "=RL = TLxLR/S = %s" % eng(l, "Ohm"),
         "=RR = TRxLR/S = %s" % eng(r, "Ohm"),
         "2) Ramos: RL+LB = %s ; RR+RB = %s" % (f4(x), f4(y)),
         "=%s // %s = %s" % (f4(x), f4(y), eng(par(x, y), "Ohm")),
         "3) Rponte = %s + %s + %s = %s" % (f4(Rs), f4(t), f4(par(x, y)), eng(Rb, "Ohm"))]
    if Rp is not None:
        L.append("4) %s // %s = %s" % (f4(Rb), f4(Rp), eng(Req, "Ohm")))
    L.append("=Req = " + eng(Req, "Ohm"))
    if V is not None:
        Ib = V / Rb
        L += ["=IT = V / Req = %s / %s = %s" % (f4(V), f4(Req), eng(V / Req, "A")),
              "I ponte = V / Rponte = " + eng(Ib, "A"),
              "I L-B = %s ; I R-B = %s" % (eng(Ib * fl, "A"), eng(Ib * fr, "A"))]
        if Rp is not None:
            L.append("I no paralelo = V / Rp = " + eng(V / Rp, "A"))
    return L


def c_kcl(v):
    ins = [a for a in v[:4] if a is not None]
    outs = [a for a in v[4:] if a is not None]
    X = kcl(ins, outs)
    sa = " + ".join([_n(a) for a in ins]) or "0"
    so = " + ".join([_n(a) for a in outs] + ["X"])
    L = ["X = incognita a SAIR do no", "=Soma entram = Soma saem", "= " + sa + " = " + so,
         "X = %s - %s" % (_n(sum(ins)), _n(sum(outs))), "=X = " + eng(X, "A")]
    if X < 0:
        L.append("!X < 0: na realidade X ENTRA no no.")
    return L


# ------------------------------------------------------------ Req por expressao
def _num(s, i):
    j = i
    while j < len(s) and s[j] in "0123456789.kMGmunp":
        j = j + 1
    if j == i:
        raise ValueError("falta um numero na posicao %d" % (i + 1))
    return val(s[i:j]), j


def _lst(s, i, f, op, st):
    L = []
    while True:
        v, i = f(s, i, st)
        L.append(v)
        if s[i:i + len(op)] != op:
            return L, i
        i = i + len(op)


def _e(s, i, st):
    L, i = _lst(s, i, _t, "+", st)
    if len(L) > 1:
        st.append("+".join([f4(v) for v in L]) + " = " + eng(sum(L), "Ohm"))
    return sum(L), i


def _t(s, i, st):
    L, i = _lst(s, i, _f, "//", st)
    return (pl(L, st) if len(L) > 1 else L[0]), i


def _f(s, i, st):
    if s[i:i + 1] == "(":
        v, i = _e(s, i + 1, st)
        if s[i:i + 1] != ")":
            raise ValueError("falta fechar o parentese")
        return v, i + 1
    return _num(s, i)


def pl(L, st):
    t = "//".join([f4(v) for v in L])
    if 0 in L:
        st.append(t + " = 0 (curto)")
        return 0.0
    if len(L) == 2:
        a, b = L
        v = a * b / (a + b)
        st.append("%s = %sx%s/(%s+%s) = %s" % (t, f4(a), f4(b), f4(a), f4(b), eng(v, "Ohm")))
        return v
    g = sum([1 / v for v in L])
    st.append(t + ":")
    st.append(" 1/R = " + "+".join(["1/" + f4(v) for v in L]) + " = " + f4(g))
    st.append(" R = 1/" + f4(g) + " = " + eng(1 / g, "Ohm"))
    return 1 / g


def req(s):
    """'9+2+(4+8)//(2+4)' -> (15.0, passos)."""
    s = s.replace(" ", "")
    if not s:
        raise ValueError("escreve uma expressao, ex 10+(20//30)")
    st = []
    v, i = _e(s, 0, st)
    if i != len(s):
        raise ValueError("nao percebi '%s'" % s[i:])
    return v, st


def c_reqx(x):
    s = x[0] or ""
    R, st = req(s)
    L = ["Expressao: " + s.replace(" ", "")] + st + ["=Req = " + eng(R, "Ohm")]
    if x[1]:
        U = val(x[1])
        L += ["=I = U / Req = %s / %s" % (f4(U), f4(R)), "I = " + eng(U / R, "A")]
    return L


def raw_form(tit, campos, fn, draw=None, ex=None):
    """form() que entrega o TEXTO dos campos (para expressoes com //)."""
    v0 = cel.val
    cel.val = lambda s: s
    try:
        form(tit, campos, fn, draw, ex)
    finally:
        cel.val = v0


KC = [("entra 1", "A", "correntes que ENTRAM (vazio = nao ha)"), ("entra 2", "A", ""), ("entra 3", "A", ""),
      ("entra 4", "A", ""), ("sai 1", "A", "correntes que SAEM, sem a incognita X"), ("sai 2", "A", ""),
      ("sai 3", "A", "")]
BR = [("R T-L", "Ohm", "topo T ao no L (esq.)"), ("R T-R", "Ohm", "topo T ao no R (dir.)"),
      ("R L-R", "Ohm", "a do meio"), ("R L-B", "Ohm", "no L a base B"), ("R R-B", "Ohm", "no R a base B"),
      ("R serie", "Ohm", "em serie com a ponte (vazio = 0)"), ("R paralelo", "Ohm", "aos terminais (vazio = nao)"),
      ("V fonte", "V", "vazio = so Req")]
S15 = ("Fonte 120 V entre a e b. Ponte (Ohm): a-c 12.5, c-b 15, a-n 10, n-b 20, c-n 5; 30 direto a-b. "
       "Req e I?")
T15 = "TP15 P2 / Aula13 P2"
EX_DY = [ex_pr(PR, 0, ["5", "10", "10"]), ex_pr(PR, 2, ["10", "50", "20"]),
         (T15, S15 + " Triangulo a-c-n: Rab=12.5 Rbc=5 Rca=10 (b = c, c = n).", ["12.5", "5", "10"])]
EX_YD = [ex_pr(PR, 1, ["5", "4", "10"]),
         (T15, S15 + " Alt.: estrela de centro n: 10 (a), 20 (b), 5 (c) -> triangulo.", ["10", "20", "5"])]
EX_BR = [ex_pr(PR, 0, ["10", "5", "10", "8", "4", "9", "", ""]),
         ex_pr(PR, 1, ["10", "5", "10", "8", "4", "9", "", ""]),
         ex_pr(PR, 2, ["10", "20", "50", "25", "30", "", "15", "25"]),
         (T15, S15 + " T = a, L = c, R = n, B = b.", ["12.5", "10", "5", "15", "20", "", "30", "120"])]
EX_KCL = [ex_pr(PR, 3, ["4", "2", "6", "9", "-1"]), ex_pr(PR, 4, ["9", "", "", "", "2", "12"]),
          ex_pr(PR, 5, ["4", "-2"]),
          ("TP7 E1", "No B: entra i2 = 10 A (da KCL em A); saem 16 A e i3. i3?", ["10", "", "", "", "16"]),
          ("TP7 E3", "No b: entram I1 = 3.6 A e a fonte de 3 A; sai I2. I2?", ["3.6", "3"])]
EX_RQ = [ex_pr(PR, 0, ["9+2+(4+8)//(2+4)", ""]), ex_pr(PR, 1, ["9+(10//27.5+8//22)//11", ""]),
         ex_pr(PR, 2, ["(2.5+(6.25+25)//(12.5+30))//15", "25"]),
         (T15, S15 + " Depois da estrela: Ra 4.545, Rc 2.273, Rn 1.818.",
          ["(4.5455+(2.2727+15)//(1.8182+20))//30", "120"]),
         ("TP4 Ex1", "10 de a ate A; A-baixo 10; A-B 8; B-baixo 3 e 6 em paralelo (Ohm). Req a-b?",
          ["10+10//(8+3//6)", ""]),
         ("TP4 Ex2", "4 ate A; A-B: ramo 1+5 e ramo 2 + (6//3); 8 de B a entrada (Ohm). Req?",
          ["4+8+(1+5)//(2+6//3)", ""]),
         ("TP4 Ex3", "Escada R1..R10 = 6,8,4,8,4,6,8,10,6,2 Ohm. Req A-B? (reduz da direita)",
          ["6+8//(4+8//(4+6//(8+6//(10+2))))", ""]),
         ("TP4 Ex4", "c-b 12, b-a 10, c-a 6, c-d 4 Ohm; a, b, d ligados por fio. Req c-d?", ["4//6//12", ""]),
         ("TP12 P3", "30 V; 12 ate X; 6 X-massa; 4 X-A; carga 2 Ohm em A-B. Rth (fonte em curto)?",
          ["12//6+4", ""]),
         ("TP12 P1", "12 V; 2 ate X; 6 X-massa; 3 X-A; RL 1.5 Ohm. RN (fonte em curto)?", ["2//6+3", ""]),
         ("TP10 P1 Thevenin", "32 V; 4 ate X; 12 X-massa; 2 A para X; 1 de X ate a. Rth (V curto, I aberta)?",
          ["4//12+1", ""])]
CALC = [
    ("Triangulo -> estrela", lambda: form("Triangulo -> estrela", [("Rab", "Ohm", "entre nos a e b"),
     ("Rbc", "Ohm", "entre nos b e c"), ("Rca", "Ohm", "entre nos c e a")], c_dy, d_equiv, EX_DY)),
    ("Estrela -> triangulo", lambda: form("Estrela -> triangulo", [("Ra", "Ohm", "do no a ao centro"),
     ("Rb", "Ohm", ""), ("Rc", "Ohm", "")], c_yd, d_equiv, EX_YD)),
    ("Ponte: Req e IT", lambda: form("Ponte (T, L, R, B)", BR, c_bridge, None, EX_BR)),
    ("KCL num no", lambda: form("KCL: X a sair do no", KC, c_kcl, None, EX_KCL)),
    ("Req por expressao (+ //)", lambda: raw_form("Req por expressao", [
        ("expressao", "", "+ serie, // paralelo (DIV 2x), ( )"),
        ("U fonte", "V", "vazio = sem fonte (so Req)")], c_reqx, d_ex1, EX_RQ)),
]


AJUDA = {
    "Triangulo -> estrela": ((0, 1),
        "1. Escreve as 3 resistencias do triangulo, cada uma entre dois nos (a, b, c).\n"
        "2. EXE: cada R da estrela = produto das 2 ligadas a esse no / soma das 3.\n"
        "!Da nome aos nos no desenho antes de comecar."),
    "Estrela -> triangulo": ((0, 2),
        "1. Escreve as 3 resistencias da estrela (de cada no ao centro).\n"
        "2. EXE: N = RaRb + RbRc + RcRa e cada R do triangulo = N / R do no oposto."),
    "Ponte: Req e IT": ((1, 2),
        "Ponte com 5 resistencias: nos T (topo), L (esquerda), R (direita) e B (base).\n"
        "1. Escreve as 5 R da ponte: T-L, T-R, L-R (a do meio), L-B e R-B.\n"
        "2. Opcional: uma R em serie com a ponte e uma R em paralelo com os terminais.\n"
        "3. Opcional: a tensao V da fonte.\n"
        "4. EXE: passa o triangulo T-L-R a estrela, junta os ramos e da Req, IT e as correntes."),
    "KCL num no": ((3, 4, 7),
        "Para achar a corrente desconhecida X de um no.\n"
        "1. Escolhe o sentido de X como a SAIR do no.\n"
        "2. Escreve as correntes que ENTRAM e as que SAEM (sem X). As que nao ha ficam vazias.\n"
        "3. EXE: soma das que entram = soma das que saem, e da X.\n"
        "!X negativo: na realidade entra no no."),
    "Req por expressao (+ //)": ((),
        "1. Escreve a associacao como uma conta: + para serie, // para paralelo (carrega 2 vezes em DIV) e ( ) para agrupar.\n"
        "Ex.: 10+(20//30) e 10 em serie com (20 em paralelo com 30). Valores em k: 4.7 e F1.\n"
        "2. Opcional: a tensao U da fonte, para a corrente total.\n"
        "3. EXE: mostra as reducoes de dentro para fora, Req e I = U / Req."),
}


def main():
    chapter("TP5 Ponte e KCL", TEORIA, PR, CALC, AJUDA)


if __name__ == "__main__":
    main()
