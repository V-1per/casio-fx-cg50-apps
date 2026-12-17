# ma3: Movimento plano do solido - velocidades (vel. relativa, projecao, CIR).
from gint import *
from mal import *
from madraw import *
from math import sqrt, sin, cos, atan2
import biela
import mpre
from mview import fazer_desenho

PI = 3.141592653589793


def F(x):
    if abs(x) < 1e-9:
        x = 0.0
    return "%.4g" % x


# ------------------------------------------------------------ desenhos
@sized(92)
def d_plano(x, y, w, h):
    bar(60, y + 70, 120, y + 30)
    joint(60, y + 70)
    joint(120, y + 30)
    lbl(48, y + 72, "A")
    lbl(124, y + 22, "B")
    lbl(150, y + 44, "=", AZ)
    bar(180, y + 70, 240, y + 30, CZ)
    vec(180, y + 70, 30, -10, VM, "vA")
    vec(240, y + 30, 30, -10, VM, "vA")
    lbl(270, y + 44, "+", AZ)
    bar(300, y + 70, 360, y + 30, CZ)
    joint(300, y + 70)
    vec(360, y + 30, 18, 26, VD, "w x r")
    arc_w(300, y + 70, 12, True, AZ, "w")
    lbl(170, y + 78, "translacao", CZ)
    lbl(296, y + 78, "rotacao em A", CZ)


@sized(90)
def d_proj(x, y, w, h):
    bar(80, y + 70, 300, y + 30)
    joint(80, y + 70)
    joint(300, y + 30)
    lbl(70, y + 74, "A")
    lbl(304, y + 22, "B")
    vec(80, y + 70, 50, -40, VM, "vA")
    vec(300, y + 30, 50, 10, VM, "vB")
    dline(80, y + 70, 130, y + 61, VD)
    dline(300, y + 30, 350, y + 21, VD)
    lbl(120, y + 80, "projecoes iguais na direcao AB", VD)


@sized(96)
def d_cir(x, y, w, h):
    I = (200, y + 10)
    A = (120, y + 80)
    B = (290, y + 70)
    dline(I[0], I[1], A[0], A[1], CZ)
    dline(I[0], I[1], B[0], B[1], CZ)
    joint(I[0], I[1])
    lbl(I[0] + 6, I[1] - 4, "I (CIR)", VM)
    bar(A[0], A[1], B[0], B[1])
    joint(A[0], A[1])
    joint(B[0], B[1])
    lbl(A[0] - 12, A[1] - 4, "A")
    lbl(B[0] + 6, B[1] - 12, "B")
    vec(A[0], A[1], 35, 40, VM, "vA")
    vec(B[0], B[1], 30, -38, VM, "vB")


def m_draw(g, h=100):
    return fazer_desenho(g()[1], None, h)


# ------------------------------------------------------------ calculos
def c_crank_h(x):
    rr, l, h, th, w, al = x
    if None in (rr, l, h, th, w):
        raise ValueError("Preciso de r, l, h, theta e w.")
    d, L = biela.crank("H", rr, l, h, th, w, al or 0.0)
    return L


def c_crank_v(x):
    rr, l, th, w, al = x
    if None in (rr, l, th, w):
        raise ValueError("Preciso de r, l, theta e w.")
    d, L = biela.crank("V", rr, l, 0, th, w, al or 0.0)
    return L


def c_guias(x):
    Lb, ang, fa, fb, quem, v, d = x
    if None in (Lb, ang, fa, fb, quem, v):
        raise ValueError("Preciso de L, angulo, guias, quem e v.")
    r, L = biela.guias2(Lb, ang, fa, fb, int(quem), v, d)
    return L


