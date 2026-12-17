# ma6: Dinamica do solido rigido - rotacao em torno de eixo fixo, tensor de inercia.
# Teoria: Beer & Johnston, Dinamica, caps. 16-18 e tabela de momentos de inercia;
# notacao da resolucao Ex5 (I_yz = integral y z dm, H = -Ixz w i - Iyz w j + Izz w k).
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
def d_ex5(x, y, w, h):
    dline(120, y + 96, 120, y + 4, C_BLACK)
    lbl(124, y + 2, "z")
    lbl(100, y + 6, "B")
    lbl(100, y + 86, "A")
    ground(120, y + 97, 24)
    dline(112, y + 10, 128, y + 10, C_BLACK)
    joint(120, y + 66)
    lbl(104, y + 62, "O")
    # cilindro inclinado gamma = 30 da vertical, de O ate O1 e depois h
    a = r(60)
    ux, uy = cos(a), -sin(a)
    o1 = (120 + 30 * ux, y + 66 + 30 * uy)
    e = (o1[0] + 60 * ux, o1[1] + 60 * uy)
    dline(120, y + 66, int(o1[0]), int(o1[1]), CZ)
    nx, ny = -uy * 14, ux * 14
    for s in (1, -1):
        dline(int(o1[0] + s * nx), int(o1[1] + s * ny), int(e[0] + s * nx), int(e[1] + s * ny), AZ)
    dline(int(o1[0] + nx), int(o1[1] + ny), int(o1[0] - nx), int(o1[1] - ny), AZ)
    dline(int(e[0] + nx), int(e[1] + ny), int(e[0] - nx), int(e[1] - ny), AZ)
    dline(int(o1[0] + nx), int(o1[1] + ny), int(e[0]), int(e[1]), CZ)
    dline(int(o1[0] - nx), int(o1[1] - ny), int(e[0]), int(e[1]), CZ)
    lbl(int(e[0]) + 6, int(e[1]) - 4, "Q (cilindro - cone)", AZ)
    arc_w(120, y + 30, 10, True, VM, "M")
    lbl(200, y + 80, "gamma = 30 graus da vertical", CZ)


@sized(80)
def d_steiner(x, y, w, h):
    wheel(150, y + 40, 30, AZ)
    dline(150, y + 2, 150, y + 78, CZ)
    dline(260, y + 2, 260, y + 78, VM)
    dline(150, y + 40, 260, y + 40, CZ)
    lbl(156, y + 4, "eixo por C", CZ)
    lbl(266, y + 4, "eixo paralelo", VM)
    lbl(196, y + 44, "d")
    lbl(140, y + 44, "C")


# ------------------------------------------------------------ calculos
def steiner(x):
    Ic, m, d = x
    if None in (Ic, m, d):
        raise ValueError("Preciso de I_C, m e d.")
    I = Ic + m * d * d
    return ["Teorema dos eixos paralelos (Steiner):",
            "=I = I_C + m d^2 = " + F(Ic) + " + " + F(m) + " x " + F(d) + "^2",
            "=I = " + F(I),
            "Produtos de inercia: I_yz = I'_yz + m yC zC (coordenadas de C no novo referencial)",
            "!So vale entre um eixo pelo CENTRO DE MASSA e um paralelo."], I


def rot_tensor(x):
    Ie, Iz, g = x
    if None in (Ie, Iz, g):
        raise ValueError("Preciso de I_eta, I_zeta e gamma.")
    s, c = sin(r(g)), cos(r(g))
    zz = Ie * s * s + Iz * c * c
    yy = Ie * c * c + Iz * s * s
    yz = (Ie - Iz) * s * c
    return ["Rotacao do referencial principal C(xi,eta,zeta) de gamma em torno de C xi = Cx:",
            "=I(Cxyz) = S^T diag(I_xi, I_eta, I_zeta) S",
            "=I'_zz = I_eta sin^2 g + I_zeta cos^2 g = " + F(zz),
            "=I'_yy = I_eta cos^2 g + I_zeta sin^2 g = " + F(yy),
            "=I'_yz = (I_eta - I_zeta) sin g cos g = " + F(yz),
            "(I'_xx = I_xi nao muda)",
            "Depois: Steiner para o referencial do apoio:",
            "=Izz = I'_zz + m (xC^2 + yC^2),  Iyz = I'_yz + m yC zC"], {"zz": zz, "yy": yy, "yz": yz}


