# c08: TP8 Metodo das malhas (supermalha, Cramer/Sarrus).
from gint import *
from cel import *
from celdraw import *
from math import sin, cos
import cel
_PRE, _CH = cel._PRE, cel._CH


# ------------------------------------------------------------ ajudas de desenho
def marc(cx, cy, r, nm, c=LAR):
    """Corrente de malha: arco no sentido horario com seta e nome ao centro."""
    a0, sw, n = 2.4, 4.9, 14
    px, py = cx + int(r * cos(a0)), cy + int(r * sin(a0))
    for i in range(1, n + 1):
        a = a0 + sw * i / n
        qx, qy = cx + int(r * cos(a)), cy + int(r * sin(a))
        dline(px, py, qx, qy, c)
        px, py = qx, qy
    tx, ty = -sin(a), cos(a)
    for s in (1, -1):
        dline(px, py, int(px - 6 * tx + 3 * s * ty), int(py - 6 * ty - 3 * s * tx), c)
    label(cx, cy + 1, nm, c)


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


def box(x1, y1, x2, y2, c):
    for d in (0, 1):
        dline(x1 + d, y1 + d, x2 - d, y1 + d, c)
        dline(x1 + d, y2 - d, x2 - d, y2 - d, c)
        dline(x1 + d, y1 + d, x1 + d, y2 - d, c)
        dline(x2 - d, y1 + d, x2 - d, y2 - d, c)


# ------------------------------------------------------------ circuitos
E1 = [("V", (0, 2), (0, 0), "V1"), ("R", (0, 0), (2, 0), "R1"), ("R", (2, 0), (2, 2), "R3"),
      ("R", (2, 0), (4, 0), "R2"), ("V", (4, 2), (4, 0), "V2"), ("W", (0, 2), (4, 2)),
      ("N", (2, 0), (2, 0)), ("N", (2, 2), (2, 2))]
FX = [("V", (0, 2), (0, 0), "V"), ("R", (0, 0), (2, 0), "R1"), ("R", (2, 0), (2, 2), "R2"),
      ("R", (2, 0), (4, 0), "R3"), ("I", (4, 2), (4, 0), "Is"), ("W", (0, 2), (4, 2)),
      ("N", (2, 0), (2, 0)), ("N", (2, 2), (2, 2))]
FI = [("V", (0, 2), (0, 0), "V"), ("R", (0, 0), (2, 0), "R1"), ("I", (2, 2), (2, 0), "Is"),
      ("R", (2, 0), (4, 0), "R2"), ("R", (4, 0), (4, 2), "R3"), ("W", (0, 2), (4, 2)),
      ("N", (2, 0), (2, 0)), ("N", (2, 2), (2, 2))]
E2 = [("V", (2, 0), (0, 0), "2.75V"), ("W", (2, 0), (4, 0)), ("R", (2, 0), (2, 1), "2"),
      ("I", (4, 0), (4, 1), "2A"), ("W", (0, 0), (0, 1)), ("I", (0, 1), (2, 1), "5A"),
      ("W", (2, 1), (4, 1)), ("R", (0, 1), (0, 2), "3"), ("V", (2, 1), (2, 2), "10V"),
      ("R", (4, 1), (4, 2), "2"), ("W", (0, 2), (4, 2))]
P1 = [("V", (0, 2), (0, 0), "10V"), ("R", (0, 0), (2, 0), "4"), ("R", (2, 0), (2, 1), "6"),
      ("V", (2, 2), (2, 1), "2V"), ("R", (2, 0), (4, 0), "2"), ("R", (4, 0), (4, 1), "7"),
      ("V", (4, 1), (4, 2), "20V"), ("W", (0, 2), (4, 2)), ("N", (2, 0), (2, 0)), ("N", (2, 2), (2, 2))]
P2 = [("W", (0, 1), (0, 0)), ("R", (0, 0), (3, 0), "9"), ("V", (3, 0), (6, 0), "12V"),
      ("W", (6, 0), (6, 1)), ("R", (0, 1), (3, 1), "10"), ("R", (3, 1), (5, 1), "11"),
      ("V", (6, 1), (5, 1), "8V"), ("R", (0, 1), (0, 2), "6"), ("V", (0, 3), (0, 2), "20V"),
      ("R", (3, 1), (3, 2), "4"), ("V", (3, 2), (3, 3), "10V"), ("R", (6, 1), (6, 3), "3"),
      ("W", (0, 3), (6, 3)), ("N", (0, 1), (0, 1)), ("N", (3, 1), (3, 1)), ("N", (6, 1), (6, 1))]
