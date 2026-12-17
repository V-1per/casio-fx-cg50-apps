# c04: TP4/TP5 Resistencias (serie, paralelo, divisores, triangulo-estrela).
from gint import *
from cel import *
from celdraw import *
import cel


# ------------------------------------------------------------ desenhos
@sized(78)
def d_ohm(x, y, w, h):
    cx = w // 2
    vsrc_v(cx - 80, y + 10, 60, "U")
    wire(cx - 80, y + 10, cx + 80, y + 10)
    res_v(cx + 80, y + 10, 60, "R")
    wire(cx - 80, y + 70, cx + 80, y + 70)
    arrow(cx - 20, y + 10, cx + 20, y + 10)
    label(cx, y + 22, "I", LAR)


@sized(56)
def d_serie(x, y, w, h):
    yy = y + 30
    term(40, yy, "a")
    res_h(43, yy, 100, "R1")
    res_h(143, yy, 100, "R2")
    res_h(243, yy, 100, "R3")
    term(346, yy, "b")
    arrow(60, yy + 12, 100, yy + 12)
    label(80, yy + 20, "I", LAR)


@sized(98)
def d_par(x, y, w, h):
    l, r = 110, 290
    term(70, y + 52, "a")
    wire(73, y + 52, l, y + 52)
    term(326, y + 52, "b")
    wire(r, y + 52, 323, y + 52)
    wire(l, y + 20, l, y + 84)
    wire(r, y + 20, r, y + 84)
    for i, n in enumerate(("R1", "R2", "R3")):
        yy = y + 20 + i * 32
        res_h(l, yy, r - l, n)
        dot(l, yy)
        dot(r, yy)


@sized(84)
def d_mista(x, y, w, h):
    yy = y + 40
    term(30, yy, "a")
    res_h(33, yy, 110, "R1")
    l, r = 143, 283
    wire(l, yy - 22, l, yy + 22)
    wire(r, yy - 22, r, yy + 22)
    res_h(l, yy - 22, r - l, "R2")
    res_h(l, yy + 22, r - l, "R3")
    dot(l, yy)
    dot(r, yy)
    wire(r, yy, 340, yy)
    term(343, yy, "b")


@sized(84)
def d_divv(x, y, w, h):
    cx = w // 2
    vsrc_v(cx - 90, y + 8, 70, "Vs")
    wire(cx - 90, y + 8, cx + 40, y + 8)
    res_v(cx + 40, y + 8, 35, "R1")
    res_v(cx + 40, y + 43, 35, "R2")
    wire(cx - 90, y + 78, cx + 40, y + 78)
    dot(cx + 40, y + 43)
    wire(cx + 40, y + 43, cx + 110, y + 43)
    wire(cx + 40, y + 78, cx + 110, y + 78)
    term(cx + 113, y + 43, "")
    term(cx + 113, y + 78, "")
    dtext(cx + 122, y + 56, VERM, "V2")


@sized(84)
def d_divi(x, y, w, h):
    cx = w // 2
    isrc_v(cx - 100, y + 8, 70, "It")
    wire(cx - 100, y + 8, cx + 90, y + 8)
    wire(cx - 100, y + 78, cx + 90, y + 78)
    res_v(cx, y + 8, 70, "R1")
    res_v(cx + 90, y + 8, 70, "R2")
    dot(cx, y + 8)
    dot(cx, y + 78)
    arrow(cx - 12, y + 26, cx - 12, y + 44)
    dtext(cx - 32, y + 30, LAR, "I1")
    arrow(cx + 78, y + 26, cx + 78, y + 44)
    dtext(cx + 58, y + 30, LAR, "I2")


def _tri(ox, y):
    a, b, c = (ox, y + 8), (ox - 50, y + 80), (ox + 50, y + 80)
    for p, q in ((a, b), (a, c), (b, c)):
        dline(p[0], p[1], q[0], q[1], RES)
    for p, n in ((a, "a"), (b, "b"), (c, "c")):
        dot(p[0], p[1])
    dtext(ox - 4, y - 4, CINZAE, "a")
    dtext(ox - 64, y + 76, CINZAE, "b")
    dtext(ox + 56, y + 76, CINZAE, "c")
    dtext(ox - 52, y + 36, AZUL, "Rab")
    dtext(ox + 24, y + 36, AZUL, "Rac")
    dtext(ox - 12, y + 84, AZUL, "Rbc")


