# mm6: Diagramas isomorfos (Cu-Ni, Bi-Sb) - "Exercicio Diagramas Isomorfos" e Revisao 4.
from gint import *
from mal import *
from mmdraw import *
from mmdata import BISB, table, lever


@sized(104)
def d_bisb(x, y, w, h):
    x0, x1, y0, y1 = 44, 380, y + 4, y + h - 14

    def X(c):
        return int(x0 + (x1 - x0) * c / 100.0)

    def Y(T):
        return int(y1 - (y1 - y0) * (T - 250) / 400.0)

    drect_border(x0, y0, x1, y1, C_WHITE, 1, C_BLACK)
    for col in (1, 2):
        prev = None
        for r in BISB:
            p = (X(r[col]), Y(r[0]))
            if prev:
                dline(prev[0], prev[1], p[0], p[1], VM)
            prev = p
    for T in (300, 400, 500, 600):
        dline(x0 + 1, Y(T), x1 - 1, Y(T), CL)
        lbl(x0 - 26, Y(T) - 6, str(T), CZ)
    lbl(X(15), Y(560), "L", AZ)
    lbl(X(30), Y(430), "L + alfa", AZ)
    lbl(X(70), Y(330), "alfa (Bi,Sb)", AZ)
    lbl(x0 - 6, y1 + 2, "Bi", CZ)
    lbl(X(50) - 30, y1 + 2, "%Sb (peso)", CZ)
    lbl(x1 - 12, y1 + 2, "Sb", CZ)


TEORIA = [
    ("Isomorfo: o que e", d_bisb,
     "Solubilidade total no solido: uma so fase solida alfa para qualquer composicao (ex.: Cu-Ni, Bi-Sb).\n"
     "Liquidus (linha de cima): acima so L. Solidus (linha de baixo): abaixo so alfa. Entre as duas: L + alfa."),
    ("Bi-Sb (exercicio)", d_bisb,
     "Bi funde a 271.4 C, Sb a 630.7 C. Eixo de baixo em %peso de Sb.\n"
     "!Cuidado: 30 %Bi = 70 %Sb ; 20 %Bi = 80 %Sb.\n"
     "Leituras da figura (aprox.):\n"
     "=400 C: liquidus 19.5 %Sb, solidus 64.5 %Sb\n"
     "=500 C: liquidus 45 %Sb, solidus 85 %Sb"),
    ("Solidificacao (Cu-35 %Ni)", None,
     "Ao arrefecer uma liga de 35 %Ni:\n"
     "=a (1300 C): so L com 35 %Ni\n"
     "=b (~1275 C, liquidus): aparece o 1o solido alfa com 49 %Ni\n"
     "=c (~1250 C): L 30 %Ni + alfa 43 %Ni\n"
     "=d (~1220 C, solidus): ultimo liquido 23 %Ni; alfa com 35 %Ni\n"
     "=e (~1175 C): so alfa com 35 %Ni\n"
     "Durante a solidificacao o liquido e o solido mudam de composicao ao longo do liquidus e do solidus."),
    ("Como resolver", None,
     "1 - Marca o ponto (C0, T).\n"
     "2 - Acima do liquidus: 100 % L com C0. Abaixo do solidus: 100 % alfa com C0.\n"
     "3 - Entre as linhas: traca a horizontal; CL no liquidus, Calfa no solidus.\n"
     "=W(alfa) = (C0 - CL)/(Calfa - CL) ; W(L) = 1 - W(alfa)"),
]


def _q(c0, cl, cs):
    w = lever(c0, cl, cs)
    return ("=Fases: L + alfa\n=C(L) = %s ; C(alfa) = %s\n"
            "=W(alfa) = (%s - %s)/(%s - %s) = %.1f %%\n=W(L) = %.1f %%" % (
                f4(cl), f4(cs), f4(c0), f4(cl), f4(cs), f4(cl), w * 100, (1 - w) * 100))


