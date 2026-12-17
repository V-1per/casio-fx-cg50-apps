# ma2: Translacao, rotacao em torno de eixo fixo, transmissoes (C8 parte 1).
from gint import *
from mal import *
from madraw import *
from math import sqrt, atan2


# ------------------------------------------------------------ desenhos
@sized(88)
def d_trans(x, y, w, h):
    for ox in (40, 230):
        drect_border(ox, y + 20, ox + 110, y + 70, C_WHITE, 1, AZ)
        joint(ox + 25, y + 35)
        joint(ox + 80, y + 58)
        lbl(ox + 14, y + 22, "A")
        lbl(ox + 84, y + 58, "B")
    vec(160, y + 45, 60, 0, CZ, "")
    vec(65, y + 35, 40, -15, VM, "v")
    vec(120, y + 58, 40, -15, VM, "v")
    lbl(150, y + 74, "vB = vA, aB = aA", AZ)


@sized(90)
def d_rot(x, y, w, h):
    cx, cy = 140, y + 50
    wheel(cx, cy, 36, AZ)
    pin(cx, cy)
    px, py = cx + 25, cy - 26
    bar(cx, cy, px, py, CZ)
    joint(px, py)
    lbl(cx + 2, cy - 22, "r")
    vec(px, py, 26, 25, VM, "v")
    vec(px, py, -16, 17, VD, "an")
    arc_w(cx, cy, 14, True, AZ, "w,alfa")
    lbl(220, y + 14, "v = w r", AZ)
    lbl(220, y + 32, "at = alfa r", AZ)
    lbl(220, y + 50, "an = w^2 r", AZ)
    lbl(220, y + 68, "a = alfa x r + w x (w x r)", AZ)


@sized(92)
def d_polias(x, y, w, h):
    c2 = (130, y + 38)
    c3 = (280, y + 46)
    wheel(c2[0], c2[1], 30, AZ)
    wheel(c2[0], c2[1], 15, AZ)
    wheel(c3[0], c3[1], 38, AZ)
    wheel(c3[0], c3[1], 24, CZ)
    dline(c2[0], c2[1] - 30, c3[0], c3[1] - 38, C_BLACK)
    dline(c2[0], c2[1] + 30, c3[0], c3[1] + 38, C_BLACK)
    dline(c2[0] - 15, c2[1], c2[0] - 15, y + 76, C_BLACK)
    drect_border(c2[0] - 26, y + 76, c2[0] - 4, y + 90, C_WHITE, 1, VD)
    lbl(c2[0] - 52, y + 78, "1", VD)
    lbl(c2[0] - 8, c2[1] - 12, "2")
    lbl(c3[0] - 4, c3[1] - 12, "3")
    lbl(c2[0] + 32, c2[1] - 22, "R2")
    lbl(c2[0] - 30, c2[1] + 2, "r2")
    lbl(c3[0] + 40, c3[1] - 20, "R3")
    joint(c3[0] + 17, c3[1] - 17)
    lbl(c3[0] + 20, c3[1] - 30, "M", VM)


@sized(84)
def d_correia(x, y, w, h):
    cx, cy, r = 200, y + 52, 30
    wheel(cx, cy, r, AZ)
    pin(cx, cy)
    dline(40, y + 50, cx - 24, cy - r + 2, C_BLACK)
    dline(cx + 24, cy - r + 2, 360, y + 50, C_BLACK)
    dline(cx - 24, cy - r + 2, cx + 24, cy - r + 2, C_BLACK)
    joint(90, y + 42)
    lbl(86, y + 46, "A")
    joint(cx, cy - r)
    lbl(cx - 3, cy - r - 14, "B")
    vec(90, y + 42, -36, 0, VM, "v")
    lbl(cx + 34, cy + 2, "r")


@sized(92)
def d_eng(x, y, w, h):
    a = (120, y + 64)
    b = (176, y + 49)
    wheel(a[0], a[1], 24, AZ)
    wheel(b[0], b[1], 34, AZ)
    pin(a[0], a[1])
    bar(a[0], a[1], b[0], b[1], VD)
    joint(b[0], b[1])
    lbl(a[0] - 16, a[1] - 6, "A")
    lbl(b[0] + 6, b[1] - 12, "B")
    lbl(280, y + 70, "rA, rB", CZ)
    lbl(280, y + 10, "braco AB", VD)


# ------------------------------------------------------------ calculos
def lei2(x0, v0, t2, x2):
    """x = c2 t^2 + c1 t + c0 com x(0)=x0, v(0)=v0, x(t2)=x2."""
    c0 = x0
    c1 = v0
    c2 = (x2 - c1 * t2 - c0) / (t2 * t2)
    return c2, c1, c0


