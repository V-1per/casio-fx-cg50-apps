# c10: TP10 Nos vs malhas, sobreposicao, transformacao de fontes, Thevenin/Norton.
from gint import *
from cel import *
from celdraw import *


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


def g6(v):
    s = "%.6g" % v
    return "(" + s + ")" if v < 0 else s


# ------------------------------------------------------------ circuitos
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
P4 = [("I", (0, 2), (0, 1), "6A"), ("R", (0, 1), (2, 1), "5"), ("R", (2, 1), (2, 2), "4"),
      ("V", (2, 1), (4, 1), "10V"), ("R", (4, 1), (4, 2), "10"), ("W", (0, 1), (0, 0)),
      ("R", (0, 0), (4, 0), "2"), ("W", (4, 0), (4, 1)), ("W", (0, 2), (4, 2)),
      ("N", (0, 1), (0, 1), "v1"), ("N", (2, 1), (2, 1), "v2"), ("N", (4, 1), (4, 1), "v3")]
SB = [("V", (0, 1), (0, 0), "3V"), ("R", (0, 0), (2, 0), "6"), ("R", (2, 0), (2, 1), "9"),
      ("W", (2, 0), (4, 0)), ("I", (4, 0), (4, 1), "2A"), ("W", (0, 1), (4, 1)), ("N", (2, 0), (2, 0), "X")]
TH = [("V", (0, 1), (0, 0), "32V"), ("R", (0, 0), (2, 0), "4"), ("R", (2, 0), (2, 1), "12"),
      ("W", (2, 0), (4, 0)), ("I", (4, 1), (4, 0), "2A"), ("R", (4, 0), (5, 0), "1"),
      ("W", (5, 0), (6, 0)), ("R", (6, 0), (6, 1), "RL"), ("W", (0, 1), (6, 1)),
      ("T", (5, 0), (5, 0), "a"), ("T", (5, 1), (5, 1), "b"), ("N", (2, 0), (2, 0), "X")]
# mini circuito da sobreposicao (g = 40)
SM = [("R", (0, 0), (1, 0), "6"), ("R", (1, 0), (1, 1), "9"), ("W", (1, 0), (2, 0)), ("W", (0, 1), (2, 1))]


@sized(136)
def d_b(x, y, w, h):
    circ2(B9, 24, y + 26, 12)
    gnd(204, y + 122)


@sized(118)
def d_c(x, y, w, h):
    circ2(C9, 44, y + 26, 40)
    gnd(204, y + 106)


@sized(130)
def d_p4(x, y, w, h):
    ox, oy = 110, y + 20
    circ2(P4, ox, oy, 48)
    gnd(ox + 96, oy + 96)
    dashr(ox + 84, oy + 17, ox + 218, oy + 64, VERM)
    dtext(ox + 226, oy + 34, VERM, "superno")


@sized(84)
def d_sb(x, y, w, h):
    ox, oy = 110, y + 18
    circ2(SB, ox, oy, 48)
    arrow(ox + 126, oy + 12, ox + 126, oy + 36, LAR)
    dtext(ox + 132, oy + 18, LAR, "ix")
    gnd(ox + 144, oy + 48)


@sized(84)
def d_th1(x, y, w, h):
    circ2(TH, 60, y + 18, 48)
    gnd(180, y + 66)


@sized(84)
def d_sob(x, y, w, h):
    oy, g = y + 18, 36
    for k, ox in ((0, 34), (1, 172), (2, 292)):
        circ(SM, ox, oy, g)
        if k < 2:
            vsrc_v(ox, oy, g, "3V")
        else:
            for d in (-1, 0, 1):
                dline(ox + d, oy, ox + d, oy + g, LAR)
        if k != 1:
            isrc_v(ox + 2 * g, oy, g, "", up=False)
        else:
            wire(ox + 2 * g, oy, ox + 2 * g, oy + 11)
            wire(ox + 2 * g, oy + 25, ox + 2 * g, oy + g)
            dcircle(ox + 2 * g, oy + 11, 2, C_WHITE, VERDE)
            dcircle(ox + 2 * g, oy + 25, 2, C_WHITE, VERDE)
    dtext(124, oy + 12, C_BLACK, "=")
    dtext(264, oy + 12, C_BLACK, "+")
    dtext(6, oy + 48, CINZAE, "2 fontes: ix")
    dtext(150, oy + 48, AZUL, "so 3V: ix'")
    dtext(284, oy + 48, AZUL, "so 2A: ix''")