P3 = [("V", (0, 2), (0, 1), "10V"), ("R", (0, 1), (2, 1), "10"), ("R", (2, 1), (2, 2), "5"),
      ("W", (0, 2), (2, 2)), ("R", (2, 2), (4, 2), "15"), ("I", (4, 2), (4, 1), "4A"),
      ("R", (2, 1), (4, 1), "20"), ("W", (2, 1), (2, 0)), ("R", (2, 0), (3, 0), "2"),
      ("V", (3, 0), (4, 0), "20V"), ("W", (4, 0), (4, 1)), ("N", (2, 1), (2, 1)),
      ("N", (4, 1), (4, 1)), ("N", (2, 2), (2, 2))]


@sized(114)
def d_e1(x, y, w, h):
    ox, oy = 102, y + 14
    circ2(E1, ox, oy, 48)
    marc(ox + 48, oy + 44, 14, "I1")
    marc(ox + 144, oy + 44, 14, "I2")


E1S = [("V", (0, 2), (0, 0), "V1"), ("R", (0, 0), (2, 0), "R1"), ("R", (2, 0), (2, 2), "R3"),
       ("R", (2, 0), (4, 0), "R2"), ("V", (4, 2), (4, 0), "V2"), ("W", (0, 2), (4, 2))]


@sized(80)
def d_e1s(x, y, w, h):
    circ2(E1S, 140, y + 18, 30)


@sized(84)
def d_part(x, y, w, h):
    wire(110, y + 8, 290, y + 8)
    wire(110, y + 72, 290, y + 72)
    res_v(198, y + 8, 64)
    dot(198, y + 8)
    dot(198, y + 72)
    dtext(204, y + 34, AZUL, "R3")
    arrow(180, y + 24, 180, y + 56, LAR)
    dtext(160, y + 34, LAR, "I1")
    arrow(228, y + 56, 228, y + 24, AZUL)
    dtext(234, y + 34, AZUL, "I2")
    marc(120, y + 40, 18, "I1")
    marc(276, y + 40, 18, "I2", AZUL)
    dtext(10, y + 14, CINZAE, "malha 1")
    dtext(330, y + 14, CINZAE, "malha 2")


@sized(70)
def d_mat(x, y, w, h):
    yy = y + 8
    a = mat(16, yy, ["R11 R12", "R21 R22"])
    a = mat(a + 6, yy, ["I1", "I2"])
    dtext(a + 6, yy + 9, C_BLACK, "=")
    mat(a + 20, yy, ["V1", "V2"])
    dtext(16, yy + 40, CINZAE, "simbolico")
    a = mat(220, yy, ["10 -6", "-6 15"], AZUL)
    a = mat(a + 6, yy, ["I1", "I2"])
    dtext(a + 6, yy + 9, C_BLACK, "=")
    mat(a + 20, yy, ["8", "22"], VERM)
    dtext(220, yy + 40, CINZAE, "ex. P1")


@sized(114)
def d_fext(x, y, w, h):
    ox, oy = 102, y + 14
    circ2(FX, ox, oy, 48)
    marc(ox + 48, oy + 44, 14, "I1")
    marc(ox + 140, oy + 44, 14, "I2")


def _fint(y):
    ox, oy = 102, y + 14
    circ2(FI, ox, oy, 48)
    marc(ox + 44, oy + 44, 13, "I1")
    marc(ox + 148, oy + 44, 13, "I2")
    return ox, oy


@sized(114)
def d_fint(x, y, w, h):
    ox, oy = _fint(y)
    dtext(ox + 104, oy + 28, VERM, "+")
    dtext(ox + 104, oy + 58, VERM, "-")
    dtext(ox + 112, oy + 43, VERM, "Vf")


@sized(114)
def d_super(x, y, w, h):
    ox, oy = _fint(y)
    box(ox + 14, oy + 14, ox + 178, oy + 82, VERM)
    dtext(ox + 200, oy + 80, VERM, "super-")
    dtext(ox + 200, oy + 92, VERM, "malha")


