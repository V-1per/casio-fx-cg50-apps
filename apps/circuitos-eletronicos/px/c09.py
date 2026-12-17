# c09: TP9 Metodo dos nos (no de referencia, KCL, superno, [G][V]=[I]).
from gint import *
from cel import *
from celdraw import *
import cel
_PRE, _CH = cel._PRE, cel._CH


# ------------------------------------------------------------ ajudas de desenho
def circ2(spec, ox, oy, g):
    """circ + corrige o sinal das fontes V horizontais com + a esquerda."""
    circ(spec, ox, oy, g)
    for t in spec:
        a, b = t[1], t[2]
        if t[0] == "V" and a[1] == b[1] and b[0] < a[0]:
            m, yy = ox + (a[0] + b[0]) * g // 2, oy + a[1] * g
            dcircle(m, yy, 11, C_WHITE, VERM)
            dtext(m - 9, yy - 5, VERM, "+")
            dtext(m + 2, yy - 5, VERM, "-")


def mat(x, y, R, c=C_BLACK):
    """Matriz: linhas de texto R entre parenteses retos. Devolve x final."""
    w = max([len(s) for s in R]) * CW
    h = len(R) * 14
    for i in range(len(R)):
        dtext(x + 4, y + 2 + i * 14, c, R[i])
    x2 = x + w + 6
    for xx, s in ((x, 1), (x2, -1)):
        dline(xx, y, xx, y + h, C_BLACK)
        dline(xx, y, xx + 3 * s, y, C_BLACK)
        dline(xx, y + h, xx + 3 * s, y + h, C_BLACK)
    return x2


def gnd(x, y, c=C_BLACK):
    """Simbolo de massa (no de referencia) por baixo de (x, y)."""
    dline(x, y, x, y + 5, c)
    for i in range(3):
        dline(x - 8 + 3 * i, y + 5 + 3 * i, x + 8 - 3 * i, y + 5 + 3 * i, c)


def dashr(x1, y1, x2, y2, c):
    """Retangulo tracejado (2 px)."""
    for d in (0, 1):
        for x in range(x1, x2, 8):
            dline(x, y1 + d, min(x + 4, x2), y1 + d, c)
            dline(x, y2 - d, min(x + 4, x2), y2 - d, c)
        for y in range(y1, y2, 8):
            dline(x1 + d, y, x1 + d, min(y + 4, y2), c)
            dline(x2 - d, y, x2 - d, min(y + 4, y2), c)


# ------------------------------------------------------------ circuitos
A9 = [("I", (0, 1), (0, 0), "I1"), ("W", (0, 0), (1, 0)), ("R", (1, 0), (1, 1), "R1"),
      ("R", (1, 0), (3, 0), "R2"), ("R", (3, 0), (3, 1), "R3"), ("R", (3, 0), (5, 0), "R4"),
      ("R", (5, 0), (5, 1), "R5"), ("W", (5, 0), (7, 0)), ("I", (7, 1), (7, 0), "I2"),
      ("W", (0, 1), (7, 1)), ("N", (1, 0), (1, 0), "V1"), ("N", (3, 0), (3, 0), "V2"),
      ("N", (5, 0), (5, 0), "V3")]
B9 = [("V", (11, 3), (3, 3), "2.75V"), ("R", (11, 3), (19, 3), "2"), ("W", (3, 3), (3, 0)),
      ("I", (3, 0), (19, 0), "5A"), ("W", (19, 0), (19, 6)), ("W", (11, 3), (11, 6)),
      ("I", (11, 6), (19, 6), "2A"), ("W", (19, 3), (29, 3)), ("V", (24, 3), (24, 8), "10V"),
      ("R", (29, 3), (29, 8), "2"), ("R", (3, 3), (3, 8), "3"), ("W", (3, 8), (29, 8)),
      ("N", (3, 3), (3, 3), "V2"), ("N", (11, 3), (11, 3), "V1"), ("N", (19, 3), (19, 3), "V3")]
C9 = [("I", (0, 2), (0, 1), "5A"), ("R", (0, 1), (0, 0), "3"), ("W", (0, 0), (2, 0)),
      ("R", (2, 0), (2, 1), "2"), ("R", (2, 1), (2, 2), "4"), ("V", (4, 0), (2, 0), "10V"),
      ("R", (4, 0), (6, 0), "2"), ("R", (6, 0), (6, 1), "1"), ("V", (6, 2), (6, 1), "5V"),
      ("W", (6, 0), (8, 0)), ("V", (8, 0), (8, 1), "3V"), ("R", (8, 1), (8, 2), "5"),
      ("W", (0, 2), (8, 2)), ("N", (2, 0), (2, 0), "VA"), ("N", (6, 0), (6, 0), "VB")]
P19 = [("V", (0, 1), (0, 0), "10V"), ("R", (0, 0), (2, 0), "1"), ("R", (2, 0), (2, 1), "5"),
       ("R", (2, 0), (4, 0), "2"), ("R", (4, 0), (4, 1), "10"), ("W", (4, 0), (6, 0)),
       ("I", (6, 1), (6, 0), "3A"), ("W", (0, 1), (6, 1)), ("N", (2, 0), (2, 0), "V1"),
       ("N", (4, 0), (4, 0), "V2")]