@sized(76)
def d_anul(x, y, w, h):
    t, b = y + 14, y + 60
    vsrc_v(40, t, b - t, "V")
    arrow(64, y + 37, 96, y + 37)
    for d in (-1, 0, 1):
        dline(120 + d, t, 120 + d, b, LAR)
    dtext(128, y + 24, LAR, "curto")
    dtext(128, y + 38, LAR, "(fio)")
    isrc_v(250, t, b - t, "I")
    arrow(274, y + 37, 306, y + 37)
    wire(330, t, 330, y + 30)
    wire(330, y + 44, 330, b)
    dcircle(330, y + 30, 2, C_WHITE, LAR)
    dcircle(330, y + 44, 2, C_WHITE, LAR)
    dtext(340, y + 24, LAR, "aberto")
    dtext(340, y + 38, LAR, "(nada)")


def _tf(y, nv, nr, ni, nr2):
    t, b = y + 20, y + 70
    vsrc_v(50, t, b - t, nv)
    res_h(50, t, 90, nr)
    wire(50, b, 140, b)
    term(143, t, "a")
    term(143, b, "b")
    label(198, y + 44, "<=>", C_BLACK)
    isrc_v(250, t, b - t, ni)
    wire(250, t, 340, t)
    wire(250, b, 340, b)
    res_v(300, t, b - t, nr2)
    term(343, t, "a")
    term(343, b, "b")


@sized(84)
def d_tf(x, y, w, h):
    _tf(y, "Vs", "R", "Is", "R")


@sized(84)
def d_tn(x, y, w, h):
    _tf(y, "Vth", "Rth", "IN", "RN")


def _rede(y, t2="(fontes + R)"):
    drect_border(12, y + 14, 120, y + 72, AZULC, 1, AZUL)
    dtext(20, y + 26, AZUL, "rede")
    dtext(20, y + 40, AZUL, "linear")
    dtext(16, y + 54, CINZAE, t2[:13])
    wire(120, y + 20, 140, y + 20)
    wire(120, y + 66, 140, y + 66)
    term(143, y + 20, "a")
    term(143, y + 66, "b")


@sized(84)
def d_th(x, y, w, h):
    t, b = y + 20, y + 66
    _rede(y)
    label(170, y + 44, "=", C_BLACK)
    vsrc_v(210, t, b - t, "")
    dtext(168, t + 18, VERM, "Vth")
    res_h(210, t, 80, "Rth")
    wire(210, b, 290, b)
    term(293, t, "a")
    term(293, b, "b")
    wire(296, t, 350, t)
    wire(296, b, 350, b)
    res_v(350, t, b - t, "RL")


@sized(84)
def d_no(x, y, w, h):
    t, b = y + 20, y + 66
    _rede(y)
    label(170, y + 44, "=", C_BLACK)
    isrc_v(210, t, b - t, "")
    dtext(176, t + 18, VERDE, "IN")
    wire(210, t, 290, t)
    wire(210, b, 290, b)
    res_v(250, t, b - t, "RN")
    term(293, t, "a")
    term(293, b, "b")
    wire(296, t, 350, t)
    wire(296, b, 350, b)
    res_v(350, t, b - t, "RL")


