# mm0: Bases necessarias para os exercicios (unidades, areas, diagramas de fases,
# regra da alavanca, escala logaritmica, %peso <-> %atomica).
from gint import *
from mal import *
from mmdraw import *
from mmdata import lever
from math import pi, log


@sized(92)
def d_alav(x, y, w, h):
    # linha de ligacao numa regiao bifasica
    x0, x1, yy = 70, 330, y + 46
    dline(x0, yy, x1, yy, C_BLACK)
    for xx, t in ((x0, "CL"), (190, "C0"), (x1, "CS")):
        dline(xx, yy - 6, xx, yy + 6, C_BLACK)
        lbl(xx - 8, yy + 9, t, AZ)
    dcircle(190, yy, 3, VM, VM)
    lbl(110, yy - 20, "braco p/ S", VD)
    lbl(230, yy - 20, "braco p/ L", VD)
    lbl(20, y + 4, "Fase L (esq.)", AZ)
    lbl(270, y + 4, "Fase S (dir.)", AZ)
    lbl(40, y + 74, "WS = (C0-CL)/(CS-CL)   WL = (CS-C0)/(CS-CL)", AZ)


@sized(70)
def d_log(x, y, w, h):
    x0, x1, yy = 30, 366, y + 30
    dline(x0, yy, x1, yy, C_BLACK)
    dec = (x1 - x0) / 3.0
    for k in range(3):
        for m in range(1, 10):
            xx = int(x0 + dec * (k + log(m) / log(10)))
            dline(xx, yy - (8 if m == 1 else 4), xx, yy, C_BLACK)
    for k, t in enumerate(("1", "10", "100", "1000")):
        lbl(int(x0 + dec * k) - 4, yy + 6, t, AZ)
    lbl(int(x0 + dec * 0.301) - 3, yy - 22, "2", VM)
    lbl(int(x0 + dec * 0.699) - 3, yy - 22, "5", VM)
    lbl(120, y + 50, "cada decada = mesma distancia", CZ)


TEORIA = [
    ("Tensao e unidades", None,
     "Tensao = forca / area.\n"
     "=sigma = F / A\n"
     "=1 Pa = 1 N/m2 ; 1 MPa = 1 N/mm2 = 10^6 Pa\n"
     "=1 GPa = 1000 MPa\n"
     "1 kgf = forca do peso de 1 kg. Nas aulas: 1 kgf = 10 N (exato: 9.81 N).\n"
     "=1 MPa = 10 kgf/cm2 ; 1 Pa = 10^-5 kgf/cm2\n"
     "Truque: N/mm2 = MPa. Se a forca esta em N e a area em mm2, a divisao da logo MPa."),
    ("Areas de seccoes", None,
     "=Circulo (barra macica): A = pi d^2 / 4 = pi r^2\n"
     "=Tubo (seccao oca): A = pi (D^2 - d^2) / 4, com d = D - 2 e\n"
     "(D = diametro exterior, e = espessura da parede)\n"
     "=Retangulo: A = a b\n"
     "Cuidado com as unidades: 4 cm = 40 mm = 0.04 m. "
     "Em mm2 a tensao sai em MPa diretamente."),
    ("Diagramas de fases: as 3 perguntas", None,
     "Num ponto (composicao C0, temperatura T) responde sempre a:\n"
     "1 - Que fases estao presentes? (le a regiao onde o ponto cai)\n"
     "2 - Qual a composicao de cada fase?\n"
     "3 - Qual a quantidade (fracao) de cada fase?\n"
     "Regiao com 1 fase: composicao = C0 e quantidade = 100%.\n"
     "Regiao com 2 fases: tracar a linha horizontal (linha de ligacao) e usar a regra da alavanca."),
    ("Linha de ligacao", None,
     "Numa regiao bifasica traca-se uma reta horizontal a temperatura T ate as fronteiras da regiao.\n"
     "As pontas dao as composicoes das duas fases (ex.: CL no liquidus, CS no solidus).\n"
     "A composicao das fases NAO e C0: so a mistura das duas tem media C0."),
    ("Regra da alavanca", d_alav,
     "A fracao de cada fase e o braco OPOSTO dividido pelo comprimento total.\n"
     "=WS = (C0 - CL) / (CS - CL)\n"
     "=WL = (CS - C0) / (CS - CL) = 1 - WS\n"
     "Vem de C0 = WL CL + WS CS com WL + WS = 1.\n"
     "Serve para qualquer par de fases: alfa + Fe3C, alfa + gama, L + alfa, alfa + theta..."),
    ("Reacoes invariantes", None,
     "=Eutetica: L -> alfa + beta (ao arrefecer)\n"
     "=Eutetoide: solido gama -> alfa + beta\n"
     "=Peritetica: alfa + L -> beta\n"
     "=Peritetoide: alfa + beta -> gama\n"
     "No Fe-C: eutetica a 1147 C (4.30%C): L -> gama + Fe3C (ledeburite). "
     "Eutetoide a 727 C (0.76%C): gama -> alfa + Fe3C (perlite).\n"
     "Indica sempre as composicoes de cada fase na reacao."),
    ("Diagrama isomorfo", None,
     "Isomorfo = solubilidade total no estado solido (ex.: Cu-Ni, Bi-Sb).\n"
     "Ha so 3 regioes: L (acima do liquidus), L + alfa (entre liquidus e solidus) e alfa (abaixo do solidus).\n"
     "Liquidus: inicio da solidificacao. Solidus: fim da solidificacao."),
    ("Escala logaritmica (tempo)", d_log,
     "Nas curvas TTT o tempo esta em escala log: 0.1, 1, 10, 100... ficam a distancias iguais.\n"
     "Dentro de uma decada: 2 fica a 30%, 3 a 48%, 5 a 70% do caminho (log10 2 = 0.30, log10 5 = 0.70).\n"
     "=posicao = log10(t)  ->  t = 10^posicao\n"
     "Ex.: 20 min = 1200 s fica logo a seguir a 10^3."),
    ("%peso <-> %atomica", None,
     "=nA = wA / MA ; nB = wB / MB (w em %peso, M em g/mol)\n"
     "=%at A = nA / (nA + nB) x 100\n"
     "Inverso:\n"
     "=%p A = aA MA / (aA MA + aB MB) x 100\n"
     "Ex.: Cu-Ni com 53 %p Ni (MNi = 58.7, MCu = 63.55) -> 55.0 %at Ni."),
    ("Estruturas cristalinas", None,
     "=CFC (cubica de faces centradas): austenite gama, Al, Cu, Ni\n"
     "=CCC (cubica de corpo centrado): ferrite alfa, beta do Ti e do latao\n"
     "=TCC (tetragonal de corpo centrado): martensite\n"
     "=HC (hexagonal compacta): Mg, Ti alfa, Zn\n"
     "A austenite (CFC) dissolve muito mais C (2.14%) do que a ferrite CCC (0.022%): os vazios intersticiais da CFC sao maiores."),
]