def c_lei(x):
    x0, v0, t2, x2, t = x
    if None in (x0, v0, t2, x2):
        raise ValueError("Preciso de x0, v0, t2 e x2.")
    c2, c1, c0 = lei2(x0, v0, t2, x2)
    L = ["=x = c2 t^2 + c1 t + c0,   v = 2 c2 t + c1",
         "t = 0: x = c0 -> c0 = x0 = " + f4(c0),
         "t = 0: v = c1 -> c1 = v0 = " + f4(c1),
         "t = t2: c2 t2^2 + c1 t2 + c0 = x2",
         "=c2 = (x2 - c1 t2 - c0)/t2^2 = (" + f4(x2) + " - " + f4(c1 * t2) + " - " + f4(c0) + ")/" + f4(t2 * t2),
         "=c2 = " + f4(c2),
         "=x(t) = " + f4(c2) + " t^2 + " + f4(c1) + " t + " + f4(c0),
         "=v(t) = " + f4(2 * c2) + " t + " + f4(c1),
         "=a = 2 c2 = " + f4(2 * c2) + " (constante)"]
    if t is not None:
        L += ["Em t = " + f4(t) + ":",
              "=x = " + f4(c2 * t * t + c1 * t + c0),
              "=v = " + f4(2 * c2 * t + c1),
              "=a = " + f4(2 * c2)]
    return L


def polias(x):
    R2, r2, R3, rM, v, a = x
    if None in (R2, r2, R3, rM, v):
        raise ValueError("Preciso de R2, r2, R3, r(M) e v da carga.")
    if a is None:
        a = 0.0
    w2 = v / r2
    e2 = a / r2
    w3 = R2 * w2 / R3
    e3 = R2 * e2 / R3
    an = w3 * w3 * rM
    at = e3 * rM
    am = sqrt(an * an + at * at)
    L = ["Carga 1 presa ao raio r2: v = w2 r2",
         "=w2 = v/r2 = " + f4(v) + "/" + f4(r2) + " = " + f4(w2),
         "=eps2 = a/r2 = " + f4(e2),
         "Correia (sem deslizar) liga R2 e R3: R2 w2 = R3 w3",
         "=w3 = R2 w2/R3 = R2 v/(r2 R3) = " + f4(w3) + " rad/s",
         "=eps3 = R2 a/(r2 R3) = " + f4(e3) + " rad/s^2",
         "Ponto M no raio r(M) = " + f4(rM) + " da polia 3:",
         "=vM = w3 r = " + f4(w3 * rM),
         "=an = w3^2 r = " + f4(w3) + "^2 x " + f4(rM) + " = " + f4(an),
         "=at = eps3 r = " + f4(e3) + " x " + f4(rM) + " = " + f4(at),
         "=aM = sqrt(an^2 + at^2) = " + f4(am)]
    return L, {"w2": w2, "e2": e2, "w3": w3, "e3": e3, "an": an, "at": at, "a": am}


def correia(x):
    r, v, at, rp = x
    if None in (r, v):
        raise ValueError("Preciso de r e v.")
    if at is None:
        at = 0.0
    if rp is None:
        rp = r
    w = v / r
    al = at / r
    an = w * w * rp
    atp = al * rp
    a = sqrt(an * an + atp * atp)
    L = ["Correia sem deslizar: v = w r, at = alfa r (no raio da polia)",
         "=w = v/r = " + f4(v) + "/" + f4(r) + " = " + f4(w) + " rad/s",
         "=alfa = at/r = " + f4(at) + "/" + f4(r) + " = " + f4(al) + " rad/s^2",
         "Ponto no raio " + f4(rp) + ":",
         "=at = alfa r = " + f4(atp),
         "=an = w^2 r = " + f4(w) + "^2 x " + f4(rp) + " = " + f4(an),
         "=a = sqrt(at^2 + an^2) = " + f4(a),
         "Angulo de a com o raio: " + f4(deg(atan2(abs(atp), an))) + " graus",
         "Sentidos: w no sentido em que a correia arrasta a polia; alfa igual a w se a "
         "correia acelera, oposto se trava."]
    return L, {"w": w, "al": al, "an": an, "at": atp, "a": a}