@sized(84)
def d_rth(x, y, w, h):
    _rede(y, "")
    dtext(30, y + 54, CINZAE, "aberto")
    dtext(160, y + 30, VERM, "+")
    dtext(160, y + 56, VERM, "-")
    dtext(172, y + 43, VERM, "Voc")
    drect_border(220, y + 14, 330, y + 72, CINZA, 1, CINZAE)
    dtext(226, y + 26, C_BLACK, "fontes")
    dtext(226, y + 40, C_BLACK, "anuladas")
    dtext(226, y + 54, CINZAE, "V=fio I=nada")
    wire(330, y + 20, 350, y + 20)
    wire(330, y + 66, 350, y + 66)
    term(353, y + 20, "a")
    term(353, y + 66, "b")
    arrow(390, y + 43, 362, y + 43, AZUL)
    dtext(356, y + 2, AZUL, "Req")


@sized(88)
def d_pmax(x, y, w, h):
    x0, y0, W, H = 60, y + 76, 280, 64
    arrow(x0, y0, x0 + W + 10, y0, C_BLACK)
    arrow(x0, y0, x0, y0 - H - 8, C_BLACK)
    dtext(x0 + W - 4, y0 - 14, C_BLACK, "RL")
    dtext(x0 - 24, y0 - H - 8, C_BLACK, "P")
    px, py = x0, y0
    for i in range(1, 57):
        r = 4.0 * i / 56          # RL / Rth de 0 a 4
        qx, qy = x0 + W * i // 56, y0 - int(H * 4 * r / (1 + r) ** 2)
        dline(px, py, qx, qy, VERM)
        px, py = qx, qy
    xm = x0 + W // 4
    for yy in range(y0 - H, y0, 6):
        dline(xm, yy, xm, yy + 3, AZUL)
    dtext(xm - 28, y0 + 2, AZUL, "RL=Rth")
    dtext(xm + 8, y0 - H + 12, AZUL, "Pmax")


@sized(66)
def d_qual(x, y, w, h):
    for x1, t, a, b, c in ((8, "NOS", "N-1 equacoes", "fonte V entre", "nos: superno"),
                           (204, "MALHAS", "1 eq. por malha", "fonte I comum:", "supermalha")):
        drect_border(x1, y + 6, x1 + 184, y + 62, AZULC, 1, AZUL)
        dtext(x1 + 6, y + 9, AZUL, t)
        dtext(x1 + 6, y + 23, C_BLACK, a)
        dtext(x1 + 6, y + 37, CINZAE, b)
        dtext(x1 + 6, y + 49, CINZAE, c)