def c_rel(x):
    vax, vay, w, rx, ry = x
    if None in (vax, vay, w, rx, ry):
        raise ValueError("Preciso de vA, w e rAB.")
    wr = (-w * ry, w * rx)
    vb = (vax + wr[0], vay + wr[1])
    return ["=vB = vA + w x rAB",
            "=w x rAB = (-w ry, w rx) = (" + F(wr[0]) + ", " + F(wr[1]) + ")",
            "=vB = (" + F(vax) + ", " + F(vay) + ") + (" + F(wr[0]) + ", " + F(wr[1]) + ")",
            "=vB = (" + F(vb[0]) + ", " + F(vb[1]) + "),  |vB| = " + F(sqrt(vb[0] ** 2 + vb[1] ** 2)),
            "angulo de vB: " + F(atan2(vb[1], vb[0]) * 180 / PI) + " graus",
            "|w x r| = |w| |rAB| = " + F(abs(w) * sqrt(rx * rx + ry * ry)) + " (perpendicular a AB)"]


def c_proj(x):
    va, aa, ab, bb = x
    if None in (va, aa, ab, bb):
        raise ValueError("Preciso de |vA|, angulos de vA, AB e vB.")
    u = (cos(ab * PI / 180), sin(ab * PI / 180))
    pa = va * (cos(aa * PI / 180) * u[0] + sin(aa * PI / 180) * u[1])
    cb = cos(bb * PI / 180) * u[0] + sin(bb * PI / 180) * u[1]
    if abs(cb) < 1e-12:
        raise ValueError("vB perpendicular a AB: a projecao nao da |vB| (usa o CIR).")
    vb = pa / cb
    return ["Teorema da projecao: vA . uAB = vB . uAB",
            "=vA cos(angulo vA-AB) = vB cos(angulo vB-AB)",
            "=projecao de vA em AB = " + F(va) + " x cos(" + F(aa - ab) + ") = " + F(pa),
            "=vB = " + F(pa) + "/cos(" + F(bb - ab) + ") = " + F(vb),
            "(vB negativo: sentido oposto ao angulo dado)"]


def c_cir(x):
    ax, ay, aa, va, bx, by, ba, px, py = x
    if None in (ax, ay, aa, va, bx, by, ba):
        raise ValueError("Preciso de A, angulo e |vA|, B e angulo de vB.")
    # I esta na perpendicular a vA por A e na perpendicular a vB por B
    na = (-sin(aa * PI / 180), cos(aa * PI / 180))
    nb = (-sin(ba * PI / 180), cos(ba * PI / 180))
    det = na[0] * (-nb[1]) - na[1] * (-nb[0])
    if abs(det) < 1e-12:
        return ["!vA e vB paralelas: perpendiculares paralelas.",
                "Se AB nao e perpendicular a v: translacao instantanea (w = 0, vB = vA).",
                "Se AB e perpendicular a v: I na reta AB (usa semelhanca de triangulos)."]
    dx, dy = bx - ax, by - ay
    t = (dx * (-nb[1]) - dy * (-nb[0])) / det
    I = (ax + t * na[0], ay + t * na[1])
    dA = sqrt((ax - I[0]) ** 2 + (ay - I[1]) ** 2)
    dB = sqrt((bx - I[0]) ** 2 + (by - I[1]) ** 2)
    w = va / dA
    L = ["I = intersecao das perpendiculares a vA (por A) e a vB (por B)",
         "=I = (" + F(I[0]) + ", " + F(I[1]) + ")",
         "=AI = " + F(dA) + ",  BI = " + F(dB),
         "=w = vA/AI = " + F(va) + "/" + F(dA) + " = " + F(w) + " rad/s",
         "=vB = w BI = " + F(w * dB)]
    if px is not None and py is not None:
        dP = sqrt((px - I[0]) ** 2 + (py - I[1]) ** 2)
        L.append("=vP = w PI = " + F(w) + " x " + F(dP) + " = " + F(w * dP))
    L.append("Sentido de w: o que faz A rodar em torno de I no sentido de vA.")
    return L


def res(L, fim):
    return "\n".join(L) + "\n" + fim