def _star(ox, y):
    m = (ox, y + 52)
    for p, n in (((ox, y + 8), "Ra"), ((ox - 50, y + 80), "Rb"), ((ox + 50, y + 80), "Rc")):
        dline(m[0], m[1], p[0], p[1], RES)
        dot(p[0], p[1])
    dot(m[0], m[1])
    dtext(ox + 4, y + 22, AZUL, "Ra")
    dtext(ox - 44, y + 56, AZUL, "Rb")
    dtext(ox + 22, y + 56, AZUL, "Rc")
    dtext(ox - 4, y - 4, CINZAE, "a")
    dtext(ox - 64, y + 76, CINZAE, "b")
    dtext(ox + 56, y + 76, CINZAE, "c")


@sized(98)
def d_delta(x, y, w, h):
    _tri(100, y)
    arrow(170, y + 50, 226, y + 50)
    _star(296, y)


@sized(98)
def d_star(x, y, w, h):
    _star(100, y)
    arrow(170, y + 50, 226, y + 50)
    _tri(296, y)


def cd(spec, h=116, ox=40, g=44, txt=(), extra=None):
    """Desenho de circuito em grelha (circ) + textos extra (col, lin, dx, dy, s)."""
    @sized(h)
    def d(x, y, w, hh):
        oy = y + 20
        circ(spec, ox, oy, g)
        for c, l, dx, dy, s in txt:
            dtext(ox + c * g + dx, oy + l * g + dy, AZUL, s)
        if extra:
            extra(ox, oy, g)
    return d


# escada do exemplo do procedimento: R1 serie, R2 derivacao, R3 serie, R4 // R5
d_proc = cd([("R", (0, 0), (2, 0), "R1"), ("R", (2, 0), (2, 2), "R2"), ("R", (2, 0), (4, 0), "R3"),
             ("R", (4, 0), (4, 2), "R4"), ("W", (4, 0), (6, 0)), ("R", (6, 0), (6, 2), "R5"),
             ("W", (0, 2), (6, 2)), ("N", (2, 0), (2, 0)), ("N", (4, 0), (4, 0)), ("N", (2, 2), (2, 2)),
             ("N", (4, 2), (4, 2)), ("T", (0, 0), (0, 0)), ("T", (0, 2), (0, 2))],
            104, 40, 40, ((6, 1, 30, -6, "<- 1o"), (0, 0, -16, -5, "a"), (0, 2, -16, -5, "b")))


@sized(70)
def d_curto(x, y, w, h):
    yy = y + 24
    term(60, yy, "a")
    wire(63, yy, 130, yy)
    res_h(130, yy, 140, "R")
    wire(270, yy, 333, yy)
    term(336, yy, "b")
    dot(130, yy)
    dot(270, yy)
    dline(130, yy, 130, yy + 30, VERM)
    dline(130, yy + 30, 270, yy + 30, VERM)
    dline(270, yy, 270, yy + 30, VERM)
    dtext(150, yy + 33, VERM, "fio: R em curto")


# ------------------------------------------------------------ problemas (circuitos)
E1 = [("R", (0, 0), (2, 0), "10"), ("R", (2, 0), (2, 2), "10"), ("R", (2, 0), (4, 0), "8"),
      ("R", (4, 0), (4, 2), "3"), ("W", (4, 0), (6, 0)), ("R", (6, 0), (6, 2), "6"), ("W", (0, 2), (6, 2)),
      ("N", (2, 0), (2, 0), "A"), ("N", (4, 0), (4, 0), "B"), ("N", (2, 2), (2, 2)), ("N", (4, 2), (4, 2)),
      ("T", (0, 0), (0, 0)), ("T", (0, 2), (0, 2))]
E2 = [("R", (0, 0), (2, 0), "4"), ("R", (2, 0), (2, 1), "1"), ("R", (2, 1), (2, 2), "5"),
      ("R", (2, 0), (4, 0), "2"), ("R", (4, 0), (4, 2), "6"), ("W", (4, 0), (6, 0)), ("R", (6, 0), (6, 2), "3"),
      ("W", (2, 2), (6, 2)), ("R", (0, 2), (2, 2), "8"), ("N", (2, 0), (2, 0), "A"), ("N", (4, 0), (4, 0), "M"),
      ("N", (2, 2), (2, 2)), ("N", (4, 2), (4, 2)), ("T", (0, 0), (0, 0), ""), ("T", (0, 2), (0, 2), "")]
