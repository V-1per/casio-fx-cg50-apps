# ma4: Movimento plano do solido - aceleracoes.
from gint import *
from mal import *
from madraw import *
from math import sqrt, sin, cos, atan2
import biela
import mpre
import mech
from mview import fazer_desenho

PI = 3.141592653589793


def F(x):
    if abs(x) < 1e-9:
        x = 0.0
    return "%.4g" % x


def VF(v):
    return "(" + F(v[0]) + ", " + F(v[1]) + ")"


def mod(v):
    return sqrt(v[0] ** 2 + v[1] ** 2)


def m_draw(g, h=100):
    return fazer_desenho(g()[1], None, h)


# ------------------------------------------------------------ desenhos
@sized(96)
def d_acc(x, y, w, h):
    A = (90, y + 70)
    B = (290, y + 40)
    bar(A[0], A[1], B[0], B[1])
    joint(A[0], A[1])
    joint(B[0], B[1])
    lbl(A[0] - 12, A[1] - 4, "A")
    lbl(B[0] + 4, B[1] + 4, "B")
    vec(A[0], A[1], 40, 10, CZ, "aA")
    vec(B[0], B[1], -40, -6, VD, "-w^2 r")
    vec(B[0], B[1], 6, -40, VM, "alfa x r")
    arc_w(A[0], A[1], 14, True, AZ, "w,alfa")


@sized(96)
def d_rolar(x, y, w, h):
    dline(30, y + 90, 370, y + 60, C_BLACK)
    cx, cy = 200, y + 44
    wheel(cx, cy, 30, AZ)
    wheel(cx, cy, 8, CZ)
    joint(cx, cy - 30)
    lbl(cx + 4, cy - 42, "A")
    lbl(cx + 10, cy - 4, "C")
    vec(cx, cy, -40, 4, VM, "vC")
    lbl(40, y + 60, "contacto: v = 0, a = w^2 R", VD)


# ------------------------------------------------------------ calculos
def arel(x):
    ax, ay, w, al, rx, ry = x
    if None in (ax, ay, w, rx, ry):
        raise ValueError("Preciso de aA, w e rAB (alfa vazio = 0).")
    al = al or 0.0
    t = (-al * ry, al * rx)
    n = (-w * w * rx, -w * w * ry)
    a = (ax + t[0] + n[0], ay + t[1] + n[1])
    L = ["=aB = aA + alfa x rAB - w^2 rAB",
         "=alfa x r = (-alfa ry, alfa rx) = " + VF(t) + "  (|.| = alfa |r| = " + F(abs(al) * mod((rx, ry))) + ")",
         "=-w^2 r = " + VF(n) + "  (|.| = w^2 |r| = " + F(w * w * mod((rx, ry))) + ", de B para A)",
         "=aB = " + VF((ax, ay)) + " + " + VF(t) + " + " + VF(n),
         "=aB = " + VF(a) + ",  |aB| = " + F(mod(a)) + ",  " + F(atan2(a[1], a[0]) * 180 / PI) + " graus"]
    return L, a


def rolar(x):
    R, be, v, a, d, ph = x
    if None in (R, v):
        raise ValueError("Preciso de R (raio que rola) e v do centro.")
    be = be or 0.0
    a = a or 0.0
    d = d or 0.0
    ph = ph or 0.0
    u = (cos(be * PI / 180), sin(be * PI / 180))
    w = -v / R
    al = -a / R
    r = (d * cos(ph * PI / 180), d * sin(ph * PI / 180))
    vC = (v * u[0], v * u[1])
    aC = (a * u[0], a * u[1])
    wr = (-w * r[1], w * r[0])
    vP = (vC[0] + wr[0], vC[1] + wr[1])
    t = (-al * r[1], al * r[0])
    n = (-w * w * r[0], -w * w * r[1])
    aP = (aC[0] + t[0] + n[0], aC[1] + t[1] + n[1])
    L = ["Rola sem deslizar sobre uma superficie a " + F(be) + " graus (por baixo):",
         "=w = -vC/R = " + F(-v) + "/" + F(R) + " = " + F(w) + " rad/s" + biela.sent(w),
         "=alfa = -aC/R = " + F(al) + " rad/s^2" + biela.sent(al),
         "(+ = ao longo da superficie no sentido do angulo; contacto: v = 0)",
         "Ponto P a " + F(d) + " do centro, angulo " + F(ph) + ":  r = " + VF(r),
         "=vP = vC + w x r = " + VF(vC) + " + " + VF(wr) + " = " + VF(vP),
         "=|vP| = " + F(mod(vP)),
         "=aP = aC + alfa x r - w^2 r",
         "=aP = " + VF(aC) + " + " + VF(t) + " + " + VF(n),
         "=aP = " + VF(aP) + ",  |aP| = " + F(mod(aP)) + ",  " + F(atan2(aP[1], aP[0]) * 180 / PI) + " graus"]
    return L, {"w": w, "al": al, "v": vP, "a": aP}