def engrenagem(x):
    wA, wAB, rA, rB = x
    if None in (wA, wAB, rA, rB):
        raise ValueError("Preciso de wA, wAB, rA e rB.")
    wB = (wAB * (rA + rB) - wA * rA) / rB
    L = ["Sinal: anti-horario +, horario - (mesma unidade: rpm ou rad/s)",
         "Ponto de contacto P (no braco, a rA de A):",
         "=vP (engrenagem A) = wA rA = " + f4(wA * rA),
         "=vB (centro de B, no braco) = wAB (rA + rB) = " + f4(wAB * (rA + rB)),
         "=vP (engrenagem B) = vB - wB rB",
         "Sem deslizar: wA rA = wAB (rA + rB) - wB rB",
         "=wB = (wAB (rA + rB) - wA rA)/rB",
         "=wB = (" + f4(wAB * (rA + rB)) + " - " + f4(wA * rA) + ")/" + f4(rB) + " = " + f4(wB),
         ("-> anti-horario" if wB > 0 else "-> horario") if wB else "-> parada",
         "Relativo ao braco: (wB - wAB)/(wA - wAB) = -rA/rB"]
    return L, wB


def c_rot(x):
    w, n, al, r = x
    if w is None and n is None:
        raise ValueError("Da w (rad/s) ou n (rpm).")
    L = []
    if w is None:
        w = rpm(n)
        L.append("=w = n pi/30 = " + f4(n) + " x pi/30 = " + f4(w) + " rad/s")
    else:
        L.append("=n = 30 w/pi = " + f4(w * 30 / 3.141592653589793) + " rpm")
    if al is None:
        al = 0.0
    if r is not None:
        v = w * r
        at = al * r
        an = w * w * r
        L += ["=v = w r = " + f4(v), "=at = alfa r = " + f4(at), "=an = w^2 r = " + f4(an),
              "=a = sqrt(at^2 + an^2) = " + f4(sqrt(at * at + an * an))]
    return L


# ------------------------------------------------------------ conteudo
TEORIA = [
    ("Translacao", d_trans,
     "Todos os segmentos do solido ficam paralelos a si mesmos.\n"
     "=rB = rA + rB/A  (rB/A constante)\n"
     "=vB = vA,   aB = aA\n"
     "Todos os pontos tem a mesma velocidade e aceleracao. As trajetorias podem ser "
     "retas (translacao retilinea) ou curvas (translacao curvilinea)."),
    ("Rotacao em torno de eixo fixo", d_rot,
     "Os pontos descrevem circulos com centro no eixo.\n"
     "=w = d(theta)/dt   [rad/s]\n"
     "=alfa (ou eps) = dw/dt = d2(theta)/dt2   [rad/s^2]\n"
     "=v = w x r,   |v| = w r\n"
     "=a = alfa x r + w x (w x r)\n"
     "=at = alfa r (tangente),   an = w^2 r (para o eixo)"),
    ("Rotacao uniforme e uniformemente variada", d_rot,
     "w constante: theta = theta0 + w t.\n"
     "alfa constante:\n"
     "=w = w0 + alfa t\n"
     "=theta = theta0 + w0 t + alfa t^2/2\n"
     "=w^2 = w0^2 + 2 alfa (theta - theta0)\n"
     "rpm -> rad/s: x pi/30.   1 rot = 2 pi rad."),
    ("Transmissao por correia", d_polias,
     "Correia inextensivel e sem deslizar: todos os pontos da correia tem a mesma velocidade "
     "e a mesma aceleracao tangencial, iguais as dos pontos das polias onde ela toca.\n"
     "=R2 w2 = R3 w3,     R2 eps2 = R3 eps3\n"
     "Carga presa por fio enrolado no raio r: v = w r, a = eps r.\n"
     "Correia cruzada inverte o sentido de rotacao."),
    ("Engrenagens / rodas em contacto", d_eng,
     "No ponto de contacto as duas rodas tem a mesma velocidade (sem deslizar).\n"
     "Eixos fixos: rA wA = rB wB (sentidos opostos para engrenagens externas).\n"
     "Braco AB a rodar (trem epicicloidal): usa velocidades relativas.\n"
     "=vP = wA rA = wAB (rA+rB) - wB rB\n"
     "Calculadora 'Engrenagem com braco'."),
    ("Correia sobre polia (tipo 15.21)", d_correia,
     "A velocidade e a aceleracao da correia dao w e alfa da polia:\n"
     "=w = v/r,   alfa = at/r\n"
     "Um ponto da correia EM CIMA da polia (B) tem tambem aceleracao normal:\n"
     "=an = v^2/r = w^2 r\n"
     "=aB = sqrt(at^2 + an^2)"),
]