# ------------------------------------------------------------ teoria
TEORIA = [
    ("Nos ou malhas?", d_qual,
     "Escolhe o metodo com MENOS equacoes:\n=nos: N - 1 ; malhas: n de malhas elementares\n"
     "Ha fontes V entre nos (supernos)? -> nos fica mais simples.\n"
     "Ha fontes I partilhadas (supermalhas)? -> malhas fica mais simples.\n"
     "So queres uma parte do circuito? -> usa o metodo que la chega mais depressa."),
    ("Sobreposicao: a ideia", d_sob,
     "So para circuitos LINEARES.\nResposta total = soma das respostas de cada fonte independente sozinha:\n"
     "=ix = ix' + ix'' + ...\nCada parcial com o seu SINAL (mesmo sentido de referencia).\n"
     "Calc: 'Sobreposicao (soma)'."),
    ("Anular uma fonte", d_anul,
     "Para deixar so uma fonte, anula as outras:\n=Fonte V -> CURTO (fio, 0 V)\n=Fonte I -> ABERTO (tira-a, 0 A)\n"
     "As R internas ficam no circuito.\nFontes DEPENDENTES nunca se anulam."),
    ("Sobreposicao e potencia", None,
     "!A potencia NAO se sobrepoe: P = R I^2 nao e linear.\n"
     "Soma primeiro as correntes (ou tensoes) e so depois calcula P:\n=P = R x (I' + I'')^2\n"
     "e nao R I'^2 + R I''^2.\nEx. P1: ix = 0.2 - 0.8 = -0.6 A -> P(9 Ohm) = 9 x 0.36 = 3.24 W."),
    ("Transformacao de fontes", d_tf,
     "Vs em serie com R <-> Is em paralelo com a MESMA R:\n=Is = Vs / R   (A)\n=Vs = R x Is   (V)\n"
     "A seta de Is aponta para o terminal + de Vs.\nUtil para juntar fontes e simplificar antes de nos/malhas.\n"
     "Calc: 'Transformacao de fontes'."),
    ("Equivalente de Thevenin", d_th,
     "Qualquer rede linear vista de 2 terminais a-b = Vth em serie com Rth.\n"
     "=IL = Vth / (Rth + RL)\n=VL = Vth x RL / (Rth + RL)\n"
     "Util quando a carga RL varia: nao e preciso reanalisar o circuito todo."),
    ("Calcular Vth e Rth", d_rth,
     "1) Retira a carga.\n=2) Vth = Voc = Vab em ABERTO\n(divisor, nos, malhas, transf. de fontes).\n"
     "=3) Rth = Req vista de a-b com as fontes anuladas\n(V -> curto, I -> aberto) (Ohm).\n"
     "4) Volta a por a carga: IL, VL."),
    ("Equivalente de Norton", d_no,
     "A mesma rede = IN em paralelo com RN.\n=IN = Isc  (corrente de CURTO-circuito a-b) (A)\n"
     "=RN = Rth = Voc / Isc\n=IL = IN x RN / (RN + RL) ; VL = IL x RL"),
    ("Thevenin <-> Norton", d_tn,
     "E uma transformacao de fontes:\n=IN = Vth / Rth\n=Vth = RN x IN\n=Rth = RN = Vth / IN\n"
     "Sabendo 2 dos 3 (Vth, IN, Rth) tens o 3o.\nCalc: 'Thevenin / Norton + RL'."),
    ("Maxima transferencia de potencia", d_pmax,
     "A carga recebe a maior potencia quando:\n=RL = Rth\n=Pmax = Vth^2 / (4 Rth)\n"
     "Nesse caso metade da potencia fica em Rth (rendimento 50 %)."),
]