def c_crank(tipo):
    def fn(x):
        if tipo == "H":
            rr, l, h, th, w, al = x
        else:
            rr, l, th, w, al = x
            h = 0
        if None in (rr, l, h, th, w):
            raise ValueError("Faltam dados.")
        return biela.crank(tipo, rr, l, h, th, w, al or 0.0)[1]
    return fn


def _pr():
    P = [("Ex3 Biela com guia: aceleracoes", m_draw(mpre.ex3),
          "Mesmo mecanismo do Ex3 (MA3): OA = 10 cm, AB = 60 cm, AC = 20 cm, wOA = 1.5 rad/s, "
          "epsOA = 2 rad/s^2 (horario). Determine as aceleracoes de B e C e a aceleracao angular de AB.",
          "Velocidades primeiro (wAB = -0.2887 rad/s). aA = epsOA x OA + wOA x (wOA x OA). B na "
          "guia vertical: aB = aB j. aB = aA + epsAB x AB - wAB^2 AB -> 2 equacoes (epsAB, aB). "
          "Depois aC = aA + epsAB x AC - wAB^2 AC. Solver 'Ex3'.",
          "=aA = -epsOA |OA| i + wOA^2 |OA| j = -20 i + 22.5 j cm/s^2\n"
          "=aB j = aA + epsAB x AB - wAB^2 AB\n"
          "x: -epsOA|OA| + epsAB|AB| sqrt3/2 + wAB^2 |AB|/2 = 0\n"
          "y: aB = wOA^2|OA| - epsAB|AB|/2 + wAB^2|AB| sqrt3/2\n"
          "=epsAB = (2/(sqrt3 |AB|))(epsOA|OA| - wAB^2|AB|/2) = 7/(12 sqrt3)\n"
          "=epsAB = 0.337 rad/s^2 (anti-horario)\n"
          "=aB = 22.5 - 10/sqrt3 = 16.73 cm/s^2 (para cima)\n"
          "=aC = aA + epsAB x AC - wAB^2 AC = -13.3 i + 20.6 j cm/s^2\n"
          "=|aC| = 24.52 cm/s^2")]
    P.append(("15.118 Volante a rolar", m_draw(mpre.p15_118),
              "O volante de 500 mm de raio esta preso a um eixo de 40 mm de raio que rola sobre "
              "trilhos a 20 graus. O centro do eixo tem v = 32 mm/s e a = 10 mm/s^2, ambas para "
              "baixo e para a esquerda. Determine a aceleracao (a) do ponto A (topo), (b) do ponto B (base).",
              "Rola sem deslizar com R = 40 mm (o eixo, nao o volante!): w = v/R, alfa = a/R. "
              "aP = aC + alfa x r - w^2 r com r = 500 mm para cima (A) ou para baixo (B). "
              "Calculadora 'Rolamento' ou Solver '15.118'.",
              "\n".join(rolar([40, 20, -32, -10, 500, 90])[0]) + "\n(B: angulo -90)\n" +
              "\n".join(rolar([40, 20, -32, -10, 500, -90])[0][-2:]) +
              "\n=|aA| = " + F(mod(rolar([40, 20, -32, -10, 500, 90])[1]["a"])) +
              " mm/s^2,  |aB| = " + F(mod(rolar([40, 20, -32, -10, 500, -90])[1]["a"])) + " mm/s^2"))
    d, L = biela.crank("H", 75, 250, 150, 0, 16.0)
    P.append(("15.122 Colar D e ponto medio G", m_draw(lambda: mpre.crank_h(0, 16.0, 75.0, 250.0, 150.0, "15.122")),
              "O braco AB (75 mm) tem w = 16 rad/s anti-horario constante; BD = 250 mm; o colar D "
              "desliza 150 mm acima de A. Para theta = 0 determine a aceleracao (a) do colar D, "
              "(b) do ponto medio G de BD.",
              "Velocidades primeiro (wBD). aB = -w^2 rAB (w constante). aD = aB + alfaBD x rBD - "
              "wBD^2 rBD com aDy = 0 (guia horizontal) -> alfaBD e aD. aG = (aB + aD)/2. "
              "Calculadora 'Biela-manivela horizontal'.",
              "\n".join(L) + "\n=(a) aD = " + F(abs(d["aD"][0])) + " mm/s^2 " +
              ("para a direita" if d["aD"][0] > 0 else "para a esquerda") +
              "\n=(b) |aG| = " + F(mod(d["aG"])) + " mm/s^2"))
    for nm, th in (("15.125 theta = 60", 60), ("15.126 theta = 120", 120)):
        d, L = biela.crank("V", 50, 150, 0, th, -900 * PI / 30)
        P.append((nm + " Pistao", m_draw(lambda: mpre.crank_v(th, -900 * PI / 30, 50.0, 150.0)),
                  "A manivela AB (50 mm) gira em torno de A a 900 rpm horario constante; biela BD = "
                  "150 mm. Determine a aceleracao do pistao P quando " + nm.split(" ", 1)[1] + " graus.",
                  "w = 900 pi/30 = 94.25 rad/s. Velocidades (wBD), depois aB = -w^2 rAB e "
                  "aD = aB + alfaBD x rBD - wBD^2 rBD com aDx = 0. Calculadora 'Biela-manivela vertical'.",
                  "\n".join(L) + "\n=aP = " + F(abs(d["aD"][1])) + " mm/s^2 = " + F(abs(d["aD"][1]) / 1000) +
                  " m/s^2 " + ("para cima" if d["aD"][1] > 0 else "para baixo")))
    P.append(("15.129 / 15.130 Barras AB, BDE, CD", m_draw(mpre.p15_129),
              "A barra AB tem w = 6 rad/s horario constante. A(0,0) e C(225,0) fixos, B(0,90), "
              "D(225,180), E(450,270) mm. 15.129: aceleracao de D. 15.130: (a) aceleracao angular de "
              "BDE, (b) aceleracao de E.",
              "Velocidades: vB = (540, 0); vD horizontal (CD vertical) -> wBDE = 0, wCD = -3. "
              "Aceleracoes: aB = -wAB^2 rAB; aD por BDE e por CD (2 eq.). Solver '15.129'.",
              "=vB = -6k x (0, 90) = (540, 0) mm/s\n"
              "=vD = vB + wBDE k x (225, 90) = (540 - 90 wBDE, 225 wBDE), vDy = 0 -> wBDE = 0\n"
              "=vD = (540, 0) -> wCD = -540/180 = -3 rad/s\n"
              "=aB = -36 (0, 90) = (0, -3240) mm/s^2\n"
              "=aD (BDE) = aB + alfaBDE k x (225, 90) = (-90 alfaBDE, -3240 + 225 alfaBDE)\n"
              "=aD (CD) = alfaCD k x (0, 180) - 9 (0, 180) = (-180 alfaCD, -1620)\n"
              "y: -3240 + 225 alfaBDE = -1620 -> alfaBDE = 7.2 rad/s^2 (anti-horario)\n"
              "=aD = (-648, -1620) mm/s^2, |aD| = 1745 mm/s^2 = 1.745 m/s^2\n"
              "=aE = aB + 7.2 k x (450, 180) = (-1296, 0) mm/s^2\n"
              "=15.130: alfaBDE = 7.2 rad/s^2 anti-horario; aE = 1.296 m/s^2 para a esquerda"))
    return P