def _pr_crank(tipo, rr, l, h, th, w, fim):
    d, L = biela.crank(tipo, rr, l, h, th, w)
    i = L.index("ACELERACOES:")
    return res(L[:i], fim(d))


RPM160 = 160 * PI / 30
RPM1000 = -1000 * PI / 30


def _pr():
    P = [("Ex3 Biela com guia: velocidades", m_draw(mpre.ex3),
          "Mecanismo plano: OA = 10 cm roda em O com wOA = 1.5 rad/s, epsOA = 2 rad/s^2; barra "
          "AB = 60 cm (30 graus com a vertical) com B numa guia vertical; C em AB com AC = 20 cm. "
          "Determine as velocidades de B e C e a velocidade angular de AB.",
          "A roda em torno de O: vA = wOA x OA. B so se move na vertical. A e B no mesmo solido: "
          "vB = vA + wAB x AB (2 equacoes escalares: wAB e vB). Depois vC = vA + wAB x AC. "
          "Verificar com o teorema da projecao. Solver: exemplo 'Ex3'.",
          "OA = -10 j, AB = 60(-i/2 - sqrt3/2 j) cm, wOA = 1.5 k\n"
          "=vA = wOA x OA = 1.5 k x (-10 j) = 15 i cm/s\n"
          "=vB j = vA + wAB k x AB = 15 i + wAB 60 (sqrt3/2 i - 1/2 j)\n"
          "x: 15 + (sqrt3/2) 60 wAB = 0\n"
          "y: vB = -30 wAB\n"
          "=wAB = -15/(30 sqrt3) = -1/(2 sqrt3) = -0.2887 rad/s (horario)\n"
          "=vB = 15/sqrt3 = 8.66 cm/s (para cima)\n"
          "AC = 20(-1/2, -sqrt3/2): wAB k x AC = wAB (17.32, -10) = (-5, 2.887)\n"
          "=vC = vA + wAB x AC = 10 i + 2.887 j = 10 i + (5/sqrt3) j\n"
          "=|vC| = sqrt(100 + 25/3) = 10.41 cm/s\n"
          "Verificacao (projecao em AB): vA.uAB = vB.uAB = vC.uAB = -7.5 cm/s.")]
    d, L = biela.guias2(500, -50, 90, 165, 2, 150)
    P.append(("15.38 Barra AB em 2 fendas (theta 40)", m_draw(mpre.p15_38),
              "O movimento da barra AB (500 mm) e guiado por pinos em A e B que deslizam nas fendas "
              "(A vertical; B a 15 graus). theta = 40 graus e o pino B desloca-se para cima e para a "
              "esquerda a 150 mm/s. Determine (a) w da barra, (b) a velocidade de A.",
              "vA vertical, vB ao longo da fenda (165 graus). vB = vA + w x rAB da 2 equacoes "
              "(x, y) em w e vA. Alternativa: CIR (perpendiculares a vA e vB). Calculadora "
              "'Barra com 2 guias' ou Solver '15.38'.",
              res(L, "=(a) w = " + F(abs(d["w"])) + " rad/s" + biela.sent(d["w"]) +
                  "\n=(b) vA = " + F(abs(d["sA"])) + " mm/s " + ("para cima" if d["sA"] > 0 else "para baixo"))))
    d, L = biela.guias2(500, -60, 90, 165, 1, -250)
    P.append(("15.39 Barra AB em 2 fendas (theta 30)", m_draw(mpre.p15_39),
              "Mesma barra (500 mm), theta = 30 graus e o pino A desloca-se para baixo a 250 mm/s "
              "(constante). Determine (a) w da barra, (b) a velocidade do pino B.",
              "Igual ao 15.38 mas a velocidade conhecida e a de A. Calculadora 'Barra com 2 guias' "
              "(quem = 1).",
              res(L, "=(a) w = " + F(abs(d["w"])) + " rad/s" + biela.sent(d["w"]) +
                  "\n=(b) vB = " + F(abs(d["sB"])) + " mm/s ao longo da fenda (15 graus)")))
    for nm, th in (("15.55 (a) theta = 0", 0), ("15.55 (b) theta = 90", 90), ("15.56 theta = 60", 60)):
        P.append((nm + " Manivela-colar", m_draw(lambda: mpre.crank_h(th, RPM160)),
                  "Manivela AB = 150 mm com 160 rpm anti-horario constante; barra BD = 500 mm; o colar "
                  "D desliza numa barra horizontal 300 mm acima de A. Determine w de BD e a velocidade "
                  "do colar D quando " + nm.split(" ", 1)[1] + ".",
                  "vB = wAB x AB (perpendicular a AB). D so se move na horizontal: vDy = 0 em "
                  "vD = vB + wBD x BD. Calculadora 'Biela-manivela horizontal' ou Solver.",
                  _pr_crank("H", 150, 500, 300, th, RPM160,
                            lambda d: "=wBD = " + F(abs(d["wBD"])) + " rad/s" + biela.sent(d["wBD"]) +
                            "\n=vD = " + F(abs(d["vD"][0])) + " mm/s " + ("para a direita" if d["vD"][0] > 0 else "para a esquerda"))))
    for nm, th in (("15.57 (a) theta = 0", 0), ("15.57 (b) theta = 90", 90), ("15.58 theta = 60", 60)):
        P.append((nm + " Biela-manivela", m_draw(lambda: mpre.crank_v(th, RPM1000)),
                  "Biela-manivela de motor: l = 160 mm, b = 60 mm; a manivela AB gira a 1000 rpm no "
                  "sentido horario. Determine a velocidade do pistao P e w da biela quando " +
                  nm.split(" ", 1)[1] + ".",
                  "vB = w x AB (|vB| = w b). O pistao D so se move na vertical: vDx = 0 em "
                  "vD = vB + wBD x BD. Ou teorema da projecao em BD. Calculadora 'Biela-manivela "
                  "vertical' (w = -1000*pi/30).",
                  _pr_crank("V", 60, 160, 0, th, RPM1000,
                            lambda d: "=vP = " + F(abs(d["vD"][1])) + " mm/s " + ("para cima" if d["vD"][1] > 0 else ("para baixo" if d["vD"][1] < 0 else "")) +
                            "\n=w biela = " + F(abs(d["wBD"])) + " rad/s" + biela.sent(d["wBD"]))))
    P.append(("15.82 Quatro barras: w de BD", m_draw(mpre.p15_82),
              "No instante mostrado wAB = 15 rad/s no sentido horario. A(0.6, 0.45) fixo, "
              "B(0.6, 0.25), D(0, 0), E(0.2, 0) fixo (m). Determine (a) w de BD, (b) a velocidade "
              "do ponto medio de BD.",
              "vB perpendicular a AB (AB vertical -> vB horizontal). vD perpendicular a DE (DE "
              "horizontal -> vD vertical). vD = vB + wBD x BD da wBD e vD. Ponto medio: "
              "(vB + vD)/2. Ou CIR de BD. Solver '15.82'.",
              "=vB = wAB x rAB = -15 k x (0, -0.2) = (-3, 0) m/s\n"
              "rBD = D - B = (-0.6, -0.25)\n"
              "=vD = vB + wBD k x rBD = (-3 + 0.25 wBD, -0.6 wBD)\n"
              "vD vertical -> -3 + 0.25 wBD = 0\n"
              "=wBD = 12 rad/s (anti-horario)\n"
              "=vD = (0, -7.2) m/s\n"
              "=vM = (vB + vD)/2 = (-1.5, -3.6) m/s\n"
              "=|vM| = 3.9 m/s, a 67.4 graus abaixo da horizontal (para a esquerda)"))
    d, L = biela.guias2(400, 30, 0, 90, 2, -1000, 800)
    P.append(("15.84 Barra ABD em 2 pistas", m_draw(mpre.p15_84),
              "A barra ABD e guiada por roletes em A (pista horizontal) e B (pista vertical). "
              "AB = BD = 400 mm, beta = 60 graus (com a vertical) e a velocidade do rolete B e "
              "1000 mm/s para baixo. Determine (a) w da barra, (b) a velocidade de D.",
              "vA horizontal, vB vertical: vB = vA + w x rAB (2 eq.). Depois vD = vA + w x rAD. "
              "Calculadora 'Barra com 2 guias' (angulo da barra 30 graus, d = 800) ou Solver.",
              res(L, "=(a) w = " + F(abs(d["w"])) + " rad/s" + biela.sent(d["w"]) +
                  "\n=(b) |vD| = " + F(sqrt(d["vD"][0] ** 2 + d["vD"][1] ** 2)) + " mm/s")))
    return P


