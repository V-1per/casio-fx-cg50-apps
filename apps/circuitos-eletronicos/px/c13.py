# c13: Aula 13 Revisoes - resolucao comentada do TP15 (P1-P5), cabula e erros.
from gint import *
from cel import *
from celdraw import *
from math import sqrt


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




P2 = br_spec("12.5", "15", "10", "20", "5", "120V", "30")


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


FR = [("V", (3, 0), (1, 0), "Vs"), ("R", (3, 0), (6, 0), "r"), ("N", (1, 0), (1, 0), "a"),
      ("N", (6, 0), (6, 0), "b")]


@sized(52)
def d_fr(x, y, w, h):
    circx(FR, 30, y + 26, 48)
    arrow(200, y + 44, 250, y + 44)
    dtext(256, y + 38, LAR, "I")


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


P4 = [("V", (0, 2), (0, 0), "12V"), ("R", (0, 0), (1, 0), "3"), ("N", (1, 0), (1, 0), "V1"),
      ("R", (1, 0), (1, 2), "6"), ("R", (1, 0), (3, 0), "2"), ("N", (3, 0), (3, 0), "V2"),
      ("I", (3, 2), (3, 0), "2A"), ("R", (3, 0), (5, 0), "4"), ("N", (5, 0), (5, 0), "V3"),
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




@sized(86)
def d_tf(x, y, w, h):
    vsrc_v(60, y + 12, 56, "V")
    res_h(60, y + 12, 80, "R")
    wire(60, y + 68, 150, y + 68)
    wire(140, y + 12, 150, y + 12)
    term(153, y + 12, "a")
    term(153, y + 68, "b")
    dtext(172, y + 34, LAR, "<->")
    isrc_v(250, y + 12, 56, "V/R")
    wire(250, y + 12, 350, y + 12)
    wire(250, y + 68, 350, y + 68)
    res_v(300, y + 12, 56, "R")
    dot(300, y + 12)
    dot(300, y + 68)
    term(353, y + 12, "a")
    term(353, y + 68, "b")


@sized(88)
def d_th(x, y, w, h):
    vsrc_v(140, y + 14, 56, "Vth")
    res_h(140, y + 14, 100, "Rth")
    wire(140, y + 70, 260, y + 70)
    wire(240, y + 14, 260, y + 14)
    term(263, y + 14, "a")
    term(263, y + 70, "b")


@sized(88)
def d_no(x, y, w, h):
    isrc_v(130, y + 14, 56, "IN")
    wire(130, y + 14, 260, y + 14)
    wire(130, y + 70, 260, y + 70)
    res_v(200, y + 14, 56, "RN")
    dot(200, y + 14)
    dot(200, y + 70)
    term(263, y + 14, "a")
    term(263, y + 70, "b")


@sized(64)
def d_tline(x, y, w, h):
    yl = y + 40
    arrow(20, yl, 376, yl, C_BLACK)
    dtext(352, yl - 16, CINZAE, "T C")
    for t in (-10, -2, 10, 20, 30):
        xx = 40 + (t + 10) * 8
        dline(xx, yl - 3, xx, yl + 3, C_BLACK)
        dtext(xx - 4 * len(str(t)), yl + 6, CINZAE, str(t))
    dot(104, yl)
    dot(280, yl)
    arrow(280, yl - 12, 104, yl - 12, VERM)
    label(192, yl - 24, "T - 20 = -2 - 20 = -22", VERM)


@sized(66)
def d_neg(x, y, w, h):
    res_h(30, y + 34, 140, "")
    arrow(70, y + 18, 130, y + 18)
    label(100, y + 8, "i4 = -5.05 A", LAR)
    dtext(56, y + 46, CINZAE, "desenhada")
    res_h(226, y + 34, 140, "")
    arrow(326, y + 18, 266, y + 18, VERDE)
    label(296, y + 8, "5.05 A", VERDE)
    dtext(270, y + 46, CINZAE, "real")
    dtext(190, y + 28, CINZAE, "=")


# ------------------------------------------------------------ teoria
TEORIA = [
    ("Cabula: R de um condutor", d_rod,
     "=R = rho x l / S\nrho resistividade (Ohm.m), l comprimento (m), S seccao (m^2).\n"
     "=S = rho x l / R\n1 mm^2 = 1e-6 m^2."),
    ("Cabula: R com a temperatura", d_rt,
     "=R(T) = R20 x [1 + alpha x (T - 20)]\nR20 a 20 C (Ohm), alpha (1/C), T (C).\n"
     "Nos metais R desce quando arrefecem."),
    ("Cabula: potencia", d_pw,
     "=P = V x I = R x I^2 = V^2 / R\nP (W), V (V), I (A), R (Ohm).\n=V = sqrt(P x R)"),
    ("Cabula: triangulo -> estrela", d_delta,
     "=Ra = Rab x Rca / (Rab + Rbc + Rca)\n"
     "Produto das 2 resistencias adjacentes a 'a' / soma das 3. Igual para Rb e Rc.\n"
     "Usa quando ha uma ponte (nem serie nem paralelo)."),
    ("Cabula: transformacao de fontes", d_tf,
     "=I = V / R   (V = I x R)\n"
     "A MESMA R passa de serie a paralelo.\nA seta de I aponta para o lado do + de V.\n"
     "Calculadora 'Transformacao de fontes'."),
    ("Cabula: Thevenin", d_th,
     "=Vth = tensao em ABERTO entre a e b\n=Rth = R vista de a-b com fontes anuladas"),
    ("Cabula: Norton", d_no,
     "=IN = corrente em CURTO-circuito a-b\n=RN = Rth\nIN = Vth / Rth."),
    ("Cabula: anular fontes", d_zero,
     "=Tensao -> curto-circuito\n=Corrente -> circuito aberto\n"
     "So as fontes independentes; as resistencias ficam."),
    ("Erro 1: anular as fontes", d_zero,
     "!Esquecer de anular as fontes, ou anular a\n!errada, ao calcular Rth/RN.\n"
     "Fonte de tensao vira FIO; fonte de corrente vira ABERTO. Nunca ao contrario.\n"
     "Ex. P4: o 12 V fica curto e a fonte 2 A desaparece."),
    ("Erro 2: o sinal de (T - 20)", d_tline,
     "!Trocar o sinal de (T - 20) em R(T).\n"
     "A -2 C: T - 20 = -2 - 20 = -22 (nao +22, nem -18).\n"
     "=R = 12 x (1 + 0.00391 x (-22)) = 10.97\nVerifica: abaixo de 20 C, R < R20."),
    ("Erro 3: r interna da fonte real", d_fr,
     "!Nos nos, esquecer a resistencia interna\n!das fontes reais.\n"
     "=I(a->b) = (Va - Vb - Vs) / r\n"
     "A r fica no ramo com a fonte: a corrente escreve-se direto (nao e superno)."),
    ("Erro 4: corrente negativa", d_neg,
     "!Uma corrente negativa NAO e erro.\n"
     "So indica sentido contrario ao desenhado.\n"
     "Ex. P3: i4 = -5.05 A (desenhada A->D) = 5.05 A de D para A. Nao mudes o sinal a meio das contas."),
    ("Onde calcular problemas novos", None,
     "TP15 Revisoes: R = rho L/A, R(T), potencia, ponte, triangulo <-> estrela (com passos).\n"
     "TP12: Thevenin <-> Norton, carga e Pmax, escada Vs-Rs-Rsh-Ro.\n"
     "Nos e malhas numa rede: editor de circuitos.\n"
     "Sistemas 3x3: Casio MENU -> Equation -> F1 SIMUL."),
]


# ------------------------------------------------------------ calculadoras
def tf(V, I, R):
    """Transformacao de fontes: R e um de V, I -> (V, I)."""
    if R is None or R == 0 or (V is None) == (I is None):
        raise ValueError("Preenche R e so um de V ou I")
    if I is None:
        return V, V / R
    return I * R, I


def c_tf(x):
    V, I, R = x
    V2, I2 = tf(V, I, R)
    if I is None:
        return ["Serie V + R -> paralelo I // R", "=I = V / R = %s / %s" % (f4(V), f4(R)),
                "I = " + eng(I2, "A"), "R fica " + eng(R, "Ohm") + " (agora em paralelo)"]
    return ["Paralelo I // R -> serie V + R", "=V = I x R = %s x %s" % (f4(I), f4(R)),
            "V = " + eng(V2, "V"), "R fica " + eng(R, "Ohm") + " (agora em serie)"]


def d2y(ab, bc, ca):
    S = ab + bc + ca
    return ab * ca / S, ab * bc / S, bc * ca / S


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


CALC = [
    ("Transformacao de fontes", lambda: form("Transformacao de fontes", [
        ("V", "V", "fonte em serie (ou vazio)"), ("I", "A", "fonte em paralelo (ou vazio)"),
        ("R", "Ohm", "a mesma nos dois")], c_tf, d_tf, E_TF)),
    ("Triangulo -> estrela", lambda: form("Triangulo -> estrela", [
        ("Rab", "Ohm", ""), ("Rbc", "Ohm", ""), ("Rca", "Ohm", "")], c_d2y, d_delta, E_D2Y)),
]


# ------------------------------------------------------------ problemas
PR = [
    ("P1 Varao de cobre", d_rod,
     "rho = 1.678e-8 Ohm.m, l = 12 m, R = 12 Ohm a 20 C, alpha20 = 0.00391 /C.\n"
     "a) Seccao S.\nb) R a -2 C.\nc) Tensao para 1 W a 20 C.",
     "a) R = rho l / S: isola S.\nb) R(T) = R20 [1 + alpha (T - 20)]. Cuidado com o sinal (Erro 2).\n"
     "c) P = V^2 / R: isola V.\nCalculadoras do TP15: 'R = rho x L / A', 'R(T)', 'Potencia'.",
     "a)\n=S = rho x l / R = 1.678e-8 x 12 / 12\n(os 12 cancelam)\nS = 1.678e-8 m^2 = 0.01678 mm^2\n"
     "b) T - 20 = -2 - 20 = -22\n1 + 0.00391 x (-22) = 0.914\n=R = 12 x 0.914\nR = 10.97 Ohm\n"
     "Faz sentido: nos metais R desce quando arrefecem.\n"
     "c)\n=V = sqrt(P x R) = sqrt(1 x 12)\nV = 3.46 V"),
    ("P2 Estrela-triangulo (ponte)", d_p2,
     "Fonte 120 V; resistencias 12.5, 10, 5, 15, 20 e 30 Ohm em ponte (ver figura).\n"
     "Calcula Req e a corrente I fornecida pela fonte.",
     "A ponte nao simplifica so com serie/paralelo.\n"
     "Transforma o triangulo a-c-n (12.5, 10, 5) em estrela; depois serie/paralelo.\n"
     "Calc. 'Triangulo -> estrela': Rab=12.5 Rbc=5 Rca=10 (a, c, n).\n"
     "Ou calc. 'Ponte' do TP15.",
     "1) Soma = 12.5 + 10 + 5 = 27.5\nRa = 12.5 x 10 / 27.5 = 4.55\nRc = 12.5 x 5 / 27.5 = 2.27\n"
     "Rn = 10 x 5 / 27.5 = 1.82 Ohm\n"
     "2) Ramo c: 2.27 + 15 = 17.27\nRamo n: 1.82 + 20 = 21.82\nParalelo: 17.27 x 21.82 / 39.09 = 9.64\n"
     "3) + Ra: 4.55 + 9.64 = 14.19\n// 30: 14.19 x 30 / 44.19\nReq = 9.63 Ohm\n"
     "=4) I = V / Req = 120 / 9.63\nI = 12.46 A"),
    ("P3 Metodo dos nos", d_p3,
     "Tensoes nos ramos e corrente no 3 Ohm.\nFonte real = ideal em serie com R interna "
     "(6 V + 0.8, 11 V + 1, 8 V + 0.4 Ohm). Referencia: no A (0 V).",
     "Incognitas VB, VC, VD (A = 0).\nEscreve cada corrente de ramo em funcao das tensoes de no "
     "(a r interna fica no ramo, Erro 3), depois KCL em B, C e D.\n"
     "Sistema 3x3: EQUA -> F1 SIMUL, ou o editor de circuitos.",
     "1) Correntes:\ni1 (A->B, 3) = -VB/3\ni2 (B->C, 1) = VB - VC\ni3 (A->C, 2) = -VC/2\n"
     "i4 (A->D, 8V+0.4) = (-VD - 8)/0.4\ni5 (D->C, 11V+1) = VD - VC - 11\ni6 (B->D, 6V+0.8) = (VB - VD - 6)/0.8\n"
     "2) KCL:\nB: i2 + i6 = i1\nC: i2 + i5 + i3 = 0\nD: i6 + i4 = i5\n"
     "3) VB = -3.10 V, VC = -8.03 V, VD = -5.98 V\n"
     "4) i1 = 1.03, i2 = 4.93, i3 = 4.02, i4 = -5.05, i5 = -8.95, i6 = -3.90 A\n"
     "No 3 Ohm passa i1 = 1.03 A.\n!Negativo = sentido contrario ao desenhado.\n(Erro 4)\n"
     "Verificacao em C: 4.93 - 8.95 + 4.02 = 0"),
    ("P4 Thevenin", d_p4,
     "Fonte 12 V, resistencias 3, 6, 2 Ohm, fonte 2 A, 4 e 8 Ohm.\n"
     "Equivalente de Thevenin visto da saida Vo.",
     "Vth: tensao em aberto, metodo dos nos com V1, V2 e V3 = Vo.\n"
     "Rth: fontes anuladas (12 V -> curto, 2 A -> aberto), serie/paralelo.\n"
     "Carga depois: calc. 'Thevenin <-> Norton' do TP12.",
     "1) Vth (em aberto):\n=No1: (V1-12)/3 + V1/6 + (V1-V2)/2 = 0\n=No2: (V2-V1)/2 - 2 + (V2-V3)/4 = 0\n"
     "=No3: (V3-V2)/4 + V3/8 = 0\n(no3 -> V3 = 2 V2 / 3)\nV1 = 10 V, V2 = 12 V, V3 = 8 V\nVth = 8 V\n"
     "2) Rth:\n3 // 6 = 2; 2 + 2 = 4; 4 + 4 = 8\n8 // 8 = 4 -> Rth = 4 Ohm\n"
     "Resultado: 8 V em serie com 4 Ohm."),
    ("P5 Norton", d_p5,
     "Fonte 2 A; ramo 4 Ohm + 12 V; 8 Ohm (cima); 5 Ohm; 8 Ohm (baixo). Terminais a-b.\n"
     "Equivalente de Norton.",
     "Simplifica da esquerda para a direita com transformacao de fontes (I = V/R).\n"
     "IN com a-b em curto (o 5 Ohm deixa de contar).\nRN com as fontes anuladas.\n"
     "Calc. 'Transformacao de fontes'.",
     "1) 12 V + 4 Ohm -> 12/4 = 3 A // 4 Ohm\nCom a fonte 2 A: 3 + 2 = 5 A // 4 Ohm\n"
     "De volta: 5 x 4 = 20 V em serie com 4 Ohm\n"
     "2) Serie: 4 + 8 + 8 = 20 Ohm a alimentar o 5 Ohm\n"
     "=3) IN = 20 / 20 = 1 A\n=4) RN = 5 // (4 + 8 + 8) = 5 // 20 = 4 Ohm\n"
     "Verificacao: Vth = 20 x 5 / 25 = 4 V; IN = Vth / RN = 4/4 = 1 A\n"
     "Resultado: 1 A em paralelo com 4 Ohm."),
]


# ------------------------------------------------------------ exercicios das calculadoras
E_TF = [ex_pr(PR, 4, ["12", "", "4"]), ex_pr(PR, 3, ["12", "", "3"]),
        ("TP15 P5 (= P5)", "Fonte 2 A // (4 Ohm + 12 V); 8 Ohm ate a; 8 Ohm ate b; 5 Ohm a-b. Norton em a-b? "
         "1o passo: 12 V + 4 Ohm -> fonte I // 4 Ohm.", ["12", "", "4"]),
        ("TP15 P4 (= P4)", "Fonte 12 V + 3 Ohm; 6 Ohm X-massa; 2 Ohm X-Y; 2 A para Y; 4 Ohm Y-Z; 8 Ohm Z-massa. "
         "Thevenin em Vo. 1o passo: 12 V + 3 Ohm -> fonte I // 3 Ohm.", ["12", "", "3"]),
        ("TP10 P1", "Fonte 32 V; 4 Ohm ate X; 12 Ohm X-massa; fonte 2 A (sobe) para X; 1 Ohm de X ate a. "
         "Thevenin em a-b? 32 V + 4 Ohm -> fonte I // 4 Ohm (junta-se a 2 A).", ["32", "", "4"])]
E_D2Y = [ex_pr(PR, 1, ["12.5", "5", "10"]),
         ("TP15 P2 (= P2)", "Fonte 120 V; ponte 12.5 a-c, 15 c-b, 10 a-n, 20 n-b, 5 c-n; 30 Ohm a-b. Req e I? "
          "Triangulo a-c-n: a=a, b=c, c=n.", ["12.5", "5", "10"]),
         ("TP5 Ex1", "9 Ohm em serie ate a. Triangulo: a-c 10, a-b 5, c-b 10. c-baixo 8, b-baixo 4 (Ohm). "
          "Req vista pela fonte? (= 15 Ohm)", ["5", "10", "10"]),
         ("TP5 Ex3", "Bateria 25 V entre T e Bt. T-L 10, T-R 20, L-R 50, L-Bt 25, R-Bt 30; 15 Ohm T-Bt. IT? "
          "Triangulo T-L-R: a=T, b=L, c=R.", ["10", "50", "20"])]


AJUDA = {
    "Transformacao de fontes": ((4,),
        "1. Escreve V (fonte em serie com R) OU I (fonte em paralelo com R), e a R.\n"
        "2. EXE: a outra forma. A R e a mesma nas duas."),
    "Triangulo -> estrela": ((3,),
        "1. Escreve as 3 resistencias do triangulo, cada uma entre dois nos (a, b, c).\n"
        "2. EXE: cada R da estrela = produto das 2 ligadas a esse no / soma das 3.\n"
        "!Da nome aos nos no desenho antes de comecar."),
}


def main():
    chapter("Aula 13 Revisoes", TEORIA, PR, CALC, AJUDA)


if __name__ == "__main__":
    main()