def composto(x):
    m1, d1, m2, d2, m3, d3 = x
    ms, ds = [], []
    for m, d in ((m1, d1), (m2, d2), (m3, d3)):
        if m is not None and d is not None:
            ms.append(m)
            ds.append(d)
    if not ms:
        raise ValueError("Da pelo menos uma parte (m, d).")
    M = sum(ms)
    if M == 0:
        raise ValueError("Massa total zero.")
    s = sum([ms[i] * ds[i] for i in range(len(ms))])
    xc = s / M
    L = ["Corpo composto (cavidade = massa NEGATIVA):",
         "=d_C = soma(m_i d_i)/soma(m_i)",
         "=soma m d = " + " + ".join([F(ms[i]) + "x" + F(ds[i]) for i in range(len(ms))]) + " = " + F(s),
         "=soma m = " + F(M),
         "=d_C = " + F(xc),
         "Massas por volume: m_i = rho V_i com rho = m/V (V total = soma V_i)."]
    return L, xc


TAB = ["1 barra fina (L)", "2 cilindro (r, h)", "3 cone (r, h)", "4 esfera (r)", "5 placa (a, b)", "6 disco fino (r)"]


def tabela(x):
    t, m, a, b = x
    if None in (t, m, a):
        raise ValueError("Preciso do tipo, m e da 1a dimensao.")
    t = int(t)
    b = b or 0.0
    d = {}
    if t == 1:
        d["eixo"] = 0.0
        d["transv"] = m * a * a / 12
        L = ["Barra fina, comprimento L = " + F(a) + ":",
             "=I (centro, perpendicular) = m L^2/12 = " + F(d["transv"]),
             "=I (extremidade) = m L^2/3 = " + F(m * a * a / 3)]
    elif t == 2:
        d["eixo"] = m * a * a / 2
        d["transv"] = m * (3 * a * a + b * b) / 12
        L = ["Cilindro r = " + F(a) + ", h = " + F(b) + ":",
             "=I (eixo) = m r^2/2 = " + F(d["eixo"]),
             "=I (transversal pelo centro) = m (3 r^2 + h^2)/12 = " + F(d["transv"]),
             "=I (transversal por uma base) = m (3 r^2 + 4 h^2)/12 = " + F(m * (3 * a * a + 4 * b * b) / 12)]
    elif t == 3:
        d["eixo"] = 3 * m * a * a / 10
        d["transv"] = 3 * m * (a * a / 4 + b * b) / 5
        L = ["Cone r = " + F(a) + ", h = " + F(b) + " (C a 3h/4 do vertice):",
             "=I (eixo) = 3 m r^2/10 = " + F(d["eixo"]),
             "=I (transversal pelo VERTICE) = (3m/5)(r^2/4 + h^2) = " + F(d["transv"]),
             "=I (transversal por C) = (3m/20)(r^2 + h^2/4) = " + F(3 * m * (a * a + b * b / 4) / 20)]
    elif t == 4:
        d["eixo"] = 2 * m * a * a / 5
        d["transv"] = d["eixo"]
        L = ["Esfera r = " + F(a) + ":", "=I = 2 m r^2/5 = " + F(d["eixo"])]
    elif t == 5:
        d["eixo"] = m * (a * a + b * b) / 12
        d["transv"] = m * a * a / 12
        L = ["Placa a x b = " + F(a) + " x " + F(b) + ":",
             "=I (perpendicular a placa, centro) = m (a^2 + b^2)/12 = " + F(d["eixo"]),
             "=I (eixo no plano, paralelo a b) = m a^2/12 = " + F(d["transv"])]
    elif t == 6:
        d["eixo"] = m * a * a / 2
        d["transv"] = m * a * a / 4
        L = ["Disco fino r = " + F(a) + ":", "=I (eixo) = m r^2/2 = " + F(d["eixo"]),
             "=I (diametro) = m r^2/4 = " + F(d["transv"])]
    else:
        raise ValueError("Tipo 1 a 6.")
    return L, d


