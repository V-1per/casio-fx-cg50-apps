# c01: TP1 Carga, tensao, corrente, parametros concentrados, AC.
from gint import *
from cel import *
from celdraw import *
from math import sin, pi, sqrt


# ------------------------------------------------------------ ajudas
def _dash(x1, y1, x2, y2, c=CINZAE):
    if y1 == y2:
        for a in range(min(x1, x2), max(x1, x2), 8):
            dline(a, y1, min(a + 4, max(x1, x2)), y1, c)
    else:
        for a in range(min(y1, y2), max(y1, y2), 8):
            dline(x1, a, x1, min(a + 4, max(y1, y2)), c)


def _darr(x1, y1, x2, y2, c=LAR):
    # seta dupla (cotas)
    mx, my = (x1 + x2) // 2, (y1 + y2) // 2
    arrow(mx, my, x1, y1, c)
    arrow(mx, my, x2, y2, c)


def _axes(x0, y0, x1, yt, xl, yl):
    arrow(x0, y0, x1, y0, C_BLACK)
    dline(x0, y0, x0, yt, C_BLACK)
    dline(x0, yt, x0 - 3, yt + 4, C_BLACK)
    dline(x0, yt, x0 + 3, yt + 4, C_BLACK)
    dtext(x1 - CW * len(xl), y0 + 3, CINZAE, xl)
    dtext(x0 + 5, yt - 3, CINZAE, yl)


def _sine(x0, x1, ym, A, per, c=VERM):
    px, py = x0, ym
    for xx in range(x0 + 2, x1 + 1, 2):
        yy = ym - int(A * sin(2 * pi * (xx - x0) / per))
        dline(px, py, xx, yy, c)
        px, py = xx, yy


def _box(x, y, s1, s2, txt=""):
    # caixa 40x24 com terminais 1 (esq) e 2 (dir); s1/s2 = sinais
    drect_border(x, y, x + 40, y + 24, C_WHITE, 1, C_BLACK)
    wire(x - 14, y + 12, x, y + 12)
    wire(x + 40, y + 12, x + 54, y + 12)
    term(x - 17, y + 12, "1")
    term(x + 57, y + 12, "2")
    dtext(x - 14, y - 4, VERM, s1)
    dtext(x + 46, y - 4, VERM, s2)
    if txt:
        label(x + 20, y + 12, txt, AZUL)


# ------------------------------------------------------------ desenhos
def _cond(y, l1, l2):
    yy = y + 34
    drect(40, yy - 3, 356, yy + 3, CINZA)
    dline(40, yy - 3, 356, yy - 3, C_BLACK)
    dline(40, yy + 3, 356, yy + 3, C_BLACK)
    term(37, yy, "")
    term(359, yy, "")
    _sine(70, 190, yy - 18, 10, 60, VERM)
    arrow(196, yy - 18, 236, yy - 18, VERM)
    dtext(242, yy - 24, VERM, l2)
    _darr(40, yy + 16, 356, yy + 16)
    label(198, yy + 26, l1, LAR)


@sized(66)
def d_lumped(x, y, w, h):
    _cond(y, "comprimento l", "v (velocidade)")


@sized(66)
def d_p1(x, y, w, h):
    _cond(y, "l = 3 m", "v = 1e8 m/s")


@sized(56)
def d_carga(x, y, w, h):
    for i in range(3):
        cx = 60 + i * 40
        dcircle(cx, y + 26, 12, C_RGB(31, 24, 24), VERM)
        label(cx, y + 26, "+", VERM)
        cx = 236 + i * 40
        dcircle(cx, y + 26, 12, C_RGB(24, 26, 31), AZUL)
        label(cx, y + 26, "-", AZUL)
    label(100, y + 49, "protoes +e", VERM)
    label(276, y + 49, "eletroes -e", AZUL)


@sized(62)
def d_tensao(x, y, w, h):
    _box(178, y + 14, "+", "-", "U")
    label(198, y + 54, "1 esta U volts acima de 2", CINZAE)