P29 = [("I", (3, 0), (1, 0), "2A"), ("W", (1, 0), (1, 1)), ("W", (3, 0), (3, 1)),
       ("R", (1, 1), (3, 1), "5"), ("R", (1, 1), (1, 2), "10"), ("R", (3, 1), (3, 2), "20"),
       ("W", (3, 1), (5, 1)), ("I", (5, 1), (5, 2), "4A"), ("W", (1, 2), (5, 2)),
       ("N", (1, 1), (1, 1), "v1"), ("N", (3, 1), (3, 1), "v2")]
P39 = [("R", (0, 0), (0, 1), "6"), ("V", (2, 0), (0, 0), "10V"), ("R", (2, 0), (4, 0), "4"),
       ("R", (4, 0), (4, 1), "10"), ("W", (4, 0), (6, 0)), ("I", (6, 0), (6, 1), "5A"),
       ("W", (0, 1), (6, 1)), ("N", (0, 0), (0, 0), "v2"), ("N", (4, 0), (4, 0), "v1")]


@sized(82)
def d_a(x, y, w, h):
    circ2(A9, 40, y + 18, 48)
    gnd(184, y + 66)


@sized(136)
def d_b(x, y, w, h):
    circ2(B9, 24, y + 26, 12)
    gnd(204, y + 122)


@sized(118)
def d_c(x, y, w, h):
    circ2(C9, 44, y + 26, 40)
    gnd(204, y + 106)


@sized(82)
def d_p1(x, y, w, h):
    circ2(P19, 60, y + 18, 48)
    gnd(204, y + 66)


@sized(118)
def d_p2(x, y, w, h):
    circ2(P29, 80, y + 26, 40)
    gnd(200, y + 106)


@sized(90)
def d_p3(x, y, w, h):
    circ2(P39, 60, y + 26, 48)
    gnd(204, y + 74)


@sized(92)
def d_ref(x, y, w, h):
    t, b = y + 18, y + 72
    wire(150, t, 150, t + 6)
    res_v(150, t + 6, b - t - 6)
    res_h(150, t, 100, "R2")
    res_v(250, t, b - t)
    wire(80, b, 320, b)
    dot(150, t)
    dot(250, t)
    dtext(146, t - 16, C_BLACK, "V1")
    dtext(256, t - 16, C_BLACK, "V2")
    arrow(126, b - 4, 126, t + 4, LAR)
    dtext(104, t + 20, LAR, "V1")
    arrow(274, b - 4, 274, t + 4, LAR)
    dtext(280, t + 20, LAR, "V2")
    gnd(200, b, VERDE)
    dtext(214, b + 4, VERDE, "ref. = 0 V")


@sized(92)
def d_kcl(x, y, w, h):
    cx, cy = 198, y + 40
    res_h(cx - 120, cy, 120)
    res_v(cx, cy, 40)
    gnd(cx, cy + 40)
    wire(cx, cy, cx + 50, cy)
    isrc_v(cx + 50, cy, 40, "", up=True)
    wire(cx + 50, cy + 40, cx + 50, cy + 44)
    gnd(cx + 50, cy + 44)
    dot(cx, cy)
    dtext(cx - 6, cy - 22, C_BLACK, "V1")
    dtext(cx - 140, cy - 5, C_BLACK, "V2")
    dtext(cx - 74, cy - 26, AZUL, "R2")
    dtext(cx + 8, cy + 30, AZUL, "R1")
    arrow(cx - 20, cy - 8, cx - 44, cy - 8, LAR)
    dtext(cx - 112, cy + 10, LAR, "(V1-V2)/R2")
    arrow(cx - 14, cy + 8, cx - 14, cy + 32, LAR)
    dtext(cx - 60, cy + 26, LAR, "V1/R1")
    dtext(cx + 66, cy + 15, VERDE, "Is entra")
    dtext(cx + 66, cy + 29, VERDE, "-> -Is")


@sized(66)
def d_rv(x, y, w, h):
    yy = y + 32
    dot(70, yy)
    dtext(54, yy - 20, C_BLACK, "VA")
    wire(70, yy, 140, yy)
    dcircle(152, yy, 11, C_WHITE, VERM)
    dtext(141, yy - 5, VERM, "+")
    dtext(157, yy - 5, VERM, "-")
    dtext(144, yy - 30, VERM, "Vs")
    res_h(163, yy, 140, "R")
    dot(303, yy)
    dtext(300, yy - 20, C_BLACK, "VB")
    arrow(200, yy + 12, 260, yy + 12, LAR)
    dtext(270, yy + 6, LAR, "I")


@sized(80)
def d_ir(x, y, w, h):
    t, b = y + 14, y + 66
    wire(120, t, 260, t)
    dot(120, t)
    dtext(100, t - 2, C_BLACK, "V")
    res_v(120, t, b - t, "R1")
    gnd(120, b)
    res_v(260, t, 30, "R")
    isrc_v(260, t + 30, b - t - 30, "Is", up=True)
    gnd(260, b)
    dline(282, t + 4, 302, t + 26, VERM)
    dline(302, t + 4, 282, t + 26, VERM)
    dtext(310, t + 4, VERM, "nao")
    dtext(310, t + 18, VERM, "entra")


