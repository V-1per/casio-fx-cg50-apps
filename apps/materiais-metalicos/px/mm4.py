# mm4: Ligas nao ferrosas 1 - cobre e aluminio (slides "Ligas nao ferrosas 1").
from gint import *
from mal import *
from mmdraw import *
from mmdata import lever, lin, table

# Al-Cu (slide 34-35): solvus lido da figura (T, %Cu max no alfa)
SOLVUS = ((300, 0.45), (350, 1.1), (400, 1.9), (450, 2.9), (500, 3.9), (548, 5.65))
CTH = 53.0     # theta = CuAl2 (~53 %p Cu)


@sized(100)
def d_alcu(x, y, w, h):
    x0, x1, y0, y1 = 44, 380, y + 4, y + h - 14

    def X(c):
        return int(x0 + (x1 - x0) * c / 60.0)

    def Y(T):
        return int(y1 - (y1 - y0) * (T - 300) / 400.0)

    drect_border(x0, y0, x1, y1, C_WHITE, 1, C_BLACK)
    for a, b, c, d in ((0, 660, 33, 548), (33, 548, 52, 590), (0, 660, 5.65, 548),
                       (5.65, 548, 53, 548), (53, 548, 53, 300)):
        dline(X(a), Y(b), X(c), Y(d), VM)
    prev = None
    for T, c in SOLVUS:
        p = (X(c), Y(T))
        if prev:
            dline(prev[0], prev[1], p[0], p[1], VM)
        prev = p
    lbl(X(0.6), Y(470), "a", AZ)
    lbl(X(18), Y(420), "alfa + theta", AZ)
    lbl(X(20), Y(640), "L", AZ)
    lbl(X(8), Y(600), "a+L", AZ)
    lbl(X(5.65) - 6, y1 + 2, "5.65", CZ)
    lbl(X(33) - 6, y1 + 2, "33", CZ)
    lbl(X(53) - 6, y1 + 2, "53", CZ)
    lbl(X(40), Y(548) - 13, "548", CZ)
    lbl(X(40), Y(360), "theta=CuAl2", CZ)


@sized(96)
def d_envelh(x, y, w, h):
    x0, yb = 30, y + 84
    dline(x0, yb, 380, yb, C_BLACK)
    dline(x0, y + 4, x0, yb, C_BLACK)
    pts = ((30, yb), (70, y + 14), (150, y + 14), (156, yb), (196, yb), (216, y + 50),
           (316, y + 50), (340, yb))
    for i in range(len(pts) - 1):
        dline(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], VM)
    lbl(74, y + 18, "Solubilizacao T0", AZ)
    lbl(160, y + 60, "agua", AZ)
    lbl(220, y + 34, "Precipitacao T2", AZ)
    lbl(300, yb + 2, "tempo", CZ)


