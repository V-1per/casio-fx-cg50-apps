# ma5: Dinamica do ponto material (Newton, energia, impulso, mola, atrito).
# Teoria: Beer & Johnston, Dinamica, caps. 12-14; notacao das resolucoes (T, V, U(nc), S(F)).
from gint import *
from mal import *
from madraw import *
from math import sqrt, sin, cos

G = 9.81
PI = 3.141592653589793


def F(x):
    if abs(x) < 1e-9:
        x = 0.0
    return "%.4g" % x


def r(g):
    return g * PI / 180


# ------------------------------------------------------------ desenhos
@sized(100)
def d_tubo(x, y, w, h):
    # tubo: A no topo, arco ate C, B em baixo, rampa BD com mola
    px = None
    for i in range(25):
        a = r(100 + i * 7.5)
        q = (140 + int(60 * cos(a)), y + 40 - int(36 * sin(a)))
        if px:
            dline(px[0], px[1], q[0], q[1], AZ)
        px = q
    dline(px[0], px[1], 200, y + 88, AZ)
    dline(200, y + 88, 330, y + 50, AZ)
    spring(290, y + 62, 340, y + 47)
    joint(130, y + 4)
    lbl(116, y + 2, "A")
    joint(86, y + 60)
    lbl(70, y + 58, "C")
    lbl(196, y + 90, "B", C_BLACK)
    lbl(276, y + 70, "D", C_BLACK)
    vec(86, y + 60, 0, 30, CZ, "G")
    vec(86, y + 60, 34, -10, VD, "N")
    lbl(300, y + 76, "beta", CZ)


@sized(90)
def d_plano(x, y, w, h):
    dline(40, y + 84, 360, y + 84, C_BLACK)
    dline(40, y + 84, 340, y + 14, C_BLACK)
    cx, cy = 200, y + 47
    drect_border(cx - 12, cy - 18, cx + 12, cy, C_WHITE, 1, VD)
    vec(cx, cy - 9, 0, 40, CZ, "mg")
    vec(cx, cy - 9, -12, -40, VD, "N")
    vec(cx, cy - 9, -40, 9, VM, "F at")
    lbl(80, y + 70, "beta", CZ)


@sized(90)
def d_curva(x, y, w, h):
    cx, cy = 200, y + 20
    px = None
    for i in range(19):
        a = r(200 + i * 7.8)
        q = (cx + int(70 * cos(a)), cy - int(70 * sin(a)))
        if px:
            dline(px[0], px[1], q[0], q[1], AZ)
        px = q
    P = (cx - 50, cy + 49)
    joint(P[0], P[1])
    vec(P[0], P[1], 35, -34, VD, "N")
    vec(P[0], P[1], 0, 34, CZ, "mg")
    lbl(cx + 4, cy - 4, "centro", CZ)
    lbl(250, y + 70, "m v^2/rho = N - (peso p/ fora)", AZ)


# ------------------------------------------------------------ calculos
def energia(x):
    m, v1, h1, h2, U, c, x1, x2 = x
    if v1 is None:
        raise ValueError("Preciso de v1.")
    m = m or 1.0
    h1, h2, U, c, x1, x2 = h1 or 0.0, h2 or 0.0, U or 0.0, c or 0.0, x1 or 0.0, x2 or 0.0
    T1 = m * v1 * v1 / 2
    V1 = m * G * h1 + c * x1 * x1 / 2
    V2g = m * G * h2
    V2e = c * x2 * x2 / 2
    T2 = T1 + V1 + U - V2g - V2e
    L = ["=T1 + V1 + U(nc) = T2 + V2",
         "=T1 = m v1^2/2 = " + F(T1) + " J",
         "=V1 = m g h1 + c xi1^2/2 = " + F(V1) + " J",
         "=V2 = m g h2 + c xi2^2/2 = " + F(V2g + V2e) + " J",
         "=U(nc) (atrito, forcas aplicadas) = " + F(U) + " J",
         "=T2 = " + F(T1) + " + " + F(V1) + " + " + F(U) + " - " + F(V2g + V2e) + " = " + F(T2) + " J"]
    if T2 < -1e-6 * max(1.0, abs(T1) + abs(V1)):
        L.append("!T2 < 0: o ponto nao chega a posicao 2.")
        return L, None
    v2 = sqrt(max(0.0, 2 * T2 / m))
    L += ["=v2 = sqrt(2 T2/m) = sqrt(v1^2 + 2 g (h1 - h2) + ...)", "=v2 = " + F(v2) + " m/s"]
    if m == 1.0 and x[0] is None:
        L.append("(m vazio = 1 kg: v2 nao depende de m se so houver peso)")
    return L, v2