PR = _pr()

TEORIA = [
    ("Movimento plano = translacao + rotacao", d_plano,
     "Todos os pontos se movem em planos paralelos. Qualquer movimento plano e a soma de uma "
     "TRANSLACAO com um ponto A e uma ROTACAO em torno de A.\n"
     "w (velocidade angular) e alfa sao os mesmos qualquer que seja o ponto de referencia."),
    ("Equacao das velocidades", d_plano,
     "=vB = vA + vB/A = vA + w x rB/A\n"
     "Em componentes (w = w k, rB/A = (rx, ry)):\n"
     "=w x r = (-w ry, w rx)\n"
     "=vBx = vAx - w ry,   vBy = vAy + w rx\n"
     "vB/A e perpendicular a AB e vale w |AB|. Sinal: anti-horario +."),
    ("Procedimento (2 equacoes escalares)", None,
     "1) Ponto com movimento conhecido (manivela: vA = w x rOA; pino em guia: direcao).\n"
     "2) Escrever vB = vA + w x rAB com as incognitas (ex.: w e |vB|).\n"
     "3) Separar em x e y: 2 equacoes, 2 incognitas.\n"
     "4) Pontos extra do mesmo solido: vC = vA + w x rAC.\n"
     "5) Verificar com a projecao ou o CIR."),
    ("Teorema da projecao das velocidades", d_proj,
     "A distancia AB nao muda, logo as projecoes de vA e vB na reta AB sao iguais:\n"
     "=vA . uAB = vB . uAB\n"
     "=vA cos(alfa_A) = vB cos(alfa_B)\n"
     "Da |vB| diretamente quando se conhece a direcao de vB (ex.: pistao). Nao da w. "
     "Calculadora 'Projecao'."),
    ("Centro instantaneo de rotacao (CIR)", d_cir,
     "No instante considerado o solido roda em torno de um ponto I com v = 0.\n"
     "I esta na perpendicular a vA tirada por A e na perpendicular a vB tirada por B.\n"
     "=w = vA/AI,   vB = w BI,   vP = w PI (perpendicular a IP)\n"
     "Rolamento sem deslizar: I = ponto de contacto."),
    ("CIR: casos especiais", d_cir,
     "vA paralela a vB e AB nao perpendicular a elas: I no infinito -> TRANSLACAO instantanea "
     "(w = 0, todos os pontos com a mesma v; ex.: biela no 15.55 b).\n"
     "vA paralela a vB e AB perpendicular: I na reta AB, encontrado por semelhanca de "
     "triangulos (une as pontas de vA e vB).\n"
     "!I tem v = 0 mas a sua aceleracao NAO e zero."),
    ("Biela-manivela", m_draw(lambda: mpre.crank_v(60, RPM1000), 100),
     "Manivela AB (r) com w; biela BD (l); pistao/colar D numa guia.\n"
     "=vB = w x rAB  (|vB| = w r)\n"
     "=vD = vB + wBD x rBD com a componente de vD perpendicular a guia = 0\n"
     "Pontos mortos (B alinhado com D): vD = 0. Com B no topo da manivela vertical "
     "(15.57 b): wBD = 0 (translacao instantanea) e vD = vB."),
    ("Barra com 2 guias / roletes", m_draw(mpre.p15_84, 100),
     "Pinos A e B em fendas: so a direcao de vA e vB e conhecida.\n"
     "=sB uB = sA uA + w x rAB\n"
     "2 equacoes (x, y) em w e na velocidade desconhecida.\n"
     "Rapido: CIR = intersecao das perpendiculares as fendas por A e B."),
    ("Qual metodo usar?", None,
     "So |vB| com direcao conhecida -> PROJECAO.\n"
     "w e v de varios pontos -> CIR (geometria simples) ou vB = vA + w x r (sempre funciona).\n"
     "Mecanismos com varias barras -> barra a barra, comecando na que tem w dado.\n"
     "Duvidas ou mecanismo novo -> SOLVER (menu principal): pontos, corpos, ligacoes, entrada."),
]