TEORIA = [
    ("Cobre: propriedades", None,
     "Elemento raro (26o, 0.005 %), minerais: calcopirite CuFeS2, calcosite Cu2S, cuprite Cu2O (minerio so com 0.5-2 % Cu).\n"
     "Cobre blister (98.5 %) -> eletrolise -> cobre eletrolitico (99.9-99.99 %).\n"
     "Puro: tao macio e ductil que e dificil de maquinar; trabalho a frio quase ilimitado (fios por trefilagem).\n"
     "Muito resistente a corrosao (ar, agua do mar), mas reage com enxofre.\n"
     "=C11000: CFC, 8.94 g/cm3, E = 120 GPa, Se = 40 MPa, Sr = 150 MPa, ~25 %, Tf = 1085 C"),
    ("Cobre: como endurecer", None,
     "A maioria das ligas de cobre NAO endurece por tratamento termico.\n"
     "Melhora-se com trabalho a frio e/ou solucao solida (ligas).\n"
     "Excecao: Cu-Be, endurecivel por precipitacao."),
    ("Ligas de cobre (slide 13)", None,
     "=Latao: Cu-Zn (ate ~36 %Zn)\n"
     "=Bronze: Cu-Sn (+ Al, Si, Ni, P)\n"
     "=Cupro-niquel: Cu-Ni (moedas: 25 %Ni)\n"
     "=Cupro-berilio: Cu-Be (1 a 2.5 %Be)\n"
     "Tambem: prata de lei (925 = 7.5 %Cu; 950 = 5 %Cu) e ouro de joalharia (Cu entre 15 e 35 %)."),
    ("Latao (Cu-Zn)", None,
     "Solucao solida alfa (CFC) ate 36 %Zn. Acima: alfa + beta (CCC).\n"
     "Mais beta: mais resistencia e dureza, menos ductilidade.\n"
     "=C26000 (Cu-30Zn): recozido Se = 75 MPa, encruado Se = 430 MPa; cartuchos, bocais de lampadas\n"
     "=C85400 (Cu-29Zn-3Pb): latao amarelo; contactos, grampos de baterias\n"
     "Metal de Muntz (~40 %Zn): boa trabalhabilidade e resistencia a corrosao (permutadores de calor)."),
    ("Bronze (Cu-Sn)", None,
     "Cobre com estanho (ate 25 %), mais Al, Zn, P, Si, Ni.\n"
     "Mais resistente que o latao e muito resistente a corrosao.\n"
     "A resistencia sobe com o Sn, mas fica fragil acima de ~20 % (junta-se P ou Al).\n"
     "Ligas comuns ficam na fase alfa (~12 %Sn): alfa Se = 150 MPa; beta (peritetica) Se = 350 MPa.\n"
     "=C90500 (10Sn-2Zn): parafusos, mancais, aneis de pistao\n"
     "=C95400 (12Sn-11Al): engrenagens, roscas sem fim\n"
     "Estatuas, sinos, instrumentos musicais."),
    ("Cu-Ni e Cu-Be", None,
     "Cu-Ni: diagrama ISOMORFO (solubilidade total, so alfa CFC no solido).\n"
     "=C71500 (Cu-30Ni): condensadores, tubos de agua salgada; recozido Se 125 MPa, a frio 480 MPa; moedas\n"
     "Cu-Be:\n"
     "=C17200 (Cu-2.5Be): endurecido por precipitacao, Se ~ 1000 MPa, maquinavel; molas, diafragmas, discos de embraiagem"),
    ("Ouro e prata", None,
     "Prata 925 (7.5 %Cu) e 950 (5 %Cu; escurece mais depressa).\n"
     "Ouro: Cu e Au nao formam solucao solida completa; composto intermetalico Au3Cu a partir de 15 %.\n"
     "=24 kt = 999 permilagem (puro) ; 22 kt = 916 ; 20 kt = 833\n"
     "=19.2 kt = 800 (ouro portugues) ; 18 kt = 750"),
    ("Aluminio: propriedades", None,
     "Metal mais abundante (3o elemento da crosta). Densidade 2.7 g/cm3: maior resistencia especifica.\n"
     "Boa condutividade eletrica e termica, maleavel (folhas), resistente a corrosao (passivacao; anodizacao).\n"
     "Reciclavel com so 5-10 % da energia da producao primaria.\n"
     "Producao: bauxite -> processo Bayer (NaOH + calcinacao) = alumina -> Hall-Heroult (eletrolise em criolite, ~1000 C)."),
    ("Ligas de Al: fundidas vs forjadas", None,
     "=FUNDIDAS (casting): > 4 % de elementos de liga, ~15 % da producao\n"
     "=FORJADAS (wrought): < 4 % de liga, ~85 % da producao\n"
     "Designacao IADS: 4 digitos (elementos de liga) + letras (tratamento).\n"
     "Elementos principais: Cu, Mn, Si, Mg, Zn, Li."),
    ("Series (slide 29)", None,
     "=1xxx Al puro (>= 99 %)\n"
     "=2xxx Cu (+ Mg, Li)\n"
     "=3xxx Mn (+ Mg)\n"
     "=4xxx Si\n"
     "=5xxx Mg\n"
     "=6xxx Mg + Si\n"
     "=7xxx Zn (+ Cu, Mg, Cr, Zr)\n"
     "=8xxx Li, Sn, Fe, Cu, Mn ; 9xxx reservada"),
    ("Quem e tratavel termicamente", None,
     "!Trataveis (endurecem por precipitacao): 2xxx, 6xxx e 7xxx.\n"
     "Nao trataveis (endurecem por encruamento): 1xxx, 3xxx, 4xxx e 5xxx.\n"
     "Al-Si (4xxx) e Al-Si-Cu: sobretudo ligas para fundicao.\n"
     "O precipitado e o reforco da liga (agente endurecedor): trava as discordancias e aumenta a resistencia mecanica."),
    ("Solubilizacao + envelhecimento", d_envelh,
     "1 - Solubilizacao: aquecer na regiao alfa (acima do solvus, abaixo do solidus) ate dissolver tudo.\n"
     "2 - Arrefecimento rapido em agua: fica alfa sobressaturada.\n"
     "3 - Precipitacao (envelhecimento): natural (a temperatura ambiente, muito longo) ou artificial (reaquecimento acima da T ambiente, mais rapido).\n"
     "Os precipitados finos (ex.: theta CuAl2, Mg2Si, MgZn2) endurecem a liga."),
    ("Diagrama Al-Cu", d_alcu,
     "Solubilidade maxima do Cu no alfa: 5.65 % a 548 C (eutetico a ~33 %Cu).\n"
     "Abaixo do solvus: alfa + theta (CuAl2, ~53 %Cu).\n"
     "Ex.: Al-4 %Cu: solubilizar entre ~503 C (solvus) e ~580 C (solidus), temperar e envelhecer."),
    ("Tratamentos: letras", None,
     "=F: como fabricado (fundicao ou trabalho a frio)\n"
     "=O: recozido (menor resistencia; so forjados)\n"
     "=H: encruado (so forjados)\n"
     "=W: solubilizado (envelhece a temperatura ambiente)\n"
     "=T: solubilizado e estabilizado (T1 a T9)"),
    ("T1 a T9", None,
     "=T1 solubilizacao parcial + envelhecimento natural\n"
     "=T2 recozimento\n"
     "=T3 solubilizacao total + deformacao a frio\n"
     "=T4 solubilizacao total + envelhecimento natural\n"
     "=T5 so envelhecimento artificial\n"
     "=T6 solubilizacao total + envelhecimento artificial\n"
     "=T7 solubilizacao + estabilizacao\n"
     "=T8 solubilizacao + deformacao a frio + envelh. artificial\n"
     "=T9 solubilizacao + envelh. artificial + deformacao a frio"),
    ("Series e aplicacoes", None,
     "1xxx: equipamento quimico, refletores, permutadores, condutores, papel de aluminio.\n"
     "2xxx (Cu): aeronautica (duraluminio 2017, 2024); resistencia ~ aco macio; pior corrosao e soldadura.\n"
     "3xxx (Mn): +20 % resistencia que a 1xxx; latas (3004).\n"
     "4xxx (Si): fundicao; beta = Si puro em particulas.\n"
     "5xxx (Mg): ambientes marinhos (corrosao salina).\n"
     "6xxx (Mg + Si -> Mg2Si): a mais comercial; caixilharia, janelas, quadros de bicicleta (6061-T4).\n"
     "7xxx (Zn + Mg): a mais resistente; aeronautica (7075-T6: 570 MPa).\n"
     "!2xxx e 7xxx: as mais importantes para a aeronautica (tambem Al-Li 2090, 8090)."),
]