def normal(x):
    m, v, rho, ph = x
    if None in (m, v, rho):
        raise ValueError("Preciso de m, v e rho.")
    ph = 0.0 if ph is None else ph
    an = v * v / rho
    gp = m * G * cos(r(ph))
    N = m * an + gp
    L = ["2a lei na direcao normal (para o centro):",
         "=m an = N - (componente do peso para fora do centro)",
         "=an = v^2/rho = " + F(v) + "^2/" + F(rho) + " = " + F(an) + " m/s^2",
         "=peso para fora = m g cos(phi) = " + F(m) + " x 9.81 x cos(" + F(ph) + ") = " + F(gp) + " N",
         "=N = m v^2/rho + m g cos(phi) = " + F(m * an) + " + " + F(gp),
         "=N = " + F(N) + " N  (forca na parede: igual e oposta)",
         "phi = angulo entre o peso e a normal para FORA (0 = fundo do arco, 180 = topo)"]
    if N < 0:
        L.append("!N < 0: perde o contacto (ou encosta a parede do outro lado do tubo).")
    return L, N


def impulso(x):
    v1, be, mu, tau, s = x
    if None in (v1, be, tau):
        raise ValueError("Preciso de v1, beta e tau (mu vazio = 0).")
    mu = mu or 0.0
    s = 1 if (s is None or s >= 0) else -1
    # eixo x no sentido do movimento; subir (s=1): peso contra; descer: peso a favor
    ax = -s * G * sin(r(be)) - mu * G * cos(r(be))
    v2 = v1 + ax * tau
    L = ["Eixo x no sentido do movimento (" + ("a subir" if s > 0 else "a descer") + "):",
         "=m v2 - m v1 = S(G) + S(N) + S(F)",
         "=S(G) = " + ("-" if s > 0 else "+") + "m g sin(beta) tau,  S(N) = 0,  S(F) = -mu m g cos(beta) tau",
         "=v2 = v1 " + ("-" if s > 0 else "+") + " g sin(beta) tau - mu g cos(beta) tau",
         "=v2 = " + F(v1) + " + (" + F(ax) + ") x " + F(tau),
         "=v2 = " + F(v2) + " m/s",
         "(aceleracao a = " + F(ax) + " m/s^2; distancia = (v1 + v2) tau/2 = " + F((v1 + v2) * tau / 2) + " m)"]
    if v2 < 0:
        L.append("!v2 < 0: o ponto parou antes de tau (para em t = " + F(-v1 / ax) + " s).")
    return L, {"v2": v2, "a": ax}


def mola(x):
    m, v, c, be, mu, s = x
    if None in (m, v, c):
        raise ValueError("Preciso de m, v e c.")
    be = be or 0.0
    mu = mu or 0.0
    s = 1 if (s is None or s >= 0) else -1
    k = m * G * (s * sin(r(be)) + mu * cos(r(be)))
    # -m v^2/2 + c xi^2/2 + s m g xi sin(beta) = -mu m g cos(beta) xi
    A, B, C = c / 2, k, -m * v * v / 2
    disc = B * B - 4 * A * C
    xi = (-B + sqrt(disc)) / (2 * A)
    xi2 = (-B - sqrt(disc)) / (2 * A)
    L = ["Desde o contacto ate parar (v final = 0): D(T + V) = U(nc)",
         "=DT = -m v^2/2 = " + F(C) + " J",
         "=DVg = " + ("+" if s > 0 else "-") + "m g xi sin(beta),  DVe = c xi^2/2",
         "=U(nc) = -mu m g cos(beta) xi",
         "=(c/2) xi^2 + m g (" + ("" if s > 0 else "-") + "sin b + mu cos b) xi - m v^2/2 = 0",
         "=" + F(A) + " xi^2 + " + F(B) + " xi + (" + F(C) + ") = 0",
         "=xi = [-b +- sqrt(b^2 - 4ac)]/(2a):  " + F(xi) + "  ou  " + F(xi2),
         "So a raiz positiva serve:",
         "=xi max = " + F(xi) + " m = " + F(xi * 100) + " cm",
         "=Forca maxima da mola = c xi = " + F(c * xi) + " N"]
    return L, xi


