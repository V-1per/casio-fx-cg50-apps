# mm7: Tensao-deformacao (Lista de exercicios n. I).
from gint import *
from mal import *
from mmdraw import *
from math import pi


@sized(100)
def d_curva(x, y, w, h):
    x0, yb = 50, y + 88
    dline(x0, yb, 370, yb, C_BLACK)
    dline(x0, y + 4, x0, yb, C_BLACK)
    pts = ((50, 88), (110, 30), (150, 18), (200, 12), (250, 16), (300, 26), (340, 40))
    for i in range(len(pts) - 1):
        dline(pts[i][0], y + pts[i][1], pts[i + 1][0], y + pts[i + 1][1], VM)
    lbl(112, y + 32, "cedencia", AZ)
    lbl(180, y - 1 + 2, "R max", AZ)
    lbl(332, y + 44, "rutura", AZ)
    lbl(60, y + 60, "elastica", VD)
    lbl(70, y + 72, "(E = declive)", VD)
    lbl(200, y + 60, "plastica", VD)
    lbl(5, y + 2, "sigma", CZ)
    lbl(330, yb + 2, "epsilon", CZ)


# Curva do ex. 7 (lida do desenho do Word: 1 quadricula = 0.1 % x 100 MPa)
EX7 = (0, 94, 215, 343, 468, 588, 693, 779, 810, 812, 811, 804, 795, 784, 771, 758, 744, 730, 715)