PR = [
    ("Lista I, ex 1: unidades", None,
     "Considerando que 1 kgf = 10 N, mostre que 1 Pa = 10^-5 kgf/cm2 e que 1 MPa = 10 kgf/cm2.",
     "Passar N para kgf (dividir por 10) e m2 para cm2 (1 m2 = 10^4 cm2).",
     "=1 Pa = 1 N/m2 = 0.1 kgf / 10^4 cm2 = 10^-5 kgf/cm2\n"
     "=1 MPa = 10^6 Pa = 10^6 x 10^-5 = 10 kgf/cm2"),
    ("Rev. 4: 53 %p Ni em %at", None,
     "Liga Cu-Ni com 53 %p Ni. Calcule a composicao em %at. MNi = 58.7 g/mol, MCu = 63.55 g/mol.",
     "Converter %peso em moles (dividir pela massa molar) e normalizar.",
     "=nNi = 53 / 58.7 = 0.9029\n"
     "=nCu = 47 / 63.55 = 0.7396\n"
     "=%at Ni = 0.9029 / (0.9029 + 0.7396) = 55.0 %at\n"
     "=%at Cu = 45.0 %at"),
]


def c_tensao(x):
    pa, mpa, kg = x[0], x[1], x[2]
    if pa is not None:
        p = pa
    elif mpa is not None:
        p = mpa * 1e6
    elif kg is not None:
        p = kg * 1e5       # kgf/cm2 -> 10 N / 10^-4 m2
    else:
        raise ValueError("preenche um dos campos")
    return ["Com 1 kgf = 10 N:",
            "=%s Pa" % f4(p),
            "=%s MPa" % f4(p / 1e6),
            "=%s kgf/cm2  (1 MPa = 10 kgf/cm2)" % f4(p / 1e5)]