PR = _pr()

TEORIA = [
    ("Equacao das aceleracoes", d_acc,
     "=aB = aA + aB/A = aA + alfa x rB/A - w^2 rB/A\n"
     "(aB/A)t = alfa x r: perpendicular a AB, |.| = alfa |AB|\n"
     "(aB/A)n = -w^2 r: de B para A, |.| = w^2 |AB|\n"
     "Em componentes: alfa x r = (-alfa ry, alfa rx)."),
    ("Procedimento", None,
     "1) Resolver SEMPRE primeiro as velocidades (w de cada barra).\n"
     "2) Aceleracao do ponto conhecido (manivela: aB = alfa x r - w^2 r; w constante -> so -w^2 r).\n"
     "3) aD = aB + alfaBD x rBD - wBD^2 rBD.\n"
     "4) Restricao: pistao/colar numa guia -> componente perpendicular a guia = 0; "
     "ponto de outra barra com pivo -> escrever aD pelas duas barras.\n"
     "5) 2 equacoes (x, y) -> alfa e a desconhecida."),
    ("Rolamento sem deslizar", d_rolar,
     "Centro C: vC = w R,  aC = alfa R (paralelos a superficie).\n"
     "Ponto de contacto: v = 0 (e o CIR) mas a = w^2 R para o centro!\n"
     "Outro ponto P: aP = aC + alfa x rCP - w^2 rCP.\n"
     "!R e o raio que toca na superficie (ex.: o eixo no 15.118, nao o volante)."),
    ("Aceleracao no CIR e erros comuns", None,
     "O CIR tem v = 0 mas em geral a != 0: NAO se usa o CIR para aceleracoes.\n"
     "alfa nao e w/t: so se alfa for constante e w0 = 0.\n"
     "w constante -> alfa = 0 nessa barra, mas as outras barras tem alfa != 0.\n"
     "Unidades: rpm -> rad/s antes de elevar ao quadrado."),
    ("Biela-manivela: aceleracao do pistao", m_draw(lambda: mpre.crank_v(60, -900 * PI / 30, 50.0, 150.0), 100),
     "=aB = -w^2 rAB (w constante)\n"
     "=aD = aB + alfaBD x rBD - wBD^2 rBD,  aD na direcao da guia\n"
     "Calculadoras 'Biela-manivela' (MA4) dao velocidades E aceleracoes com passos."),
]