PR = [
    ("Ex2 Polias: lei do movimento e ponto M", d_polias,
     "A carga 1 move-se segundo x = c2 t^2 + c1 t + c0. Em t = 0: x0 = 14 cm, v0 = 5 cm/s; "
     "em t2 = 2 s: x2 = 168 cm. R2 = 50, r2 = 25, R3 = 65, r3 = 40 cm. Determine os c e a "
     "velocidade e aceleracao do ponto M (no raio r3 da polia 3) em t1 = 1 s.",
     "1) Usar as condicoes em t = 0 e t2 com x = c2 t^2 + c1 t + c0 e v = 2c2 t + c1 "
     "(calculadora 'Lei x = c2 t^2 + c1 t + c0').\n"
     "2) Fio da carga no raio r2: v = w2 r2. Correia entre R2 e R3: R2 w2 = R3 w3. "
     "3) M roda com a polia 3: an = w3^2 r3, at = eps3 r3 (calculadora 'Polias com correia').",
     "1) t = 0: c0 = x0 = 14 cm, c1 = v0 = 5 cm/s\n"
     "t = 2: 4 c2 + 2(5) + 14 = 168 -> c2 = 144/4 = 36 cm/s^2\n"
     "=x(t) = 36 t^2 + 5 t + 14 (cm),  v(t) = 72 t + 5 (cm/s)\n"
     "2) v = w2 r2 e R2 w2 = R3 w3:\n"
     "=w3 = R2 v/(r2 R3) = 50 (72 t + 5)/(25 x 65) = 2.215 t + 0.154 rad/s\n"
     "=eps3 = dw3/dt = 2.215 rad/s^2\n"
     "Em t = 1 s: w3 = 2.37 rad/s, eps3 = 2.22 rad/s^2\n"
     "3) Ponto M (r3 = 40 cm):\n"
     "=an = w3^2 r3 = 2.369^2 x 40 = 224 cm/s^2\n"
     "=at = eps3 r3 = 2.215 x 40 = 88.6 cm/s^2\n"
     "=aM = sqrt(an^2 + at^2) = 241 cm/s^2\n"
     "=vM = w3 r3 = 94.8 cm/s"),
    ("15.21 Polia esticadora", d_correia,
     "Componentes movidos por uma correia passam sobre uma polia esticadora de 150 mm de raio. "
     "No instante mostrado, a velocidade do ponto A e 400 mm/s para a esquerda e a sua "
     "aceleracao 250 mm/s^2 para a direita. Determine (a) w e alfa da polia, (b) a aceleracao "
     "total do componente em B (no topo da polia).",
     "Correia sem deslizar: v e at da correia sao os da periferia da polia. Em B o componente "
     "descreve um arco de raio 150 mm, logo tem tambem an = v^2/r. Calculadora 'Correia sobre polia'.",
     "(a) w = v/r = 400/150 = 2.667 rad/s (anti-horario: o topo vai para a esquerda)\n"
     "=alfa = at/r = 250/150 = 1.667 rad/s^2 (horario: a correia esta a travar)\n"
     "(b) Em B:\n"
     "=at = 250 mm/s^2 (para a direita)\n"
     "=an = v^2/r = 400^2/150 = 1066.7 mm/s^2 (para baixo, para o centro)\n"
     "=aB = sqrt(250^2 + 1066.7^2) = 1095.6 mm/s^2 = 1.096 m/s^2\n"
     "angulo com a vertical: atan(250/1066.7) = 13.2 graus"),
    ("15.50 Engrenagem com braco", d_eng,
     "A engrenagem A gira a 120 rpm no sentido horario. Sabendo que a velocidade angular do "
     "braco AB e 90 rpm no sentido horario, determine a velocidade angular da engrenagem B. "
     "rA = 60 mm, rB = 90 mm.",
     "O centro A e fixo. O ponto de contacto P tem a mesma velocidade nas duas engrenagens. "
     "vB (centro de B) vem do braco: vB = wAB (rA + rB). Calculadora 'Engrenagem com braco' "
     "(horario = negativo).",
     "Anti-horario +: wA = -120 rpm, wAB = -90 rpm.\n"
     "=vP = wA rA = -120 x 60 = -7200 (mm.rpm)\n"
     "=vB = wAB (rA + rB) = -90 x 150 = -13500\n"
     "=vP = vB - wB rB -> -7200 = -13500 - 90 wB\n"
     "=wB = (-13500 + 7200)/90 = -70 rpm\n"
     "=wB = 70 rpm no sentido horario (7.33 rad/s)"),
]