@sized(62)
def d_polar(x, y, w, h):
    _box(60, y + 14, "+", "-", "5V")
    label(198, y + 26, "=", C_BLACK)
    _box(280, y + 14, "-", "+", "-5V")
    label(198, y + 54, "1 esta 5 V acima de 2 nos dois", CINZAE)


@sized(56)
def d_corr(x, y, w, h):
    yy = y + 32
    drect(40, yy - 10, 356, yy + 10, C_RGB(28, 28, 28))
    dline(40, yy - 10, 356, yy - 10, C_BLACK)
    dline(40, yy + 10, 356, yy + 10, C_BLACK)
    for i in range(6):
        cx = 70 + i * 50
        dcircle(cx, yy, 6, C_RGB(31, 24, 24), VERM)
        label(cx, yy, "+", VERM)
        arrow(cx + 9, yy, cx + 22, yy, VERM)
    arrow(150, y + 8, 246, y + 8)
    dtext(254, y + 3, LAR, "I = dq/dt")


@sized(80)
def d_qt(x, y, w, h):
    x0, y0 = 60, y + 70
    drect(61, y + 30, 260, y0 - 1, C_RGB(31, 26, 18))
    dline(60, y + 30, 260, y + 30, VERM)
    _dash(260, y + 30, 260, y0)
    _axes(x0, y0, 340, y + 4, "t (s)", "i (A)")
    dtext(40, y + 25, VERM, "I")
    label(160, y + 50, "area = q = I x t", AZUL)
    dtext(256, y0 + 3, CINZAE, "t")


@sized(96)
def d_sin(x, y, w, h):
    ym, A = y + 46, 34
    _axes(40, ym, 380, y + 4, "t", "i")
    _sine(40, 280, ym, A, 120)
    _dash(40, ym - A, 320, ym - A)
    dtext(326, ym - A - 5, VERM, "Imax")
    _darr(300, ym - A + 2, 300, ym + A, LAR)
    dtext(306, ym + 6, LAR, "Ipp")
    _dash(70, ym - A, 70, ym + A + 8)
    _dash(190, ym - A, 190, ym + A + 8)
    _darr(72, ym + A + 8, 188, ym + A + 8)
    dtext(196, ym + A + 2, LAR, "T")


@sized(90)
def d_rms(x, y, w, h):
    ym, A = y + 46, 34
    _axes(40, ym, 380, y + 4, "t", "i")
    _sine(40, 280, ym, A, 120)
    _dash(40, ym - A, 300, ym - A, VERM)
    dtext(304, ym - A - 5, VERM, "Imax")
    r = int(A * 0.707)
    _dash(40, ym - r, 300, ym - r, VERDE)
    dline(40, ym - r + 1, 300, ym - r + 1, VERDE)
    dtext(304, ym - r - 2, VERDE, "Irms")
    dtext(300, ym + 14, CINZAE, "media=0")