PR = [
    ("Al-4 %Cu: solubilizacao", d_alcu,
     "Liga Al-4 %Cu. (a) Fases e quantidades a 300 C. (b) Entre que temperaturas se faz a solubilizacao? (c) O que se faz a seguir?",
     "(a) Regiao alfa + theta: alavanca entre o solvus a 300 C e theta (53 %Cu). (b) Regiao alfa: entre o solvus e o solidus para 4 %Cu.",
     "(a) A 300 C: C(alfa) ~ 0.45 %Cu ; C(theta) ~ 53 %Cu\n"
     "=W(theta) = (4 - 0.45)/(53 - 0.45) = 6.8 % ; W(alfa) = 93.2 %\n"
     "(b) Solvus com 4 %Cu ~ 503 C ; solidus ~ 580 C\n"
     "=solubilizar entre ~503 e ~580 C (ex.: 540 C): so alfa\n"
     "(c) Temperar em agua (alfa sobressaturada) e envelhecer: natural (T4) ou artificial (T6). Precipita theta fina que endurece a liga."),
    ("Mg-Al: eutetico (slide 4, Ligas 2)", None,
     "No diagrama Mg-Al, escreva a reacao eutetica e calcule as fases logo abaixo de 437 C de uma liga Mg-20 %Al.",
     "Reacao: L (32.3) -> alfa (12.7) + gama (40.2) a 437 C. Abaixo: alavanca alfa-gama.",
     "=L (32.3 %Al) -> alfa (12.7 %Al) + gama Al12Mg17 (40.2 %Al)\n"
     "=W(gama) = (20 - 12.7)/(40.2 - 12.7) = 26.5 %\n"
     "=W(alfa) = 73.5 %\n"
     "gama e o precipitado endurecedor das ligas de Mg."),
]