CALC = [
    ("Lei x = c2 t^2 + c1 t + c0", lambda: form("Lei x = c2 t^2 + c1 t + c0", [
        ("x0", "", "posicao em t = 0"), ("v0", "", "velocidade em t = 0"), ("t2", "s", ""),
        ("x2", "", "posicao em t2"), ("t", "s", "instante pedido (opcional)")], c_lei, None, [
        ex_pr(PR, 0, ["14", "5", "2", "168", "1"])])),
    ("Polias com correia (Ex2)", lambda: form("Polias com correia", [
        ("R2", "", "raio da correia, polia 2"), ("r2", "", "raio do fio da carga"),
        ("R3", "", "raio da correia, polia 3"), ("r(M)", "", "raio do ponto M"),
        ("v carga", "", "no instante pedido"), ("a carga", "", "vazio = 0")],
        lambda v: polias(v)[0], d_polias, [
        ex_pr(PR, 0, ["50", "25", "65", "40", "72*1+5", "72"])])),
    ("Correia sobre polia (15.21)", lambda: form("Correia sobre polia", [
        ("r polia", "", ""), ("v correia", "", ""), ("at correia", "", "vazio = 0"),
        ("r do ponto", "", "vazio = r polia")], lambda v: correia(v)[0], d_correia, [
        ex_pr(PR, 1, ["150", "400", "250", "150"])])),
    ("Engrenagem com braco (15.50)", lambda: form("Engrenagem com braco", [
        ("wA", "rpm", "horario = negativo"), ("wAB", "rpm", "braco"), ("rA", "", ""), ("rB", "", "")],
        lambda v: engrenagem(v)[0], d_eng, [ex_pr(PR, 2, ["-120", "-90", "60", "90"])])),
    ("Rotacao: w, rpm, v, at, an", lambda: form("Rotacao em eixo fixo", [
        ("w", "rad/s", "ou vazio e da n"), ("n", "rpm", ""), ("alfa", "rad/s^2", "vazio = 0"),
        ("r", "", "distancia ao eixo")], c_rot, d_rot)),
]


AJUDA = {
    "Lei x = c2 t^2 + c1 t + c0": ((0, 2),
        "Para um movimento com aceleracao constante (lei de 2o grau).\n"
        "1. Escreve x0 e v0 (posicao e velocidade em t = 0).\n"
        "2. Escreve um instante t2 e a posicao x2 nesse instante (dados do enunciado).\n"
        "3. Opcional: o instante t que queres saber.\n"
        "4. EXE: c0 = x0, c1 = v0, c2 sai de x(t2) = x2; da x(t), v(t) e a = 2 c2."),
    "Polias com correia (Ex2)": ((3, 4),
        "Carga presa por um fio a polia 2; correia liga a polia 2 a polia 3.\n"
        "1. Escreve os raios: R2 (onde passa a correia na polia 2), r2 (onde enrola o fio da carga) e R3 (correia na polia 3).\n"
        "2. r(M): raio do ponto M da polia 3 que queres estudar.\n"
        "3. Escreve v e a da carga no instante pedido (a vazio = 0).\n"
        "4. EXE: w2 = v/r2, w3 = R2 w2/R3 e a velocidade e aceleracao de M (an, at)."),
    "Correia sobre polia (15.21)": ((5, 3),
        "1. Escreve o raio da polia e a velocidade da correia.\n"
        "2. at da correia: a aceleracao dela (vazio = 0).\n"
        "3. r do ponto: distancia ao eixo do ponto que queres (vazio = na periferia).\n"
        "4. EXE: w = v/r, alfa = at/r e a aceleracao do ponto (an = w^2 r, at = alfa r)."),
    "Engrenagem com braco (15.50)": ((4,),
        "Engrenagem A fixa ao eixo, braco AB a rodar e engrenagem B no fim do braco.\n"
        "1. Escreve wA (engrenagem A) e wAB (braco), na mesma unidade (rpm ou rad/s).\n"
        "2. Sinal: anti-horario +, horario -.\n"
        "3. Escreve os raios rA e rB.\n"
        "4. EXE: no ponto de contacto as velocidades sao iguais; da wB e o sentido."),
    "Rotacao: w, rpm, v, at, an": ((1, 2),
        "1. Escreve w (rad/s) OU n (rpm), deixa o outro vazio.\n"
        "2. Escreve alfa (vazio = 0) e a distancia r do ponto ao eixo.\n"
        "3. EXE: converte rpm <-> rad/s e da v = w r, at = alfa r, an = w^2 r."),
}


def main():
    chapter("MA2 Rotacao e transmissoes", TEORIA, PR, CALC, AJUDA)