CALC = [
    ("Biela-manivela horizontal (colar)", lambda: form("Biela-manivela horizontal", [
        ("r = AB", "", "manivela"), ("l = BD", "", "biela"), ("h", "", "altura da guia acima de A"),
        ("theta", "graus", "AB com a horizontal"), ("w AB", "rad/s", "anti-hor. +; rpm*pi/30"),
        ("alfa AB", "rad/s^2", "vazio = 0")], c_crank_h, None, [
        (PR[3][0], PR[3][2], ["150", "500", "300", "0", "160*pi/30", ""]),
        (PR[4][0], PR[4][2], ["150", "500", "300", "90", "160*pi/30", ""]),
        (PR[5][0], PR[5][2], ["150", "500", "300", "60", "160*pi/30", ""]),
        ("MA4 15.122", "Braco AB 75 mm a 16 rad/s anti-hor., BD 250 mm, colar 150 mm acima, theta 0.",
         ["75", "250", "150", "0", "16", ""])])),
    ("Biela-manivela vertical (pistao)", lambda: form("Biela-manivela vertical", [
        ("r = AB", "", "manivela (b)"), ("l = BD", "", "biela"),
        ("theta", "graus", "AB com a vertical"), ("w AB", "rad/s", "horario: -n*pi/30"),
        ("alfa AB", "rad/s^2", "vazio = 0")], c_crank_v, None, [
        (PR[6][0], PR[6][2], ["60", "160", "0", "-1000*pi/30", ""]),
        (PR[7][0], PR[7][2], ["60", "160", "90", "-1000*pi/30", ""]),
        (PR[8][0], PR[8][2], ["60", "160", "60", "-1000*pi/30", ""]),
        ("MA4 15.125", "Manivela 50 mm a 900 rpm horario, biela 150 mm, theta 60.", ["50", "150", "60", "-900*pi/30", ""]),
        ("MA4 15.126", "Manivela 50 mm a 900 rpm horario, biela 150 mm, theta 120.", ["50", "150", "120", "-900*pi/30", ""])])),
    ("Barra com 2 guias", lambda: form("Barra com 2 guias", [
        ("L = AB", "", ""), ("ang. barra", "graus", "direcao de A para B (de x)"),
        ("guia A", "graus", "direcao da fenda de A"), ("guia B", "graus", "direcao da fenda de B"),
        ("conhecida", "", "1 = vA, 2 = vB"), ("v", "", "ao longo da guia (sinal!)"),
        ("d (ponto D)", "", "dist. A->D na barra (opc.)")], c_guias, None, [
        (PR[1][0], PR[1][2], ["500", "-50", "90", "165", "2", "150", ""]),
        (PR[2][0], PR[2][2], ["500", "-60", "90", "165", "1", "-250", ""]),
        (PR[10][0], PR[10][2], ["400", "30", "0", "90", "2", "-1000", "800"])])),
    ("CIR (centro instantaneo)", lambda: form("CIR", [
        ("xA", "", ""), ("yA", "", ""), ("ang. vA", "graus", ""), ("|vA|", "", ""),
        ("xB", "", ""), ("yB", "", ""), ("ang. vB", "graus", ""),
        ("xP", "", "ponto extra (opcional)"), ("yP", "", "")], c_cir, d_cir)),
    ("Projecao das velocidades", lambda: form("Teorema da projecao", [
        ("|vA|", "", ""), ("ang. vA", "graus", "de x"), ("ang. AB", "graus", "de A para B"),
        ("ang. vB", "graus", "direcao conhecida de vB")], c_proj, d_proj)),
    ("vB = vA + w x rAB", lambda: form("Velocidade relativa", [
        ("vAx", "", ""), ("vAy", "", ""), ("w", "rad/s", "anti-horario +"),
        ("rABx", "", "B - A"), ("rABy", "", "")], c_rel, d_plano)),
]