def al_cu(c, T):
    L = ["Al-%s %%Cu a %s C" % (f4(c), f4(T))]
    if c > 33 or T < 300 or T > 700:
        raise ValueError("so ate 33 %Cu e entre 300 e 700 C")
    tsol = lin(c, 0, 660, 5.65, 548) if c <= 5.65 else 548
    tliq = lin(c, 0, 660, 33, 548)
    if T >= tliq:
        L.append("=So liquido L (composicao %s %%Cu)" % f4(c))
    elif T >= 548:
        if T <= tsol:
            L.append("=So alfa (100 %%, %s %%Cu)" % f4(c))
        else:
            ca = lin(T, 660, 0, 548, 5.65)
            cl = lin(T, 660, 0, 548, 33)
            w = lever(c, ca, cl)
            L += ["Fases alfa + L", "=C(alfa) = %s ; C(L) = %s %%Cu" % (f4(ca), f4(cl)),
                  "=W(L) = (%s - %s)/(%s - %s) = %.1f %%" % (f4(c), f4(ca), f4(cl), f4(ca), w * 100),
                  "=W(alfa) = %.1f %%" % ((1 - w) * 100)]
    else:
        cs = table(SOLVUS, T, 1)
        if c <= cs:
            L.append("=So alfa (100 %%): abaixo do solvus (%s %%Cu a esta T)" % f4(cs))
        else:
            w = lever(c, cs, CTH)
            L += ["Fases alfa + theta (CuAl2)", "=C(alfa) = %s ; C(theta) = %s %%Cu" % (f4(cs), f4(CTH)),
                  "=W(theta) = (%s - %s)/(%s - %s) = %.1f %%" % (f4(c), f4(cs), f4(CTH), f4(cs), w * 100),
                  "=W(alfa) = %.1f %%" % ((1 - w) * 100)]
    if c <= 5.65:
        tv = 300
        while tv < 548 and table(SOLVUS, tv, 1) < c:
            tv = tv + 1
        L.append("Solubilizacao: entre ~%d C (solvus) e ~%.0f C (solidus)" % (tv, tsol))
    L.append("(linhas lidas da figura: aproximado)")
    return L


def c_alcu(x):
    return al_cu(x[0], x[1])


INV = (("Al-Si (577 C)", "alfa", 1.6, "Si (beta)", 100.0),
       ("Mg-Al (437 C)", "alfa", 12.7, "gama", 40.2),
       ("Al-Cu (548 C)", "alfa", 5.65, "theta", 53.0))


def c_inv(x):
    k, c = int(x[0]), x[1]
    if not 1 <= k <= 3:
        raise ValueError("diagrama 1, 2 ou 3")
    n, f1, c1, f2, c2 = INV[k - 1]
    if not c1 <= c <= c2:
        return ["!%s: C0 tem de estar entre %s e %s" % (n, f4(c1), f4(c2))]
    w = lever(c, c1, c2)
    return ["%s, logo abaixo do eutetico:" % n,
            "=W(%s) = (%s - %s)/(%s - %s) = %.1f %%" % (f2, f4(c), f4(c1), f4(c2), f4(c1), w * 100),
            "=W(%s) = %.1f %%" % (f1, (1 - w) * 100)]


CALC = [
    ("Diagrama Al-Cu (ponto)", lambda: form("Al-Cu", [
        ("C0", "%Cu", "ate 33"), ("T", "C", "300 a 700")], c_alcu, d_alcu, [ex_pr(PR, 0, ["4", "300"])])),
    ("Abaixo do eutetico (Al-Si, Mg-Al...)", lambda: form("Logo abaixo do eutetico", [
        ("diagrama", "", "1 Al-Si, 2 Mg-Al, 3 Al-Cu"), ("C0", "%", "%Si / %Al / %Cu")], c_inv, None, [
        ex_pr(PR, 1, ["2", "20"])])),
]


AJUDA = {
    "Diagrama Al-Cu (ponto)": ((12, 11),
        "1. Escreve C0 (%Cu, ate 33) e T (300 a 700 C).\n"
        "2. EXE: fases nesse ponto, composicoes (pontas da linha de ligacao) e quantidades (alavanca)."),
    "Abaixo do eutetico (Al-Si, Mg-Al...)": ((12,),
        "Para uma liga logo abaixo da temperatura eutetica.\n"
        "1. Escolhe o diagrama: 1 Al-Si, 2 Mg-Al, 3 Al-Cu.\n"
        "2. Escreve C0 (%Si, %Al ou %Cu).\n"
        "3. EXE: alavanca entre as duas fases solidas, nas pontas da linha eutetica.\n"
        "!C0 tem de estar entre essas duas pontas."),
}


def main():
    chapter("MM4 Ligas de Cu e Al", TEORIA, PR, CALC, AJUDA)