E3 = [("R", (0, 0), (1, 0), "6"), ("R", (1, 0), (1, 2), "8"), ("R", (1, 0), (3, 0), "4"),
      ("R", (3, 0), (3, 2), "8"), ("W", (3, 0), (7, 0)), ("R", (5, 0), (5, 2), "6"), ("R", (6, 0), (6, 1), "10"),
      ("R", (6, 1), (7, 1)), ("R", (7, 0), (7, 1), "6"), ("R", (7, 1), (7, 2), "8"), ("W", (5, 2), (7, 2)),
      ("R", (3, 2), (5, 2), "4"), ("W", (0, 2), (3, 2)), ("N", (1, 0), (1, 0), "P"), ("N", (3, 0), (3, 0), "T"),
      ("N", (7, 1), (7, 1)), ("N", (5, 2), (5, 2)), ("N", (5, 0), (5, 0)), ("N", (6, 0), (6, 0)),
      ("N", (1, 2), (1, 2)), ("N", (3, 2), (3, 2)), ("T", (0, 0), (0, 0)), ("T", (0, 2), (0, 2))]
E4 = [("W", (0, 0), (5, 0)), ("R", (1, 0), (1, 2), "4"), ("R", (3, 0), (3, 1), "12"), ("R", (3, 1), (5, 1), "10"),
      ("R", (5, 0), (5, 1), "6"), ("W", (0, 2), (5, 2)), ("N", (1, 0), (1, 0)), ("N", (3, 0), (3, 0)),
      ("N", (1, 2), (1, 2)), ("N", (3, 1), (3, 1)), ("N", (5, 1), (5, 1)), ("N", (3, 2), (3, 2)),
      ("T", (0, 0), (0, 0)), ("T", (0, 2), (0, 2))]


def _fios(ox, oy, g):   # fios a-d e b-d a vermelho (curto-circuitam o 10 Ohm)
    for c in (3, 5):
        dline(ox + c * g + 1, oy + g, ox + c * g + 1, oy + 2 * g, VERM)
        dline(ox + c * g, oy + g, ox + c * g, oy + 2 * g, VERM)
    dtext(ox + 6 * g - 10, oy + g + 14, VERM, "a=b=d")


LAB = ((0, 0, -16, -5, "a"), (0, 2, -16, -5, "b"))
d_e1 = cd(E1, 116, 40, 44, LAB)
d_e2 = cd(E2)
d_e3 = cd(E3, 116, 24, 44, ((7, 1, -32, 6, "2"), (7, 1, 7, -4, "V"), (5, 2, 4, -16, "U"), (0, 0, -16, -5, "A"), (0, 2, -16, -5, "B")))
d_e4 = cd(E4, 116, 40, 44, ((0, 0, -16, -5, "c"), (0, 2, -16, -5, "d"), (3, 1, -12, 3, "b"), (5, 1, 5, 3, "a")), _fios)