AJUDA = {
    "Biela-manivela horizontal (colar)": ((6, 8),
        "Manivela AB roda em A; biela BD; o colar D anda numa guia horizontal.\n"
        "1. Escreve r = AB, l = BD e h (altura da guia acima de A; 0 se passa em A).\n"
        "2. theta: angulo de AB com a horizontal, na posicao pedida.\n"
        "3. w AB: anti-horario +; em rpm escreve n*pi/30. alfa AB vazio = 0.\n"
        "4. EXE: velocidade do colar D, w da biela e os passos."),
    "Biela-manivela vertical (pistao)": ((6, 8),
        "Motor: manivela AB, biela BD, pistao D na vertical de A.\n"
        "1. Escreve r = AB e l = BD.\n"
        "2. theta: angulo de AB com a vertical.\n"
        "3. w AB: horario = negativo (ex.: -2000*pi/30). alfa AB vazio = 0.\n"
        "4. EXE: velocidade do pistao, w da biela e os passos."),
    "Barra com 2 guias": ((7, 1),
        "Barra AB com A e B a deslizar em duas guias (fendas).\n"
        "1. Escreve o comprimento L = AB e o angulo da barra (de A para B, medido de x).\n"
        "2. Escreve a direcao de cada guia (angulo da fenda de A e da de B).\n"
        "3. Conhecida: 1 se sabes vA, 2 se sabes vB. Em v escreve esse valor, com sinal ao longo da guia.\n"
        "4. Opcional: d, distancia de A a um ponto D da barra.\n"
        "5. EXE: resolve vB = vA + w x rAB e da a outra velocidade e w."),
    "CIR (centro instantaneo)": ((4, 5),
        "1. Escreve as coordenadas de A, o angulo de vA (de x) e |vA|.\n"
        "2. Escreve as coordenadas de B e o angulo de vB (so a direcao).\n"
        "3. Opcional: um ponto P para saber vP.\n"
        "4. EXE: o CIR I e o cruzamento das perpendiculares a vA (por A) e a vB (por B).\n"
        "=w = vA / AI ; vB = w BI ; vP = w PI"),
    "Projecao das velocidades": ((3,),
        "Usa quando sabes vA e so a DIRECAO de vB.\n"
        "1. Escreve |vA| e o angulo de vA (de x).\n"
        "2. Escreve o angulo da barra AB (de A para B) e o angulo de vB.\n"
        "3. EXE: as projecoes de vA e vB sobre AB sao iguais; da |vB|.\n"
        "!Nao serve se vB for perpendicular a AB: usa o CIR."),
    "vB = vA + w x rAB": ((1, 2),
        "1. Escreve as componentes de vA (x e y).\n"
        "2. Escreve w (anti-horario +).\n"
        "3. Escreve rAB = B - A (componentes x e y).\n"
        "4. EXE: vB = vA + w x rAB, com |vB| e o angulo."),
}


def main():
    chapter("MA3 Mov. plano: velocidades", TEORIA, PR, CALC, AJUDA)