@sized(72)
def d_p2(x, y, w, h):
    D = (("(a)", "+", "-", "-5V"), ("(b)", "-", "+", "5V"), ("(c)", "+", "-", "5V"), ("(d)", "-", "+", "-5V"))
    for i in range(4):
        n, a, b, u = D[i]
        cx = 50 + (i % 2) * 196
        cy = y + 8 + (i // 2) * 36
        dtext(cx - 46, cy + 5, CINZAE, n)
        _box(cx + 20, cy, a, b, u)


@sized(84)
def d_p3(x, y, w, h):
    circ([("I", (1, 1), (1, 0), "5A"), ("W", (1, 0), (4, 0)), ("W", (1, 1), (4, 1)),
          ("A", (2, 0), (3, 0), "I")], 60, y + 18, 60)
    drect_border(270, y + 30, 330, y + 66, C_WHITE, 1, AZUL)
    dtext(278, y + 42, AZUL, "q(t)")
    wire(300, y + 18, 300, y + 30)
    wire(300, y + 66, 300, y + 78)
    dtext(282, y + 4, CINZAE, "terminal sup.")


# ------------------------------------------------------------ teoria
TEORIA = [
    ("Parametros concentrados", d_lumped,
     "=tp = l / v      T = 1 / f\n"
     "tp tempo de propagacao (s), l comprimento (m), v velocidade do sinal (m/s), T periodo (s), f frequencia (Hz).\n"
     "Modelo valido se tp << T (ou tp << dt): o sinal chega 'ao mesmo tempo' a todo o circuito.\n"
     "!Se tp ~ T: modelo NAO valido."),
    ("Carga eletrica", d_carga,
     "=e = 1.6022e-19 C\n"
     "Carga em coulomb (C). E bipolar (+ e -), discreta (multiplos de e) e conserva-se: nao se cria nem destroi."),
    ("Tensao", d_tensao,
     "=U = dE / dq     (V = J/C)\n"
     "Energia E (J) por unidade de carga q (C).\n"
     "+ no terminal 1: o terminal 1 esta U volts acima do terminal 2."),
    ("Polaridade da tensao", d_polar,
     "Trocar o par +/- equivale a trocar o sinal de U.\n"
     "=+ em 1, U=5 V  <=>  + em 2, U=-5 V\n"
     "U negativo nao e erro: so diz que a referencia escolhida esta ao contrario."),
    ("Corrente", d_corr,
     "=I = dq / dt     (A = C/s)\n"
     "Sentido = movimento das cargas POSITIVAS (os eletroes vao ao contrario).\n"
     "A seta faz parte da definicao: I<0 = cargas + no sentido oposto a seta."),
    ("Carga a partir de i(t)", d_qt,
     "=q(t) = integral de i dt  (+ q0)\n"
     "=I constante: q = I x t\n"
     "q carga (C), I corrente (A), t tempo (s). Graficamente q e a area sob i(t)."),
    ("Corrente alternada (AC)", d_sin,
     "=i(t) = Imax x sin(w t)\n"
     "=w = 2 pi f      T = 1 / f\n"
     "=Ipp = 2 x Imax      Imed = 0\n"
     "Imax amplitude (A), Ipp pico-a-pico, w (rad/s), f (Hz), T (s)."),
    ("Valor eficaz (RMS)", d_rms,
     "=Irms = Imax / sqrt(2) = 0.707 x Imax\n"
     "Irms = corrente continua que aquece uma resistencia como a sinusoide.\n"
     "A media de uma sinusoide e 0, por isso usa-se o RMS."),
]


# ------------------------------------------------------------ calculo
def one(x):
    """Indice do unico campo vazio (ValueError se nao for exatamente 1)."""
    n = [i for i in range(len(x)) if x[i] is None]
    if len(n) != 1:
        raise ValueError("Deixa exatamente 1 campo vazio.")
    return n[0]


def lumped(l, v, f):
    tp = l / v
    T = 1 / f
    return tp, T, tp / T


def c_lumped(x):
    l, v, f = x
    tp, T, r = lumped(l, v, f)
    L = ["=tp = l / v", "= %s / %s" % (f4(l), f4(v)), "tp = " + eng(tp, "s"),
         "=T = 1 / f", "= 1 / %s" % f4(f), "T = " + eng(T, "s"),
         "tp / T = %s" % f4(r)]
    if r < 0.1:
        L.append("tp << T: modelo VALIDO")
    elif r < 0.5:
        L.append("!Duvidoso (tp < T mas nao <<)")
    else:
        L.append("!tp ~ T: modelo NAO valido")
    return L


def charge(q, I, t):
    if q is None:
        return I * t, I, t
    if I is None:
        return q, q / t, t
    return q, I, q / I


def c_charge(x):
    j = one(x)
    q, I, t = charge(*x)
    if j == 0:
        return ["=q = I x t", "= %s x %s" % (f4(I), f4(t)), "q = " + eng(q, "C")]
    if j == 1:
        return ["=I = q / t", "= %s / %s" % (f4(q), f4(t)), "I = " + eng(I, "A")]
    return ["=t = q / I", "= %s / %s" % (f4(q), f4(I)), "t = " + eng(t, "s")]


def sine(kind, a, fkind, b):
    # kind: 1 Imax, 2 Ipp, 3 Irms ; fkind: 1 f, 2 w, 3 T
    imax = (a, a / 2, a * sqrt(2))[kind - 1]
    f = (b, b / (2 * pi), 1 / b)[fkind - 1]
    return imax, 2 * imax, imax / sqrt(2), f, 2 * pi * f, 1 / f


def c_sine(x):
    a = [v for v in x[0:3] if v is not None]
    b = [v for v in x[3:6] if v is not None]
    if len(a) != 1 or len(b) != 1:
        raise ValueError("Preenche 1 de Imax/Ipp/Irms e 1 de f/w/T.")
    k = [i for i in range(3) if x[i] is not None][0] + 1
    j = [i for i in range(3) if x[3 + i] is not None][0] + 1
    imax, ipp, irms, f, w, T = sine(k, a[0], j, b[0])
    L = []
    if k == 2:
        L += ["=Imax = Ipp / 2 = %s / 2" % f4(ipp)]
    if k == 3:
        L += ["=Imax = Irms x sqrt(2) = %s x 1.414" % f4(irms)]
    L += ["Imax = " + f4(imax), "=Ipp = 2 x Imax", "Ipp = " + f4(ipp),
          "=Irms = Imax / sqrt(2)", "Irms = " + f4(irms)]
    if j == 2:
        L += ["=f = w / (2 pi) = %s / 6.283" % f4(w)]
    if j == 3:
        L += ["=f = 1 / T = 1 / %s" % f4(T)]
    L += ["f = " + eng(f, "Hz"), "=w = 2 pi f", "w = " + f4(w) + " rad/s",
          "=T = 1 / f", "T = " + eng(T, "s")]
    if x[6] is not None:
        t = x[6]
        L += ["=i(t) = Imax x sin(w t)",
              "= %s x sin(%s x %s)" % (f4(imax), f4(w), f4(t)),
              "i(t) = " + f4(imax * sin(w * t))]
    return L


def energy(U, E, q):
    if U is None:
        U = E / q
    elif E is None:
        E = U * q
    else:
        q = E / U
    return U, E, q


def c_energy(x):
    j = one(x)
    U, E, q = energy(*x)
    if j == 0:
        return ["=U = E / q", "= %s / %s" % (f4(E), f4(q)), "U = " + eng(U, "V")]
    if j == 1:
        return ["=E = U x q", "= %s x %s" % (f4(U), f4(q)), "E = " + eng(E, "J")]
    return ["=q = E / U", "= %s / %s" % (f4(E), f4(U)), "q = " + eng(q, "C")]


# ------------------------------------------------------------ problemas
PR = [
    ("Ex1 Parametros concentrados", d_p1,
     "U(t) = A cos(2 pi f t) aplicada num condutor com l = 3 m; o sinal propaga-se a v = 1e8 m/s.\n"
     "O modelo de parametros concentrados e valido a 20 MHz? E a 2 MHz?",
     "Comparar o tempo de propagacao com o periodo.\n=tp = l / v     T = 1 / f\n"
     "Valido se tp << T.\nCalculadora: 'Parametros concentrados'.",
     "=tp = 3 / 1e8 = 30 ns\n"
     "20 MHz: T = 1/20e6 = 50 ns\n!tp ~ T -> NAO valido\n"
     "2 MHz: T = 1/2e6 = 500 ns\ntp << T (tp/T = 0.06) -> valido"),
    ("Ex2 Polaridades", d_p2,
     "4 caixas com terminais 1 e 2:\n(a) + em 1, U = -5 V\n(b) + em 2, U = 5 V\n(c) + em 1, U = 5 V\n(d) + em 2, U = -5 V\n"
     "Que terminal esta a maior potencial?",
     "Trocar o par +/- equivale a trocar o sinal de U. Reescreve tudo com + em 1 e compara.",
     "(a) + em 1, U=-5 V -> terminal 2 esta 5 V acima do 1.\n"
     "(b) + em 2, U=5 V -> terminal 2 esta 5 V acima do 1.\n"
     "(c) + em 1, U=5 V -> terminal 1 esta 5 V acima do 2.\n"
     "(d) + em 2, U=-5 V -> terminal 1 esta 5 V acima do 2."),
    ("Ex3 Carga com I = 5 A", d_p3,
     "Sem carga para t < 0. Em t = 0 comeca uma corrente I = 5 A para o terminal superior.\n"
     "a) q(t) para t > 0?\nb) Se a corrente parar aos 10 s, que carga acumulou?",
     "=q = integral de i dt\nI constante -> q = I x t.\nCalculadora: 'q = I x t' (q vazio).",
     "=a) q(t) = 5 t  C\n=b) q(10) = 5 x 10 = 50 C"),
]


# ------------------------------------------------------------ calculadoras
CALC = [
    ("Parametros concentrados", lambda: form("Parametros concentrados",
        [("l", "m", "comprimento do condutor"), ("v", "m/s", "velocidade do sinal"),
         ("f", "Hz", "frequencia")], c_lumped, d_lumped,
        [("Ex1 a 20 MHz", PR[0][2], ["3", "1e8", "20M"]), ("Ex1 a 2 MHz", PR[0][2], ["3", "1e8", "2M"])])),
    ("q = I x t", lambda: form("q = I x t (vazio = ?)",
        [("q", "C", "deixa 1 campo vazio"), ("I", "A", ""), ("t", "s", "")], c_charge, d_qt,
        [ex_pr(PR, 2, ["", "5", "10"])])),
    ("Sinusoide AC", lambda: form("Sinusoide AC",
        [("Imax", "", "preenche 1 de Imax/Ipp/Irms"), ("Ipp", "", "preenche 1 de Imax/Ipp/Irms"),
         ("Irms", "", "preenche 1 de Imax/Ipp/Irms"), ("f", "Hz", "preenche 1 de f/w/T"),
         ("w", "rad/s", "preenche 1 de f/w/T"), ("T", "s", "preenche 1 de f/w/T"),
         ("t", "s", "opcional: calcula i(t)")], c_sine)),
    ("U = E / q", lambda: form("U = E / q (vazio = ?)",
        [("U", "V", "deixa 1 campo vazio"), ("E", "J", ""), ("q", "C", "")], c_energy, d_tensao)),
]


AJUDA = {
    "Parametros concentrados": ((0,),
        "Ve se o circuito pode ser tratado com parametros concentrados.\n"
        "1. Escreve o comprimento l do condutor (m), a velocidade do sinal v (m/s; luz = 3e8) e a frequencia f (Hz).\n"
        "2. EXE: tp = l / v (tempo de propagacao) e T = 1 / f (periodo).\n"
        "3. Se tp for muito menor que T (tp/T < 0.1), o modelo vale."),
    "q = I x t": ((1, 4),
        "1. Deixa VAZIO o campo que queres calcular e preenche os outros.\n"
        "2. Unidades: q em C, I em A, t em s (1 h = 3600 s; 1 mA = 1m: usa F3).\n"
        "3. EXE: resolve q = I t para o campo vazio."),
    "Sinusoide AC": ((6, 7),
        "1. Preenche UM de Imax, Ipp ou Irms (o que o enunciado da).\n"
        "2. Preenche UM de f, w ou T.\n"
        "3. Opcional: um instante t para calcular i(t).\n"
        "4. EXE: da os outros.\n"
        "=Ipp = 2 Imax ; Irms = Imax / sqrt(2)\n"
        "=w = 2 pi f ; T = 1 / f"),
    "U = E / q": ((2,),
        "1. Deixa VAZIO o campo que queres calcular e preenche os outros.\n"
        "2. EXE: resolve U = E / q (U em V, E em J, q em C)."),
}


def main():
    chapter("TP1 Carga, U, I, AC", TEORIA, PR, CALC, AJUDA)


if __name__ == "__main__":
    main()