# ------------------------------------------------------------ teoria
TEORIA = [
    ("Lei de Ohm", d_ohm,
     "=U = R x I\nU tensao (V), R resistencia (Ohm), I corrente (A).\n"
     "=P = U x I = R x I^2 = U^2 / R\n"
     "Convencao passiva: se I entra pelo +, P>0 e absorvida."),
    ("Resistencias em serie", d_serie,
     "=Req = R1 + R2 + R3 + ...\n"
     "Serie = um so caminho: a MESMA corrente I passa em todas.\n"
     "As tensoes somam: U = U1 + U2 + U3.\n"
     "Req e sempre MAIOR que a maior resistencia."),
    ("Resistencias em paralelo", d_par,
     "=1/Req = 1/R1 + 1/R2 + 1/R3\n"
     "Paralelo = ligadas aos MESMOS dois nos (a e b): a MESMA tensao U em todas.\n"
     "As correntes somam: I = I1 + I2 + I3.\n"
     "Req e sempre MENOR que a menor resistencia."),
    ("Duas em paralelo", d_par,
     "=Req = R1 x R2 / (R1 + R2)\n(produto a dividir pela soma)\n"
     "=n iguais: Req = R / n\n"
     "Ex: 6 // 3 = 18/9 = 2 Ohm. Na calculadora escreve 6//3."),
    ("Condutancia G = 1/R", d_par,
     "=G = 1 / R   (S, siemens)\n"
     "=Paralelo: Geq = G1 + G2 + ... + Gn\n"
     "Em paralelo as condutancias SOMAM (como as R em serie).\n"
     "Ex: 4 // 4 -> G = 0.25 + 0.25 = 0.5 S\nReq = 1 / 0.5 = 2 Ohm."),
    ("Associacao mista", d_mista,
     "Reduz por partes, comecando pelo lado OPOSTO a fonte.\n"
     "1) Junta as que estao claramente em serie ou em paralelo.\n"
     "2) Redesenha e repete.\n"
     "=Aqui: Req = R1 + (R2 // R3)\n"
     "!Com uma ponte, serie/paralelo nao chega:\n!usa triangulo-estrela."),
    ("Procedimento de reducao", d_proc,
     "Comeca no LADO OPOSTO aos terminais a-b e anda ate eles:\n"
     "=Rx = R4 x R5 / (R4 + R5)\n=Ry = Rx + R3\n=Rz = R2 x Ry / (R2 + Ry)\n=Req = Rz + R1\n"
     "Expressao: R1+R2//(R3+R4//R5)"),
    ("Curto-circuito", d_curto,
     "Elemento com as DUAS pontas no MESMO no esta em curto: nao passa corrente nele.\n"
     "=R // 0 = 0\n"
     "Retira-se do circuito (ou poe-se 0 na expressao)."),
    ("Nos ligados por fio", d_e4,
     "Pontos ligados so por fio sao o MESMO no (aqui a, b e d sao um so no).\n"
     "Redesenha juntando-os: o 10 Ohm fica em curto e as outras ficam entre c e d.\n"
     "=Req = 4 // 6 // 12 = 2 Ohm"),
    ("Calculadora Req (+ e //)", d_mista,
     "Escreve a associacao numa linha:\n"
     "=+ serie    // paralelo (DIV duas vezes)\n"
     "// tem prioridade sobre +; usa ( ) para agrupar.\n"
     "=R1+(R2//R3) ;  10+10//(8+3//6)\n"
     "Mostra cada reducao, de dentro para fora."),
    ("Divisor de tensao", d_divv,
     "=V2 = Vs x R2 / (R1 + R2)\n"
     "Varias em serie: Vk = Vs x Rk / Rtotal.\n"
     "Usa quando queres a tensao numa resistencia de um grupo em SERIE."),
    ("Divisor de corrente", d_divi,
     "=I1 = It x R2 / (R1 + R2)\n"
     "(a corrente num ramo usa a resistencia do OUTRO ramo)\n"
     "Varias em paralelo: Ik = It x (1/Rk) / (1/R1 + 1/R2 + ...).\n"
     "Usa quando queres a corrente num ramo de um PARALELO."),
    ("Triangulo -> estrela", d_delta,
     "=Ra = Rab x Rac / (Rab + Rac + Rbc)\n"
     "=Rb = Rab x Rbc / soma\n=Rc = Rac x Rbc / soma\n"
     "Cada R da estrela = produto das 2 do triangulo que tocam esse no / soma das 3.\n"
     "Iguais: RY = Rtriangulo / 3."),
    ("Estrela -> triangulo", d_star,
     "=N = RaRb + RbRc + RcRa\n"
     "=Rab = N/Rc   Rac = N/Rb   Rbc = N/Ra\n"
     "Divide pela R da estrela que esta no no OPOSTO.\n"
     "Iguais: Rtriangulo = 3 x RY."),
]


# ------------------------------------------------------------ problemas
PR = [
    ("Ex1 Req = 15 Ohm", d_e1,
     "Valores em Ohm. Entre a e b: 10 em serie ate A; de A, 10 para baixo; de A, 8 ate B; "
     "de B, 3 e 6 em paralelo para baixo. Req entre a e b?",
     "So ha associacoes serie e paralelo -> reduz a partir do lado OPOSTO aos terminais (a direita).\n"
     "Calculadora 'Req por expressao':\n=10+10//(8+3//6)",
     "=3 // 6 = 3x6/(3+6) = 2 Ohm\n=8 + 2 = 10 Ohm (A ate baixo pelo B)\n=10 // 10 = 5 Ohm\n=Req = 10 + 5 = 15 Ohm"),
    ("Ex2 Req = 14.4 Ohm", d_e2,
     "Valores em Ohm. Entrada de cima: 4 ate A. De A ate B (fio de baixo): ramo 1 = 1 + 5; "
     "ramo 2 = 2 ate M e, de M, 6 // 3. Entrada de baixo: 8 ate B. Req?",
     "Serie/paralelo a partir do lado oposto a entrada. O 4 e o 8 estao em serie com tudo.\n"
     "Calculadora 'Req por expressao':\n=4+(1+5)//(2+6//3)+8",
     "=6 // 3 = 18/9 = 2 Ohm\n=2 + 2 = 4 Ohm (ramo 2)\n=1 + 5 = 6 Ohm (ramo 1)\n=6 // 4 = 24/10 = 2.4 Ohm\n"
     "=Req = 4 + 2.4 + 8 = 14.4 Ohm"),
    ("Ex3 Req com R1..R10", d_e3,
     "A-P: R1=6; P-B: R2=8; P-T: R3=4; T-B: R4=8; T-U: R6=6; B-U: R5=4; T-canto: R8=10; "
     "canto-V: R10=2; T-V: R9=6; U-V: R7=8. Req entre A e B?",
     "E uma 'escada': reduz a partir da DIREITA (longe de A-B), sempre serie ou paralelo.\n"
     "Calculadora 'Req por expressao':\n=6+8//(4+8//(4+6//(8+6//(10+2))))",
     "=10 + 2 = 12 ; 12 // 6 = 4 Ohm (T-V)\n=4 + 8 = 12 Ohm (T-U pelo V)\n=12 // 6 = 4 ; 4 + 4 = 8 Ohm (T-B)\n"
     "=8 // 8 = 4 ; 4 + 4 = 8 Ohm (P-B)\n=8 // 8 = 4 Ohm\n=Req = 4 + 6 = 10 Ohm"),
    ("Ex4 Curto-circuito", d_e4,
     "Valores em Ohm. c-b: 12; b-a: 10; c-a: 6; c-d: 4. Os nos a e b estao ligados por fio ao fio de baixo d. "
     "Req entre c e d?",
     "Nos ligados por fio sao o mesmo no (a, b e d). O 10 Ohm tem as duas pontas no mesmo no -> curto, retira-se.\n"
     "O 4, o 6 e o 12 ficam todos entre c e d -> paralelo.\n=4//6//12",
     "=6 // 12 = 72/18 = 4 Ohm\n=4 // 4 = 2 Ohm\n=Req = 2 Ohm\n(1/Req = 1/4 + 1/6 + 1/12 = 0.5)"),
]