# ------------------------------------------------------------ problemas
PR = [
    ("Superno (=TP9-B)", d_b,
     "Igual ao TP9-B: fonte 2.75 V (V2 - V1 = 2.75), 2 Ohm V1-V3, 2 A de V1 para V3, 5 A de V2 para V3, "
     "V3 = -10 V (fonte 10 V, + na massa), 3 Ohm V2-massa, 2 Ohm V3-massa.",
     "Superno {V1, V2, fonte 2.75 V}; a fonte de 10 V a massa fixa V3.\n"
     "Nos e melhor que malhas aqui: as fontes V viram equacoes simples.\n"
     "Calc 'Sistema 3x3' do TP9 (c09): 1/2 1/3 -1/2 | -7 ; -1 1 0 | 2.75 ; 0 0 1 | -10.",
     "=V2/3 + 5 + (V1-V3)/2 + 2 = 0\n=V2 - V1 = 2.75\n=V3 = -10\nV1 = -15.5 V\nV2 = -12.75 V\nV3 = -10 V"),
    ("Nos principais (=TP9-C)", d_c,
     "Igual ao TP9-C: VA com 2 + 4 Ohm a massa, fonte 5 A (entra em VA) em serie com 3 Ohm, "
     "ramo VA->VB com 10 V (+ do lado VA) + 2 Ohm; VB com 1 Ohm + 5 V e 3 V + 5 Ohm a massa.",
     "So nos principais VA, VB; ramos R + fonte escritos direto.\nCalc 'Sistema 2x2' do TP9 (c09): 4 -3 | 60 ; -5 17 | -6.",
     "=VA/6 - 5 + (VA-VB-10)/2 = 0\n=(VB-VA+10)/2 + (VB-5)/1 + (VB+3)/5 = 0\nVA = 18.906 V\nVB = 5.208 V"),
    ("P4 Nos V1, V2, V3", d_p4,
     "2 Ohm v1-v3 (topo); 5 Ohm v1-v2; fonte 10 V entre v2 (-) e v3 (+); fonte 6 A (sobe) da massa para v1; "
     "4 Ohm v2-massa; 10 Ohm v3-massa. Determina v1, v2, v3.",
     "Nos com SUPERNO {v2, v3}, porque a fonte de 10 V nao toca na referencia.\n"
     "KCL em v1 e no superno + equacao da fonte v3 - v2 = 10.\nCalc 'Sistema 3x3' do TP9 (c09).",
     "=v1: (v1-v3)/2 + (v1-v2)/5 - 6 = 0\n7 v1 - 2 v2 - 5 v3 = 60\n"
     "=superno: (v2-v1)/5 + v2/4 + (v3-v1)/2 + v3/10 = 0\n-14 v1 + 9 v2 + 12 v3 = 0\n"
     "=v3 = v2 + 10\n7 v1 - 7 v2 = 110 ; -14 v1 + 21 v2 = -120\n7 v2 = 100\n"
     "v1 = 30 V\nv2 = 100/7 = 14.286 V\nv3 = 170/7 = 24.286 V"),
    ("P1 Sobreposicao", d_sb,
     "Fonte 3 V (+ em cima) a esq.; 6 Ohm no topo ate X; 9 Ohm X-massa (ix desce); fonte 2 A de X para a massa. "
     "Calcula ix por sobreposicao e verifica.",
     "Sobreposicao: cada fonte sozinha (I aberta, V em curto) e depois soma com sinal.\n"
     "So 3 V: divisor/serie. So 2 A: divisor de corrente.\nCalc 'Divisor / serie / paralelo' e 'Sobreposicao (soma)'. "
     "Verifica pelo metodo dos nos.",
     "=So 3 V (2 A aberta): ix' = 3 / (6 + 9)\nix' = 0.2 A\n=So 2 A (3 V curto): ix'' = -2 x 6 / (6 + 9)\n"
     "ix'' = -0.8 A (so com a fonte 2 A, a corrente sobe no 9 Ohm)\n=ix = ix' + ix''\n"
     "ix = 0.2 - 0.8 = -0.6 A (0.6 A sobe no 9 Ohm)\nVerificacao (nos):\n=(Vx - 3)/6 + Vx/9 + 2 = 0\n"
     "Vx = -5.4 V -> ix = Vx / 9 = -0.6 A"),
    ("P1 Thevenin", d_th1,
     "Fonte 32 V (+ em cima); 4 Ohm ate X; 12 Ohm X-massa; fonte 2 A (sobe) da massa para X; 1 Ohm de X ate a; "
     "b = massa; carga RL variavel. Equivalente de Thevenin a esq. de a-b? IL para RL = 6, 16, 36 Ohm?",
     "Carga variavel -> Thevenin.\nRth com fontes anuladas (32 V curto, 2 A aberto).\n"
     "Vth em aberto: no 1 Ohm nao passa corrente, Vth = Vx (nos em X).\nCalc 'Thevenin / Norton + RL' para IL.",
     "=Rth = (4 // 12) + 1\nRth = 3 + 1 = 4 Ohm\n=(Vx - 32)/4 + Vx/12 - 2 = 0\n4 Vx = 120 -> Vx = 30 V\nVth = 30 V\n"
     "=IL = Vth / (Rth + RL) = 30 / (4 + RL)\nRL = 6 -> IL = 3 A\nRL = 16 -> IL = 1.5 A\nRL = 36 -> IL = 0.75 A"),
]


# ------------------------------------------------------------ calculadoras
def tf(k, x, R):
    # k=1: Vs serie R -> Is ; k=2: Is paralelo R -> Vs
    return x / R if k == 1 else x * R


def c_tf(x):
    Vs, Is, R = x
    if [Vs, Is, R].count(None) != 1:
        raise ValueError("Preenche 2 dos 3 campos.")
    if Is is None:
        L = ["Vs em serie com R -> Is em paralelo com R", "=Is = Vs / R",
             "Is = %s / %s = %s" % (f4(Vs), f4(R), eng(tf(1, Vs, R), "A"))]
    elif Vs is None:
        L = ["Is em paralelo com R -> Vs em serie com R", "=Vs = R x Is",
             "Vs = %s x %s = %s" % (f4(R), f4(Is), eng(tf(2, Is, R), "V"))]
    else:
        L = ["=R = Vs / Is", "R = %s / %s = %s" % (f4(Vs), f4(Is), eng(Vs / Is, "Ohm"))]
    return L + ["A R e a mesma nos 2 circuitos.", "A seta de Is aponta para o + de Vs."]


