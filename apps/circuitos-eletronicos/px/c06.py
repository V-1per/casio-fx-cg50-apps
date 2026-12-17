# c06: TP6 KVL (lei das malhas), subscrito duplo, malha unica, potencia.
from gint import *
from cel import *
from celdraw import *
from math import sin, cos, sqrt, pi


# ------------------------------------------------------------ ajudas de desenho
def darrow(x1, y1, x2, y2, c=LAR):
    dline(x1, y1, x2, y2, c)
    dx, dy = x2 - x1, y2 - y1
    L = sqrt(dx * dx + dy * dy) or 1
    ux, uy = dx / L, dy / L
    for s in (1, -1):
        dline(x2, y2, int(x2 - 6 * ux - s * 3 * uy), int(y2 - 6 * uy + s * 3 * ux), c)


def loop_arrow(cx, cy, r, cw=True, s="", c=LAR):
    """Seta circular de percurso (horario se cw)."""
    a = [t * pi / 180 for t in range(130, 411, 20)]
    if not cw:
        a.reverse()
    p = [(int(cx + r * cos(t)), int(cy + r * sin(t))) for t in a]
    for i in range(len(p) - 2):
        dline(p[i][0], p[i][1], p[i + 1][0], p[i + 1][1], c)
    darrow(p[-2][0], p[-2][1], p[-1][0], p[-1][1], c)
    if s:
        dtext(cx - len(s) * CW // 2, cy - 5, c, s)


def box(x1, y1, x2, y2, nm=""):
    """Elemento generico (retangulo) entre dois pontos alinhados."""
    if y1 == y2:
        m = (x1 + x2) // 2
        wire(min(x1, x2), y1, m - 14, y1)
        wire(m + 14, y1, max(x1, x2), y1)
        drect_border(m - 14, y1 - 6, m + 14, y1 + 6, C_WHITE, 1, RES)
        if nm:
            label(m, y1 - 14, nm)
    else:
        m = (y1 + y2) // 2
        wire(x1, min(y1, y2), x1, m - 14)
        wire(x1, m + 14, x1, max(y1, y2))
        drect_border(x1 - 6, m - 14, x1 + 6, m + 14, C_WHITE, 1, RES)
        if nm:
            dtext(x1 + 10, m - 5, AZUL, nm)


def pm(x1, y1, x2, y2):
    """Sinais + (lado do 1o ponto) e - (lado do 2o) junto a um elemento."""
    if y1 == y2:
        m = (x1 + x2) // 2
        s = 1 if x1 < x2 else -1
        dtext(m - 23 * s - 3, y1 + 3, VERM, "+")
        dtext(m + 23 * s - 3, y1 + 3, VERM, "-")
    else:
        m = (y1 + y2) // 2
        s = 1 if y1 < y2 else -1
        dtext(x1 - 15, m - 22 * s - 5, VERM, "+")
        dtext(x1 - 15, m + 22 * s - 5, VERM, "-")


def cdx(h, ox, g, spec=(), el=(), sg=(), lp=(), tx=(), top=20):
    """Desenho em grelha: spec (circ), el caixas (p1, p2, nome), sg sinais (p1=+, p2=-),
    lp setas de malha (col, lin, raio, horario, nome), tx textos (col, lin, dx, dy, s)."""
    @sized(h)
    def d(x, y, w, hh):
        oy = y + top
        P = lambda q: (ox + int(q[0] * g), oy + int(q[1] * g))
        for a, b, nm in el:
            (x1, y1), (x2, y2) = P(a), P(b)
            box(x1, y1, x2, y2, nm)
        circ(spec, ox, oy, g)
        for a, b in sg:
            (x1, y1), (x2, y2) = P(a), P(b)
            pm(x1, y1, x2, y2)
        for c, l, r, cw, s in lp:
            loop_arrow(ox + int(c * g), oy + int(l * g), r, cw, s)
        for c, l, dx, dy, s in tx:
            dtext(ox + int(c * g) + dx, oy + int(l * g) + dy, CINZAE, s)
    return d


# ------------------------------------------------------------ desenhos teoria
KV = [("V", (0, 2), (0, 0), "Us"), ("R", (0, 0), (4, 0), "R1"), ("R", (4, 0), (4, 2), "R2"), ("W", (0, 2), (4, 2))]
d_kvl = cdx(112, 120, 44, KV, (), (((0, 0), (4, 0)), ((4, 0), (4, 2))), ((2, 1, 18, True, "I"),),
            ((2, 0, 20, -17, "U1"), (4, 1, -40, -5, "U2")))


@sized(84)
def d_queda(x, y, w, h):
    for yy, cw in ((y + 22, True), (y + 64, False)):
        box(60, yy, 200, yy, "")
        pm(60, yy, 200, yy)
        if cw:
            darrow(90, yy - 14, 170, yy - 14)
            dtext(220, yy - 5, AZUL, "queda: +U")
        else:
            darrow(170, yy - 14, 90, yy - 14)
            dtext(220, yy - 5, AZUL, "elevacao: -U")


@sized(56)
def d_uab(x, y, w, h):
    yy = y + 26
    term(80, yy, "a")
    box(83, yy, 313, yy, "")
    term(316, yy, "b")
    dtext(72, yy - 20, VERM, "+")
    dtext(312, yy - 20, VERM, "-")
    dtext(140, yy - 22, AZUL, "Uab = Va - Vb")


@sized(56)
def d_uneg(x, y, w, h):
    yy = y + 26
    term(80, yy, "a")
    box(83, yy, 313, yy, "")
    term(316, yy, "b")
    dtext(72, yy - 20, VERM, "+")
    dtext(312, yy - 20, VERM, "-")
    dtext(148, yy - 22, AZUL, "U = -9 V")
    dtext(110, yy + 10, VERM, "+ real em b: Uba = 9 V")


L1 = [("V", (0, 2), (0, 0), "Us"), ("R", (0, 0), (2, 0), "R1"), ("R", (2, 0), (4, 0), "R2"),
      ("R", (4, 0), (4, 2), "R3"), ("W", (0, 2), (4, 2))]
d_loop1 = cdx(112, 120, 44, L1, (), (), ((2, 1, 16, True, "I"),))


@sized(84)
def d_sign(x, y, w, h):
    for yy, ok in ((y + 24, True), (y + 66, False)):
        res_h(70, yy, 140, "R")
        pm(70, yy, 210, yy)
        if ok:
            arrow(30, yy, 62, yy)
            dtext(230, yy - 5, AZUL, "UR = +R x I")
        else:
            arrow(250 - 20, yy, 214, yy)
            dtext(250, yy - 5, AZUL, "UR = -R x I")
        dtext(36 if ok else 232, yy + 4, LAR, "I")


DV = [("V", (0, 2), (0, 0), "U"), ("W", (0, 0), (3, 0)), ("R", (3, 0), (3, 1), "R1"), ("R", (3, 1), (3, 2), "R2"),
      ("W", (0, 2), (3, 2))]
d_divv = cdx(112, 140, 44, DV, (), (((3, 0), (3, 1)), ((3, 1), (3, 2))), ((1.5, 1, 14, True, "I"),),
             ((3, 0.5, 30, -5, "U1"), (3, 1.5, 30, -5, "U2")))

PF = [("V", (0, 2), (0, 0), "Us"), ("W", (0, 0), (3, 0)), ("R", (3, 0), (3, 2), "R"), ("W", (0, 2), (3, 2)),
      ("A", (1, 0), (2, 0), "I")]
d_pot = cdx(112, 140, 44, PF, (), (((3, 0), (3, 2)),), (), ((3, 1, 34, -5, "absorve"), (0, 1, 18, -5, "fornece")))


# ------------------------------------------------------------ desenhos problemas
E1 = [("V", (0, 2), (0, 0), "U1"), ("V", (0, 0), (4, 0), "U2"), ("V", (4, 2), (4, 0), "U4"),
      ("V", (0, 2), (4, 2), "U3"), ("N", (0, 2), (0, 2))]
d_e1 = cdx(120, 120, 40, E1, (), (), ((2, 1, 14, True, ""),), ((0, 2, -14, -14, "a"),), 28)

# grelha 3x3 (u3, u4 sem polaridade: nao entram nos percursos)
E2 = [((0, 0), (3, 0), "u2"), ((3, 0), (6, 0), "u5"), ((6, 0), (6, 1), "u6"), ((6, 1), (6, 2), "u8"),
      ((3, 2), (6, 2), "u9"), ((0, 2), (3, 2), "u11"), ((0, 1), (0, 2), "u12"), ((0, 0), (0, 1), "u1"),
      ((3, 1), (6, 1), "u7"), ((3, 1), (3, 2), "u10"), ((3, 0), (3, 1), "u3"), ((0, 1), (3, 1), "u4")]
E2S = (((0, 0), (3, 0)), ((6, 0), (3, 0)), ((6, 1), (6, 0)), ((6, 2), (6, 1)), ((6, 2), (3, 2)),
       ((0, 2), (3, 2)), ((0, 1), (0, 2)), ((0, 1), (0, 0)), ((3, 1), (6, 1)), ((3, 1), (3, 2)))
d_e2 = cdx(116, 60, 44, [("N", (c, l), (c, l)) for c in (0, 3, 6) for l in (0, 1, 2)],
           E2, E2S, (), ((0, 0, -14, -12, "b"), (6, 1, 10, -5, "a")))

E3 = [((0, 0), (4, 0), "1"), ((4, 0), (4, 2), "2"), ((0, 2), (4, 2), "3"), ((0, 0), (0, 2), "4")]
d_e3 = cdx(112, 120, 44, [("N", (c, l), (c, l)) for c in (0, 4) for l in (0, 2)], E3, (),
           ((2, 1, 14, True, ""),), ((0, 0, -14, -12, "b"), (4, 0, 6, -12, "a"), (4, 2, 6, -14, "x"), (0, 2, -14, -14, "y")))

E4 = [("V", (2, 0), (0, 0), "20V"), ("R", (2, 0), (4, 0), "8V"), ("V", (4, 0), (6, 0), "10V"),
      ("R", (6, 0), (6, 2), "12V"), ("V", (3, 2), (6, 2), "30V"), ("R", (0, 2), (3, 2), "15V"), ("R", (0, 0), (0, 2), "5V")]
E4 = E4 + [("N", (c, l), (c, l)) for c, l in ((0, 0), (2, 0), (4, 0), (6, 0), (6, 2), (3, 2), (0, 2))]
E4S = (((4, 0), (2, 0)), ((6, 2), (6, 0)), ((0, 2), (3, 2)), ((0, 0), (0, 2)))
d_e4 = cdx(120, 40, 40, E4, (), E4S, (),
           ((0, 0, -14, -12, "a"), (4, 0, -3, 6, "b"), (6, 0, 4, -14, "c"), (6, 2, 4, -14, "d"),
            (3, 2, -3, -16, "e"), (0, 2, -14, -14, "f")), 28)

E5 = [("V", (0, 2), (0, 0), "U"), ("R", (0, 0), (3, 0), "R2"), ("R", (3, 0), (3, 2), "R1"), ("W", (0, 2), (3, 2))]
d_e5 = cdx(112, 130, 44, E5, (), (((0, 0), (3, 0)), ((3, 0), (3, 2))), ((1.5, 1, 14, True, "i1"),),
           ((1.5, 0, 20, -17, "U2"), (3, 1, -40, -5, "U1")))

E6 = [("V", (0, 2), (0, 0), "U"), ("R", (0, 0), (2, 0), "R3"), ("R", (2, 0), (4, 0), "R2"),
      ("R", (4, 0), (4, 2), "R1"), ("W", (0, 2), (4, 2))]
d_e6 = cdx(112, 120, 44, E6, (), (((4, 0), (4, 2)),), ((2, 1, 14, True, "I"),), ((4, 1, -40, -5, "U1"),))

E7 = [("V", (0, 2), (0, 0), "50V"), ("R", (0, 0), (2, 0), "R3=?"), ("R", (2, 0), (4, 0), "11"),
      ("R", (4, 0), (4, 2), "4"), ("W", (0, 2), (4, 2))]
d_e7 = cdx(112, 120, 44, E7, (), (), ((2, 1, 14, True, "I"),), ((4, 1, 9, 8, "16 W"),))

E8 = [("V", (2, 0), (0, 0), "30V"), ("R", (2, 0), (4, 0), "20"), ("V", (4, 0), (6, 0), "10V"),
      ("R", (6, 0), (6, 2), "40"), ("V", (4, 2), (6, 2), "20V"), ("R", (2, 2), (4, 2), "5"), ("W", (0, 2), (2, 2)),
      ("R", (0, 0), (0, 2), "15"), ("N", (6, 0), (6, 0), "a")]
E8S = (((2, 0), (4, 0)), ((6, 2), (6, 0)), ((2, 2), (4, 2)), ((0, 2), (0, 0)))
d_e8 = cdx(120, 40, 40, E8, (), E8S, ((3, 1, 14, False, "I"),),
           ((3, 0, 20, -17, "U1"), (6, 1, 9, 8, "U2"), (0, 1, 9, 8, "U3"), (3, 2, 20, -17, "U4")), 28)

E9 = [("V", (2, 0), (0, 0), "Us1"), ("R", (2, 0), (4, 0), "R1"), ("V", (4, 0), (6, 0), "Us3"),
      ("R", (6, 0), (6, 2), "R4"), ("V", (4, 2), (6, 2), "Us2"), ("R", (2, 2), (4, 2), "R3"), ("W", (0, 2), (2, 2)),
      ("R", (0, 0), (0, 2), "R2")]
d_e9 = cdx(120, 40, 40, E9, (), (), ((3, 1, 14, True, "I"),), (), 28)


# ------------------------------------------------------------ teoria
TEORIA = [
    ("KVL: lei das malhas", d_kvl,
     "Num percurso FECHADO, a soma algebrica das tensoes e 0 (conservacao da energia).\n"
     "=Soma das quedas = 0\n"
     "=Aqui: -Us + U1 + U2 = 0\n"
     "U em volt (V)."),
    ("KVL: as 3 formas", d_kvl,
     "Sao a mesma equacao, escrita de 3 maneiras:\n"
     "=Soma(quedas) = 0\n=Soma(elevacoes) = 0\n=Soma(elevacoes) = Soma(quedas)\n"
     "Aqui: Us = U1 + U2 (elevacao = quedas)."),
    ("Queda e elevacao", d_queda,
     "Anda no sentido do percurso:\n"
     "QUEDA: entras pelo + e sais pelo - -> conta +U.\n"
     "ELEVACAO: entras pelo - e sais pelo + -> conta -U (na soma das quedas).\n"
     "=queda de +U = elevacao de -U"),
    ("Inicio e sentido", d_kvl,
     "O ponto de partida e o sentido do percurso sao ARBITRARIOS: escolhe e acaba no ponto de partida.\n"
     "Mudar o sentido so troca todos os sinais (mesma equacao).\n"
     "!Nao existe 'soma das tensoes num no'.\n!Nos -> KCL (correntes)."),
    ("Subscrito duplo Uab", d_uab,
     "=Uab = Va - Vb\n"
     "a e o terminal +, b o terminal -.\n"
     "Uab e a queda de tensao de a para b.\n"
     "=Uba = -Uab"),
    ("Tensao negativa", d_uneg,
     "Se U = -9 V com o + marcado em a, o + REAL esta em b.\n"
     "=-9 V (+ em a) = 9 V (+ em b)\n"
     "Mantem as marcas e o sinal ate ao fim."),
    ("Uab por qualquer caminho", d_e4,
     "=Uab = soma das quedas de a ate b\n"
     "Qualquer caminho de a ate b da o MESMO valor.\n"
     "Ex: Uad pelo caminho a-f-e-d ou a-b-c-d.\n"
     "Usa o outro caminho para verificar."),
    ("Malha unica: Us, Req e I", d_loop1,
     "Us = soma das elevacoes das fontes no sentido de I:\n=Us = Us1 + Us2 + ...\n"
     "=Req = R1 + R2 + ... + Rn (Ohm)\n"
     "=I = Us / Req (A)\n"
     "Fonte a 'favor' de I (I sai pelo +): soma; contra: subtrai."),
    ("Tensao na R: o sinal", d_sign,
     "=UR = R x I se I entra pelo + marcado\n"
     "=UR = -R x I se I entra pelo - marcado\n"
     "(convencao passiva: I entra pelo + -> sem sinal -)"),
    ("Divisor de tensao", d_divv,
     "Resistencias em serie (mesma I):\n"
     "=Uk = U x Rk / (R1 + R2 + ... + Rn)\n"
     "=U1 = U x R1 / (R1 + R2)\n"
     "Deduz-se da KVL: U = U1 + U2 e Uk = Rk x I."),
    ("Potencia na resistencia", d_pot,
     "=P = R x I^2 = U x I = U^2 / R   (W)\n"
     "Uma resistencia absorve sempre (P >= 0)."),
    ("Potencia na fonte e balanco", d_pot,
     "Fonte: I SAI pelo + -> fornece U x I.\n"
     "I ENTRA pelo + -> absorve U x I (e carregada).\n"
     "=Soma P fornecidas = Soma P absorvidas\n"
     "Usa o balanco para verificar o resultado."),
]


# ------------------------------------------------------------ problemas
PR = [
    ("E1 Malha com 4 elementos", d_e1,
     "Malha retangular: U1 a esq. (+ em cima), U2 em cima (+ a dir.), U4 a dir. (+ em cima), "
     "U3 em baixo (+ a dir.). Escreve a KVL a partir de a.",
     "KVL a partir de a, nas 3 formas. O sentido e arbitrario: faz horario e anti-horario.\n"
     "Horario: U1 entra-se pelo - (elevacao), U2 pelo - (elev.), U4 pelo + (queda), U3 pelo + (queda).",
     "=quedas horario: -U1 - U2 + U4 + U3 = 0\n=quedas anti-h.: -U3 - U4 + U2 + U1 = 0\n"
     "=elevacoes horario: U1 + U2 - U4 - U3 = 0\n=elevacoes anti-h.: U3 + U4 - U2 - U1 = 0\n"
     "=elev. = quedas: U1 + U2 = U4 + U3"),
    ("E2 Grelha 2x2 (12 elementos)", d_e2,
     "Grelha de 3x3 nos com 12 elementos u1..u12. b no canto sup. esq., a no meio da direita. "
     "KVL (soma das quedas = 0) em 3 percursos.",
     "Soma das quedas = 0 ao longo de cada percurso: +u se entras pelo +, -u se entras pelo -.\n"
     "u3 e u4 nao entram nestes percursos (posicao/polaridade: ver figura do slide).\n"
     "Calc. 'Uab por caminho' se tiveres valores.",
     "P1 (malha inf. dir., de a):\n=-u7 + u10 - u9 + u8 = 0\nP2 (exterior, de b):\n=u2-u5-u6-u8+u9-u11-u12+u1 = 0\n"
     "P3 (de b, pelo meio):\n=u2-u5-u6-u7+u10-u11-u12+u1 = 0\n"
     "P3 = P2 + P1: so ha um numero fixo de equacoes independentes."),
    ("E3 Subscrito duplo", d_e3,
     "Malha com nos b (sup. esq.), a (sup. dir.), x (inf. dir.) e y (inf. esq.), um elemento por lado. "
     "KVL no sentido horario com Uij.",
     "Usa Uij = Vi - Vj. Elevacoes no sentido horario a partir de b: indo de i para j, a elevacao e Uji.",
     "b -> a: Uab ; a -> x: Uxa\nx -> y: Uyx ; y -> b: Uby\n=Uab + Uxa + Uyx + Uby = 0\n"
     "Em potenciais:\n(Va-Vb)+(Vx-Va)+(Vy-Vx)+(Vb-Vy) = 0"),
    ("E4 Uad e Ufc", d_e4,
     "a-b: fonte 20 V (+ em a) e R com 8 V (+ a dir.); b-c: fonte 10 V (+ em c); c-d: R 12 V (+ em d); "
     "d-e: fonte 30 V (+ em d); e-f: R 15 V (+ em f); f-a: R 5 V (+ em a). Uad e Ufc?",
     "Uad e a soma das quedas de a ate d por um caminho (calc. 'Uab por caminho').\n"
     "Ou: KVL num percurso fechado com Uad como se fosse um elemento. O outro caminho verifica.",
     "=Uad + 30 - 15 - 5 = 0 -> Uad = -10 V\nverif: Uad + 12 + 10 + 8 - 20 = 0\n"
     "=Ufc - 12 + 30 - 15 = 0 -> Ufc = -3 V\nverif: Ufc + 10 + 8 - 20 + 5 = 0"),
    ("E5 Deduzir o divisor", d_e5,
     "Fonte U, R2 (tensao U2) e R1 (tensao U1) em serie, com corrente i1. Deduz U1.",
     "KVL na malha + lei de Ohm em cada R (calc. 'Divisor de tensao').",
     "=KVL: U = U1 + U2\n=Ohm: U1 = i1 x R1 ; U2 = i1 x R2\n=i1 = U / (R1 + R2)\n=U1 = U x R1 / (R1 + R2)"),
    ("E6 U1 com 3 resistencias", d_e6,
     "Fonte U em serie com R3, R2 e R1. Qual a tensao U1 em R1?",
     "Malha unica: a mesma I em todas; depois Ohm em R1 = divisor de tensao (calc. 'Divisor de tensao').",
     "=I = U / (R1 + R2 + R3)\n=U1 = I x R1 = U x R1 / (R1 + R2 + R3)"),
    ("E7 Determinar R3", d_e7,
     "Malha unica: U = 50 V, R3 = ?, R2 = 11 Ohm, R1 = 4 Ohm. A potencia em R1 e 16 W. R3?",
     "P = R x I^2 em R1 da I. Depois KVL: U = I x (R1 + R2 + R3) (calc. 'R via potencia').",
     "=16 = I^2 x 4 -> I = 2 A\n=50 = 2 x (R1 + R2 + R3) -> soma = 25 Ohm\n=R3 = 25 - 15 = 10 Ohm"),
    ("E8 I, U1..U4 e P da fonte 10 V", d_e8,
     "Malha unica com fontes 30 V, 10 V, 20 V e R 20, 40, 5, 15 Ohm (polaridades na figura). "
     "I anti-horaria. I, U1..U4 e a potencia da fonte de 10 V?",
     "KVL (soma das quedas nula) no sentido de I. Ohm com polaridades; se I entra pelo -:\n=Uk = -R x I\n"
     "Calc. 'KVL malha unica' com fontes +30, +20, -10 e R 20, 15, 5, 40.",
     "de a:\n=10+20I-30+15I+5I-20+40I = 0\n=80 I = 40 -> I = 0.5 A\n"
     "U1 = -20I = -10 V ; U2 = 40I = 20 V\nU3 = -15I = -7.5 V ; U4 = 5I = 2.5 V\n"
     "Fonte 10 V: I entra pelo + -> absorve 5 W (fornece -5 W).\n"
     "Balanco: 30 V e 20 V fornecem 15 + 10 = 25 W = 20 W (R) + 5 W."),
    ("E9 Fonte e R equivalentes", d_e9,
     "Malha unica, I horaria. Topo: Us1 (+ esq.), R1, Us3 (+ dir.). Dir.: R4. Baixo: Us2 (+ dir.), R3. "
     "Esq.: R2. Fonte Us e Req equivalentes?",
     "Us = soma das elevacoes no sentido de I; Req = soma das R (calc. 'KVL malha unica').",
     "quedas:\n=Us1+R1I-Us3+R4I+Us2+R3I+R2I = 0\n=Us = Us3 - Us1 - Us2\n"
     "=Req = R1 + R2 + R3 + R4\n=I = Us / Req"),
]


# ------------------------------------------------------------ matematica
def loop(us, rs):
    """us: fontes (+ se I sai pelo +), rs: resistencias -> U, R, I, UR, Pfornecida."""
    U = sum(us)
    R = sum(rs)
    I = U / R
    return U, R, I, [r * I for r in rs], [u * I for u in us]


def vdiv(U, rs):
    I = U / sum(rs)
    return I, [r * I for r in rs]


def rfromp(U, rsum, rk, pk):
    """Malha com soma de R conhecidas (inclui rk) e P em rk -> I e R em falta."""
    if pk < 0 or rk <= 0:
        raise ValueError("P >= 0 e Rk > 0.")
    I = sqrt(pk / rk)
    return I, U / I - rsum


def _n(v):
    return "(%s)" % f4(v) if v < 0 else f4(v)


def _vals(v, nm):
    return [(nm + str(i + 1), a) for i, a in enumerate(v) if a is not None]


# ------------------------------------------------------------ calculadoras
def c_loop(v):
    us = _vals(v[:3], "Us")
    rs = _vals(v[3:], "R")
    if not us or not rs:
        raise ValueError("Preenche pelo menos 1 fonte e 1 R.")
    U, R, I, ur, pu = loop([a for n, a in us], [a for n, a in rs])
    L = ["Fontes: + se I sai pelo +",
         "=Us = " + " + ".join([_n(a) for n, a in us]) + " = " + eng(U, "V"),
         "=Req = " + " + ".join([f4(a) for n, a in rs]) + " = " + eng(R, "Ohm"),
         "=I = Us / Req = %s / %s" % (f4(U), f4(R)), "I = " + eng(I, "A"),
         "Tensoes (+ por onde I entra):"]
    L += ["U%s = %s x %s = %s" % (rs[k][0], f4(rs[k][1]), f4(I), eng(ur[k], "V")) for k in range(len(rs))]
    L.append("Potencias fornecidas (Us x I):")
    L += ["P%s = %s" % (us[k][0], eng(pu[k], "W")) + (" (absorve)" if pu[k] < 0 else "") for k in range(len(us))]
    L += ["P nas R = I^2 x Req = " + eng(I * I * R, "W"), "Balanco: soma Pforn = " + eng(sum(pu), "W")]
    return L


def c_vdiv(v):
    U = v[0]
    rs = _vals(v[1:], "R")
    if U is None or not rs:
        raise ValueError("Preenche U e pelo menos R1.")
    I, us = vdiv(U, [a for n, a in rs])
    Rt = sum([a for n, a in rs])
    L = ["=Rt = " + " + ".join([f4(a) for n, a in rs]) + " = " + eng(Rt, "Ohm"),
         "=I = U / Rt = %s / %s = %s" % (f4(U), f4(Rt), eng(I, "A")), "=Uk = U x Rk / Rt"]
    L += ["U%d = %s x %s / %s = %s" % (k + 1, f4(U), f4(rs[k][1]), f4(Rt), eng(us[k], "V")) for k in range(len(rs))]
    return L


def c_rfromp(v):
    U, rs, rk, pk = v
    I, Rx = rfromp(U, rs, rk, pk)
    return ["=P = Rk x I^2 -> I = raiz(P / Rk)", "= raiz(%s / %s)" % (f4(pk), f4(rk)), "I = " + eng(I, "A"),
            "=KVL: U = I x (soma R + Rx)", "=Rx = U / I - soma R", "= %s / %s - %s" % (f4(U), f4(I), f4(rs)),
            "Rx = " + eng(Rx, "Ohm")] + (["!Rx < 0: dados incoerentes."] if Rx < 0 else [])


def c_path(v):
    q = [a for a in v if a is not None]
    if not q:
        raise ValueError("Preenche pelo menos q1.")
    s = sum(q)
    return ["=Uab = soma das quedas de a ate b", "(+U se entras pelo +, -U se pelo -)",
            "= " + " + ".join([_n(a) for a in q]), "=Uab = " + eng(s, "V"), "Uba = -Uab = " + eng(-s, "V")]


S12 = "30 V (+ cima); 12 Ohm ate X; 6 Ohm X-massa; 4 Ohm X-A; carga 2 Ohm em A-B. "
EX_LOOP = [ex_pr(PR, 7, ["30", "20", "-10", "20", "15", "5", "40"]), ex_pr(PR, 8, None),
           ("TP7 E3", "Malha esq.: 18 V, 3 Ohm, fonte 3 A com P = 0 (Ube = 0), 2 Ohm. I1?",
            ["18", "", "", "3", "2"])]
EX_VD = [ex_pr(PR, 4, None), ex_pr(PR, 5, None),
         ("TP12 P3", S12 + "Vth = U no 6 (em aberto)?", ["30", "12", "6"]),
         ("TP12 P1", "12 V; 2 Ohm ate X; 6 Ohm X-massa; 3 Ohm X-A; RL 1.5. Vth = U no 6 (em aberto)?",
          ["12", "2", "6"])]
EX_PATH = [("E4 Uad", PR[3][2], ["5", "15", "-30"]), ("E4 Ufc", PR[3][2], ["15", "-30", "12"]),
           ex_pr(PR, 1, None),
           ("TP7 E1", "A-B 8 V (+A), B-C 2 V (+B), C-G 4 V (+C). u1 = UAG pelo caminho A-B-C-G?", ["8", "2", "4"]),
           ("TP2 Ex2 (i)", "6 pilhas de 1.5 V em serie, todas no mesmo sentido. U total?", ["1.5"] * 6),
           ("TP2 Ex2 (ii)", "6 pilhas de 1.5 V em serie, uma invertida. U total?", ["1.5"] * 5 + ["-1.5"])]
CALC = [
    ("KVL malha unica", lambda: form("KVL malha unica", [
        ("Us1", "V", "+ se I sai pelo + (a favor de I)"), ("Us2", "V", "vazio = nao existe"), ("Us3", "V", ""),
        ("R1", "Ohm", "vazio = nao existe"), ("R2", "Ohm", ""), ("R3", "Ohm", ""), ("R4", "Ohm", "")], c_loop, None, EX_LOOP)),
    ("Divisor de tensao", lambda: form("Divisor de tensao", [
        ("U", "V", "tensao total"), ("R1", "Ohm", "vazio = nao existe"), ("R2", "Ohm", ""), ("R3", "Ohm", ""),
        ("R4", "Ohm", ""), ("R5", "Ohm", "")], c_vdiv, None, EX_VD)),
    ("R via potencia", lambda: form("R desconhecida via P", [
        ("U fonte", "V", ""), ("soma R conh.", "Ohm", "todas as R conhecidas (com Rk)"),
        ("Rk", "Ohm", "R onde conheces P"), ("Pk", "W", "potencia em Rk")], c_rfromp, d_e7,
        [ex_pr(PR, 6, ["50", "15", "4", "16"])])),
    ("Uab por caminho", lambda: form("Uab = soma das quedas", [
        ("q1", "V", "+U se entras pelo + (vazio=nao)"), ("q2", "V", ""), ("q3", "V", ""), ("q4", "V", ""),
        ("q5", "V", ""), ("q6", "V", "")], c_path, None, EX_PATH)),
]


AJUDA = {
    "KVL malha unica": ((7, 0, 8),
        "Circuito com uma so malha: a mesma corrente I em tudo.\n"
        "1. Escolhe o sentido de I.\n"
        "2. Escreve as fontes: + se I sai pelo + da fonte, - se sai pelo -.\n"
        "3. Escreve as resistencias. Campos que nao ha: vazios.\n"
        "4. EXE: I = soma das fontes / soma das R, as tensoes nas R e o balanco de potencias."),
    "Divisor de tensao": ((9,),
        "Para resistencias em SERIE com uma tensao total U.\n"
        "1. Escreve U e as resistencias (as que nao ha ficam vazias).\n"
        "2. EXE: I = U / Rt e a tensao em cada uma.\n"
        "=Uk = U Rk / Rt"),
    "R via potencia": ((10, 7),
        "Malha unica com uma R desconhecida Rx, sabendo a potencia numa R conhecida Rk.\n"
        "1. Escreve a tensao da fonte U.\n"
        "2. Escreve a soma de todas as R conhecidas (incluindo Rk).\n"
        "3. Escreve Rk e a potencia Pk nela.\n"
        "4. EXE: I = sqrt(Pk / Rk) e Rx = U / I - soma das R."),
    "Uab por caminho": ((6, 4, 2),
        "Tensao entre a e b andando por um caminho de a ate b.\n"
        "1. Percorre o caminho de a para b, elemento a elemento.\n"
        "2. Em cada um escreve a tensao: +U se entras pelo +, -U se entras pelo -.\n"
        "3. EXE: Uab = soma das quedas (e Uba = -Uab)."),
}


def main():
    chapter("TP6 KVL", TEORIA, PR, CALC, AJUDA)


if __name__ == "__main__":
    main()