# ------------------------------------------------------------ Req por expressao
def _num(s, i):
    j = i
    while j < len(s) and s[j] in "0123456789.kMGmunp":
        j = j + 1
    if j == i:
        raise ValueError("falta um numero na posicao %d" % (i + 1))
    return val(s[i:j]), j


def _lst(s, i, f, op, st):
    L = []
    while True:
        v, i = f(s, i, st)
        L.append(v)
        if s[i:i + len(op)] != op:
            return L, i
        i = i + len(op)


def _e(s, i, st):
    L, i = _lst(s, i, _t, "+", st)
    if len(L) > 1:
        st.append("+".join([f4(v) for v in L]) + " = " + eng(sum(L), "Ohm"))
    return sum(L), i


def _t(s, i, st):
    L, i = _lst(s, i, _f, "//", st)
    return (pl(L, st) if len(L) > 1 else L[0]), i


def _f(s, i, st):
    if s[i:i + 1] == "(":
        v, i = _e(s, i + 1, st)
        if s[i:i + 1] != ")":
            raise ValueError("falta fechar o parentese")
        return v, i + 1
    return _num(s, i)


def pl(L, st):
    """Paralelo de uma lista, com os passos em st."""
    t = "//".join([f4(v) for v in L])
    if 0 in L:
        st.append(t + " = 0 (curto)")
        return 0.0
    if len(L) == 2:
        a, b = L
        v = a * b / (a + b)
        st.append("%s = %sx%s/(%s+%s) = %s" % (t, f4(a), f4(b), f4(a), f4(b), eng(v, "Ohm")))
        return v
    g = sum([1 / v for v in L])
    st.append(t + ":")
    st.append(" 1/R = " + "+".join(["1/" + f4(v) for v in L]) + " = " + f4(g))
    st.append(" R = 1/" + f4(g) + " = " + eng(1 / g, "Ohm"))
    return 1 / g


def req(s):
    """'10+10//(8+3//6)' -> (15.0, passos). // = paralelo (antes de +)."""
    s = s.replace(" ", "")
    if not s:
        raise ValueError("escreve uma expressao, ex 10+(20//30)")
    st = []
    v, i = _e(s, 0, st)
    if i != len(s):
        raise ValueError("nao percebi '%s'" % s[i:])
    return v, st


def c_reqx(x):
    s = x[0] or ""
    R, st = req(s)
    L = ["Expressao: " + s.replace(" ", ""), "Reducoes (de dentro p/ fora):"] + st
    L.append("=Req = " + eng(R, "Ohm"))
    if x[1]:
        U = val(x[1])
        L += ["Com a fonte U:", "=I = U / Req", "= %s / %s" % (f4(U), f4(R)), "I = " + eng(U / R, "A")]
    return L


def raw_form(tit, campos, fn, draw=None, ex=None):
    """form() que entrega o TEXTO dos campos (para expressoes com //)."""
    v0 = cel.val
    cel.val = lambda s: s
    try:
        form(tit, campos, fn, draw, ex)
    finally:
        cel.val = v0


# ------------------------------------------------------------ calculadoras
def _rs(x):
    r = [v for v in x if v is not None]
    if not r:
        raise ValueError("Preenche pelo menos R1.")
    return r