# ------------------------------------------------------------ conteudo
TEORIA = [
    ("2a lei de Newton", d_plano,
     "=m a = soma F\n"
     "Cartesianas: m x'' = Fx, m y'' = Fy, m z'' = Fz.\n"
     "Diagrama de corpo livre: peso G = m g, reacao normal N, atrito F, forca da mola, ...\n"
     "Unidades SI: m em kg, a em m/s^2, F em N. g = 9.81 m/s^2."),
    ("Componentes naturais (curvas)", d_curva,
     "=m at = m dv/dt = soma Ft\n"
     "=m an = m v^2/rho = soma Fn  (para o centro de curvatura)\n"
     "Usa-se para achar a reacao numa curva (tubo, pista, looping).\n"
     "A forca que o ponto faz na parede e igual e oposta a N (acao-reacao)."),
    ("Atrito (Coulomb)", d_plano,
     "=F = mu N   (oposto ao movimento relativo)\n"
     "Plano inclinado beta: N = m g cos(beta).\n"
     "=a = -g sin(beta) - mu g cos(beta)  (a subir)\n"
     "=a = +g sin(beta) - mu g cos(beta)  (a descer)\n"
     "Sem atrito em curvas: muitas vezes o enunciado diz que e desprezavel."),
    ("Trabalho de uma forca", None,
     "=U(1->2) = integral F . dr\n"
     "Peso: U = m g (h1 - h2)  (positivo a descer)\n"
     "Mola: U = c xi1^2/2 - c xi2^2/2  (c = rigidez, xi = deformacao)\n"
     "Atrito: U = -mu N s  (sempre negativo)\n"
     "Forca constante F na direcao do deslocamento d: U = F d cos(angulo)."),
    ("Energia cinetica e potencial", None,
     "=T = m v^2/2\n"
     "=Teorema da energia cinetica: T2 - T1 = U(1->2)\n"
     "Forcas conservativas (peso, mola) tem energia potencial:\n"
     "=V = m g h + c xi^2/2\n"
     "=Conservacao: T + V = const  (so peso/mola/forcas que nao trabalham, ex.: N)\n"
     "=Com atrito: D(T + V) = U(nc)  (trabalho das nao-conservativas)"),
    ("Quantidade de movimento e impulso", d_plano,
     "=m v2 - m v1 = soma S(F),   S(F) = integral F dt\n"
     "Forca constante: S(F) = F tau.\n"
     "Projeta-se num eixo (ex.: ao longo do tubo/plano): as forcas perpendiculares "
     "(N) tem impulso 0 nesse eixo.\n"
     "Usa-se quando o TEMPO e dado (ex.: tau no segmento BD do Ex4)."),
    ("Qual teorema usar?", d_tubo,
     "Dados posicoes/alturas, pede v -> ENERGIA (T + V, com U(nc) se houver atrito).\n"
     "Dado o TEMPO -> IMPULSO (m v2 - m v1 = S).\n"
     "Pede forca num ponto (N numa curva) -> NEWTON natural (m v^2/rho).\n"
     "Mola ate parar -> energia com v final = 0 (equacao do 2o grau em xi, raiz positiva).\n"
     "Ex4 usa os 4 (ver Problemas)."),
]

EX4 = ("Uma bola (m = 0.5 kg) move-se a partir de A dentro de um tubo no plano vertical (R = 0.2 m, "
       "alfa = 60, beta = 30 graus). vA = 0.8 m/s. Atrito so no troco reto BD (mu = 0.1), percorrido em "
       "tau = 0.1 s. Em D a bola toca numa mola (c = 1000 N/m, xi0 = 0). ")

