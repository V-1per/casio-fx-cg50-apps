# ma1: Cinematica do ponto (C7). Cartesianas, coordenadas naturais, at/an, rho.
from gint import *
from mal import *
from madraw import *
from math import sqrt, atan2, cos, sin


def V(a):
    return "(" + ", ".join([f4(c) for c in a]) + ")"


def dot3(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross3(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def nrm(a):
    return sqrt(dot3(a, a))


# ------------------------------------------------------------ desenhos
@sized(96)
def d_traj(x, y, w, h):
    px = None
    for i in range(21):
        u = i / 20
        q = (60 + int(260 * u), y + 88 - int(70 * u * u))
        if px:
            dline(px[0], px[1], q[0], q[1], C_BLACK)
        px = q
    dline(20, y + 90, 380, y + 90, CZ)
    dline(20, y + 90, 20, y + 4, CZ)
    lbl(24, y + 2, "y")
    lbl(370, y + 76, "x")
    vec(20, y + 90, 175, -25, AZ, "r")
    joint(195, y + 65)
    lbl(185, y + 70, "M")
    vec(195, y + 65, 60, -28, VM, "v")


@sized(96)
def d_nat(x, y, w, h):
    px = None
    for i in range(21):
        u = i / 20
        q = (40 + int(300 * u), y + 85 - int(70 * u * u))
        if px:
            dline(px[0], px[1], q[0], q[1], C_BLACK)
        px = q
    cx, cy = 190, y + 63
    joint(cx, cy)
    lbl(cx - 12, cy + 4, "M")
    vec(cx, cy, 60, -26, VM, "et")
    vec(cx, cy, -20, -46, VD, "en")
    vec(cx, cy, 40, -48, LJ, "a")
    lbl(230, y + 2, "en aponta p/ centro C", CZ)


@sized(90)
def d_circ(x, y, w, h):
    cx, cy, r = 160, y + 48, 38
    wheel(cx, cy, r, CZ)
    px, py = cx + 27, cy - 27
    bar(cx, cy, px, py, CZ)
    lbl(cx + 6, cy - 6, "r")
    joint(px, py)
    vec(px, py, 30, 30, VM, "v")
    vec(px, py, -18, 18, VD, "an")
    arc_w(cx, cy, 14, True, AZ, "w")
    lbl(250, y + 20, "v = w r", AZ)
    lbl(250, y + 40, "at = alfa r", AZ)
    lbl(250, y + 60, "an = w^2 r", AZ)


@sized(92)
def d_mr(x, y, w, h):
    # montanha-russa (11.136) / curva de raio rho
    px = None
    for i in range(31):
        u = i / 30 * 2 - 1
        q = (200 + int(160 * u), y + 80 - int(55 * u * u))
        if px:
            dline(px[0], px[1], q[0], q[1], C_BLACK)
        px = q
    dline(200, y + 80, 200, y + 10, CZ)
    lbl(204, y + 30, "rho")
    joint(200, y + 80)
    vec(200, y + 80, 0, -34, VD, "an")
    vec(200, y + 80, 50, 0, VM, "v")


# ------------------------------------------------------------ calculos
def ponto(ex, ey, ez, t):
    from jet import ev
    X = [ev(e if e.strip() else "0", t) for e in (ex, ey, ez)]
    r = tuple(c[0] for c in X)
    v = tuple(c[1] for c in X)
    a = tuple(c[2] for c in X)
    vm = nrm(v)
    am = nrm(a)
    d = {"r": r, "v": v, "a": a, "vmod": vm, "amod": am}
    if vm == 0:
        d["at"] = None
        d["an"] = None
        d["rho"] = None
        d["et"] = None
        d["anv"] = None
        return d
    et = tuple(c / vm for c in v)
    at = dot3(a, et)
    anv = tuple(a[i] - at * et[i] for i in range(3))
    an = nrm(anv)
    d["et"] = et
    d["at"] = at
    d["anv"] = anv
    d["an"] = an
    d["rho"] = vm * vm / an if an > 1e-12 else None
    if an > 1e-12:
        d["en"] = tuple(c / an for c in anv)
        d["eb"] = cross3(et, d["en"])
    return d


def passos_ponto(x):
    ex, ey, ez, t = x
    if t is None:
        raise ValueError("Falta o instante t.")
    d = ponto(ex, ey, ez, t)
    L = ["Instante t = " + f4(t),
         "=r = (x, y, z) = " + V(d["r"]),
         "Derivando uma vez (v = dr/dt):",
         "=v = " + V(d["v"]),
         "=|v| = sqrt(vx^2+vy^2+vz^2) = " + f4(d["vmod"]),
         "Derivando outra vez (a = dv/dt):",
         "=a = " + V(d["a"]),
         "=|a| = " + f4(d["amod"])]
    if d["et"] is None:
        L.append("!v = 0: et, at, an e rho nao estao definidos neste instante.")
        return L
    L += ["Versor tangente:",
          "=et = v/|v| = " + V(d["et"]),
          "Aceleracao tangencial (projecao de a em et):",
          "=at = a.et = (a.v)/|v| = " + f4(d["at"]),
          "Aceleracao normal (o resto de a):",
          "=an(vetor) = a - at et = " + V(d["anv"]),
          "=an = |a - at et| = sqrt(|a|^2 - at^2) = " + f4(d["an"])]
    if d["rho"] is None:
        L.append("!an = 0: trajetoria localmente reta (rho infinito).")
    else:
        L += ["Raio de curvatura:",
              "=rho = v^2/an = " + f4(d["vmod"] ** 2) + "/" + f4(d["an"]) + " = " + f4(d["rho"]),
              "Versores normal e binormal:",
              "=en = an/|an| = " + V(d["en"]),
              "=eb = et x en = " + V(d["eb"]),
              "Verificacao: at^2 + an^2 = |a|^2 -> " + f4(d["at"] ** 2 + d["an"] ** 2) + " = " + f4(d["amod"] ** 2)]
    L.append("(unidades: as das equacoes; ex.: cm, cm/s, cm/s^2)")
    return L


def an_rho(x):
    v, rho, an = x
    n = [v, rho, an].count(None)
    if n != 1:
        raise ValueError("Deixa vazio exatamente um campo (a incognita).")
    L = ["=an = v^2 / rho"]
    if v is None:
        r = sqrt(an * rho)
        L += ["=v = sqrt(an rho) = sqrt(" + f4(an) + " x " + f4(rho) + ")",
              "=v = " + f4(r) + " m/s = " + f4(r * 3.6) + " km/h"]
    elif rho is None:
        r = v * v / an
        L += ["=rho = v^2/an = " + f4(v) + "^2/" + f4(an), "=rho = " + f4(r) + " m"]
    else:
        r = v * v / rho
        L += ["=an = " + f4(v) + "^2/" + f4(rho), "=an = " + f4(r) + " m/s^2 = " + f4(r / 9.81) + " g"]
    L.append("Dica: km/h -> m/s: divide por 3.6 (escreve 72/3.6). 3g -> 3*9.81.")
    return L, r


def circular(x):
    r, w, al = x
    if r is None or w is None:
        raise ValueError("Preciso de r e w (alfa vazio = 0).")
    if al is None:
        al = 0.0
    v = w * r
    at = al * r
    an = w * w * r
    a = sqrt(at * at + an * an)
    L = ["=v = w r = " + f4(w) + " x " + f4(r) + " = " + f4(v),
         "=at = alfa r = " + f4(al) + " x " + f4(r) + " = " + f4(at),
         "=an = w^2 r = " + f4(w) + "^2 x " + f4(r) + " = " + f4(an),
         "(an = v^2/r = " + f4(v * v / r) + ")",
         "=a = sqrt(at^2 + an^2) = " + f4(a)]
    if a > 0:
        L.append("Angulo de a com o raio (para o centro): " + f4(deg(atan2(abs(at), an))) + " graus")
    L.append("rpm -> rad/s: x pi/30 (escreve 160*pi/30)")
    return L, {"v": v, "at": at, "an": an, "a": a}


# ------------------------------------------------------------ conteudo
TEORIA = [
    ("Posicao e trajetoria", d_traj,
     "O ponto M e dado pelo vetor posicao r(t) = x(t) i + y(t) j + z(t) k.\n"
     "As equacoes x(t), y(t), z(t) sao as EQUACOES DO MOVIMENTO.\n"
     "A TRAJETORIA e a curva descrita por M. Obtem-se eliminando t entre as equacoes "
     "(projecoes nos planos xy, zy, zx).\n"
     "Deslocamento: Dr = r(t2) - r(t1). Distancia percorrida s e medida ao longo da trajetoria."),
    ("Velocidade", d_traj,
     "=v = dr/dt = (dx/dt, dy/dt, dz/dt)\n"
     "=|v| = sqrt(vx^2 + vy^2 + vz^2) = ds/dt\n"
     "A velocidade e sempre TANGENTE a trajetoria.\n"
     "Unidades: m/s (ou cm/s se as equacoes estiverem em cm)."),
    ("Aceleracao", d_traj,
     "=a = dv/dt = d2r/dt2 = (vx', vy', vz')\n"
     "=|a| = sqrt(ax^2 + ay^2 + az^2)\n"
     "Em geral a NAO e tangente a trajetoria: tem uma parte tangente (muda o modulo de v) "
     "e uma parte normal (muda a direcao de v)."),
    ("Coordenadas naturais", d_nat,
     "Triedro natural no ponto M:\n"
     "et = versor TANGENTE (sentido do movimento) = v/|v|\n"
     "en = versor NORMAL principal (aponta para o centro de curvatura C)\n"
     "eb = et x en = BINORMAL\n"
     "et e en definem o PLANO OSCULADOR. Na direcao eb a aceleracao e sempre zero."),
    ("Aceleracao tangencial e normal", d_nat,
     "=a = at et + an en\n"
     "=at = dv/dt = (a . v)/|v|\n"
     "=an = v^2 / rho = sqrt(|a|^2 - at^2)\n"
     "=|v x a| = v^3/rho   ->   rho = v^3/|v x a|\n"
     "at mede a variacao do MODULO da velocidade; an mede a variacao da DIRECAO. "
     "an >= 0 e aponta sempre para o centro de curvatura."),
    ("Raio de curvatura rho", d_mr,
     "=rho = v^2 / an\n"
     "rho e o raio do circulo que melhor encosta a trajetoria no ponto (circulo osculador). "
     "Reta: rho infinito, an = 0. Circulo: rho = R.\n"
     "Problemas tipicos: limite de an (ex.: an <= 3g) -> v maxima = sqrt(an rho); "
     "ou rho minimo = v^2/an_max."),
    ("Movimento circular", d_circ,
     "Trajetoria circular de raio r (rho = r), theta = angulo:\n"
     "=w = d(theta)/dt  [rad/s]     alfa = dw/dt  [rad/s^2]\n"
     "=v = w r    at = alfa r    an = w^2 r = v^2/r\n"
     "=a = sqrt(at^2 + an^2)\n"
     "rpm -> rad/s: multiplicar por 2 pi/60 = pi/30."),
    ("Procedimento (tipo Ex1)", None,
     "1) Trajetoria: elimina t (ex.: x = 2t -> t = x/2 -> y = ...).\n"
     "2) Posicao: substitui t1 em x, y, z.\n"
     "3) v: deriva; calcula |v| e et = v/|v|.\n"
     "4) a: deriva outra vez.\n"
     "5) at = a . et;  an(vetor) = a - at et;  an = |an|.\n"
     "6) Verifica at . an = 0.\n"
     "7) rho = v^2/an.\n"
     "A calculadora 'Ponto x(t), y(t), z(t)' faz 2) a 7) com todos os passos."),
]

PR = [
    ("Ex1 Ponto: trajetoria, at, an, rho", d_nat,
     "Equacoes do movimento do ponto M: x = 2t, y = 4t^2 - 1, z = 4t (cm), t1 = 1/4 s. "
     "Determinar a forma da trajetoria e, em t1, a posicao, a velocidade, a aceleracao total, "
     "tangencial e normal, e o raio de curvatura.",
     "Trajetoria: eliminar t entre as equacoes (projecoes nos planos). "
     "Depois derivar uma e duas vezes e decompor a em at (projecao em et) e an (resto). "
     "rho = v^2/an. Calculadora: 'Ponto x(t), y(t), z(t)'.",
     "1) Trajetoria:\n"
     "Plano xy: t = x/2 -> y = x^2 - 1 (parabola)\n"
     "Plano zy: t = z/4 -> y = z^2/4 - 1 (parabola)\n"
     "Plano zx: x = z/2 (reta). A curva 3D esta no plano x = z/2.\n"
     "Posicao em t1 = 1/4: x = 1/2, y = 4/16 - 1 = -3/4, z = 1 (cm)\n"
     "!A folha do professor escreve y = -15/16, mas 4(1/4)^2 - 1 = -3/4 (gralha).\n"
     "2) Velocidade: vx = 2, vy = 8t = 2, vz = 4 (cm/s)\n"
     "=v = 2i + 2j + 4k,  |v| = sqrt(24) = 2 sqrt6 = 4.899 cm/s\n"
     "=et = (i + j + 2k)/sqrt6\n"
     "3) Aceleracao: ax = 0, ay = 8, az = 0 -> a = 8j cm/s^2 (constante)\n"
     "=at = a . et = 8/sqrt6 = 3.266 cm/s^2\n"
     "=an(vetor) = 8j - (8/sqrt6)(i+j+2k)/sqrt6 = (4/3)(-i + 5j - 2k)\n"
     "=an = (4/3) sqrt30 = 7.303 cm/s^2\n"
     "Verificacao: at . an = (16/9)(-1 + 5 - 4) = 0.\n"
     "4) Raio de curvatura:\n"
     "=rho = v^2/an = 24/((4/3) sqrt30) = 3 sqrt30/5 = 3.286 cm"),
    ("11.136 Montanha-russa (v max)", d_mr,
     "Determine a velocidade escalar maxima que os carros da montanha-russa podem atingir ao "
     "longo da secao circular AB da pista (raio 24 m) se a componente normal da aceleracao "
     "nao pode exceder 3g.",
     "Na secao circular rho = 24 m. an = v^2/rho <= 3g -> v <= sqrt(3 g rho). "
     "Calculadora: 'an = v^2/rho' com v vazio.",
     "=an = v^2/rho <= 3g\n"
     "=v_max = sqrt(3 g rho) = sqrt(3 x 9.81 x 24) = sqrt(706.3)\n"
     "=v_max = 26.58 m/s = 95.7 km/h"),
    ("11.135 Raio minimo da rodovia", d_mr,
     "Determine o menor raio que deveria ser usado para a rodovia se a componente normal da "
     "aceleracao do carro viajando a 72 km/h nao pudesse exceder 0,7 m/s^2.",
     "Converter para m/s e usar an = v^2/rho <= an_max -> rho >= v^2/an_max. "
     "Calculadora: 'an = v^2/rho' com rho vazio (v = 72/3.6).",
     "=v = 72 km/h = 72/3.6 = 20 m/s\n"
     "=rho_min = v^2/an_max = 20^2/0.7 = 400/0.7\n"
     "=rho_min = 571.4 m"),
]

CAMPOS_PONTO = [("x(t)", "", "XOT = t; SIN COS ^ ( )"), ("y(t)", "", "ex.: 4t^2-1"),
                ("z(t)", "", "vazio = 0 (movimento plano)"), ("t", "s", "instante (aceita 1/4)")]

CALC = [
    ("Ponto: x(t), y(t), z(t)", lambda: form("Ponto: x(t), y(t), z(t)", CAMPOS_PONTO, passos_ponto, None, [
        ex_pr(PR, 0, ["2*t", "4*t^2-1", "4*t", "1/4"]),
        ("Exemplo circular", "x = 2cos(3t), y = 2sin(3t), z = 0 em t = 1 s: deve dar rho = 2.",
         ["2*cos(3*t)", "2*sin(3*t)", "", "1"])], txt=(0, 1, 2))),
    ("an = v^2/rho (1 incognita)", lambda: form("an = v^2/rho", [
        ("v", "m/s", "km/h: escreve 72/3.6"), ("rho", "m", "raio de curvatura"),
        ("an", "m/s^2", "3g: escreve 3*9.81")], lambda v: an_rho(v)[0], d_mr, [
        ex_pr(PR, 1, ["", "24", "3*9.81"]), ex_pr(PR, 2, ["72/3.6", "", "0.7"])])),
    ("Movimento circular (w, alfa, r)", lambda: form("Movimento circular", [
        ("r", "m", "raio"), ("w", "rad/s", "rpm: escreve n*pi/30"), ("alfa", "rad/s^2", "vazio = 0")],
        lambda v: circular(v)[0], d_circ)),
]


AJUDA = {
    "Ponto: x(t), y(t), z(t)": ((7, 1, 2, 4),
        "1. Escreve as equacoes do movimento x(t), y(t) e z(t) (z vazio = movimento plano). O t escreve-se com a tecla X,theta,T.\n"
        "2. Escreve o instante t pedido.\n"
        "3. EXE: posicao r, velocidade v = dr/dt e aceleracao a = dv/dt nesse instante.\n"
        "4. Depois: at (projecao de a na direcao de v), an (o resto de a) e o raio de curvatura.\n"
        "=rho = v^2 / an\n"
        "As unidades sao as das equacoes (ex.: cm, cm/s, cm/s^2)."),
    "an = v^2/rho (1 incognita)": ((5, 4),
        "1. Preenche dois dos tres campos (v, rho, an) e deixa VAZIO o que queres calcular.\n"
        "2. km/h para m/s: escreve 72/3.6. Aceleracao em g: escreve 3*9.81.\n"
        "3. EXE: resolve an = v^2 / rho para o campo vazio."),
    "Movimento circular (w, alfa, r)": ((6, 4),
        "1. Escreve o raio r e a velocidade angular w (rad/s). Se vier em rpm: n*pi/30.\n"
        "2. Escreve alfa (rad/s^2); vazio = 0 (rotacao uniforme).\n"
        "3. EXE: v = w r, at = alfa r, an = w^2 r e a aceleracao total.\n"
        "!an aponta para o centro; at e tangente a trajetoria."),
}


def main():
    chapter("MA1 Cinematica do ponto", TEORIA, PR, CALC, AJUDA)