def c_serie(x):
    r = _rs(x)
    s = sum(r)
    return ["=Req = " + " + ".join([f4(v) for v in r]), "Req = " + eng(s, "Ohm")]


def c_par(x):
    r = _rs(x)
    if len(r) == 2:
        q = r[0] * r[1] / (r[0] + r[1])
        return ["Duas em paralelo:", "=Req = R1 x R2 / (R1 + R2)",
                "= %s x %s / (%s + %s)" % (f4(r[0]), f4(r[1]), f4(r[0]), f4(r[1])),
                "Req = " + eng(q, "Ohm")]
    g = sum([1 / v for v in r])
    return ["=1/Req = " + " + ".join(["1/" + f4(v) for v in r]),
            "1/Req = %s S" % f4(g), "Req = 1 / %s" % f4(g), "Req = " + eng(1 / g, "Ohm")]


def inv(q, r1):
    """R2 tal que R1 // R2 = Req."""
    if r1 <= q:
        raise ValueError("R1 tem de ser maior que Req.")
    return r1 * q / (r1 - q)


def c_inv(x):
    q, r1 = x
    r2 = inv(q, r1)
    return ["R1 // R2 = Req -> isolar R2:", "=R2 = R1 x Req / (R1 - Req)",
            "= %s x %s / (%s - %s)" % (f4(r1), f4(q), f4(r1), f4(q)), "R2 = " + eng(r2, "Ohm"),
            "Verif: %s//%s = %s" % (f4(r1), f4(r2), eng(r1 * r2 / (r1 + r2), "Ohm"))]


def c_divv(x):
    vs, r1, r2 = x
    rt = r1 + r2
    return ["Rtotal = R1 + R2 = %s" % eng(rt, "Ohm"),
            "=V1 = Vs x R1 / Rtotal", "= %s x %s / %s" % (f4(vs), f4(r1), f4(rt)),
            "V1 = " + eng(vs * r1 / rt, "V"),
            "=V2 = Vs x R2 / Rtotal", "= %s x %s / %s" % (f4(vs), f4(r2), f4(rt)),
            "V2 = " + eng(vs * r2 / rt, "V"),
            "I = Vs / Rtotal = " + eng(vs / rt, "A")]


def c_divi(x):
    it, r1, r2 = x
    return ["=I1 = It x R2 / (R1 + R2)", "= %s x %s / (%s + %s)" % (f4(it), f4(r2), f4(r1), f4(r2)),
            "I1 = " + eng(it * r2 / (r1 + r2), "A"),
            "=I2 = It x R1 / (R1 + R2)", "= %s x %s / (%s + %s)" % (f4(it), f4(r1), f4(r1), f4(r2)),
            "I2 = " + eng(it * r1 / (r1 + r2), "A")]


def c_d2y(x):
    ab, ac, bc = x
    s = ab + ac + bc
    return ["Soma = %s + %s + %s = %s" % (f4(ab), f4(ac), f4(bc), f4(s)),
            "=Ra = Rab x Rac / soma", "= %s x %s / %s = %s" % (f4(ab), f4(ac), f4(s), eng(ab * ac / s, "Ohm")),
            "=Rb = Rab x Rbc / soma", "= %s x %s / %s = %s" % (f4(ab), f4(bc), f4(s), eng(ab * bc / s, "Ohm")),
            "=Rc = Rac x Rbc / soma", "= %s x %s / %s = %s" % (f4(ac), f4(bc), f4(s), eng(ac * bc / s, "Ohm"))]


def c_y2d(x):
    a, b, c = x
    n = a * b + b * c + c * a
    return ["N = RaRb + RbRc + RcRa = %s" % f4(n),
            "=Rab = N / Rc = %s / %s = %s" % (f4(n), f4(c), eng(n / c, "Ohm")),
            "=Rac = N / Rb = %s / %s = %s" % (f4(n), f4(b), eng(n / b, "Ohm")),
            "=Rbc = N / Ra = %s / %s = %s" % (f4(n), f4(a), eng(n / a, "Ohm"))]


R4 = [("R1", "Ohm", "ex: 4.7 F1 = 4.7k"), ("R2", "Ohm", ""), ("R3", "Ohm", "vazio = nao existe"),
      ("R4", "Ohm", "vazio = nao existe")]