PR = [
    ("Ex4 (1) Velocidades em B e C", d_tubo,
     EX4 + "Determine a velocidade da bola em B e em C.",
     "Na parte curva so o peso trabalha (atrito desprezado, N perpendicular): conservacao "
     "T + V = const. Alturas pela geometria: H1 = |AB| sin(alfa), H2 = 4R sin(alfa) + 2R cos(alfa). "
     "Calculadora 'Energia: T1 + V1 + U = T2 + V2'.",
     "=m vA^2/2 + m g H1 = m vB^2/2\n"
     "=H1 = (2R + 2(2R)) sin 60 = 6R sqrt3/2 = 3 sqrt3 R = 1.039 m\n"
     "=vB = sqrt(vA^2 + 6 sqrt3 R g) = sqrt(0.64 + 20.39) = 4.59 m/s\n"
     "=H2 = 4R sin(alfa) + 2R cos(alfa) = R(2 sqrt3 + 1) = 0.8928 m\n"
     "=vC = sqrt(vA^2 + 2 g R (2 sqrt3 + 1)) = sqrt(0.64 + 17.52) = 4.26 m/s"),
    ("Ex4 (2) Forca na parede em C", d_tubo,
     EX4 + "Determine a forca de pressao que a bola aplica ao tubo em C.",
     "2a lei na direcao normal em C (raio 2R): m an = N - G cos(alfa). A forca na parede e "
     "igual e oposta a N. Calculadora 'Normal numa curva' (phi = 60).",
     "=m a = N + G  -> normal: m an = Nc - G cos(alfa)\n"
     "=an = vC^2/(2R) = 18.16/0.4 = 45.4 m/s^2\n"
     "=Nc = m vC^2/(2R) + m g cos 60 = 22.70 + 2.45\n"
     "=Nc = 25.15 N (folha: 25.2 N, arredondada); a bola carrega o tubo com ~25.2 N"),
    ("Ex4 (3) Velocidade em D", d_plano,
     EX4 + "Determine a velocidade da bola em D (fim do troco BD, com atrito).",
     "O tempo tau e dado -> teorema da quantidade de movimento projetado no eixo do tubo "
     "(N nao da impulso nesse eixo). Calculadora 'Impulso em plano inclinado' (a subir).",
     "=m vD - m vB = Sx(G) + Sx(N) + Sx(F)\n"
     "=Sx(G) = -m g sin(beta) tau,  Sx(N) = 0,  Sx(F) = -mu m g cos(beta) tau\n"
     "=vD = vB - (g sin beta + mu g cos beta) tau\n"
     "=vD = 4.586 - 9.81 (0.5 + 0.0866) 0.1 = 4.01 m/s"),
    ("Ex4 (4) Deformacao maxima da mola", d_plano,
     EX4 + "Determine a deformacao maxima da mola.",
     "Depois de D: D(T + V) = U(nc) com v final = 0. V = Vg + Ve; U(nc) = trabalho do atrito. "
     "Da uma equacao do 2o grau em xi: raiz positiva. Calculadora 'Mola + atrito em rampa'.",
     "=DT = -m vD^2/2,  DVg = m g xi sin 30,  DVe = c xi^2/2\n"
     "=U(nc) = -mu m g cos 30 xi\n"
     "=-m vD^2/2 + c xi^2/2 + m g xi sin 30 = -mu m g xi cos 30\n"
     "=c xi^2 + m g xi (1 + mu sqrt3) - m vD^2 = 0\n"
     "=1000 xi^2 + 5.754 xi - 8.04 = 0\n"
     "=xi = -0.003 +- 0.090 -> xi* = 0.087 m = 8.7 cm"),
]