@sized(70)
def d_gmat(x, y, w, h):
    yy = y + 8
    a = mat(16, yy, ["G11 G12", "G21 G22"])
    a = mat(a + 6, yy, ["V1", "V2"])
    dtext(a + 6, yy + 9, C_BLACK, "=")
    mat(a + 20, yy, ["I1", "I2"])
    dtext(16, yy + 40, CINZAE, "simbolico")
    a = mat(204, yy, ["1.7 -0.5", "-0.5 0.6"], AZUL)
    a = mat(a + 6, yy, ["V1", "V2"])
    dtext(a + 6, yy + 9, C_BLACK, "=")
    mat(a + 20, yy, ["10", "3"], VERM)
    dtext(204, yy + 40, CINZAE, "ex. P1 (S, V, A)")


@sized(84)
def d_vref(x, y, w, h):
    t, b = y + 16, y + 70
    wire(140, t, 260, t)
    vsrc_v(140, t, b - t, "Vs")
    res_v(260, t, b - t, "R")
    wire(140, b, 260, b)
    dot(140, t)
    dtext(146, t - 15, C_BLACK, "V1 = Vs")
    gnd(200, b)


def _vint(y):
    t, b = y + 36, y + 86
    wire(110, t, 179, t)
    wire(201, t, 290, t)
    dcircle(190, t, 11, C_WHITE, VERM)
    dtext(180, t - 5, VERM, "-")
    dtext(195, t - 5, VERM, "+")
    dtext(182, t - 26, VERM, "Vs")
    res_v(110, t, b - t, "R1")
    res_v(290, t, b - t, "R2")
    wire(110, b, 290, b)
    dot(110, t)
    dot(290, t)
    dtext(90, t - 18, C_BLACK, "Va")
    dtext(294, t - 18, C_BLACK, "Vb")
    gnd(200, b)
    return t, b


@sized(100)
def d_vint(x, y, w, h):
    t, b = _vint(y)
    arrow(140, t + 10, 170, t + 10, LAR)
    dtext(142, t + 14, LAR, "If")


@sized(100)
def d_super(x, y, w, h):
    t, b = _vint(y)
    dashr(80, t - 32, 320, t + 16, VERM)
    dtext(326, t - 4, VERM, "super")
    dtext(326, t + 10, VERM, "no")


N2 = [("I", (0, 1), (0, 0), "I1"), ("W", (0, 0), (1, 0)), ("R", (1, 0), (1, 1), "Ra"),
      ("R", (1, 0), (4, 0), "Rb"), ("R", (4, 0), (4, 1), "Rc"), ("W", (4, 0), (6, 0)),
      ("I", (6, 1), (6, 0), "I2"), ("W", (0, 1), (6, 1)), ("N", (1, 0), (1, 0), "1"),
      ("N", (4, 0), (4, 0), "2")]


@sized(70)
def d_2n(x, y, w, h):
    circ2(N2, 90, y + 18, 40)
    gnd(210, y + 58)


# ------------------------------------------------------------ teoria
TEORIA = [
    ("Metodo dos nos", d_p1,
     "1) Escolhe o no de referencia (massa, 0 V).\n2) Da nome V1, V2, ... aos outros nos.\n"
     "3) KCL em cada no (exceto a ref.), com as correntes pela lei de Ohm.\n4) Resolve o sistema.\n"
     "=N nos -> N-1 equacoes\nIncognitas: tensoes de no (V)."),
    ("No de referencia (massa)", d_ref,
     "Escolhe como referencia o no com MAIS ligacoes (em geral o de baixo).\n"
     "Todas as tensoes de no sao medidas em relacao a ele:\n=V1 = tensao entre o no 1 e a massa\n"
     "A tensao numa R entre 2 nos e a diferenca V1 - V2."),
    ("KCL: correntes a sair", d_kcl,
     "Soma das correntes que SAEM do no = 0.\n=R a massa: I = V1 / R1\n=R entre nos: I = (V1 - V2) / R2\n"
     "=Fonte I que ENTRA: -Is ; que SAI: +Is\nAqui: (V1 - V2)/R2 + V1/R1 - Is = 0"),
    ("Ramo R + fonte de tensao", d_rv,
     "Ramo de A para B com Vs (+ do lado A) e R em serie:\n=I = (VA - VB - Vs) / R\nSe o + estiver do lado B:\n"
     "=I = (VA - VB + Vs) / R\nO ponto entre Vs e R nao precisa de variavel."),
    ("Fonte I em serie com R", d_ir,
     "Num ramo com fonte de corrente a corrente e a da fonte, seja qual for a R em serie.\n=I do ramo = Is\n"
     "Essa R nao entra nas equacoes dos nos (so muda a tensao aos terminais da fonte)."),
    ("Forma matricial [G][V]=[I]", d_gmat,
     "So com fontes de corrente (ou depois de transformar fontes):\n=Gkk = soma das 1/R ligadas ao no k (S)\n"
     "=Gkj = - soma das 1/R entre k e j\n=Ik = soma das fontes I que ENTRAM em k (A)\n"
     "G e simetrica. Calc: 'Sistema 2x2/3x3' ou '2 nos'."),
    ("Fonte V ligada a referencia", d_vref,
     "Fonte de tensao ideal entre um no e a massa: a tensao do no fica conhecida.\n"
     "=V1 = +Vs  (+ do lado do no)\n=V1 = -Vs  (+ do lado da massa)\nNao se escreve KCL nesse no: menos 1 incognita."),
    ("Fonte V entre 2 nos: Met. 1", d_vint,
     "A corrente numa fonte de tensao ideal nao sai da lei de Ohm.\n"
     "Met. 1: poe a corrente If como incognita e faz KCL nos 2 nos (If sai de Va e entra em Vb).\n"
     "Junta a equacao da fonte:\n=Vb - Va = Vs\nMais 1 incognita (If) e mais 1 equacao."),
    ("Superno: Met. 2", d_super,
     "Junta os 2 nos e a fonte num SUPERNO (tracejado).\n"
     "KCL a todo o superno: correntes que SAEM pela fronteira = 0 (If e interna: nao entra).\n"
     "=Va/R1 + Vb/R2 + ... = 0\n=Vb - Va = Vs\nMenos equacoes que o Met. 1."),
    ("Nos principais", d_c,
     "So os nos onde se juntam 3 ou mais ramos precisam de variavel (aqui VA e VB).\n"
     "O ponto entre 2 R em serie nao e no principal: junta as R (2 + 4 = 6 Ohm).\n"
     "Ramos R + fonte escrevem-se direto: I = (VA - VB - Vs) / R."),
]