PR = [
    ("Bi-Sb A: 40 %Sb a 600 C", d_bisb,
     "Sistema isomorfo Bi-Sb. Ponto A: 40 %Sb a 600 C. Fases, composicao e quantidade.",
     "Comparar 600 C com o liquidus para 40 %Sb (~485 C).",
     "A 600 C o liquidus esta em ~84.5 %Sb; 40 %Sb fica a esquerda, acima do liquidus.\n"
     "=Fase: so L ; composicao 40 %Sb (60 %Bi) ; 100 %"),
    ("Bi-Sb B: 40 %Sb a 400 C", d_bisb,
     "Ponto B: 40 %Sb a 400 C. Fases, composicao e quantidade.",
     "Entre liquidus e solidus: linha de ligacao a 400 C e alavanca.",
     "A 400 C: liquidus 19.5 %Sb, solidus 64.5 %Sb (leitura da figura).\n" + _q(40, 19.5, 64.5)),
    ("Bi-Sb C: 30 %Bi a 500 C", d_bisb,
     "Ponto C: 30 %Bi a 500 C. Fases, composicao e quantidade.",
     "30 %Bi = 70 %Sb. Linha de ligacao a 500 C.",
     "=C0 = 100 - 30 = 70 %Sb\n"
     "A 500 C: liquidus 45 %Sb, solidus 85 %Sb.\n" + _q(70, 45, 85)),
    ("Bi-Sb D: 20 %Bi a 300 C", d_bisb,
     "Ponto D: 20 %Bi a 300 C. Fases, composicao e quantidade.",
     "20 %Bi = 80 %Sb. A 300 C o solidus esta em ~19 %Sb.",
     "=C0 = 80 %Sb, abaixo do solidus\n"
     "=Fase: so alfa (solucao solida Bi,Sb) ; 80 %Sb ; 100 %"),
    ("Cu-Ni: pontos a a e", None,
     "Sistema Cu-Ni (figura com liga de 35 %Ni). Quantidades de fase liquida e solida nos pontos a, b, c, d, e (f e g nao aparecem na figura enviada).",
     "Ler as composicoes indicadas na figura e aplicar a alavanca nos pontos bifasicos.",
     "=a (1300 C): 100 % L (35 %Ni)\n"
     "=b (liquidus): ~100 % L; 1o alfa com 49 %Ni (quantidade ~0)\n"
     "=c: L 30 %Ni, alfa 43 %Ni\n"
     "=W(alfa) = (35 - 30)/(43 - 30) = 38.5 % ; W(L) = 61.5 %\n"
     "=d (solidus): ~100 % alfa (35 %Ni); ultimo L com 23 %Ni\n"
     "=e: 100 % alfa (35 %Ni)\n"
     "!Se a tua figura tiver f e g, usa a calculadora da regra da alavanca (MM0) com as composicoes lidas."),
]


def bisb(c, T):
    L = ["Bi-Sb: %s %%Sb a %s C" % (f4(c), f4(T))]
    if T < 271.4:
        L.append("=Abaixo de 271 C: so alfa (100 %%, %s %%Sb)" % f4(c))
        return L
    if T > 630.7:
        L.append("=Acima de 631 C: so L (100 %%, %s %%Sb)" % f4(c))
        return L
    cl = table(BISB, T, 1)
    cs = table(BISB, T, 2)
    L.append("A %s C: liquidus %s %%Sb ; solidus %s %%Sb" % (f4(T), f4(cl), f4(cs)))
    if c <= cl:
        L.append("=Acima do liquidus: so L (100 %%, %s %%Sb)" % f4(c))
    elif c >= cs:
        L.append("=Abaixo do solidus: so alfa (100 %%, %s %%Sb)" % f4(c))
    else:
        L += _q(c, cl, cs).split("\n")
    L.append("(linhas lidas da figura: aprox. +-2 %)")
    return L


def c_bisb(x):
    c = x[0] if x[0] is not None else 100 - x[1]
    return bisb(c, x[2])


CALC = [
    ("Bi-Sb: ponto qualquer", lambda: form("Bi-Sb isomorfo", [
        ("%Sb", "%", "ou vazio e da %Bi"), ("%Bi", "%", "so se %Sb vazio"), ("T", "C", "")],
        c_bisb, d_bisb, [ex_pr(PR, 0, ["40", "", "600"]), ex_pr(PR, 1, ["40", "", "400"]),
                         ex_pr(PR, 2, ["", "30", "500"]), ex_pr(PR, 3, ["", "20", "300"])])),
]


AJUDA = {
    "Bi-Sb: ponto qualquer": ((3, 0),
        "1. Escreve %Sb. Se o enunciado da %Bi, deixa %Sb vazio e escreve %Bi.\n"
        "2. Escreve T (C).\n"
        "3. EXE: fases (L, alfa ou L + alfa), composicao de cada uma e quantidades pela alavanca."),
}


def main():
    chapter("MM6 Diagramas isomorfos", TEORIA, PR, CALC, AJUDA)