CALC = [
    ("Energia: T1 + V1 + U = T2 + V2", lambda: form("Energia", [
        ("m", "kg", "vazio = 1 (se so ha peso)"), ("v1", "m/s", ""), ("h1", "m", "altura inicial"),
        ("h2", "m", "altura final"), ("U(nc)", "J", "atrito: -mu N s (negativo)"),
        ("c", "N/m", "rigidez da mola (opc.)"), ("xi1", "m", "deformacao inicial"),
        ("xi2", "m", "deformacao final")], lambda v: energia(v)[0], d_tubo, [
        (PR[0][0] + " (vB)", PR[0][2], ["0.5", "0.8", "3*sqrt(3)*0.2", "0", "", "", "", ""]),
        (PR[0][0] + " (vC)", PR[0][2], ["0.5", "0.8", "0.2*(2*sqrt(3)+1)", "0", "", "", "", ""])])),
    ("Normal numa curva (Newton)", lambda: form("Normal numa curva", [
        ("m", "kg", ""), ("v", "m/s", ""), ("rho", "m", "raio da curva"),
        ("phi", "graus", "peso vs normal p/ fora")], lambda v: normal(v)[0], d_curva, [
        (PR[1][0], PR[1][2], ["0.5", "4.261", "0.4", "60"])])),
    ("Impulso em plano inclinado", lambda: form("Impulso em plano inclinado", [
        ("v1", "m/s", ""), ("beta", "graus", ""), ("mu", "", "vazio = 0"), ("tau", "s", "tempo"),
        ("sentido", "", "1 = a subir, -1 = a descer")], lambda v: impulso(v)[0], d_plano, [
        (PR[2][0], PR[2][2], ["4.586", "30", "0.1", "0.1", "1"])])),
    ("Mola + atrito em rampa", lambda: form("Mola + atrito em rampa", [
        ("m", "kg", ""), ("v contacto", "m/s", ""), ("c", "N/m", "10 N/cm = 1000 N/m"),
        ("beta", "graus", "0 = horizontal"), ("mu", "", "vazio = 0"),
        ("sentido", "", "1 = a subir, -1 = a descer")], lambda v: mola(v)[0], d_plano, [
        (PR[3][0], PR[3][2], ["0.5", "4.01", "1000", "30", "0.1", "1"])])),
]


AJUDA = {
    "Energia: T1 + V1 + U = T2 + V2": ((4, 3, 6),
        "Para saber a velocidade v2 numa posicao 2.\n"
        "1. Escreve m (vazio = 1 kg: se so ha peso, v2 nao depende de m) e v1.\n"
        "2. Escreve as alturas h1 e h2 (mesma referencia).\n"
        "3. U(nc): trabalho das forcas nao conservativas (atrito = negativo).\n"
        "4. Com mola: rigidez c e deformacoes xi1 e xi2.\n"
        "5. EXE: T1 + V1 + U = T2 + V2 da T2 e v2.\n"
        "!Se T2 der negativo, o corpo nao chega a posicao 2."),
    "Normal numa curva (Newton)": ((1, 0),
        "1. Escreve m, a velocidade v nesse ponto e o raio da curva rho.\n"
        "2. phi: angulo entre o peso e a normal para FORA (0 = fundo do arco, 180 = topo).\n"
        "3. EXE: m v^2/rho = N - m g cos(phi) da a forca normal N.\n"
        "!N negativo: perde o contacto."),
    "Impulso em plano inclinado": ((5, 2),
        "1. Escreve v1, a inclinacao beta e mu (vazio = sem atrito).\n"
        "2. Escreve o tempo tau e o sentido: 1 a subir, -1 a descer.\n"
        "3. EXE: m v2 - m v1 = impulso do peso + atrito; da v2 e a distancia."),
    "Mola + atrito em rampa": ((4, 3, 2),
        "Corpo que bate numa mola e a comprime ate parar.\n"
        "1. Escreve m e a velocidade no contacto com a mola.\n"
        "2. Escreve a rigidez c em N/m (10 N/cm = 1000 N/m).\n"
        "3. Escreve beta (0 = horizontal), mu (vazio = 0) e o sentido (1 a subir, -1 a descer).\n"
        "4. EXE: equacao de 2o grau em xi; so a raiz positiva serve. Da a compressao maxima e a forca."),
}


def main():
    chapter("MA5 Dinamica do ponto", TEORIA, PR, CALC, AJUDA)