@sized(60)
def d_cr2(x, y, w, h):
    yy = y + 10
    dtext(10, yy + 9, C_BLACK, "D =")
    dline(54, yy + 8, 104, yy + 22, VERDE)
    dline(104, yy + 8, 54, yy + 22, VERM)
    a = mat(40, yy, ["a11 a12", "a21 a22"])
    dtext(a + 8, yy + 9, CINZAE, "= a11a22 - a12a21")
    dtext(10, yy + 40, VERDE, "+ diag. principal")
    dtext(170, yy + 40, VERM, "- outra diagonal")
    dtext(300, yy - 4, C_BLACK, "D1 =")
    mat(300, yy + 8, ["b1 a12", "b2 a22"])
    dtext(304, yy + 10, VERM, "b1")
    dtext(304, yy + 24, VERM, "b2")


@sized(68)
def d_sar(x, y, w, h):
    x0, y0, dx, dy = 40, y + 8, 40, 18
    for j in range(3):
        dline(x0 + j * dx + 10, y0 + 5, x0 + (j + 2) * dx + 10, y0 + 2 * dy + 5, VERDE)
        dline(x0 + (j + 2) * dx + 10, y0 + 5, x0 + j * dx + 10, y0 + 2 * dy + 5, VERM)
    for i in range(3):
        for j in range(5):
            dtext(x0 + j * dx, y0 + i * dy, C_BLACK if j < 3 else CINZAE, "a%d%d" % (i + 1, j % 3 + 1))
    dline(x0 - 6, y0 - 2, x0 - 6, y0 + 52, C_BLACK)
    dline(x0 + 3 * dx - 10, y0 - 2, x0 + 3 * dx - 10, y0 + 52, C_BLACK)
    dtext(250, y0 + 4, VERDE, "3 diag. ->  +")
    dtext(250, y0 + 22, VERM, "3 diag. <-  -")
    dtext(250, y0 + 40, CINZAE, "(repete col.1,2)")


@sized(56)
def d_e3(x, y, w, h):
    yy = y + 6
    a = mat(60, yy, [" 3  7 -5", " 1  0  8", " 2 -1  3"], AZUL)
    a = mat(a + 8, yy, ["Ia", "Ib", "Ic"])
    dtext(a + 8, yy + 16, C_BLACK, "=")
    mat(a + 24, yy, ["-7", " 4", " 1"], VERM)


@sized(124)
def d_e2(x, y, w, h):
    ox, oy = 100, y + 24
    circ2(E2, ox, oy, 48)
    marc(ox + 22, oy + 24, 10, "I1")
    marc(ox + 144, oy + 24, 10, "I2")
    marc(ox + 34, oy + 72, 10, "I3")
    marc(ox + 144, oy + 72, 10, "I4")


@sized(114)
def d_p1(x, y, w, h):
    ox, oy = 102, y + 14
    circ2(P1, ox, oy, 48)
    marc(ox + 48, oy + 40, 14, "I1")
    marc(ox + 138, oy + 40, 14, "I2")


@sized(136)
def d_p2(x, y, w, h):
    ox, oy = 90, y + 28
    circ2(P2, ox, oy, 36)
    marc(ox + 44, oy + 72, 12, "I1")
    marc(ox + 166, oy + 72, 12, "I2")
    marc(ox + 108, oy + 17, 10, "I3")


@sized(128)
def d_p3(x, y, w, h):
    ox, oy = 110, y + 28
    circ2(P3, ox, oy, 48)
    marc(ox + 48, oy + 72, 10, "I1")
    marc(ox + 144, oy + 66, 9, "I2")
    marc(ox + 118, oy + 22, 9, "I3")