@sized(112)
def d_ex7(x, y, w, h):
    x0, yb, cw, ch = 80, y + 104, 22, 10
    for i in range(11):
        dline(x0 + i * cw, yb, x0 + i * cw, yb - 10 * ch, CZ if i == 0 else C_RGB(26, 26, 26))
        dline(x0, yb - i * ch, x0 + 10 * cw, yb - i * ch, CZ if i == 0 else C_RGB(26, 26, 26))
    for i in range(len(EX7) - 1):
        dline(x0 + i * cw // 2, yb - EX7[i] * ch // 100, x0 + (i + 1) * cw // 2, yb - EX7[i + 1] * ch // 100, VM)
    dline(x0, yb, x0 + 3 * cw, yb - 7 * ch, AZ)
    lbl(x0 - 62, yb - 10 * ch - 6, "1000 MPa", CZ)
    lbl(x0 - 54, yb - 5 * ch - 6, "500 MPa", CZ)
    lbl(x0 + 5 * cw - 14, yb + 1, "0.5%", CZ)
    lbl(x0 + 10 * cw - 8, yb + 1, "1%", CZ)
    lbl(x0 + 3 * cw + 4, yb - 7 * ch + 2, "700", AZ)
    lbl(x0 + 4 * cw, yb - 9 * ch - 2, "810", VM)
    lbl(x0 + 9 * cw - 6, yb - 7 * ch + 2, "715", VM)


TEORIA = [
    ("Tensao e deformacao", d_curva,
     "=sigma = F / A0 (tensao, Pa ou MPa)\n"
     "=epsilon = dL / L0 (deformacao, sem unidades; x100 = %)\n"
     "Ensaio de tracao: puxa-se o provete e regista-se sigma em funcao de epsilon."),
    ("Regime elastico: lei de Hooke", None,
     "No inicio a curva e reta: deformacao elastica (desaparece quando se tira a carga).\n"
     "=sigma = E epsilon  ->  E = sigma / epsilon\n"
     "E = modulo de elasticidade (de Young), em GPa: declive da reta.\n"
     "Valores tipicos: aco ~200 GPa, Ti ~103, Cu ~120, Al ~70, Mg ~45 GPa.\n"
     "Maior E -> material mais rigido: para a mesma tensao deforma menos."),
    ("Cedencia e regime plastico", None,
     "Tensao limite de elasticidade (cedencia) sigma_e: fim da reta. Acima ha deformacao plastica (permanente).\n"
     "Quando nao ha ponto nitido usa-se a tensao a 0.2 % (reta paralela a elastica a partir de epsilon = 0.002).\n"
     "Forca maxima sem deformacao plastica:\n"
     "=F = sigma_e A"),
    ("Resistencia, ductilidade, tenacidade", None,
     "Resistencia a tracao (R max): ponto mais alto da curva.\n"
     "Ductilidade: deformacao ate a rutura (%AL alongamento, ou %RA reducao de area).\n"
     "Tenacidade: energia absorvida ate a rutura = area debaixo da curva (J/m3 = Pa; MPa x adimensional = MJ/m3).\n"
     "Resiliencia: area da parte elastica = sigma_e^2 / (2E)."),
    ("Unidades uteis", None,
     "=N/mm2 = MPa ; 1 GPa = 1000 MPa\n"
     "=1 kgf = 10 N (g = 10 m/s2) ; 1 MPa = 10 kgf/cm2\n"
     "=A em mm2: sigma = F(N)/A(mm2) da logo MPa\n"
     "=dL e L0 na mesma unidade (mm com mm)"),
]

PR = [
    ("Lista I, ex 2: tubo de aco", None,
     "Barra de seccao cilindrica oca em aco, diametro exterior 30 mm, espessura 2 mm, comprimento 80 cm, forca de tracao 40 000 N, alonga 0.270 mm. (a) Tensao em MPa; comente (sigma_e = 300 MPa). (b) Modulo de elasticidade em GPa.",
     "Area do tubo: pi (D^2 - d^2)/4 com d = D - 2e. sigma = F/A. epsilon = dL/L0 e E = sigma/epsilon.",
     "=d = 30 - 2x2 = 26 mm\n"
     "=A = pi (30^2 - 26^2)/4 = pi x 224 / 4 = 175.9 mm2\n"
     "=sigma = 40 000 / 175.9 = 227.4 MPa\n"
     "227 MPa < 300 MPa: regime elastico, a barra volta ao comprimento inicial.\n"
     "=epsilon = 0.270 / 800 = 3.375 x 10^-4\n"
     "=E = 227.4 / 3.375x10^-4 = 673 700 MPa = 674 GPa\n"
     "!Muito acima dos ~200 GPa de um aco real: e o que os dados dao (o comentario pode ser este)."),
    ("Lista I, ex 3: barra de aluminio", None,
     "Barra de aluminio, diametro 4 cm, comprimento 30 cm, forca de tracao 340 kN, alonga 0.9 mm. Tensao e modulo elastico.",
     "A = pi d^2/4 em mm2; sigma = F/A; E = sigma/epsilon.",
     "=A = pi x 40^2 / 4 = 1256.6 mm2\n"
     "=sigma = 340 000 / 1256.6 = 270.6 MPa\n"
     "=epsilon = 0.9 / 300 = 0.003\n"
     "=E = 270.6 / 0.003 = 90 200 MPa = 90.2 GPa\n"
     "(o Al real tem ~70 GPa)"),
    ("Lista I, ex 4: pessoa de pe", None,
     "Tensao de compressao de uma pessoa de 70 kg em repouso, area de apoio 2 x 25 cm x 10 cm. Compare em MPa e kgf/cm2.",
     "F = m g com g = 10 m/s2 (1 kgf = 10 N). A = 2 x 25 x 10 = 500 cm2 = 0.05 m2.",
     "=F = 70 x 10 = 700 N = 70 kgf\n"
     "=A = 500 cm2 = 0.05 m2\n"
     "=sigma = 700 / 0.05 = 14 000 Pa = 0.014 MPa\n"
     "=sigma = 70 kgf / 500 cm2 = 0.14 kgf/cm2\n"
     "Confere: 0.014 MPa x 10 = 0.14 kgf/cm2."),
    ("Lista I, ex 5: cabo metalico", None,
     "Forca de tracao 10 780 N num cabo com 50 cm e 12 mm de diametro; estica 1.5 mm. Tensao e modulo de elasticidade.",
     "A = pi d^2/4; sigma = F/A; E = sigma/epsilon.",
     "=A = pi x 12^2 / 4 = 113.1 mm2\n"
     "=sigma = 10 780 / 113.1 = 95.3 MPa\n"
     "=epsilon = 1.5 / 500 = 0.003\n"
     "=E = 95.3 / 0.003 = 31 800 MPa = 31.8 GPa"),
    ("Lista I, ex 6: comentario", None,
     "Comente: \"O aumento do modulo de elasticidade implica uma diminuicao da deformacao do material\".",
     "Lei de Hooke: epsilon = sigma / E.",
     "Verdade no regime elastico e para a mesma tensao: epsilon = sigma/E, logo E maior da epsilon menor (material mais rigido).\n"
     "Nao diz nada sobre a deformacao plastica nem sobre a ductilidade (deformacao ate a rutura): um material pode ter E alto e ser muito ductil."),
    ("Lista I, ex 7: curva", d_ex7,
     "Na curva tensao-deformacao da figura (eixos com 500 e 1000 MPa; 0.5 % e 1 %) determine: (A) tensao limite de elasticidade, (B) modulo de elasticidade, (C) tenacidade.",
     "Cada quadricula = 0.1 % (x) por 100 MPa (y). Ler o fim da parte reta (A), o declive da reta (B) e a area debaixo da curva ate a rutura (C).",
     "Pontos lidos: reta da origem ate (0.3 %, 700 MPa); maximo ~810 MPa a 0.45 %; rutura ~715 MPa a 0.9 %.\n"
     "(A) Fim da parte reta (3 quadriculas, 7 quadriculas):\n"
     "=sigma_e ~ 700 MPa\n"
     "(B) E = sigma / epsilon, com epsilon em fracao (0.3 % = 0.003):\n"
     "=E = 700 / 0.003 = 233 000 MPa ~ 233 GPa\n"
     "(confere: a 0.2 % a curva da ~470 MPa -> 235 GPa)\n"
     "(C) Tenacidade = area debaixo da curva (MPa x fracao = MJ/m3):\n"
     "=0-0.3 %: 700 x 0.003 / 2 = 1.05\n"
     "=0.3-0.5 %: (700 + 810)/2 x 0.002 = 1.51\n"
     "=0.5-0.7 %: (810 + 770)/2 x 0.002 = 1.58\n"
     "=0.7-0.9 %: (770 + 715)/2 x 0.002 = 1.49\n"
     "=U ~ 5.6 MJ/m3\n"
     "(contando quadriculas: cada uma vale 100 x 0.001 = 0.1 MJ/m3; ~57 quadriculas)"),
]


def g6(v):
    return "%.6g" % v


def area(t, a, b):
    """t: 1 macica (a = d), 2 tubo (a = D, b = e), 3 retangulo (a x b). Em mm -> mm2."""
    if t == 1:
        return pi * a * a / 4, "=A = pi x %s^2 / 4" % f4(a)
    if t == 2:
        d = a - 2 * b
        return pi * (a * a - d * d) / 4, "=d = %s - 2x%s = %s ; A = pi (D^2 - d^2)/4" % (f4(a), f4(b), f4(d))
    return a * b, "=A = %s x %s" % (f4(a), f4(b))


def c_sigma(x):
    t, a, b, F, L0, dL = x
    t = int(t) if t else 1
    A, s = area(t, a, b if b else 0)
    sg = F / A
    L = [s, "=A = %s mm2" % f4(A), "=sigma = F/A = %s / %s = %s MPa" % (g6(F), f4(A), f4(sg))]
    if L0 and dL:
        e = dL / L0
        L += ["=epsilon = dL/L0 = %s / %s = %s" % (f4(dL), f4(L0), f4(e)),
              "=E = sigma/epsilon = %s MPa = %s GPa" % (g6(sg / e), f4(sg / e / 1000))]
    L.append("=sigma = %s kgf/cm2 (1 MPa = 10 kgf/cm2)" % f4(sg * 10))
    return L


def c_curva(x):
    se, ee, sr, er = x
    E = se / (ee / 100)
    L = ["=E = sigma_e / epsilon_e = %s / %s = %s MPa = %s GPa" % (
        f4(se), f4(ee / 100), g6(E), f4(E / 1000)),
         "=Resiliencia = sigma_e eps_e / 2 = %s MJ/m3" % f4(se * ee / 100 / 2)]
    if sr is not None and er is not None:
        ut = se * ee / 100 / 2 + (se + sr) / 2 * (er - ee) / 100
        L += ["Tenacidade (triangulo + trapezio ate a rutura):",
              "=U = %s x %s/2 + (%s + %s)/2 x %s" % (f4(se), f4(ee / 100), f4(se), f4(sr), f4((er - ee) / 100)),
              "=U ~ %s MJ/m3 (= MPa)" % f4(ut),
              "Se a curva sobe e desce muito, divide em mais trapezios."]
    return L


CALC = [
    ("Tensao, deformacao, E", lambda: form("sigma, epsilon, E", [
        ("seccao", "", "1 macica, 2 tubo, 3 retangulo"), ("d / D / a", "mm", ""),
        ("e / b", "mm", "tubo: espessura"), ("F", "N", ""), ("L0", "mm", "opcional"),
        ("dL", "mm", "opcional")], c_sigma, None, [
        ex_pr(PR, 0, ["2", "30", "2", "40000", "800", "0.27"]),
        ex_pr(PR, 1, ["1", "40", "", "340000", "300", "0.9"]),
        ex_pr(PR, 3, ["1", "12", "", "10780", "500", "1.5"])])),
    ("Curva: E e tenacidade", lambda: form("Da curva sigma-epsilon", [
        ("sigma_e", "MPa", "fim da reta"), ("eps_e", "%", "no fim da reta"),
        ("sigma rutura", "MPa", "opcional"), ("eps rutura", "%", "opcional")], c_curva, d_curva, [
        ex_pr(PR, 5, ["700", "0.3", "715", "0.9"])])),
]


AJUDA = {
    "Tensao, deformacao, E": ((0, 1, 4),
        "1. Escolhe a seccao: 1 macica (d), 2 tubo (D e espessura e), 3 retangulo (a e b).\n"
        "2. Escreve as medidas em mm e a forca F em N.\n"
        "3. Opcional: L0 e o alongamento dL (mm), para obter epsilon e E.\n"
        "4. EXE: A, sigma = F / A (MPa), epsilon = dL / L0 e E = sigma / epsilon."),
    "Curva: E e tenacidade": ((3, 1),
        "1. No grafico sigma-epsilon le o fim da parte reta: sigma_e (MPa) e eps_e (%).\n"
        "2. Opcional: o ponto de rutura (sigma e eps).\n"
        "3. EXE: E = sigma_e / eps_e, resiliencia (area do triangulo) e tenacidade (area ate a rutura)."),
}


def main():
    chapter("MM7 Tensao-deformacao", TEORIA, PR, CALC, AJUDA)