CALC = [
    ("aB = aA + alfa x r - w^2 r", lambda: form("Aceleracao relativa", [
        ("aAx", "", ""), ("aAy", "", ""), ("w", "rad/s", "anti-horario +"), ("alfa", "rad/s^2", "vazio = 0"),
        ("rABx", "", "B - A"), ("rABy", "", "")], lambda v: arel(v)[0], d_acc, [
        ("15.129 aD por BDE", "aB = (0, -3240), wBDE = 0, alfaBDE = 7.2, rBD = (225, 90).",
         ["0", "-3240", "0", "7.2", "225", "90"])])),
    ("Rolamento sem deslizar", lambda: form("Rolamento sem deslizar", [
        ("R", "", "raio que toca na superficie"), ("ang. sup.", "graus", "inclinacao (vazio = 0)"),
        ("vC", "", "+ no sentido do angulo"), ("aC", "", "vazio = 0"),
        ("d ponto", "", "distancia ao centro"), ("ang. ponto", "graus", "90 = topo, -90 = base")],
        lambda v: rolar(v)[0], d_rolar, [
        (PR[1][0] + " (A)", PR[1][2], ["40", "20", "-32", "-10", "500", "90"]),
        (PR[1][0] + " (B)", PR[1][2], ["40", "20", "-32", "-10", "500", "-90"])])),
    ("Biela-manivela horizontal (v e a)", lambda: form("Biela-manivela horizontal", [
        ("r = AB", "", ""), ("l = BD", "", ""), ("h", "", "altura da guia acima de A"),
        ("theta", "graus", "AB com a horizontal"), ("w AB", "rad/s", "anti-hor. +"),
        ("alfa AB", "rad/s^2", "vazio = 0")], c_crank("H"), None, [
        (PR[2][0], PR[2][2], ["75", "250", "150", "0", "16", ""])])),
    ("Biela-manivela vertical (v e a)", lambda: form("Biela-manivela vertical", [
        ("r = AB", "", ""), ("l = BD", "", ""), ("theta", "graus", "AB com a vertical"),
        ("w AB", "rad/s", "horario: -n*pi/30"), ("alfa AB", "rad/s^2", "vazio = 0")], c_crank("V"), None, [
        (PR[3][0], PR[3][2], ["50", "150", "60", "-900*pi/30", ""]),
        (PR[4][0], PR[4][2], ["50", "150", "120", "-900*pi/30", ""])])),
]


AJUDA = {
    "aB = aA + alfa x r - w^2 r": ((0, 1),
        "1. Escreve as componentes de aA (x e y).\n"
        "2. Escreve w e alfa do corpo (anti-horario +; alfa vazio = 0). O w costuma vir da analise de velocidades.\n"
        "3. Escreve rAB = B - A.\n"
        "4. EXE: aB = aA + alfa x rAB - w^2 rAB, com |aB| e o angulo."),
    "Rolamento sem deslizar": ((2, 3),
        "1. R: raio que toca na superficie.\n"
        "2. ang. sup.: inclinacao da superficie (vazio = 0, horizontal).\n"
        "3. vC e aC: velocidade e aceleracao do centro (+ no sentido do angulo).\n"
        "4. O ponto: distancia ao centro e angulo (90 = topo, -90 = base).\n"
        "5. EXE: w = -vC/R, alfa = -aC/R e a velocidade e aceleracao do ponto.\n"
        "!O ponto de contacto tem v = 0, mas a aceleracao NAO e zero."),
    "Biela-manivela horizontal (v e a)": ((4, 1),
        "Igual a da velocidade, mas tambem da as aceleracoes.\n"
        "1. Escreve r, l, h, theta (com a horizontal), w AB e alfa AB.\n"
        "2. EXE: velocidades e depois aceleracoes do colar D e da biela."),
    "Biela-manivela vertical (v e a)": ((4, 1),
        "Igual a da velocidade, mas tambem da as aceleracoes.\n"
        "1. Escreve r, l, theta (com a vertical), w AB (horario = negativo) e alfa AB.\n"
        "2. EXE: velocidades e depois aceleracoes do pistao e da biela."),
}


def main():
    chapter("MA4 Mov. plano: aceleracoes", TEORIA, PR, CALC, AJUDA)