def thev(V, I, R):
    # 2 de 3 (Vth, IN, Rth) -> os 3
    if V is None:
        V = I * R
    elif I is None:
        I = V / R
    elif R is None:
        R = V / I
    return V, I, R


def load(V, R, RL):
    IL = V / (R + RL)
    return IL, IL * RL, IL * IL * RL


def c_thev(x):
    V, I, R, RL = x
    if [V, I, R].count(None) > 1:
        raise ValueError("Preciso de 2 dos 3: Vth, IN, Rth.")
    L = []
    if V is None:
        L += ["=Vth = RN x IN", "Vth = %s x %s" % (f4(R), f4(I))]
    elif I is None:
        L += ["=IN = Vth / Rth", "IN = %s / %s" % (f4(V), f4(R))]
    elif R is None:
        L += ["=Rth = Vth / IN", "Rth = %s / %s" % (f4(V), f4(I))]
    V, I, R = thev(V, I, R)
    L += ["Vth = " + eng(V, "V"), "IN = " + eng(I, "A"), "Rth = RN = " + eng(R, "Ohm")]
    if R > 0:
        L += ["=Pmax (RL = Rth) = Vth^2 / (4 Rth)",
              "Pmax = %s^2 / (4 x %s) = %s" % (f4(V), f4(R), eng(V * V / (4 * R), "W"))]
    if RL is not None:
        IL, VL, PL = load(V, R, RL)
        L += ["=IL = Vth / (Rth + RL)", "IL = %s / (%s + %s) = %s" % (f4(V), f4(R), f4(RL), eng(IL, "A")),
              "=VL = IL x RL", "VL = %s x %s = %s" % (f4(IL), f4(RL), eng(VL, "V")),
              "=PL = IL^2 x RL", "PL = " + eng(PL, "W")]
    return L


def c_sup(x):
    p = [v for v in x[:4] if v is not None]
    R = x[4]
    if not p:
        raise ValueError("Indica pelo menos uma parcial.")
    t = sum(p)
    L = ["=Total = soma das parciais (com sinal)", "Total = " + " + ".join([g6(v) for v in p]),
         "Total = %s" % ("%.6g" % t)]
    if R is not None:
        L += ["=P = R x Total^2", "P = %s x %s^2 = %s" % (f4(R), g6(t), eng(R * t * t, "W")),
              "!Errado: R x (soma dos quadrados) = " + eng(R * sum([v * v for v in p]), "W"),
              "(a potencia nao se sobrepoe)"]
    return L


def div(x, R1, R2):
    # divisor de tensao (V1,V2) ; de corrente: (I1,I2)=(V2,V1) trocados
    return x * R1 / (R1 + R2), x * R2 / (R1 + R2)


def c_div(x):
    R1, R2, Vt, It = x
    if R1 is None or R2 is None:
        raise ValueError("R1 e R2 sao obrigatorias.")
    L = ["=Serie: R1 + R2 = " + eng(R1 + R2, "Ohm"), "=Paralelo: R1 R2 / (R1 + R2) = " + eng(R1 * R2 / (R1 + R2), "Ohm")]
    if Vt is not None:
        v = div(Vt, R1, R2)
        L += ["Divisor de tensao (serie):", "=V1 = Vt x R1 / (R1 + R2)",
              "V1 = %s x %s / %s = %s" % (f4(Vt), f4(R1), f4(R1 + R2), eng(v[0], "V")),
              "=V2 = Vt x R2 / (R1 + R2)", "V2 = %s x %s / %s = %s" % (f4(Vt), f4(R2), f4(R1 + R2), eng(v[1], "V"))]
    if It is not None:
        i = div(It, R1, R2)
        L += ["Divisor de corrente (paralelo):", "=I1 = It x R2 / (R1 + R2)",
              "I1 = %s x %s / %s = %s" % (f4(It), f4(R2), f4(R1 + R2), eng(i[1], "A")),
              "=I2 = It x R1 / (R1 + R2)", "I2 = %s x %s / %s = %s" % (f4(It), f4(R1), f4(R1 + R2), eng(i[0], "A"))]
    return L