# ------------------------------------------------------------ teoria
TEORIA = [
    ("Metodo das malhas", d_e1,
     "1) Identifica as malhas elementares (janelas).\n2) Uma corrente por malha, todas no sentido horario.\n"
     "3) KVL em cada malha + lei de Ohm.\n4) Resolve o sistema [R][I] = [V].\n"
     "=N equacoes = N malhas elementares\nIncognitas: correntes de malha I1, I2, ... (A)."),
    ("R partilhada: I1 - I2", d_part,
     "=malha 1: queda em R3 = R3 x (I1 - I2)\n=malha 2: queda em R3 = R3 x (I2 - I1)\n"
     "R so de uma malha: queda = R x I dessa malha.\n"
     "Na R partilhada passam as 2 correntes em sentidos opostos: a corrente real e a diferenca.\n"
     "Comeca sempre pela corrente da malha que estas a percorrer."),
    ("2 malhas: caso tipo", d_e1,
     "=M1: -V1 + R1 I1 + R3 (I1 - I2) = 0\n=M2: R3 (I2 - I1) + R2 I2 + V2 = 0\n"
     "Arrumando:\n=(R1 + R3) I1 - R3 I2 = V1\n=-R3 I1 + (R2 + R3) I2 = -V2\n=Vo = R3 x (I1 - I2)  (+ em cima)\n"
     "Fonte: entras pelo - e sais pelo + -> -V na soma (elevacao).\nCalc: '2 malhas (caso tipo)'."),
    ("Forma matricial", d_mat,
     "Sem fontes de corrente escreve logo a matriz:\n=Rii = soma das R da malha i (Ohm)\n"
     "=Rij = - (R partilhada entre i e j)\n=Vi = soma das ELEVACOES das fontes no sentido da malha i (V)\n"
     "A matriz e simetrica (Rij = Rji): bom teste para erros."),
    ("Fonte de I num ramo exterior", d_fext,
     "Se a fonte so pertence a UMA malha, ja sabes essa corrente:\n=Ik = +Is  (seta no sentido de Ik)\n"
     "=Ik = -Is  (seta ao contrario)\nAqui I2 desce no lado dir. e Is sobe: I2 = -Is.\n"
     "Faz KVL so nas outras malhas.\nNa calc. Sistema 3x3 a eq. I2 = Is entra como linha 0 1 0 | Is."),
    ("Fonte de I interior: Met. 1", d_fint,
     "Fonte partilhada por 2 malhas: a tensao nela (Vf) e desconhecida.\n"
     "Met. 1: poe Vf como incognita e faz KVL em TODAS as malhas (Vf entra como uma fonte de tensao).\n"
     "Junta a equacao da fonte:\n=Is = I2 - I1   (seta para cima, aqui)\nMais 1 incognita (Vf) e mais 1 equacao."),
    ("Supermalha: Met. 2", d_super,
     "Junta as 2 malhas numa SUPERMALHA: KVL no contorno exterior (vermelho), sem passar pela fonte.\n"
     "=-V + R1 I1 + R2 I2 + R3 I2 = 0\n=Is = I2 - I1\nNao precisas de Vf: menos equacoes.\n"
     "Depois, se quiseres Vf, faz KVL numa das malhas."),
    ("Cramer 2x2", d_cr2,
     "=xk = Dk / D\nD: determinante da matriz.\nDk: mesmo determinante com a coluna k trocada por [b].\n"
     "=D = a11 a22 - a12 a21\n!D = 0: sistema singular (sem solucao unica).\nCalc: 'Sistema 2x2'."),
    ("Cramer 3x3: Sarrus", d_sar,
     "Repete as 2 primeiras colunas a direita.\n=D = a11a22a33 + a12a23a31 + a13a21a32\n"
     "=  - a13a22a31 - a12a21a33 - a11a23a32\n"
     "Diagonais para a direita (verde) somam; para a esquerda (vermelho) subtraem.\n"
     "Dk: troca a coluna k por [b] e repete. Calc: 'Sistema 3x3'."),
]


