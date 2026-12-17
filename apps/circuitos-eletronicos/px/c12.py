# c12: TP12 Thevenin e Norton (problemas e calculadoras).
from gint import *
from cel import *
from celdraw import *


# ------------------------------------------------------------ ajudas
def circx(spec, ox, oy, g):
    """circ() + tipos "t" (terminal, nome a direita) e "u" (nome em cima)."""
    circ([t for t in spec if t[0] not in "tu"], ox, oy, g)
    for t in spec:
        if t[0] in "tu":
            x, y = ox + t[1][0] * g, oy + t[1][1] * g
            term(x, y, "")
            if t[0] == "t":
                dtext(x + 7, y - 5, CINZAE, t[3])
            else:
                dtext(x - 3, y - 16, CINZAE, t[3])


def box(x1, y1, x2, y2, a, b):
    drect_border(x1, y1, x2, y2, C_WHITE, 1, C_BLACK)
    cx = (x1 + x2) // 2
    label(cx, (y1 + y2) // 2 - 6, a, CINZAE)
    label(cx, (y1 + y2) // 2 + 8, b, CINZAE)


def thev(x, y, l, xr):
    """Vth em serie com Rth, terminais a-b em xr."""
    vsrc_v(x, y, l, "Vth")
    res_h(x, y, xr - x - 20, "Rth")
    wire(xr - 20, y, xr, y)
    wire(x, y + l, xr, y + l)


def nort(x, y, l, xr):
    isrc_v(x, y, l, "IN")
    wire(x, y, xr, y)
    wire(x, y + l, xr, y + l)
    res_v(x + 60, y, l, "RN")
    dot(x + 60, y)
    dot(x + 60, y + l)


# ------------------------------------------------------------ desenhos
@sized(80)
def d_thev(x, y, w, h):
    box(20, y + 10, 118, y + 72, "rede", "linear")
    wire(118, y + 20, 150, y + 20)
    wire(118, y + 62, 150, y + 62)
    term(153, y + 20, "a")
    term(153, y + 62, "b")
    arrow(176, y + 41, 206, y + 41)
    thev(256, y + 20, 42, 350)
    term(353, y + 20, "a")
    term(353, y + 62, "b")


@sized(80)
def d_voc(x, y, w, h):
    box(60, y + 10, 170, y + 72, "rede", "s/ carga")
    wire(170, y + 20, 230, y + 20)
    wire(170, y + 62, 230, y + 62)
    term(233, y + 20, "a")
    term(233, y + 62, "b")
    dtext(250, y + 18, VERM, "+")
    dtext(250, y + 36, VERM, "Voc = Vth")
    dtext(250, y + 56, VERM, "-")
    dtext(180, y + 26, LAR, "I=0")


@sized(74)
def d_zero(x, y, w, h):
    vsrc_v(50, y + 8, 56, "V")
    arrow(72, y + 36, 102, y + 36)
    wire(130, y + 8, 130, y + 64)
    dot(130, y + 8)
    dot(130, y + 64)
    dtext(140, y + 30, AZUL, "curto")
    isrc_v(232, y + 8, 56, "I")
    arrow(254, y + 36, 284, y + 36)
    wire(310, y + 8, 310, y + 26)
    wire(310, y + 46, 310, y + 64)
    term(310, y + 29, "")
    term(310, y + 43, "")
    dtext(320, y + 30, AZUL, "aberto")


@sized(78)
def d_carga(x, y, w, h):
    thev(90, y + 16, 54, 250)
    res_v(250, y + 16, 54, "RL")
    arrow(214, y + 6, 240, y + 6)
    dtext(200, y + 0, LAR, "IL")
    dtext(290, y + 38, VERM, "VL")


@sized(88)
def d_norton(x, y, w, h):
    nort(110, y + 14, 56, 250)
    term(253, y + 14, "a")
    term(253, y + 70, "b")
    dtext(270, y + 36, CINZAE, "IN = Isc")


@sized(88)
def d_tn(x, y, w, h):
    thev(70, y + 14, 56, 150)
    term(153, y + 14, "a")
    term(153, y + 70, "b")
    dtext(172, y + 36, LAR, "<->")
    nort(250, y + 14, 56, 356)
    term(359, y + 14, "a")
    term(359, y + 70, "b")


@sized(84)
def d_pmax(x, y, w, h):
    x0, yb = 50, y + 66
    arrow(x0, yb, 360, yb, C_BLACK)
    arrow(x0, yb, x0, y + 4, C_BLACK)
    dtext(x0 - 12, y + 2, CINZAE, "P")
    dtext(340, yb - 16, CINZAE, "RL")
    px, py = x0, yb
    for i in range(1, 61):
        r = i * 0.08
        nx = x0 + i * 5
        ny = yb - int(232 * r / (1 + r) ** 2)
        dline(px, py, nx, ny, VERM)
        px, py = nx, ny
    xm = x0 + 62
    for k in range(yb - 58, yb, 6):
        dline(xm, k, xm, k + 3, CINZAE)
    dtext(xm - 26, yb + 2, AZUL, "RL=Rth")
    dtext(xm + 8, yb - 66, VERM, "Pmax = Vth^2/(4Rth)")


def lad_spec(vs, rs, rsh, ro, rl):
    s = [("V", (0, 2), (0, 0), vs), ("R", (0, 0), (2, 0), rs), ("N", (2, 0), (2, 0), "X"),
         ("R", (2, 0), (2, 2), rsh), ("R", (2, 0), (4, 0), ro), ("W", (0, 2), (4, 2)), ("N", (2, 2), (2, 2))]
    if rl:
        s += [("W", (4, 0), (6, 0)), ("W", (4, 2), (6, 2)), ("R", (6, 0), (6, 2), rl)]
    return s + [("u", (4, 0), (4, 0), "A"), ("u", (4, 2), (4, 2), "B")]


LAD = lad_spec("Vs", "Rs", "Rsh", "Ro", "")
P3 = lad_spec("30V", "12", "6", "4", "2 Vx")
P1 = lad_spec("12V", "2", "6", "3", "RL")


@sized(116)
def d_lad(x, y, w, h):
    circx(LAD, 70, y + 18, 40)


@sized(76)
def d_ladf(x, y, w, h):
    circx(LAD, 70, y + 16, 28)


@sized(116)
def d_p3(x, y, w, h):
    circx(P3, 70, y + 18, 40)


@sized(116)
def d_p1(x, y, w, h):
    circx(P1, 70, y + 18, 40)


# TP12 P2 (g=16): 1o ponto da fonte V = -, 2o = +
P2 = [("V", (2, 0), (2, 2), "10V"), ("R", (2, 0), (14, 0), "R1 5k"), ("W", (14, 0), (14, 2)),
      ("V", (2, 6), (2, 2), "12V"), ("R", (2, 2), (8, 2), "R2 1k"), ("R", (8, 2), (14, 2), "R3 3k"),
      ("R", (8, 2), (8, 4), "R4 2k"), ("V", (8, 6), (8, 4), "3V"), ("W", (2, 6), (8, 6)),
      ("R", (8, 6), (14, 6), "R5 4k"), ("V", (14, 4), (14, 2), "4V"), ("R", (14, 4), (14, 6), "R6 1k"),
      ("W", (14, 2), (17, 2)), ("W", (14, 6), (17, 6)), ("N", (2, 2), (2, 2)),
      ("N", (8, 2), (8, 2), "M"), ("N", (14, 2), (14, 2), "A"), ("N", (8, 6), (8, 6)),
      ("t", (17, 2), (17, 2), "a"), ("t", (17, 6), (17, 6), "b")]


@sized(116)
def d_p2(x, y, w, h):
    circx(P2, 40, y + 16, 16)


# ------------------------------------------------------------ teoria
TEORIA = [
    ("Thevenin: a ideia", d_thev,
     "Qualquer rede linear vista de 2 terminais a-b = fonte Vth em serie com Rth.\n"
     "=Vth = Vab com a-b em ABERTO (V)\n"
     "=Rth = R vista de a-b, fontes anuladas (Ohm)\n"
     "Usa quando pedem o 'equivalente' ou a corrente numa carga que muda."),
    ("Passos 1-2: Vth em aberto", d_voc,
     "1) Retira a carga RL.\n2) Calcula Vab com a-b em aberto (I = 0 nos terminais).\n"
     "=Vth = Voc\n"
     "Ferramentas: divisor de tensao, nos, malhas, transformacao de fontes."),
    ("Passo 3: Rth, fontes anuladas", d_zero,
     "=Fonte de tensao -> curto-circuito (fio)\n=Fonte de corrente -> circuito aberto\n"
     "As resistencias ficam. Rth = Req vista de a-b (serie/paralelo).\n"
     "!Erro comum: anular a fonte errada."),
    ("Passo 4: religar a carga", d_carga,
     "=IL = Vth / (Rth + RL)\n=VL = Vth x RL / (Rth + RL)\n"
     "IL em A, VL em V, R em Ohm.\n"
     "Trocar RL e so refazer esta conta: Vth e Rth nao mudam."),
    ("Norton", d_norton,
     "Mesma rede = fonte de corrente IN em paralelo com RN.\n"
     "=IN = corrente de CURTO-circuito a-b (A)\n=RN = Rth (mesmo calculo)\n"
     "=IL = IN x RN / (RN + RL)\n(divisor de corrente)"),
    ("Thevenin <-> Norton", d_tn,
     "=Vth = RN x IN\n=IN = Vth / Rth\n=Rth = Voc / Isc\n"
     "Verificacao: calcula Voc (aberto) e Isc (curto); Voc/Isc tem de dar Rth."),
    ("Maxima transferencia de potencia", d_pmax,
     "A potencia na carga e maxima quando RL = Rth.\n"
     "=Pmax = Vth^2 / (4 Rth)   (W)\n"
     "=PL = Vth^2 x RL / (Rth + RL)^2\n"
     "Com RL = Rth metade da potencia fica em Rth (rendimento 50%)."),
    ("Escada Vs-Rs-Rsh-Ro", d_lad,
     "=Vth = Vs x Rsh / (Rs + Rsh)\n=Rth = (Rs // Rsh) + Ro\n"
     "Em aberto nao passa corrente em Ro: Vth e so o divisor Rs-Rsh.\n"
     "Calculadora 'Escada' (com RL opcional)."),
    ("Sistemas 3x3 (malhas ou nos)", None,
     "Quando Vth sai de malhas ou nos ficam 3 equacoes.\n"
     "Resolve na Casio: MENU -> Equation (EQUA) -> F1 SIMUL -> 3 incognitas; escreve os coeficientes de cada linha.\n"
     "Redes maiores: usa o editor de circuitos (Thevenin de rede)."),
]


# ------------------------------------------------------------ calculadoras
def lad(vs, rs, rsh, ro):
    return vs * rsh / (rs + rsh), rs * rsh / (rs + rsh) + ro


def tn(V, I, R):
    """2 de 3 (None = calcular) -> (Vth, IN, Rth)."""
    if [V, I, R].count(None) > 1:
        raise ValueError("Preciso de 2 dos 3 valores")
    if V is None:
        V = I * R
    elif R is None:
        R = V / I
    elif I is None:
        I = V / R
    return V, I, R


def carga(V, R, RL):
    """Linhas Norton, Pmax e (se RL) IL, VL, PL."""
    if R <= 0:
        raise ValueError("Rth tem de ser > 0")
    L = ["=IN = Vth / Rth = %s / %s" % (f4(V), f4(R)), "IN = " + eng(V / R, "A"),
         "Potencia maxima com RL = Rth = " + eng(R, "Ohm"),
         "=Pmax = Vth^2 / (4 Rth)", "= %s^2 / (4 x %s)" % (f4(V), f4(R)),
         "Pmax = " + eng(V * V / (4 * R), "W")]
    if RL is not None:
        il = V / (R + RL)
        L += ["=IL = Vth / (Rth + RL)", "= %s / (%s + %s)" % (f4(V), f4(R), f4(RL)),
              "IL = " + eng(il, "A"),
              "=VL = IL x RL = %s x %s" % (f4(il), f4(RL)), "VL = " + eng(il * RL, "V"),
              "=PL = IL^2 x RL", "PL = " + eng(il * il * RL, "W"),
              "(Norton: IL = IN x RN/(RN+RL), o mesmo)"]
    return L


def c_lad(x):
    vs, rs, rsh, ro, rl = x
    if None in (vs, rs, rsh, ro):
        raise ValueError("Preenche Vs, Rs, Rsh e Ro")
    V, R = lad(vs, rs, rsh, ro)
    p = rs * rsh / (rs + rsh)
    return ["=Vth = Vs x Rsh / (Rs + Rsh)", "= %s x %s / (%s + %s)" % (f4(vs), f4(rsh), f4(rs), f4(rsh)),
            "Vth = " + eng(V, "V"),
            "=Rth = Rs x Rsh / (Rs + Rsh) + Ro", "= %s x %s / %s + %s" % (f4(rs), f4(rsh), f4(rs + rsh), f4(ro)),
            "= %s + %s" % (f4(p), f4(ro)), "Rth = " + eng(R, "Ohm")] + carga(V, R, rl)


def c_tn(x):
    V, I, R, RL = x
    V2, I2, R2 = tn(V, I, R)
    if V is None:
        L = ["=Vth = IN x RN = %s x %s" % (f4(I), f4(R)), "Vth = " + eng(V2, "V")]
    elif R is None:
        L = ["=Rth = Vth / IN = %s / %s" % (f4(V), f4(I)), "Rth = " + eng(R2, "Ohm")]
    else:
        L = ["Vth = %s, Rth = %s" % (eng(V2, "V"), eng(R2, "Ohm"))]
    return L + carga(V2, R2, RL)


CALC = [
    ("Escada Vs-Rs-Rsh-Ro (+RL)", lambda: form("Escada Vs-Rs-Rsh-Ro", [
        ("Vs", "V", "fonte"), ("Rs", "Ohm", "serie com a fonte"), ("Rsh", "Ohm", "shunt (de X a massa)"),
        ("Ro", "Ohm", "saida (de X ate A)"), ("RL", "Ohm", "carga; vazio = sem carga")], c_lad, d_ladf, E_LAD)),
    ("Thevenin <-> Norton + RL", lambda: form("Thevenin <-> Norton + RL", [
        ("Vth", "V", "2 de 3: vazio = calcular"), ("IN", "A", "corrente de curto"),
        ("Rth=RN", "Ohm", ""), ("RL", "Ohm", "carga; vazio = sem carga")], c_tn, d_carga, E_TN)),
]


# ------------------------------------------------------------ problemas
PR = [
    ("TP12 P2 Thevenin por malhas", d_p2,
     "Equivalente de Thevenin entre a e b.\nR1=5k R2=1k R3=3k R4=2k R5=4k R6=1k (Ohm).\n"
     "Fontes: 10 V em serie com R1 (+ do lado de ML), 12 V a esquerda (+ em cima), 3 V com R4 e "
     "4 V com R6 (+ em cima). Malhas IA (topo), IB (inf. esq.), IC (inf. dir.), horarias.",
     "Em aberto nao sai corrente por a-b: Vth sai das malhas.\n"
     "=Vth = Va - Vb = 4 V + R6 x IC\n"
     "(sobe de b para a por R6 e pela fonte de 4 V)\n"
     "3 equacoes: resolve no modo EQUA (F1 SIMUL).\n"
     "Rth: fontes de tensao em curto -> ML, BL e BM ficam o mesmo no G; depois serie/paralelo.\n"
     "Editor de circuitos: nos 1=ML, 2=M, 3=A, 4=b, 0=massa (BL/BM). V 1-0 12V; R 1-3 5k c/ 10V; R 1-2 1k; "
     "R 2-3 3k; R 2-0 2k c/ 3V; R 0-4 4k; R 3-4 1k c/ 4V; a=3, b=4.",
     "(kOhm, mA, V)\n=A: 9IA - IB - 3IC = -10\n=B: -IA + 3IB - 2IC = 9\n=C: -3IA - 2IB + 10IC = -1\n"
     "IA = -0.6865 mA\nIB = 548/185 = 2.962 mA\nIC = 53/185 = 0.2865 mA\n"
     "=Vth = 4 + 1 x 0.2865\nVth = 793/185 = 4.286 V\n"
     "Rth (fontes em curto):\nR2//R4 = 0.667k; +R3 = 3.667k\n//R1 = 2.115k (entre A e G); +R5 = 6.115k\n"
     "=Rth = 6.115k // R6\nRth = 159/185 k = 859.5 Ohm\nIN = Vth/Rth = 4.987 mA"),
    ("TP12 P3 Vx por Thevenin", d_p3,
     "Fonte 30 V (+ em cima); 12 Ohm ate X; 6 Ohm de X a massa; 4 Ohm de X ate A; carga 2 Ohm entre A e B "
     "(Vx, + em A); B = massa.\nCalcula Vx usando Vth e Rth vistos a esquerda de A-B.",
     "Em aberto nao ha corrente no 4 Ohm -> Vth e o divisor 12-6.\n"
     "Rth: fonte em curto -> (12 // 6) + 4.\n"
     "Vx: divisor de tensao entre Rth e a carga.\n"
     "Calculadora 'Escada': Vs=30, Rs=12, Rsh=6, Ro=4, RL=2.",
     "=Vth = 30 x 6 / (12 + 6)\nVth = 10 V\n=Rth = (12 // 6) + 4 = 4 + 4\nRth = 8 Ohm\n"
     "=Vx = Vth x RL / (Rth + RL)\n= 10 x 2 / (8 + 2)\nVx = 2 V"),
    ("TP12 P1 Norton RL=1.5", d_p1,
     "Fonte 12 V (+ em cima); 2 Ohm ate X; 6 Ohm de X a massa; 3 Ohm de X ate A; RL = 1.5 Ohm entre A e B "
     "(B = massa).\nCalcula RN, IN, IL e VL pelo equivalente de Norton.",
     "RN: fonte em curto -> serie/paralelo.\n"
     "IN: liga A-B em curto; a corrente da fonte divide-se entre 6 e 3 Ohm (divisor de corrente).\n"
     "Carga: divisor de corrente entre RN e RL.\n"
     "Calculadora 'Escada' (Vs=12, Rs=2, Rsh=6, Ro=3, RL=1.5) ou 'Thevenin <-> Norton'.",
     "=RN = (2 // 6) + 3 = 1.5 + 3\nRN = 4.5 Ohm\n"
     "Curto A-B: Rtot = 2 + (6 // 3) = 4 Ohm\nI = 12 / 4 = 3 A\n=IN = 3 x 6 / (6 + 3)\nIN = 2 A\n"
     "(Vth = 12 x 6/8 = 9 V = 2 x 4.5)\n=IL = IN x RN / (RN + RL)\n= 2 x 4.5 / (4.5 + 1.5)\nIL = 1.5 A\n"
     "=VL = IL x RL = 1.5 x 1.5\nVL = 2.25 V"),
]


# ------------------------------------------------------------ exercicios das calculadoras
T4 = ("TP15 P4 / Aula13 P4", "Fonte 12 V; 3 Ohm ate X; 6 Ohm X-massa; 2 Ohm X-Y; fonte 2 A (sobe) da massa "
      "para Y; 4 Ohm Y-Z; 8 Ohm Z-massa. Thevenin em Vo (Z-massa).")
E_LAD = [ex_pr(PR, 1, ["30", "12", "6", "4", "2"]), ex_pr(PR, 2, ["12", "2", "6", "3", "1.5"]),
         (T4[0], T4[1] + "\n1o passo: a escada 12V-3-6-2 vista de Y da 8 V em serie com 4 Ohm.",
          ["12", "3", "6", "2", ""])]
E_TN = [ex_pr(PR, 0, ["793/185", "", "159k/185", ""]), ex_pr(PR, 2, ["", "2", "4.5", "1.5"]),
        ("TP10 P1", "Fonte 32 V; 4 Ohm ate X; 12 Ohm X-massa; fonte 2 A (sobe) para X; 1 Ohm de X ate a; "
         "b = massa. Com Vth = 30 V e Rth = 4 Ohm (nos): IL para RL = 6, 16, 36 Ohm?", ["30", "", "4", "6"]),
        (T4[0], T4[1] + "\nCom Vth = 8 V e Rth = 4 Ohm: Norton (IN)?", ["8", "", "4", ""]),
        ("TP15 P5 / Aula13 P5", "Fonte 2 A // (4 Ohm + 12 V); 8 Ohm ate a; 8 Ohm ate b; 5 Ohm a-b. "
         "Com IN = 1 A e RN = 4 Ohm: Vth?", ["", "1", "4", ""])]


AJUDA = {
    "Escada Vs-Rs-Rsh-Ro (+RL)": ((7, 1, 2, 3),
        "Fonte Vs com Rs em serie, Rsh de X a massa e Ro de X ate a saida A.\n"
        "1. Escreve Vs, Rs, Rsh e Ro.\n"
        "2. Opcional: a carga RL.\n"
        "3. EXE: Vth = Vs Rsh / (Rs + Rsh) e Rth = Rs // Rsh + Ro; com RL, IL, VL e PL."),
    "Thevenin <-> Norton + RL": ((5, 4, 6),
        "1. Preenche 2 de Vth, IN e Rth (= RN) e deixa o terceiro vazio.\n"
        "2. Opcional: a carga RL.\n"
        "3. EXE: Vth = RN IN ou Rth = Vth / IN e a corrente, tensao e potencia na carga."),
}


def main():
    chapter("TP12 Thevenin e Norton", TEORIA, PR, CALC, AJUDA)


if __name__ == "__main__":
    main()