# ------------------------------------------------------------ problemas
PR = [
    ("TP9-A So fontes I", d_a,
     "I1 (sobe) da massa para o no 1; R1 no1-massa; R2 no1-no2; R3 no2-massa; R4 no2-no3; R5 no3-massa; "
     "I2 (sobe) da massa para o no 3. Simbolico: escreve as equacoes e a matriz.",
     "Metodo dos nos, convencao 'sair = +'.\nSo ha fontes de corrente -> [G][V] = [I] direto.\n"
     "Calc '3 nos em escada' resolve com numeros.",
     "=no1: (V1-V2)/R2 + V1/R1 - I1 = 0\n=no2: (V2-V1)/R2 + V2/R3 + (V2-V3)/R4 = 0\n=no3: (V3-V2)/R4 + V3/R5 - I2 = 0\n"
     "G = [1/R1+1/R2, -1/R2, 0;\n-1/R2, 1/R2+1/R3+1/R4, -1/R4;\n0, -1/R4, 1/R4+1/R5]\n[I] = [I1; 0; I2]"),
    ("TP9-B Superno", d_b,
     "Ref. em baixo. Fonte 2.75 V entre V2 (+) e V1 (V2 - V1 = 2.75). 2 Ohm V1-V3. Fonte 2 A de V1 para V3. "
     "Fonte 5 A de V2 para V3. Fonte 10 V: - em V3, + na massa (V3 = -10 V). 3 Ohm V2-massa. 2 Ohm V3-massa.",
     "Fontes de tensao ideais. A de 10 V toca na massa -> V3 = -10 V.\n"
     "A de 2.75 V esta entre 2 nos -> superno {V1, V2} (Met. 2) ou correntes If1, If2 (Met. 1).\n"
     "Calc 'Sistema 3x3': 1/2 1/3 -1/2 | -7 ; -1 1 0 | 2.75 ; 0 0 1 | -10.",
     "Met. 1:\n=1: If1 + (V1-V3)/2 + 2 = 0\n=2: -If1 + 5 + V2/3 = 0\n=3: (V3-V1)/2 - 5 + If2 - 2 + V3/2 = 0\n"
     "=4: V2 - V1 = 2.75 ; 5: V3 = -10\nMet. 2 (superno):\n=V2/3 + 5 + (V1-V3)/2 + 2 = 0\n"
     "V1 = V2 - 2.75, V3 = -10:\nV2/3 + (V2 + 7.25)/2 + 7 = 0 -> 5 V2 = -63.75\n"
     "V2 = -12.75 V\nV1 = -15.5 V\nV3 = -10 V\nIf1 = 0.75 A, If2 = 9.25 A"),
    ("TP9-C Nos principais", d_c,
     "Ref. em baixo. VA: 2 + 4 Ohm em serie a massa (6 Ohm); fonte 5 A (sobe, entra em VA) em serie com 3 Ohm; "
     "ramo VA->VB: fonte 10 V (+ do lado VA) + 2 Ohm. VB: 1 Ohm + fonte 5 V (+ em cima) a massa; "
     "fonte 3 V (- em VB, + em baixo) + 5 Ohm a massa.",
     "So 2 nos principais (VA, VB); os ramos serie escrevem-se direto.\n"
     "O 3 Ohm em serie com a fonte 5 A nao entra.\nCalc 'Sistema 2x2': 4 -3 | 60 ; -5 17 | -6.",
     "I_R2 = (VA - VB - 10)/2\nI_1 = (VB - 5)/1\nI_5 = (VB + 3)/5\n=A: VA/6 - 5 + (VA-VB-10)/2 = 0\n4 VA - 3 VB = 60\n"
     "=B: (VB-VA+10)/2 + (VB-5) + (VB+3)/5 = 0\n-5 VA + 17 VB = -6\nVA = 1002/53 = 18.906 V\nVB = 276/53 = 5.208 V"),
    ("P1 V em 5 e 10 Ohm", d_p1,
     "Fonte 10 V (+ em cima); do + sai 1 Ohm ate V1; 5 Ohm V1-massa; 2 Ohm V1-V2; 10 Ohm V2-massa; "
     "fonte 3 A (sobe) da massa para V2. Tensao nas R de 5 e 10 Ohm?",
     "Nos (2 nos). A fonte de 10 V tem R em serie -> I = (V1 - 10)/1: nao e superno.\n"
     "Calc 'Sistema 2x2' (17 -5 | 100 ; -5 6 | 30) ou '2 nos' com Ra = 5/6 (1//5) e I1 = 10 (transf. de fonte).",
     "=1: (V1-10)/1 + V1/5 + (V1-V2)/2 = 0\n17 V1 - 5 V2 = 100\n=2: (V2-V1)/2 + V2/10 - 3 = 0\n-5 V1 + 6 V2 = 30\n"
     "D = 102 - 25 = 77\nV1 = 750/77 = 9.740 V (5 Ohm)\nV2 = 1010/77 = 13.117 V (10 Ohm)"),
    ("P2 V1 e V2", d_p2,
     "Fonte 2 A de v2 para v1 (ramo de cima); 5 Ohm v1-v2; 10 Ohm v1-massa; 20 Ohm v2-massa; "
     "fonte 4 A de v2 para a massa. Determina v1 e v2.",
     "So fontes de corrente -> [G][V] = [I].\nNo 1: entra 2 A. No 2: saem 2 A e 4 A -> -6 A.\n"
     "Calc '2 nos': Ra = 10, Rb = 5, Rc = 20, I1 = 2, I2 = -6.",
     "=1: (v1-v2)/5 + v1/10 - 2 = 0\n3 v1 - 2 v2 = 20\n=2: (v2-v1)/5 + v2/20 + 2 + 4 = 0\n-4 v1 + 5 v2 = -120\n"
     "D = 15 - 8 = 7\nv1 = -20 V\nv2 = -40 V"),
    ("P3 V1, V2, I6, I10", d_p3,
     "v2 a esq., v1 a dir. Ramo v2->v1: 4 Ohm + fonte 10 V (+ do lado v2). 6 Ohm v2-massa; 10 Ohm v1-massa; "
     "fonte 5 A de v1 para a massa. Determina v1, v2 e as correntes em 6 e 10 Ohm.",
     "Nos; o ramo serie escreve-se i = (v2 - v1 - 10)/4.\n"
     "Calc 'Sistema 2x2' com incognitas (v1, v2): -3 5 | 30 ; 7 -5 | -150.",
     "=v2: v2/6 + (v2-v1-10)/4 = 0\n-3 v1 + 5 v2 = 30\n=v1: v1/10 + 5 - (v2-v1-10)/4 = 0\n7 v1 - 5 v2 = -150\n"
     "v1 = -30 V\nv2 = -12 V\nI6 = v2/6 = -2 A (2 A sobe)\nI10 = v1/10 = -3 A (3 A sobe)\nRamo 4 Ohm: 2 A de v2 para v1"),
]