def reacoes(x):
    m, xc, yc, Izz, Iyz, Ixz, M, t, w0, Lab = x
    if None in (m, yc, Izz, Iyz, M, t, Lab):
        raise ValueError("Faltam dados (m, yC, Izz, Iyz, M, t, AB).")
    xc = xc or 0.0
    Ixz = Ixz or 0.0
    w0 = w0 or 0.0
    eps = M / Izz
    w = w0 + eps * t
    By = -(-Ixz * eps + Iyz * w * w + m * G * yc) / Lab
    Bx = (-Iyz * eps - Ixz * w * w - m * G * xc) / Lab
    Ax = m * (-eps * yc - w * w * xc) - Bx
    Ay = m * (eps * xc - w * w * yc) - By
    Az = m * G
    L = ["Eixo fixo Az (A na origem, B a AB acima; B sem componente axial).",
         "=Izz eps = M  ->  eps = " + F(M) + "/" + F(Izz) + " = " + F(eps) + " rad/s^2",
         "=w = w0 + eps t = " + F(w0) + " + " + F(eps) + " x " + F(t) + " = " + F(w) + " rad/s",
         "Momento cinetico: dH/dt = (-Ixz eps + Iyz w^2) i + (-Iyz eps - Ixz w^2) j + Izz eps k",
         "M_A = M k + AC x G + AB x B = (-m g yC - AB By) i + (m g xC + AB Bx) j + M k",
         "=x: -Ixz eps + Iyz w^2 = -m g yC - AB By",
         "=By = -(" + F(-Ixz * eps + Iyz * w * w) + " + " + F(m * G * yc) + ")/" + F(Lab) + " = " + F(By) + " N",
         "=y: -Iyz eps - Ixz w^2 = m g xC + AB Bx",
         "=Bx = " + F(Bx) + " N",
         "2a lei: m aC = G + A + B, aC = eps k x rC - w^2 rC",
         "=Ax = m(-eps yC - w^2 xC) - Bx = " + F(Ax) + " N",
         "=Ay = m(eps xC - w^2 yC) - By = " + F(Ay) + " N",
         "=Az = m g = " + F(Az) + " N"]
    return L, {"eps": eps, "w": w, "Bx": Bx, "By": By, "Ax": Ax, "Ay": Ay, "Az": Az}


def ex5():
    m, g_, rr, OO1, h, a, b, M, tau = 32.0, 30.0, 0.25, 0.5, 1.0, 1.0, 2.0, 60.0, 2.0
    O1C = 3 * h / 8
    OC = OO1 + O1C
    yc = OC * sin(r(g_))
    zc = a + OC * cos(r(g_))
    Ie = 3 * m / 10 * rr * rr + 19 * m / 320 * h * h
    Iz = 3 * m * rr * rr / 5
    L, t = rot_tensor([Ie, Iz, g_])
    Izz = t["zz"] + m * yc * yc
    Iyz = t["yz"] + m * yc * zc
    L, d = reacoes([m, 0, yc, Izz, Iyz, 0, M, tau, 0, a + b])
    d.update({"O1C": O1C, "yc": yc, "zc": zc, "Ieta": Ie, "Izeta": Iz, "Izz": Izz, "Iyz": Iyz,
              "Izz1": t["zz"], "Iyz1": t["yz"], "L": L})
    return d


