# mmdata: dados lidos das figuras dos slides/exercicios + interpolacao.
# Leituras feitas a partir das imagens (pixeis -> eixos calibrados pelas grelhas).
# Sao ESTIMATIVAS (como no enunciado: "estimar"); os pontos notaveis do Fe-C sao exatos.
from math import log, exp

# ---- Fe-C (diagrama Fe-Fe3C, slides Acos 1 / exercicio Fe-C)
CA = 0.022    # %C max na ferrite alfa (727 C)
CE = 0.76     # eutetoide
CG = 2.14     # %C max na austenite (1147 C)
CU = 4.30     # eutetico
CC = 6.70     # cementite Fe3C
TE = 727.0    # eutetoide
TU = 1147.0   # eutetico

# TTT isotermico, aco EUTETOIDE (Exercicios curvas TTT, fig. 1 = slide 43)
# (T [C], inicio [s], 50% [s], fim [s])
TTT_EUT = (
    (240, 174, 1390, 13500), (260, 146, 993, 6770), (280, 108, 682, 3670),
    (300, 68.6, 468, 1870), (320, 39.4, 264, 993), (340, 23.1, 174, 548),
    (360, 12.3, 108, 303), (380, 6.77, 62.2, 167), (400, 4.13, 37.4, 100),
    (420, 2.57, 22.5, 58.6), (440, 1.69, 13.5, 34.3), (460, 1.23, 8.26, 21.3),
    (480, 0.993, 5.45, 14.1), (500, 0.848, 3.74, 9.67), (520, 0.799, 2.84, 6.91),
    (540, 0.768, 2.42, 5.67), (560, 0.831, 2.37, 5.24), (580, 0.993, 3.26, 6.02),
    (600, 1.34, 4.47, 8.26), (620, 2.15, 6.14, 14.7), (640, 4.21, 11.6, 35.7),
    (660, 10.1, 31.1, 115), (680, 41, 190, 899), (700, 432, 0, 0))
MS, M50, M90 = 220, 166, 130   # martensite (eutetoide)

# TTT aco HIPEREUTETOIDE 1.13%C (exercicio Fe-C + TTT, slide 36)
# (T, inicio cementite proeut., inicio perlite, 50%, fim)
TTT_HIP = (
    (600, 0.403, 0.511, 1.2, 2.56), (620, 0.454, 0.699, 1.54, 3.25),
    (640, 0.519, 1.03, 2.34, 4.58), (660, 0.602, 1.69, 3.71, 7.38),
    (680, 0.699, 3.06, 6.65, 15.5), (700, 0.861, 8.07, 25, 72.2))

# TAC eutetoide (fig. 2): regioes pela escala de baixo (tempo total ate ~T amb.)
TAC_M = 8.0      # s: ate aqui so martensite (curva 140 C/s)
TAC_P = 500.0    # s: daqui para cima so perlite (curva 35 C/s)

# Bi-Sb isomorfo (exercicio diagramas isomorfos): (T, liquidus %Sb, solidus %Sb)
BISB = (
    (271.4, 0, 0), (280, 2.3, 8), (300, 4, 19), (320, 6, 28.7), (340, 9, 39.7),
    (360, 12.3, 51.3), (380, 15.4, 58.2), (400, 19.5, 64.5), (420, 23.4, 69.5),
    (440, 27.4, 74.1), (460, 32, 78.1), (480, 37.2, 81.6), (500, 45, 85),
    (520, 51.2, 88.4), (540, 58.2, 90.9), (560, 67.4, 93.7), (580, 75.9, 95.9),
    (600, 84.5, 97.8), (620, 95.5, 99.5), (630.7, 100, 100))

# Propriedades do aco eutetoide vs T de transformacao (Acos 2 slide 6)
# (T, dureza Brinell, resist. tracao MPa, ductilidade %RA)
PROP = (
    (300, 515, 1776, 38.4), (350, 455, 1571, 46.1), (400, 387, 1336, 51.6),
    (450, 365, 1259, 54.2), (500, 365, 1259, 46.4), (550, 359, 1239, 34.7),
    (600, 337, 1162, 37.8), (650, 283, 978, 32.3), (700, 200, 690, 21.5))


def lin(x, x0, y0, x1, y1):
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)


def table(tab, x, col, logy=False):
    """Interpola a coluna col da tabela (ordenada pela coluna 0)."""
    if x < tab[0][0] or x > tab[-1][0]:
        return None
    for i in range(len(tab) - 1):
        a, b = tab[i], tab[i + 1]
        if a[0] <= x <= b[0]:
            ya, yb = a[col], b[col]
            if not ya or not yb:
                return None
            if logy:
                return exp(lin(x, a[0], log(ya), b[0], log(yb)))
            return lin(x, a[0], ya, b[0], yb)
    return None


def lever(c0, ca, cb):
    """Regra da alavanca: fracao da fase b (composicao cb) numa mistura a+b."""
    return (c0 - ca) / (cb - ca)


def eut_produto(T):
    """Nome do produto isotermico do aco eutetoide a T (C)."""
    if T >= TE:
        return "austenite estavel (acima de 727 C)"
    if T >= 680:
        return "perlite grossa"
    if T >= 540:
        return "perlite fina"
    if T >= 350:
        return "bainite superior"
    if T > MS:
        return "bainite inferior"
    return "martensite (abaixo de Ms = 220 C)"