# ------------------------------------------------------------ matematica
def det(A):
    if len(A) == 2:
        return A[0][0] * A[1][1] - A[0][1] * A[1][0]
    a, b, c = A[0]
    d, e, f = A[1]
    g, h, i = A[2]
    return a * e * i + b * f * g + c * d * h - c * e * g - b * d * i - a * f * h


def swap(A, b, k):
    n = len(b)
    return [[b[r] if c == k else A[r][c] for c in range(n)] for r in range(n)]


def cramer(A, b):
    """-> D, [D1..Dn], [x1..xn] (x = None se D = 0)."""
    n = len(b)
    D = det(A)
    Dk = [det(swap(A, b, k)) for k in range(n)]
    s = max([abs(v) for r in A for v in r] + [1e-300])
    return D, Dk, (None if abs(D) <= 1e-12 * s ** n else [d / D for d in Dk])


def g6(v):
    s = "%.6g" % v
    return "(" + s + ")" if v < 0 else s


def dsteps(nm, A):
    """Linhas com o calculo de um determinante 2x2 ou 3x3."""
    n = len(A)
    L = [nm + " = det de:"]
    for i in range(n):
        L.append("| " + " ".join(["%7s" % ("%.5g" % v) for v in A[i]]) + " |")
    if n == 2:
        p, q = A[0][0] * A[1][1], A[0][1] * A[1][0]
        L.append("%s = %s x %s - %s x %s" % (nm, g6(A[0][0]), g6(A[1][1]), g6(A[0][1]), g6(A[1][0])))
        L.append("%s = %s - %s = %s" % (nm, g6(p), g6(q), "%.6g" % (p - q)))
    else:
        a = A
        p = [a[0][0] * a[1][1] * a[2][2], a[0][1] * a[1][2] * a[2][0], a[0][2] * a[1][0] * a[2][1]]
        q = [a[0][2] * a[1][1] * a[2][0], a[0][1] * a[1][0] * a[2][2], a[0][0] * a[1][2] * a[2][1]]
        L.append("(+) %s + %s + %s = %s" % (g6(p[0]), g6(p[1]), g6(p[2]), "%.6g" % sum(p)))
        L.append("(-) %s + %s + %s = %s" % (g6(q[0]), g6(q[1]), g6(q[2]), "%.6g" % sum(q)))
        L.append("%s = %s - %s = %s" % (nm, g6(sum(p)), g6(sum(q)), "%.6g" % (sum(p) - sum(q))))
    return L