def _ex5_txt():
    d = ex5()
    return ("I. Equacoes (eixo z de rotacao, A na origem):\n"
            "=m aC = G + A + B,   dH_A/dt = M_A\n"
            "=-eps m yC = Ax + Bx;  -w^2 m yC = Ay + By;  0 = -m g + Az\n"
            "=Iyz w^2 = -m g yC - (a+b) By;  -Iyz eps = (a+b) Bx;  Izz eps = M\n"
            "II. Centro de massa (cilindro m1 = 3m/2, cavidade conica m2 = -m/2):\n"
            "=O1C = (3m/2 x h/2 - m/2 x 3h/4)/m = 3h/8 = " + F(d["O1C"]) + " m\n"
            "=yC = OC sin g = (3/8 + 1/2) sin 30 = 7/16 = " + F(d["yc"]) + " m\n"
            "=zC = a + OC cos g = " + F(d["zc"]) + " m\n"
            "III. Inercia em C(xi,eta,zeta) (tabela + Steiner, massas +/-):\n"
            "=I_eta = 3m r^2/10 + 19m h^2/320 = " + F(d["Ieta"]) + " kg m^2\n"
            "=I_zeta = 3m r^2/5 = " + F(d["Izeta"]) + " kg m^2\n"
            "Rotacao de gamma = 30 graus em torno de C xi:\n"
            "=I'zz = I_eta sin^2 g + I_zeta cos^2 g = " + F(d["Izz1"]) + "\n"
            "=I'yz = (I_eta - I_zeta) sin g cos g = " + F(d["Iyz1"]) + "\n"
            "Steiner ate A:\n"
            "=Izz = I'zz + m yC^2 = " + F(d["Izz"]) + " kg m^2\n"
            "!A folha parece dizer 4.65 mas e 7.65 (so assim eps = 60/Izz = 7.85).\n"
            "=Iyz = I'yz + m yC zC = " + F(d["Iyz"]) + " kg m^2\n"
            "IV. Movimento e reacoes em t = 2 s:\n" + "\n".join(d["L"][1:3]) + "\n" +
            "=By = " + F(d["By"]) + " N,  Bx = " + F(d["Bx"]) + " N\n"
            "=Ax = " + F(d["Ax"]) + " N,  Ay = " + F(d["Ay"]) + " N,  Az = " + F(d["Az"]) + " N\n"
            "(folha: By = -2120, Bx = -65.8, Ax = -43.6, Ay = -1340, Az = 314 N; diferencas de "
            "arredondamento. Na eq. de Ay a folha omite m mas usa-o no valor.)")