@sized(56)
def d_tfs(x, y, w, h):
    t, b = y + 8, y + 50
    vsrc_v(60, t, b - t, "Vs")
    res_h(60, t, 70, "R")
    wire(60, b, 130, b)
    label(198, y + 30, "<=>", C_BLACK)
    isrc_v(260, t, b - t, "Is")
    wire(260, t, 320, t)
    wire(260, b, 320, b)
    res_v(320, t, b - t, "R")


# ------------------------------------------------------------ exercicios por calculadora
_P4 = ("TP15 P4 (= Aula 13 P4)", "12 V (+ em cima) + 3 Ohm ate X; 6 Ohm X-massa; 2 Ohm X-Y; 2 A entra em Y; "
       "4 Ohm Y-Z; 8 Ohm Z-massa. Thevenin em Vo (Z-massa). ")
_P5 = ("TP15 P5 (= Aula 13 P5)", "2 A (entra em T) // 4 Ohm + 12 V (+ em cima) entre T e Bt; 8 Ohm T-a; "
       "8 Ohm Bt-b; 5 Ohm a-b. Norton em a-b. ")
_T12 = ("TP12 P3 Vx por Thevenin", "30 V (+ em cima); 12 Ohm ate X; 6 Ohm X-massa; 4 Ohm X-A; carga 2 Ohm A-B "
        "(Vx); B = massa. Vx por Thevenin. ")
_T12b = ("TP12 P1 Norton RL=1.5", "12 V (+ em cima); 2 Ohm ate X; 6 Ohm X-massa; 3 Ohm X-A; RL = 1.5 Ohm A-B "
         "(B = massa). RN, IN, IL e VL. ")
EXT = [ex_pr(PR, 4, ["32", "", "4"]), ex_pr(PR, 3, ["3", "", "6"]),
       (_P5[0], _P5[1] + "1o passo: 12 V + 4 Ohm -> Is.", ["12", "", "4"]),
       (_P4[0], _P4[1] + "1o passo: 12 V + 3 Ohm -> Is.", ["12", "", "3"]),
       ("TP9 P1 V em 5 e 10 Ohm", "10 V (+ em cima) + 1 Ohm ate V1; 5 Ohm V1-massa; 2 Ohm V1-V2; 10 Ohm V2-massa; "
        "3 A entra em V2. 10 V + 1 Ohm -> fonte I para o '2 nos'.", ["10", "", "1"])]
EXH = [ex_pr(PR, 4, ["30", "", "4", "6"]),
       (_T12[0], _T12[1] + "Vth = 10 V, Rth = 8 Ohm: VL = Vx.", ["10", "", "8", "2"]),
       (_T12b[0], _T12b[1] + "IN = 2 A, RN = 4.5 Ohm.", ["", "2", "4.5", "1.5"]),
       ("TP12 P2 Thevenin por malhas", "R1=5k R2=1k R3=3k R4=2k R5=4k R6=1k; fontes 10, 12, 3 e 4 V. "
        "Thevenin e Norton em a-b: Vth = 793/185 V, Rth = 159/185 kOhm -> IN.", ["793/185", "", "159/185k", ""]),
       (_P4[0], _P4[1] + "Vth = 8 V, Rth = 4 Ohm.", ["8", "", "4", ""]),
       (_P5[0], _P5[1] + "IN = 1 A, RN = 4 Ohm.", ["", "1", "4", ""])]