# ------------------------------------------------------------ problemas
PR = [
    ("E1 2 malhas simbolico", d_e1,
     "V1 (+ em cima) a esq., R1 no topo esq., R3 vertical ao centro (Vo, + em cima), R2 no topo dir., "
     "V2 (+ em cima) a dir. I1 e I2 horarias.\nEscreve as equacoes das malhas e Vo.",
     "Metodo das malhas: nao ha fontes de corrente, so KVL em cada malha.\n"
     "R3 e partilhada: R3(I1-I2) na malha 1, R3(I2-I1) na malha 2.\n"
     "Calc '2 malhas (caso tipo)' resolve com numeros.",
     "=M1: -V1 + R1 I1 + R3 (I1 - I2) = 0\n=M2: R3 (I2 - I1) + R2 I2 + V2 = 0\n"
     "(R1 + R3) I1 - R3 I2 = V1\n-R3 I1 + (R2 + R3) I2 = -V2\n=Vo = R3 x (I1 - I2)"),
    ("E2 4 malhas com fontes I", d_e2,
     "Grelha 2x2, correntes horarias. M1 (sup. esq.): 2.75 V no topo (+ esq.). Ramo 1-2: 2 Ohm. "
     "M2: fonte 2 A no lado dir., para baixo (exterior). Ramo 1-3: fonte 5 A para a dir. (interior). "
     "M3: 3 Ohm a esq. Ramo 3-4: 10 V (+ em baixo). M4: 2 Ohm a dir. Correntes de malha?",
     "Fonte 2 A exterior (so da malha 2, no sentido de I2) -> I2 = 2 A.\n"
     "Fonte 5 A interior (malhas 1 e 3) -> supermalha 1+3 (Met. 2) ou Vf nas fontes (Met. 1).\n"
     "M4 fica sozinha: KVL direto.\nCalc 'Sistema 2x2' para I1, I3.",
     "Met. 1 (Vf1 + a dir., Vf2 + em baixo):\n=2.75 + 2(I1-I2) + Vf1 = 0\n=2(I2-I1) - Vf2 = 0\n=-Vf1 - 10 + 3 I3 = 0\n"
     "=10 + 2 I4 = 0 ; 5 = I3 - I1 ; I2 = 2\nMet. 2 (supermalha 1+3):\n=2.75 + 2(I1-I2) - 10 + 3 I3 = 0\n=I3 - I1 = 5\n"
     "Com I2 = 2: 2 I1 + 3 I3 = 11.25 e I3 = I1 + 5\n"
     "I1 = -0.75 A\nI2 = 2 A\nI3 = 4.25 A\nI4 = -5 A\nVf1 = 3 I3 - 10 = 2.75 V\nVf2 = 2(I2 - I1) = 5.5 V"),
    ("P1 2 malhas", d_p1,
     "Esq.: 10 V (+ em cima). Topo esq.: 4 Ohm. Ramo central: 6 Ohm em serie com 2 V (+ em cima). "
     "Topo dir.: 2 Ohm. Dir.: 7 Ohm em serie com 20 V (+ em baixo). Fundo: fio. I1, I2 horarias.\n"
     "Determina I1, I2 e a corrente no ramo central.",
     "So fontes de tensao -> malhas + Cramer 2x2.\n"
     "R11 = 4+6 = 10, R22 = 6+2+7 = 15, R12 = -6.\nCalc 'Sistema 2x2' com 10 -6 | 8 e -6 15 | 22.",
     "=M1: -10 + 4 I1 + 6(I1 - I2) + 2 = 0\n10 I1 - 6 I2 = 8\n=M2: -2 + 6(I2 - I1) + 2 I2 + 7 I2 - 20 = 0\n"
     "-6 I1 + 15 I2 = 22\nD = 150 - 36 = 114\nD1 = 8x15 - (-6)(22) = 252\nD2 = 10x22 - (-6)(8) = 268\n"
     "I1 = 252/114 = 2.211 A\nI2 = 268/114 = 2.351 A\nRamo central (para baixo): I1 - I2 = -0.140 A"),
    ("P2 3 malhas", d_p2,
     "Nos L, M, Rn (nivel medio) e linha de baixo. L-baixo: 6 Ohm + 20 V (+ em cima). L-M: 10 Ohm. "
     "M-baixo: 4 Ohm + 10 V (+ em baixo). M-Rn: 11 Ohm + 8 V (+ a esq.). Rn-baixo: 3 Ohm. "
     "Topo L-Rn: 9 Ohm + 12 V (+ a dir.). Horarias: I1 inf. esq., I2 inf. dir., I3 superior.",
     "3 malhas sem fontes de corrente -> sistema 3x3 resolvido por Cramer (Sarrus).\n"
     "Calc 'Sistema 3x3': 20 -4 -10 | 30 ; -4 18 -11 | -18 ; -10 -11 30 | 20.",
     "=M1: -20 + 6I1 + 10(I1-I3) + 4(I1-I2) - 10 = 0\n20 I1 - 4 I2 - 10 I3 = 30\n"
     "=M2: 10 + 4(I2-I1) + 11(I2-I3) + 8 + 3 I2 = 0\n-4 I1 + 18 I2 - 11 I3 = -18\n"
     "=M3: 9 I3 - 12 - 8 + 11(I3-I2) + 10(I3-I1) = 0\n-10 I1 - 11 I2 + 30 I3 = 20\n"
     "D = 5220\nD1 = 12910, D2 = 3100, D3 = 8920\nI1 = 2.473 A\nI2 = 0.594 A\nI3 = 1.709 A"),
    ("E3 Cramer 3x3", d_e3,
     "Resolve o sistema:\n=-7 = 3 Ia + 7 Ib - 5 Ic\n=4 = Ia + 8 Ic\n=1 = 2 Ia - Ib + 3 Ic",
     "Cramer com a regra de Sarrus: D e os 3 determinantes Da, Db, Dc (coluna trocada por [b]).\n"
     "Atencao aos zeros (Ib nao aparece na 2a eq.: coef. 0).\nCalc 'Sistema 3x3'.",
     "D = det[3 7 -5; 1 0 8; 2 -1 3]\nD = 0 + 112 + 5 - 0 - 21 + 24 = 120\nDa = -64\nDb = -44\nDc = 68\n"
     "Ia = -64/120 = -0.533 A\nIb = -44/120 = -0.367 A\nIc = 68/120 = 0.567 A"),
    ("P3 Fonte I exterior", d_p3,
     "Esq.: 10 V (+ em cima) ate E. E-M: 10 Ohm. M-B (central): 5 Ohm. B-canto inf. dir.: 15 Ohm. "
     "Lado dir.: fonte 4 A para cima. M-Rn: 20 Ohm. Topo M-Rn: 2 Ohm + 20 V (+ a dir.). "
     "Horarias: I1 (10V, 10, 5), I2 (inf. dir.: 20, 4A, 15, 5), I3 (superior: 2, 20V, 20).",
     "A fonte 4 A esta num ramo EXTERIOR (so da malha 2). I2 horaria desce no lado dir. e a fonte sobe "
     "-> I2 = -4 A.\nKVL so nas malhas 1 e 3.\nCalc 'Sistema 3x3', linha de I2: 0 1 0 | -4.",
     "I2 = -4 A\n=M1: -10 + 10 I1 + 5(I1 - I2) = 0\n15 I1 - 5 I2 = 10 -> 15 I1 = -10\nI1 = -0.667 A\n"
     "=M3: 2 I3 - 20 + 20(I3 - I2) = 0\n22 I3 - 20 I2 = 20 -> 22 I3 = -60\nI3 = -2.727 A"),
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


def mesh2(V1, V2, R1, R2, R3):
    D, Dk, x = cramer([[R1 + R3, -R3], [-R3, R2 + R3]], [V1, -V2])
    return x[0], x[1], R3 * (x[0] - x[1])


def need(x):
    if None in x:
        raise ValueError("Preenche todos os campos.")


def c_mesh2(x):
    need(x)
    V1, V2, R1, R2, R3 = x
    A, b = [[R1 + R3, -R3], [-R3, R2 + R3]], [V1, -V2]
    L = ["=(R1+R3) I1 - R3 I2 = V1", "%s I1 - %s I2 = %s" % (g6(A[0][0]), g6(R3), g6(V1)),
         "=-R3 I1 + (R2+R3) I2 = -V2", "%s I1 + %s I2 = %s" % (g6(-R3), g6(A[1][1]), g6(-V2))]
    L += cramer_steps(A, b)
    I1, I2, Vo = mesh2(V1, V2, R1, R2, R3)
    return L + ["=I em R3 (para baixo) = I1 - I2", "I1 - I2 = " + eng(I1 - I2, "A"),
                "=Vo = R3 x (I1 - I2)", "Vo = %s x %s = %s" % (g6(R3), g6(I1 - I2), eng(Vo, "V"))]


# ------------------------------------------------------------ exercicios por calculadora
# Grelhas: valores por linhas [a11, a12, b1, a21, a22, b2] (3x3: 4 por linha).
_T12P3 = "TP12 P3: 30 V (+ em cima); 12 Ohm ate X; 6 Ohm X-massa; 4 Ohm X-A; carga 2 Ohm A-massa (Vx). "
_T12P1 = "TP12 P1: 12 V (+ em cima); 2 Ohm ate X; 6 Ohm X-massa; 3 Ohm X-A; RL = 1.5 Ohm A-massa. "
EX2 = [ex_pr(PR, 2, ["10", "-6", "8", "-6", "15", "22"]),
       (PR[1][0] + " (I1, I3)", PR[1][2] + "\nCom I2 = 2: grelha I1 -> I1, I2 -> I3.",
        ["2", "3", "11.25", "-1", "1", "5"]),
       ("TP12 P3 por malhas", _T12P3 + "Vx por malhas: I2 na carga, Vx = 2 x I2 (= 2 V).",
        ["18", "-6", "30", "-6", "12", "0"]),
       ("TP12 P1 por malhas", _T12P1 + "IL por malhas: IL = I2 (= 1.5 A).",
        ["8", "-6", "12", "-6", "10.5", "0"])]
EX3 = [ex_pr(PR, 3, ["20", "-4", "-10", "30", "-4", "18", "-11", "-18", "-10", "-11", "30", "20"]),
       ex_pr(PR, 4, ["3", "7", "-5", "-7", "1", "0", "8", "4", "2", "-1", "3", "1"]),
       ex_pr(PR, 5, ["15", "-5", "0", "10", "0", "1", "0", "-4", "0", "-20", "22", "20"]),
       (PR[1][0] + " (3x3)", PR[1][2] + "\nSupermalha 1+3, I2 = 2 e I3 - I1 = 5.",
        ["2", "-2", "3", "7.25", "0", "1", "0", "2", "-1", "0", "1", "5"]),
       ("TP12 P2 Vth por malhas", "R1=5k R2=1k R3=3k R4=2k R5=4k R6=1k; fontes 10, 12, 3 e 4 V. "
        "Malhas IA, IB, IC horarias:\n=9k IA - 1k IB - 3k IC = -10\n=-1k IA + 3k IB - 2k IC = 9\n"
        "=-3k IA - 2k IB + 10k IC = -1\nVth = 4 + R6 x IC.",
        ["9k", "-1k", "-3k", "-10", "-1k", "3k", "-2k", "9", "-3k", "-2k", "10k", "-1"])]
EXM = [ex_pr(PR, 0),
       ("TP12 P3 por malhas", _T12P3 + "R2 = 4 + 2 = 6, V2 = 0: Vx = 2 x I2.", ["30", "0", "12", "6", "6"]),
       ("TP12 P1 por malhas", _T12P1 + "R2 = 3 + 1.5, V2 = 0: IL = I2.", ["12", "0", "2", "4.5", "6"])]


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

CALC = [
    ("Sistema 2x2 (Cramer)", lambda: matform("Sistema 2x2 [R][I]=[V]", 2, ex=EX2)),
    ("Sistema 3x3 (Sarrus)", lambda: matform("Sistema 3x3 [R][I]=[V]", 3, ex=EX3)),
    ("2 malhas (caso tipo)", lambda: form("2 malhas (caso tipo)",
                                          [("V1", "V", "fonte esq., + em cima"), ("V2", "V", "fonte dir., + em cima"),
                                           ("R1", "Ohm", "topo esq."), ("R2", "Ohm", "topo dir."),
                                           ("R3", "Ohm", "ramo central (Vo)")], c_mesh2, d_e1s, EXM)),
]


AJUDA = {
    "Sistema 2x2 (Cramer)": ((7, 3),
        "1. Escreve as equacoes das malhas na forma [R][I] = [V], uma linha por malha.\n"
        "2. Na grelha: cada linha e uma equacao; as colunas a sao os coeficientes de I1, I2...; a ultima coluna b e o lado direito.\n"
        "3. Diagonal: soma das R da malha. Fora da diagonal: menos a R partilhada.\n"
        "4. Setas para mudar de casa; EXE resolve pela regra de Cramer, com os determinantes."),
    "Sistema 3x3 (Sarrus)": ((8, 3),
        "1. Escreve as equacoes das malhas na forma [R][I] = [V], uma linha por malha.\n"
        "2. Na grelha: cada linha e uma equacao; as colunas a sao os coeficientes de I1, I2...; a ultima coluna b e o lado direito.\n"
        "3. Diagonal: soma das R da malha. Fora da diagonal: menos a R partilhada.\n"
        "4. Setas para mudar de casa; EXE resolve pela regra de Cramer, com os determinantes."),
    "2 malhas (caso tipo)": ((2, 1, 0),
        "Duas malhas: fonte V1 a esquerda, V2 a direita, R3 no ramo do meio.\n"
        "1. Escreve V1 e V2 (+ em cima) e R1 (topo esquerdo), R2 (topo direito), R3 (meio).\n"
        "2. EXE: monta as 2 equacoes, resolve por Cramer e da I1, I2, a corrente em R3 (I1 - I2) e Vo.\n"
        "!Se o teu circuito for diferente, usa o Sistema 2x2."),
}


def main():
    chapter("TP8 Metodo das malhas", TEORIA, PR, CALC, AJUDA)


if __name__ == "__main__":
    main()