# ------------------------------------------------------------ conteudo
TEORIA = [
    ("Equacoes do movimento do solido", d_ex5,
     "=m aC = soma F   (movimento do centro de massa)\n"
     "=dH_A/dt = soma M_A   (A fixo ou A = C)\n"
     "H = momento cinetico (angular). Com 2 apoios A e B num eixo fixo tem-se 6 equacoes "
     "escalares: 3 de forcas e 3 de momentos."),
    ("Tensor de inercia", None,
     "=Ixx = integral (y^2 + z^2) dm, Iyy, Izz analogos (momentos)\n"
     "=Ixy = integral x y dm, Iyz = integral y z dm, Ixz (produtos)\n"
     "=I = [[Ixx, -Ixy, -Ixz], [-Ixy, Iyy, -Iyz], [-Ixz, -Iyz, Izz]]\n"
     "!Atencao aos sinais: os produtos entram com sinal menos na matriz.\n"
     "Plano de simetria x = 0 -> Ixy = Ixz = 0 (x e eixo principal)."),
    ("Eixos principais", None,
     "Referencial em que o tensor e diagonal: diag(I1, I2, I3).\n"
     "Eixos de simetria do corpo sao eixos principais.\n"
     "Rodar de gamma em torno de x:\n"
     "=I'zz = I2 sin^2 g + I3 cos^2 g\n"
     "=I'yy = I2 cos^2 g + I3 sin^2 g\n"
     "=I'yz = (I2 - I3) sin g cos g   (I = S^T I0 S)"),
    ("Teorema dos eixos paralelos", d_steiner,
     "=I = I_C + m d^2   (eixo por C -> eixo paralelo a distancia d)\n"
     "=Izz = I'zz + m (xC^2 + yC^2)\n"
     "=Iyz = I'yz + m yC zC  (produtos)\n"
     "!I' tem de ser em relacao ao CENTRO DE MASSA C."),
    ("Tabela de momentos de inercia", None,
     "Barra L: mL^2/12 (centro), mL^2/3 (ponta)\n"
     "Cilindro r, h: eixo m r^2/2; transversal (centro) m(3r^2 + h^2)/12\n"
     "Cone r, h: eixo 3mr^2/10; transversal pelo vertice (3m/5)(r^2/4 + h^2); C a 3h/4 do vertice\n"
     "Esfera: 2mr^2/5. Disco fino: m r^2/2 (eixo), m r^2/4 (diametro)\n"
     "Placa a x b: m(a^2+b^2)/12 (perp.), m a^2/12\n"
     "Calculadora 'Tabela de inercias'."),
    ("Corpos compostos", None,
     "Centro de massa: d_C = soma(m_i d_i)/soma(m_i).\n"
     "Cavidades: massa NEGATIVA. Densidade comum rho = m/V (V = volume final).\n"
     "Inercia: somar as partes depois de as levar ao mesmo eixo (Steiner).\n"
     "Ex5: cilindro (3m/2) menos cone (m/2)."),
    ("Rotacao em torno de eixo fixo z", d_ex5,
     "=w = w k,  eps = eps k\n"
     "=H_A = -Ixz w i - Iyz w j + Izz w k\n"
     "=dH_A/dt = (-Ixz eps + Iyz w^2) i + (-Iyz eps - Ixz w^2) j + Izz eps k\n"
     "=Izz eps = M_z  ->  eps = M/Izz;  w = w0 + eps t\n"
     "=aC = eps k x rC - w^2 rC (componentes x, y)\n"
     "As componentes x, y de dH/dt dao as reacoes dinamicas nos apoios."),
    ("Procedimento (tipo Ex5)", None,
     "1) Referencial A xyz no apoio, z = eixo. B sem forca axial.\n"
     "2) Centro de massa C (corpo composto).\n"
     "3) Inercias principais em C (tabela + Steiner + massas negativas).\n"
     "4) Rodar o tensor (angulo gamma) e Steiner ate A: Izz, Iyz.\n"
     "5) eps = M/Izz, w = eps t.\n"
     "6) Momentos -> Bx, By; forcas -> Ax, Ay, Az.\n"
     "Calculadoras: 'Rotacao do tensor', 'Steiner', 'Reacoes em eixo fixo'."),
]

PR = [
    ("Ex5 Reacoes num eixo fixo", d_ex5,
     "O corpo Q (cilindro com cavidade conica) gira em torno do eixo fixo Az sob um binario "
     "M = 60 N.m. Em t = 0 esta em repouso. m = 32 kg, gamma = 30 graus, r = 0.25 m, "
     "OO1 = 0.5 m, h = 1 m, a = 1 m, b = 2 m. Achar as reacoes nos apoios A e B em t = 2 s.",
     "2a lei (m aC = F) e lei do momento cinetico (dH_A/dt = M_A) em componentes. Precisa de yC, "
     "Izz e Iyz: corpo composto (massa negativa), tabela, rotacao do tensor e Steiner. "
     "Calculadoras: 'Corpo composto', 'Tabela', 'Rotacao do tensor', 'Reacoes em eixo fixo'.",
     _ex5_txt()),
]