CALC = [
    ("Serie", lambda: form("Resistencias em serie", R4, c_serie, d_serie, [
        ex_pr(PR, 0, ["10", "5"]), ex_pr(PR, 1, ["4", "2.4", "8"]), ex_pr(PR, 2, ["4", "6"]),
        ("TP6 E8", "Malha unica com R de 20, 40, 5 e 15 Ohm em serie. Req (80 I = 40)?", ["20", "40", "5", "15"]),
        ("TP15 P5", "Norton: com as fontes anuladas, 8 + 4 + 8 Ohm ficam em serie (depois // 5).", ["8", "4", "8"])])),
    ("Paralelo", lambda: form("Resistencias em paralelo", R4, c_par, d_par, [
        ex_pr(PR, 3, ["4", "6", "12"]), ex_pr(PR, 0, ["3", "6"]), ex_pr(PR, 1, ["6", "3"]),
        ("TP10 P1 Thevenin", "Rth: 32 V em curto -> 4 // 12 Ohm (depois + 1 Ohm).", ["4", "12"]),
        ("TP12 P3", "Rth: 30 V em curto -> 12 // 6 Ohm (depois + 4 Ohm).", ["12", "6"])])),
    ("Req por expressao (+ //)", lambda: raw_form("Req por expressao", [
        ("expressao", "", "+ serie, // paralelo (DIV 2x), ( )"),
        ("U fonte", "V", "vazio = sem fonte (so Req)")], c_reqx, d_mista, [
        ex_pr(PR, 0, ["10+10//(8+3//6)", ""]), ex_pr(PR, 1, ["4+(1+5)//(2+6//3)+8", ""]),
        ex_pr(PR, 2, ["6+8//(4+8//(4+6//(8+6//(10+2))))", ""]), ex_pr(PR, 3, ["4//6//12", ""]),
        ("TP5 Ex1", "Ponte ja em estrela: 9 + 2 + (4+8) // (2+4). Req?", ["9+2+(4+8)//(2+4)", ""]),
        ("TP5 Ex3", "Ponte ja em estrela (2.5, 6.25, 12.5), 25 e 30 Ohm, tudo // 15 Ohm, V = 25 V. IT?",
         ["(2.5+(6.25+25)//(12.5+30))//15", "25"]),
        ("TP15 P2", "Ponte ja em estrela (4.545, 2.273, 1.818), 15 e 20 Ohm, tudo // 30 Ohm, 120 V. Req e I?",
         ["(4.545+(2.273+15)//(1.818+20))//30", "120"]),
        ("TP10 P1 Thevenin", "Rth: 32 V curto, 2 A aberto: (4 // 12) + 1 Ohm.", ["4//12+1", ""]),
        ("TP12 P3", "Rth com 30 V em curto: (12 // 6) + 4 Ohm.", ["12//6+4", ""]),
        ("TP12 P1", "RN com 12 V em curto: (2 // 6) + 3 Ohm.", ["2//6+3", ""]),
        ("TP15 P4", "Rth: 12 V curto, 2 A aberto: (((3//6) + 2) + 4) // 8.", ["(3//6+2+4)//8", ""]),
        ("TP15 P5", "RN: 2 A aberto, 12 V curto: (8 + 4 + 8) // 5.", ["(8+4+8)//5", ""])])),
    ("Paralelo inverso (R2?)", lambda: form("R1 // R2 = Req -> R2", [
        ("Req", "Ohm", "valor pretendido"), ("R1", "Ohm", "a que ja existe (R1 > Req)")], c_inv, d_par)),
    ("Divisor de tensao", lambda: form("Divisor de tensao", [("Vs", "V", ""), ("R1", "Ohm", ""), ("R2", "Ohm", "")], c_divv, d_divv, [
        ("TP12 P3 Vth", "30 V, 12 Ohm ate X, 6 Ohm X-massa (4 Ohm em aberto). Vth = V no 6 Ohm?", ["30", "12", "6"]),
        ("TP12 P3 Vx", "Vth = 10 V, Rth = 8 Ohm, carga 2 Ohm. Vx na carga?", ["10", "8", "2"]),
        ("TP12 P1 Vth", "12 V, 2 Ohm ate X, 6 Ohm X-massa. Vth = V no 6 Ohm?", ["12", "2", "6"]),
        ("TP10 P1 Sobrep.", "So a fonte 3 V (2 A aberta): 6 e 9 Ohm em serie. ix' no 9 Ohm?", ["3", "6", "9"]),
        ("TP15 P4 Vth", "No fim: 16 V com 8 Ohm em serie e 8 Ohm em Vo. Vth?", ["16", "8", "8"])])),
    ("Divisor de corrente", lambda: form("Divisor de corrente", [("It", "A", ""), ("R1", "Ohm", ""), ("R2", "Ohm", "")], c_divi, d_divi, [
        ("TP7 E5", "0.9 mA em paralelo com 60 kOhm (I1) e com 40k + 80k (I2). I1, I2? U0 = 80k x I2.",
         ["0.9m", "60k", "120k"]),
        ("TP10 P1 Sobrep.", "So a fonte 2 A (3 V curto): divide-se por 9 Ohm e 6 Ohm. ix'' no 9 Ohm?", ["2", "9", "6"]),
        ("TP12 P1 IN", "Curto A-B: 3 A da fonte dividem-se por 6 e 3 Ohm. IN = I no 3 Ohm?", ["3", "6", "3"]),
        ("TP12 P1 IL", "Norton IN = 2 A, RN = 4.5 Ohm, RL = 1.5 Ohm. IL?", ["2", "4.5", "1.5"])])),
    ("Triangulo -> estrela", lambda: form("Triangulo -> estrela", [("Rab", "Ohm", ""), ("Rac", "Ohm", ""), ("Rbc", "Ohm", "")], c_d2y, d_delta, [
        ("TP5 Ex1", "Triangulo a-b 5, a-c 10, c-b 10 Ohm (ponte). Estrela?", ["5", "10", "10"]),
        ("TP5 Ex3", "Triangulo T-L 10, T-R 20, L-R 50 Ohm (a=T, b=L, c=R). Estrela?", ["10", "20", "50"]),
        ("TP15 P2", "Triangulo a-c 12.5, a-n 10, c-n 5 Ohm (b=c, c=n). Estrela?", ["12.5", "10", "5"])])),
    ("Estrela -> triangulo", lambda: form("Estrela -> triangulo", [("Ra", "Ohm", ""), ("Rb", "Ohm", ""), ("Rc", "Ohm", "")], c_y2d, d_star, [
        ("TP5 Ex2", "Estrela (centro no b): Ra = 5 ate a, Rb = 4 ate baixo, Rc = 10 ate c. Triangulo?", ["5", "4", "10"])])),
]