EXD = [ex_pr(PR, 3, ["6", "9", "3", "2"]),
       (_T12[0], _T12[1] + "Vth = divisor 12-6; Rth usa 12 // 6.", ["12", "6", "30", ""]),
       (_T12b[0], _T12b[1] + "IN: curto A-B, 3 A dividem-se entre 6 e 3 Ohm.", ["6", "3", "", "3"]),
       (_P5[0], _P5[1] + "Verif.: 20 V + 20 Ohm sobre o 5 Ohm; RN = 20 // 5.", ["20", "5", "20", ""]),
       ("TP7 E5 Divisor de corrente", "0.9 mA em paralelo com 60 kOhm (I1) e com 40k + 80k = 120 kOhm (I2). "
        "I1, I2, U0 = 80k x I2?", ["60k", "120k", "", "0.9m"])]


CALC = [
    ("Transformacao de fontes", lambda: form("Transformacao de fontes",
                                             [("Vs", "V", "fonte V em serie (vazio = ?)"),
                                              ("Is", "A", "fonte I em paralelo (vazio = ?)"),
                                              ("R", "Ohm", "a mesma R nos dois")], c_tf, d_tfs, EXT)),
    ("Thevenin / Norton + RL", lambda: form("Thevenin / Norton + RL",
                                            [("Vth", "V", "= Voc (vazio = ?)"), ("IN", "A", "= Isc (vazio = ?)"),
                                             ("Rth", "Ohm", "= RN (vazio = ?)"),
                                             ("RL", "Ohm", "carga (vazio = sem carga)")], c_thev, d_tn, EXH)),
    ("Sobreposicao (soma)", lambda: form("Sobreposicao (soma)",
                                         [("parcial 1", "", "com sinal (A ou V)"), ("parcial 2", "", "vazio = nao ha"),
                                          ("parcial 3", "", "vazio = nao ha"), ("parcial 4", "", "vazio = nao ha"),
                                          ("R", "Ohm", "para P = R I^2 (vazio = nao)")], c_sup, None,
                                         [ex_pr(PR, 3, ["0.2", "-0.8", "", "", ""])])),
    ("Divisor / serie / paralelo", lambda: form("Divisor / serie / paralelo",
                                                [("R1", "Ohm", ""), ("R2", "Ohm", ""),
                                                 ("Vtotal", "V", "serie (vazio = nao)"),
                                                 ("Itotal", "A", "paralelo (vazio = nao)")], c_div, None, EXD)),
]


AJUDA = {
    "Transformacao de fontes": ((4,),
        "Fonte de tensao Vs em serie com R <-> fonte de corrente Is em paralelo com a mesma R.\n"
        "1. Preenche 2 dos 3 campos; o vazio e o que se calcula.\n"
        "2. EXE: Is = Vs / R ou Vs = R Is.\n"
        "!A seta de Is aponta para o + de Vs."),
    "Thevenin / Norton + RL": ((5, 6, 7, 8, 9),
        "1. Calcula no circuito 2 de: Vth (tensao em aberto), IN (corrente de curto) e Rth (com as fontes anuladas).\n"
        "2. Escreve esses 2 e deixa o terceiro vazio.\n"
        "3. Opcional: a carga RL.\n"
        "4. EXE: o que falta, a potencia maxima (com RL = Rth) e IL, VL e PL na carga."),
    "Sobreposicao (soma)": ((1, 2, 3),
        "1. Calcula a grandeza pedida com cada fonte sozinha (as outras anuladas: V em curto, I em aberto).\n"
        "2. Escreve cada parcial com o seu sinal.\n"
        "3. Opcional: R, para a potencia.\n"
        "4. EXE: total = soma das parciais; P = R total^2.\n"
        "!A potencia NAO se soma por parciais."),
    "Divisor / serie / paralelo": ((),
        "1. Escreve R1 e R2.\n"
        "2. Se estao em serie com uma tensao, escreve Vtotal; se estao em paralelo com uma corrente, escreve Itotal.\n"
        "3. EXE: Req em serie e em paralelo e o divisor de tensao ou de corrente."),
}


def main():
    chapter("TP10 Sobreposicao, Thevenin", TEORIA, PR, CALC, AJUDA)


if __name__ == "__main__":
    main()