CALC = [
    ("Reacoes em eixo fixo (Ex5)", lambda: form("Reacoes em eixo fixo", [
        ("m", "kg", ""), ("xC", "m", "vazio = 0"), ("yC", "m", ""), ("Izz", "kg m^2", "em A"),
        ("Iyz", "kg m^2", "em A"), ("Ixz", "kg m^2", "vazio = 0"), ("M", "N m", "binario"),
        ("t", "s", ""), ("w0", "rad/s", "vazio = 0"), ("AB", "m", "distancia entre apoios")],
        lambda v: reacoes(v)[0], d_ex5, [
        ex_pr(PR, 0, ["32", "0", "7/16", "7.65", "25.17", "0", "60", "2", "0", "3"])])),
    ("Rotacao do tensor (gamma)", lambda: form("Rotacao do tensor", [
        ("I_eta", "kg m^2", "principal"), ("I_zeta", "kg m^2", "principal (eixo de simetria)"),
        ("gamma", "graus", "rotacao em torno de C xi")], lambda v: rot_tensor(v)[0], None, [
        ex_pr(PR, 0, ["3*32/10*0.25^2+19*32/320", "3*32*0.25^2/5", "30"])])),
    ("Steiner (eixos paralelos)", lambda: form("Steiner", [
        ("I_C", "kg m^2", "pelo centro de massa"), ("m", "kg", ""), ("d", "m", "distancia entre eixos")],
        lambda v: steiner(v)[0], d_steiner, [
        ex_pr(PR, 0, ["1.525", "32", "7/16"])])),
    ("Corpo composto (centro de massa)", lambda: form("Corpo composto", [
        ("m1", "kg", "parte 1"), ("d1", "m", "posicao de C1"), ("m2", "kg", "cavidade: negativa"),
        ("d2", "m", ""), ("m3", "kg", "opcional"), ("d3", "m", "")], lambda v: composto(v)[0], None, [
        ex_pr(PR, 0, ["3*32/2", "1/2", "-32/2", "3/4", "", ""])])),
    ("Tabela de inercias", lambda: form("Tabela de inercias", [
        ("tipo", "", "1 barra 2 cil 3 cone 4 esf 5 placa 6 disco"), ("m", "kg", ""),
        ("dim 1", "m", "L, r ou a"), ("dim 2", "m", "h ou b")], lambda v: tabela(v)[0])),
]


AJUDA = {
    "Reacoes em eixo fixo (Ex5)": ((7, 6, 0),
        "Corpo a rodar num eixo vertical Az com apoios A (em baixo) e B (a AB acima).\n"
        "1. Escreve m e o centro de massa (xC, yC) no referencial de A.\n"
        "2. Escreve Izz, Iyz e Ixz em A (usa Steiner e a rotacao do tensor se for preciso).\n"
        "3. Escreve o binario M, o instante t, w0 (vazio = 0) e a distancia AB.\n"
        "4. EXE: eps = M/Izz, w = w0 + eps t e as reacoes em A e B."),
    "Rotacao do tensor (gamma)": ((1, 2),
        "1. Escreve os momentos principais I_eta e I_zeta (zeta = eixo de simetria).\n"
        "2. Escreve gamma: o angulo de rotacao em torno do eixo C xi.\n"
        "3. EXE: I'zz, I'yy e I'yz no referencial rodado.\n"
        "4. Depois usa Steiner para passar ao referencial do apoio."),
    "Steiner (eixos paralelos)": ((3,),
        "1. Escreve I_C: momento de inercia pelo centro de massa.\n"
        "2. Escreve a massa m e a distancia d entre os dois eixos paralelos.\n"
        "3. EXE: I = I_C + m d^2.\n"
        "!So funciona a partir do eixo que passa pelo centro de massa."),
    "Corpo composto (centro de massa)": ((5,),
        "1. Para cada parte escreve a massa m e a posicao d do seu centro de massa.\n"
        "2. Uma cavidade (furo) entra com massa NEGATIVA.\n"
        "3. EXE: d_C = soma(m d) / soma(m)."),
    "Tabela de inercias": ((4,),
        "1. Escolhe o tipo: 1 barra, 2 cilindro, 3 cone, 4 esfera, 5 placa, 6 disco.\n"
        "2. Escreve a massa m.\n"
        "3. dim 1: L (barra), r (cilindro, cone, esfera, disco) ou a (placa).\n"
        "4. dim 2: h (cilindro, cone) ou b (placa); vazio nos outros.\n"
        "5. EXE: momentos de inercia pelo centro e por outros eixos."),
}


def main():
    chapter("MA6 Dinamica do solido", TEORIA, PR, CALC, AJUDA)