def cramer_steps(A, b, xs="I", un="A"):
    n = len(b)
    D, Dk, x = cramer(A, b)
    if n == 2:
        L = ["=D = a11 a22 - a12 a21"]
    else:
        L = ["=Sarrus: D = a11a22a33 + a12a23a31", "=+ a13a21a32 - a13a22a31", "=- a12a21a33 - a11a23a32"]
    L += dsteps("D", A)
    for k in range(n):
        L.append("=D%d: coluna %d trocada por [b]" % (k + 1, k + 1))
        L += dsteps("D%d" % (k + 1), swap(A, b, k))
    if x is None:
        L.append("!D = 0: sistema singular (sem solucao unica).")
        return L
    for k in range(n):
        L.append("=%s%d = D%d / D" % (xs, k + 1, k + 1))
        L.append("%s%d = %s / %s = %s" % (xs, k + 1, "%.6g" % Dk[k], "%.6g" % D, eng(x[k], un)))
    return L


def need(x):
    if None in x:
        raise ValueError("Preenche todos os campos.")


# ------------------------------------------------------------ exercicios por calculadora
# Grelhas: valores por linhas [a11, a12, b1, a21, a22, b2] (3x3: 4 por linha).
_T15P2 = ("TP15 P2 (= Aula 13 P2)", "Fonte 120 V entre a (+) e b (massa). 12.5 Ohm a-c, 15 Ohm c-b, 10 Ohm a-n, "
          "20 Ohm n-b, 5 Ohm c-n; 30 Ohm a-b. Req e I? Nos c, n (Va = 120): ")
_T10P4 = ("TP10 P4 Nos V1, V2, V3", "2 Ohm v1-v3; 5 Ohm v1-v2; fonte 10 V v2 (-) v3 (+); 6 A entra em v1; "
          "4 Ohm v2-massa; 10 Ohm v3-massa. v1, v2, v3? ")
EX2 = [ex_pr(PR, 2, ["4", "-3", "60", "-5", "17", "-6"]),
       ex_pr(PR, 3, ["17", "-5", "100", "-5", "6", "30"]),
       ex_pr(PR, 4, ["3", "-2", "20", "-4", "5", "-120"]),
       ex_pr(PR, 5, ["-3", "5", "30", "7", "-5", "-150"]),
       (_T15P2[0], _T15P2[1] + "26 Vc - 15 Vn = 720 ; -4 Vc + 7 Vn = 240 (V1 = Vc, V2 = Vn).",
        ["26", "-15", "720", "-4", "7", "240"]),
       (_T10P4[0], _T10P4[1] + "Superno, v3 = v2 + 10: 7 v1 - 7 v2 = 110 ; -14 v1 + 21 v2 = -120.",
        ["7", "-7", "110", "-14", "21", "-120"])]
EX3 = [ex_pr(PR, 1, ["1/2", "1/3", "-1/2", "-7", "-1", "1", "0", "2.75", "0", "0", "1", "-10"]),
       (_T10P4[0], _T10P4[1] + "KCL em v1, superno e v3 - v2 = 10.",
        ["7", "-2", "-5", "60", "-14", "9", "12", "0", "0", "-1", "1", "10"]),
       ("TP15 P3 (= Aula 13 P3)", "Nos A (massa), B, C, D. 1 Ohm B-C; 6 V (+ B) + 0.8 Ohm B-D; 11 V (+ D) + 1 Ohm D-C; "
        "8 V (+ A) + 0.4 Ohm A-D; 3 Ohm A-B; 2 Ohm A-C. VB, VC, VD e I no 3 Ohm?",
        ["31", "-12", "-15", "90", "5", "4", "-19", "66", "2", "-5", "2", "22"]),
       ("TP15 P4 (= Aula 13 P4)", "12 V (+ em cima) + 3 Ohm ate V1; 6 Ohm V1-massa; 2 Ohm V1-V2; 2 A entra em V2; "
        "4 Ohm V2-V3; 8 Ohm V3-massa. Vth = V3 (x6, x4, x8):\n=6V1 - 3V2 = 24\n=-2V1 + 3V2 - V3 = 8\n=-2V2 + 3V3 = 0",
        ["6", "-3", "0", "24", "-2", "3", "-1", "8", "0", "-2", "3", "0"])]
EXN = [ex_pr(PR, 4, ["10", "5", "20", "2", "-6"]),
       (PR[3][0], PR[3][2] + "\n10 V + 1 Ohm -> 10 A // 1 Ohm; Ra = 1 // 5.", ["1/(1+1/5)", "2", "10", "10", "3"]),
       (_T15P2[0], _T15P2[1] + "fontes -> 9.6 A // 12.5 em c, 12 A // 10 em n.",
        ["1/(1/12.5+1/15)", "5", "1/(1/10+1/20)", "120/12.5", "120/10"])]