AJUDA = {
    "Serie": ((1,),
        "1. Escreve as resistencias em serie (as que nao ha ficam vazias). 4.7k: escreve 4.7 e F1.\n"
        "2. EXE: Req = soma.\n"
        "!Em serie: a mesma corrente passa em todas."),
    "Paralelo": ((2, 3, 4),
        "1. Escreve as resistencias em paralelo (as que nao ha ficam vazias).\n"
        "2. EXE: com 2, Req = R1 R2 / (R1 + R2); com mais, 1/Req = soma de 1/R.\n"
        "!Req e sempre menor que a menor R."),
    "Req por expressao (+ //)": ((9, 6),
        "1. Escreve a associacao como uma conta: + para serie, // para paralelo (carrega 2 vezes em DIV) e ( ) para agrupar.\n"
        "Ex.: 10+(20//30) e 10 em serie com (20 em paralelo com 30). Valores em k: 4.7 e F1.\n"
        "2. Opcional: a tensao U da fonte, para a corrente total.\n"
        "3. EXE: mostra as reducoes de dentro para fora, Req e I = U / Req."),
    "Paralelo inverso (R2?)": ((3,),
        "Que R2 por em paralelo com R1 para dar Req?\n"
        "1. Escreve o Req que queres e a R1 que ja existe (R1 tem de ser maior que Req).\n"
        "2. EXE: R2 = R1 Req / (R1 - Req)."),
    "Divisor de tensao": ((10,),
        "Duas resistencias em serie com uma tensao Vs.\n"
        "1. Escreve Vs, R1 e R2.\n"
        "2. EXE: V1 = Vs R1 / (R1 + R2), V2 = Vs R2 / (R1 + R2) e a corrente."),
    "Divisor de corrente": ((11,),
        "Duas resistencias em paralelo com uma corrente total It.\n"
        "1. Escreve It, R1 e R2.\n"
        "2. EXE: I1 = It R2 / (R1 + R2) e I2 = It R1 / (R1 + R2).\n"
        "!Cada corrente usa a R da OUTRA."),
    "Triangulo -> estrela": ((12,),
        "1. Escreve as 3 resistencias do triangulo, cada uma entre dois nos (a, b, c).\n"
        "2. EXE: cada R da estrela = produto das 2 ligadas a esse no / soma das 3.\n"
        "!Da nome aos nos no desenho antes de comecar."),
    "Estrela -> triangulo": ((13,),
        "1. Escreve as 3 resistencias da estrela (de cada no ao centro).\n"
        "2. EXE: N = RaRb + RbRc + RcRa e cada R do triangulo = N / R do no oposto."),
}


def main():
    chapter("TP4 Resistencias", TEORIA, PR, CALC, AJUDA)


if __name__ == "__main__":
    main()