def c_alav(x):
    c0, ca, cb = x[0], x[1], x[2]
    if not (min(ca, cb) <= c0 <= max(ca, cb)):
        return ["!C0 tem de estar entre as composicoes das duas fases.",
                "Se nao esta, o ponto nao esta nesta regiao bifasica (so ha 1 fase)."]
    wb = lever(c0, ca, cb)
    return ["Fase 1 (composicao C1 = %s), fase 2 (C2 = %s)" % (f4(ca), f4(cb)),
            "=W2 = (C0 - C1)/(C2 - C1) = (%s - %s)/(%s - %s)" % (f4(c0), f4(ca), f4(cb), f4(ca)),
            "=W2 = %.4f = %.1f %%" % (wb, wb * 100),
            "=W1 = 1 - W2 = %.1f %%" % ((1 - wb) * 100),
            "Composicao de cada fase: a da ponta da linha de ligacao (C1 e C2), nao C0."]


def c_at(x):
    wa, ma, mb = x[0], x[1], x[2]
    na, nb = wa / ma, (100 - wa) / mb
    a = na / (na + nb) * 100
    return ["=nA = %s / %s = %.4f" % (f4(wa), f4(ma), na),
            "=nB = %s / %s = %.4f" % (f4(100 - wa), f4(mb), nb),
            "=%%at A = %.2f %%   %%at B = %.2f %%" % (a, 100 - a)]


def c_log(x):
    t = x[0]
    p = log(t) / log(10)
    k = int(p // 1)
    return ["=log10(%s) = %.3f" % (f4(t), p),
            "Fica na decada 10^%d a 10^%d, a %.0f %% do caminho." % (k, k + 1, (p - k) * 100),
            "(conta a partir da linha 10^%d)" % k]


CALC = [
    ("Conversor Pa / MPa / kgf/cm2", lambda: form("Conversor de tensoes", [
        ("Pa", "Pa", "preenche so um campo"), ("MPa", "MPa", ""), ("kgf/cm2", "", "")], c_tensao)),
    ("Regra da alavanca", lambda: form("Regra da alavanca", [
        ("C0", "%", "composicao da liga"), ("C1 (fase 1)", "%", "ponta esquerda"),
        ("C2 (fase 2)", "%", "ponta direita")], c_alav, d_alav)),
    ("%peso -> %atomica", lambda: form("%peso -> %atomica", [
        ("%p de A", "%", ""), ("M de A", "g/mol", ""), ("M de B", "g/mol", "")], c_at, None, [
        ex_pr(PR, 1, ["53", "58.7", "63.55"])])),
    ("Posicao na escala log", lambda: form("Escala logaritmica", [
        ("tempo t", "s", "ex.: 1200")], c_log, d_log)),
]


AJUDA = {
    "Conversor Pa / MPa / kgf/cm2": ((0,),
        "1. Escreve o valor num so campo (Pa, MPa ou kgf/cm2).\n"
        "2. EXE: aparecem os outros dois.\n"
        "=1 MPa = 10^6 Pa = 10 kgf/cm2"),
    "Regra da alavanca": ((2, 3, 4),
        "1. No diagrama marca o ponto da liga: C0 (eixo de baixo) e a temperatura T.\n"
        "2. Ve a regiao onde cai. Se so tem 1 fase, nao ha alavanca: essa fase tem C0 e 100%.\n"
        "3. Se tem 2 fases, traca uma linha horizontal em T ate as duas fronteiras da regiao (linha de ligacao).\n"
        "4. Le no eixo de baixo a composicao de cada ponta: C1 (esquerda) e C2 (direita).\n"
        "5. Escreve C0, C1 e C2 e carrega em EXE.\n"
        "=W2 = (C0 - C1) / (C2 - C1)\n"
        "=W1 = 1 - W2\n"
        "6. Cada fase usa o braco do lado OPOSTO: a fase 2 (direita) usa C0 - C1.\n"
        "Exemplo: C0 = 40, C1 = 20, C2 = 70: W2 = 20/50 = 40 % e W1 = 60 %.\n"
        "!A composicao de cada fase e C1 ou C2, nao C0."),
    "%peso -> %atomica": ((8,),
        "1. Escreve a %peso do elemento A (o B e o resto ate 100).\n"
        "2. Escreve as massas atomicas de A e de B (g/mol, tabela periodica).\n"
        "3. EXE: nA = %pA / MA, nB = %pB / MB e %at A = nA / (nA + nB)."),
    "Posicao na escala log": ((7,),
        "Serve para marcar um tempo no eixo logaritmico das curvas TTT e TAC.\n"
        "1. Escreve o tempo t em segundos.\n"
        "2. EXE: da log10(t). Ex.: 1200 s da 3.08: fica entre 10^3 e 10^4, a 8 % do caminho.\n"
        "3. No grafico mede a distancia entre as linhas 10^3 e 10^4 e anda essa percentagem a partir de 10^3."),
}


def main():
    chapter("MM0 Bases", TEORIA, PR, CALC, AJUDA)