# ------------------------------------------------------------ formulario de matriz
def msolve(vals, n, xs="I", un="A"):
    """vals: lista plana por linhas [a11..a1n, b1, a21.., b2, ...] -> passos de Cramer."""
    M = [[val(s) if s.strip() else 0.0 for s in vals[i * (n + 1):(i + 1) * (n + 1)]] for i in range(n)]
    return cramer_steps([w[:n] for w in M], [w[n] for w in M], xs, un)


def matform(tit, n, xs="I", un="A", bn="V", ex=None):
    """Grelha n x (n+1) para [A | b]. Setas movem, vazio = 0, EXE resolve por Cramer.
    ex: (titulo, enunciado, valores) com valores na ordem de msolve.
    SHIFT+<> muda de exercicio, SHIFT+^v le o enunciado, OPTN preenche."""
    v = [[""] * (n + 1) for i in range(n)]
    r = c = ei = eoff = nl = 0
    cw = (DWIDTH - 16) // (n + 1)
    while True:
        dclear(C_WHITE)
        head(tit, "[A|b]")
        y0 = TOP + 6
        if ex:
            y0, nl = exbox(TOP + 3, ex, ei, eoff, True)
        for j in range(n + 1):
            dtext(12 + j * cw, y0, VERM if j == n else CINZAE, "b (%s)" % bn if j == n else "%s%d" % (xs, j + 1))
        for i in range(n):
            yy = y0 + 14 + i * 20
            for j in range(n + 1):
                xx = 8 + j * cw
                s = i == r and j == c
                drect_border(xx, yy, xx + cw - 8, yy + 16, AZULC if s else C_WHITE, 1, AZUL if s else CINZA)
                t = v[i][j] + ("_" if s else "")
                dtext(xx + 3, yy + 3, C_BLACK, t[-((cw - 14) // CW):])
        xb = 8 + n * cw - 4
        dline(xb, y0 + 12, xb, y0 + 16 + n * 20, VERM)
        yy = y0 + 20 + n * 20
        eq = " + ".join(["a%d%d %s%d" % (r + 1, j + 1, xs, j + 1) for j in range(n)]) + " = b%d" % (r + 1)
        dtext(8, yy, AZUL, "Eq.%d: %s" % (r + 1, eq))
        dtext(8, yy + 14, CINZAE, "Vazio = 0. SHIFT+^v le o enunciado." if ex else "Campo vazio = 0. Linha i = equacao i.")
        foot("<>^v mover SHIFT+<> exerc. OPTN dados EXE" if ex else "<>^v mover  F1-F5 atalhos  F6 teoria  EXE")
        dupdate()
        k, sh = key()
        d = keycode_digit(k)
        if k == KEY_EXIT:
            return
        elif ex and sh and k in (KEY_LEFT, KEY_RIGHT):
            ei, eoff = (ei + (1 if k == KEY_RIGHT else -1)) % len(ex), 0
        elif ex and sh and k == KEY_UP:
            eoff = max(0, eoff - 1)
        elif ex and sh and k == KEY_DOWN:
            eoff = min(max(0, nl - EXL), eoff + 1)
        elif ex and k == KEY_OPTN and ex[ei][2]:
            w = ex[ei][2]
            v = [[w[i * (n + 1) + j] if i * (n + 1) + j < len(w) else "" for j in range(n + 1)] for i in range(n)]
        elif k == KEY_UP:
            r = (r - 1) % n
        elif k == KEY_DOWN:
            r = (r + 1) % n
        elif k == KEY_LEFT:
            c = (c - 1) % (n + 1)
        elif k == KEY_RIGHT:
            c = (c + 1) % (n + 1)
        elif k == KEY_DEL:
            v[r][c] = v[r][c][:-1]
        elif k == KEY_ACON:
            v[r][c] = ""
        elif d >= 0:
            v[r][c] += str(d)
        elif k in _PRE and _PRE[k] is None:
            cel.ajuda(tit, [], ex)
        elif k in _PRE:
            v[r][c] += _PRE[k]
        elif k in _CH:
            v[r][c] += _CH[k]
        elif k == KEY_EXE:
            try:
                L = msolve([s for w in v for s in w], n, xs, un)
            except Exception as e:
                L = ["!Dados invalidos.", str(e)]
            pages(tit, [("Cramer com passos", None, "\n".join(L))])


def inv(R):
    return 0.0 if R is None else 1.0 / R


def g2nos(Ra, Rb, Rc):
    ga, gb, gc = inv(Ra), inv(Rb), inv(Rc)
    return [[ga + gb, -gb], [-gb, gb + gc]]


def c_2nos(x):
    Ra, Rb, Rc, I1, I2 = x
    if Ra is None and Rb is None and Rc is None:
        raise ValueError("Indica pelo menos uma R.")
    I1, I2 = I1 or 0.0, I2 or 0.0
    G = g2nos(Ra, Rb, Rc)
    L = ["=G11 = 1/Ra + 1/Rb", "G11 = %s + %s = %s S" % (g6(inv(Ra)), g6(inv(Rb)), g6(G[0][0])),
         "=G22 = 1/Rb + 1/Rc", "G22 = %s + %s = %s S" % (g6(inv(Rb)), g6(inv(Rc)), g6(G[1][1])),
         "=G12 = G21 = -1/Rb = %.6g S" % G[0][1],
         "=I = fontes que ENTRAM: [%s ; %s] A" % (g6(I1), g6(I2))]
    return L + cramer_steps(G, [I1, I2], "V", "V")


def escada(R1, R2, R3, R4, R5):
    a, b, c, d, e = 1.0 / R1, 1.0 / R2, 1.0 / R3, 1.0 / R4, 1.0 / R5
    return [[a + b, -b, 0.0], [-b, b + c + d, -d], [0.0, -d, d + e]]


def c_escada(x):
    need(x)
    R1, R2, R3, R4, R5, I1, I2 = x
    G = escada(R1, R2, R3, R4, R5)
    L = ["=G11 = 1/R1 + 1/R2 = %s S" % g6(G[0][0]), "=G22 = 1/R2 + 1/R3 + 1/R4 = %s S" % g6(G[1][1]),
         "=G33 = 1/R4 + 1/R5 = %s S" % g6(G[2][2]), "=G12 = -1/R2 = %.6g S" % G[0][1],
         "=G23 = -1/R4 = %.6g S" % G[1][2], "G13 = 0 (sem R entre 1 e 3)",
         "=[I] = [I1 ; 0 ; I2] = [%s ; 0 ; %s] A" % (g6(I1), g6(I2))]
    return L + cramer_steps(G, [I1, 0.0, I2], "V", "V")


CALC = [
    ("Sistema 2x2 [G][V]=[I]", lambda: matform("Sistema 2x2 [G][V]=[I]", 2, "V", "V", "A", EX2)),
    ("Sistema 3x3 [G][V]=[I]", lambda: matform("Sistema 3x3 [G][V]=[I]", 3, "V", "V", "A", EX3)),
    ("2 nos (R e fontes I)", lambda: form("2 nos (R e fontes I)",
                                          [("Ra", "Ohm", "no 1 -> massa (vazio = nao ha)"),
                                           ("Rb", "Ohm", "entre o no 1 e o no 2"),
                                           ("Rc", "Ohm", "no 2 -> massa (vazio = nao ha)"),
                                           ("I1", "A", "fonte que ENTRA no no 1 (sai: -)"),
                                           ("I2", "A", "fonte que ENTRA no no 2 (sai: -)")], c_2nos, d_2n, EXN)),
    ("3 nos em escada (TP9-A)", lambda: form("3 nos em escada (TP9-A)",
                                             [("R1", "Ohm", "no 1 -> massa"), ("R2", "Ohm", "no 1 - no 2"),
                                              ("R3", "Ohm", "no 2 -> massa"), ("R4", "Ohm", "no 2 - no 3"),
                                              ("R5", "Ohm", "no 3 -> massa"), ("I1", "A", "entra no no 1"),
                                              ("I2", "A", "entra no no 3")], c_escada, None, [ex_pr(PR, 0)])),
]


AJUDA = {
    "Sistema 2x2 [G][V]=[I]": ((5, 0),
        "1. Escreve as equacoes dos nos na forma [G][V] = [I], uma linha por no (sem o de referencia).\n"
        "2. Na grelha: colunas a = coeficientes de V1, V2...; coluna b = correntes de fontes que ENTRAM no no.\n"
        "3. Diagonal: soma das condutancias (1/R) ligadas ao no. Fora: menos 1/R entre os dois nos.\n"
        "4. Setas para mudar de casa; EXE resolve pela regra de Cramer."),
    "Sistema 3x3 [G][V]=[I]": ((5, 0),
        "1. Escreve as equacoes dos nos na forma [G][V] = [I], uma linha por no (sem o de referencia).\n"
        "2. Na grelha: colunas a = coeficientes de V1, V2...; coluna b = correntes de fontes que ENTRAM no no.\n"
        "3. Diagonal: soma das condutancias (1/R) ligadas ao no. Fora: menos 1/R entre os dois nos.\n"
        "4. Setas para mudar de casa; EXE resolve pela regra de Cramer."),
    "2 nos (R e fontes I)": ((0, 2, 5),
        "Dois nos alem da massa, com resistencias e fontes de corrente.\n"
        "1. Ra: do no 1 a massa; Rb: entre os nos 1 e 2; Rc: do no 2 a massa (vazio = nao ha).\n"
        "2. I1 e I2: fontes que ENTRAM em cada no (se saem, com -).\n"
        "3. EXE: monta [G][V] = [I] e da V1 e V2."),
    "3 nos em escada (TP9-A)": ((0, 5),
        "Tres nos em escada: R1, R3, R5 de cada no a massa; R2 entre 1 e 2; R4 entre 2 e 3.\n"
        "1. Escreve R1 a R5.\n"
        "2. Escreve as fontes que entram no no 1 (I1) e no no 3 (I2).\n"
        "3. EXE: monta [G][V] = [I] 3x3 e da V1, V2 e V3."),
}


def main():
    chapter("TP9 Metodo dos nos", TEORIA, PR, CALC, AJUDA)


if __name__ == "__main__":
    main()
