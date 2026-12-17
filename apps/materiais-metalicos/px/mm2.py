# mm2: Diagrama Fe-C, acos hipo/hipereutetoides, tipos de aco, inoxidaveis
# (Acos 1 slides 2, 29-36; Acos 2 slides 13-16; exercicio "diagrama Fe-C + curva TTT").
from gint import *
from mal import *
from mmdraw import *
from mmdata import CA, CE, CG, CU, CC, TE, TU, lever, lin
from math import pi


@sized(120)
def d_fec(x, y, w, h):
    fec(x, y, w, h)


TEORIA = [
    ("Diagrama Fe-Fe3C", d_fec,
     "Eixo x: %C em peso (0 a 6.70 = Fe3C). Eixo y: temperatura.\n"
     "Linhas a decorar: 727 C (eutetoide) e 1147 C (eutetica)."),
    ("Fases do Fe-C", None,
     "=alfa = ferrite: CCC, ate 0.022 %C (727 C). Macia e ductil.\n"
     "=gama = austenite: CFC, ate 2.14 %C (1147 C). So existe acima de 727 C.\n"
     "=delta: CCC, a alta temperatura (perto de 1500 C).\n"
     "=Fe3C = cementite: 6.70 %C. Muito dura e fragil.\n"
     "=L = liquido\n"
     "Temperaturas do Fe puro: 1538 C (fusao), 1394 C (delta/gama), 912 C (gama/alfa)."),
    ("Pontos notaveis", None,
     "=Eutetoide: 727 C, 0.76 %C: gama -> alfa (0.022) + Fe3C (6.70) = perlite\n"
     "=Eutetico: 1147 C, 4.30 %C: L -> gama (2.14) + Fe3C (6.70) = ledeburite\n"
     "=Aco: ate 2.14 %C. Ferro fundido: acima de 2.14 %C (na pratica 3 a 4.5 %C).\n"
     "Hipoeutetoide: < 0.76 %C. Hipereutetoide: 0.76 a 2.14 %C."),
    ("Aco eutetoide (0.76 %C)", None,
     "Arrefecimento lento: a austenite passa toda a perlite a 727 C.\n"
     "Perlite = camadas de ferrite alfa e Fe3C (mecanicamente intermedia).\n"
     "=alfa = (6.70 - 0.76)/(6.70 - 0.022) = 89 %\n"
     "=Fe3C = 11 %\n"
     "Abaixo de 727 quase nao muda: no maximo 88.6 % alfa e 11.4 % Fe3C (C na ferrite ~ 0)."),
    ("Hipoeutetoide (< 0.76 %C)", None,
     "Entre A3 e 727 C forma-se ferrite proeutetoide (antes da perlite). A 727 C a austenite que resta (0.76 %C) passa a perlite.\n"
     "Microestrutura: ferrite proeutetoide + perlite.\n"
     "=alfa proeut. = (0.76 - C0)/(0.76 - 0.022) (logo acima de 727)\n"
     "=perlite = (C0 - 0.022)/(0.76 - 0.022)\n"
     "=alfa total = (6.70 - C0)/(6.70 - 0.022) ; Fe3C = resto (logo abaixo de 727)\n"
     "Ex. 0.38 %C: 51 % alfa proeut. + 49 % perlite; 95 % alfa e 5 % Fe3C."),
    ("Hipereutetoide (> 0.76 %C)", None,
     "Entre Acm e 727 C forma-se cementite proeutetoide nos limites de grao. Depois a austenite (0.76 %C) passa a perlite.\n"
     "Microestrutura: cementite proeutetoide + perlite.\n"
     "=Fe3C proeut. = (C0 - 0.76)/(6.70 - 0.76)\n"
     "=perlite = (6.70 - C0)/(6.70 - 0.76)\n"
     "=Fe3C total = (C0 - 0.022)/(6.70 - 0.022)\n"
     "Ex. 1.4 %C: 10.7 % Fe3C proeut. + 89.3 % perlite; Fe3C total 20.6 %."),
    ("Fases vs microconstituintes", None,
     "Fases: alfa e Fe3C (as quantidades vem da alavanca alfa-Fe3C, entre 0.022 e 6.70).\n"
     "Microconstituintes: proeutetoide + perlite (alavanca logo acima de 727, com 0.76 no meio).\n"
     "A perlite e um microconstituinte com 2 fases (alfa + Fe3C), nao e uma fase."),
    ("Acos de baixo carbono", None,
     "< 0.25 %C. Nao formam martensite com tratamento termico: aumentam a resistencia por trabalho a frio.\n"
     "Microestrutura ferrite + perlite: pouco duros e resistentes, mas ductilidade e tenacidade excecionais; maquinaveis, soldaveis, os mais baratos.\n"
     "Ex.: carrocarias, vigas I, chapas, latas. Cedencia ~275 MPa, tracao 415-550 MPa, 25 % AL."),
    ("Acos de medio carbono", None,
     "0.25 a 0.60 %C. Tratados por austenitizacao, tempera e revenido: usados com martensite revenida.\n"
     "Cr, Ni e Mo melhoram a capacidade de serem tratados termicamente.\n"
     "Mais resistentes que os de baixo C, com menos ductilidade e tenacidade.\n"
     "Ex.: rodas e carris de comboio, engrenagens, cambotas."),
    ("Acos de alto carbono", None,
     "0.60 a 1.4 %C. Os mais duros e resistentes e os menos ducteis dos acos carbono.\n"
     "Quase sempre temperados e revenidos: resistem ao desgaste e mantem o fio de corte.\n"
     "Acos ferramenta: com Cr, V, W, Mo, que formam carbonetos muito duros (Cr23C6, V4C3, WC).\n"
     "Ex.: ferramentas de corte, matrizes, facas, laminas de serra, molas."),
    ("Acos inoxidaveis", None,
     "Muito resistentes a corrosao (ferrugem), sobretudo na atmosfera.\n"
     "!Elemento principal: cromo, pelo menos 11 %Cr (pode ir ate 25 %), com pouco C (~0.1 %).\n"
     "Ni e Mo melhoram ainda mais a resistencia a corrosao.\n"
     "3 classes, pela fase principal: martensiticos, ferriticos e austeniticos."),
]


def fe_c(c, T):
    """Fases, composicoes e fracoes num ponto do Fe-C. Devolve lista de passos.
    Linhas entre os pontos notaveis aproximadas por retas."""
    L = ["Ponto: %s %%C a %s C" % (f4(c), f4(T))]
    if c < 0 or c > CC:
        raise ValueError("%C entre 0 e 6.70")

    def duas(f1, c1, f2, c2):
        w2 = lever(c, c1, c2)
        L.append("Fases: %s + %s" % (f1, f2))
        L.append("=C(%s) = %s %%C ; C(%s) = %s %%C" % (f1, f4(c1), f2, f4(c2)))
        L.append("=W(%s) = (%s - %s)/(%s - %s) = %.1f %%" % (f2, f4(c), f4(c1), f4(c2), f4(c1), w2 * 100))
        L.append("=W(%s) = %.1f %%" % (f1, (1 - w2) * 100))
        return w2

    def uma(f):
        L.append("Uma so fase: %s" % f)
        L.append("=composicao = %s %%C ; quantidade = 100 %%" % f4(c))

    if T > TU:
        if c <= CU:
            tl = lin(c, 0, 1538, CU, TU)
            if T >= tl:
                uma("L (liquido)")
            elif T > 1493:
                L.append("!Zona do delta (perto de 1500 C): fora desta calculadora.")
            else:
                ts = lin(c, 0.17, 1493, CG, TU) if c <= CG else TU
                if c <= CG and T <= ts:
                    uma("gama (austenite)")
                else:
                    duas("gama", lin(T, 1493, 0.17, TU, CG), "L", lin(T, 1538, 0, TU, CU))
        else:
            if T >= lin(c, CU, TU, CC, 1250):
                uma("L (liquido)")
            else:
                duas("L", lin(T, TU, CU, 1250, CC), "Fe3C", CC)
    elif T > TE:
        if c > CG:
            duas("gama", lin(T, TE, CE, TU, CG), "Fe3C", CC)
        elif c >= CE:
            if T >= lin(c, CE, TE, CG, TU):
                uma("gama (austenite)")
            else:
                duas("gama", lin(T, TE, CE, TU, CG), "Fe3C", CC)
        else:
            if T >= 912 or T >= lin(c, 0, 912, CE, TE):
                uma("gama (austenite)")
            else:
                ca = lin(T, 912, 0, TE, CA)
                if c <= ca:
                    uma("alfa (ferrite)")
                else:
                    duas("alfa", ca, "gama", lin(T, 912, 0, TE, CE))
                    if T - TE < 3:
                        L.append("Logo acima de 727: alfa = ferrite proeutetoide, gama -> perlite.")
    else:
        if c <= CA:
            uma("alfa (ferrite)")
            return L
        duas("alfa", CA, "Fe3C", CC)
        L.append("Microconstituintes (alavanca logo acima de 727 C):")
        if c > CG:
            L.append("!Ferro fundido branco: cementite + perlite (ledeburite transformada).")
        elif abs(c - CE) < 1e-9:
            L.append("=100 % perlite (aco eutetoide)")
        elif c < CE:
            p = lever(c, CA, CE)
            L.append("=alfa proeut. = (0.76 - %s)/(0.76 - 0.022) = %.1f %%" % (f4(c), (1 - p) * 100))
            L.append("=perlite = %.1f %%" % (p * 100))
        else:
            q = lever(c, CE, CC)
            L.append("=Fe3C proeut. = (%s - 0.76)/(6.70 - 0.76) = %.1f %%" % (f4(c), q * 100))
            L.append("=perlite = %.1f %%" % ((1 - q) * 100))
    L.append("(fronteiras aproximadas por retas entre os pontos notaveis)")
    return L


def c_fec(x):
    return fe_c(x[0], x[1])


def c_micro(x):
    c = x[0]
    if c > CG or c <= CA:
        raise ValueError("aco: entre 0.022 e 2.14 %C")
    return fe_c(c, 700)


def forca(se, d):
    """Forca maxima sem deformacao plastica: F = sigma_e A (A em m2)."""
    a = pi * (d / 1000.0) ** 2 / 4
    return a, se * 1e6 * a


def c_forca(x):
    se, d = x[0], x[1]
    a, f = forca(se, d)
    return ["=A = pi d^2 / 4 = pi x %s^2 / 4 = %s mm2 = %s m2" % (f4(d), f4(a * 1e6), f4(a)),
            "=F = sigma_e A = %s x 10^6 x %s" % (f4(se), f4(a)),
            "=F = %s N" % f4(f),
            "=F = %s kgf (1 kgf = 10 N)" % f4(f / 10),
            "Acima desta forca o cilindro entra em deformacao plastica."]


PR = [
    ("Slide 32: perlite eutetoide", None,
     "Quantidades de ferrite e cementite na perlite eutetoide (logo abaixo de 727 C).",
     "Alavanca alfa-Fe3C com C0 = 0.76, alfa = 0.022, Fe3C = 6.70.",
     "=alfa = (6.70 - 0.76)/(6.70 - 0.022) = 0.889 -> 89 %\n"
     "=Fe3C = 11 %\n"
     "A temperatura ambiente (C na ferrite ~ 0): 88.6 % e 11.4 %."),
    ("Slide 33: aco 0.38 %C", None,
     "Aco hipoeutetoide com 0.38 %C: quantidades de ferrite proeutetoide, perlite, ferrite total e Fe3C.",
     "Logo acima de 727: alfa (0.022) + gama (0.76). Logo abaixo: alfa (0.022) + Fe3C (6.70).",
     "=alfa proeut. = (0.76 - 0.38)/(0.76 - 0.022) = 51 % (e 49 % austenite)\n"
     "=alfa total = (6.70 - 0.38)/(6.70 - 0.022) = 95 % ; Fe3C = 5 %\n"
     "=perlite = 49 % = 44 % alfa (95 - 51) + 5 % Fe3C"),
    ("Slide 34: aco 1.4 %C", None,
     "Aco hipereutetoide com 1.4 %C: cementite proeutetoide, perlite, Fe3C total.",
     "Logo acima de 727: gama (0.76) + Fe3C (6.70). Logo abaixo: alfa + Fe3C.",
     "=Fe3C proeut. = (1.4 - 0.76)/(6.70 - 0.76) = 10.7 % (e 89.3 % austenite)\n"
     "=Fe3C total = (1.4 - 0.022)/(6.70 - 0.022) = 20.6 % ; alfa = 79.4 %\n"
     "=perlite = 89.3 % = 79.4 % alfa + 9.9 % Fe3C"),
    ("Fe-C+TTT 1A: 650 C 200 s, 700 C 20 h", None,
     "Cilindro de aco 1.13 %C (50 cm, d = 4 cm). Arrefecido rapido ate 650 C e mantido 200 s; depois aquecido a 700 C durante 20 h. Fases, quantidades e microestrutura apos cada tratamento.",
     "1o: TTT hipereutetoide a 650 C (cementite comeca ~0.55 s, perlite ~1.3 s, fim ~6 s). Quantidades pela alavanca do Fe-C.\n"
     "2o: 700 C durante ~20 h = tratamento de esferoidizacao (slide 40).",
     "1o tratamento: 200 s > fim (~6 s): tudo transformado.\n"
     "=Microestrutura: cementite proeutetoide + perlite (fina)\n"
     "=Fe3C proeut. = (1.13 - 0.76)/(6.70 - 0.76) = 6.2 % ; perlite = 93.8 %\n"
     "=Fases: alfa = (6.70 - 1.13)/(6.70 - 0.022) = 83.4 % ; Fe3C = 16.6 %\n"
     "2o tratamento (700 C, 20 h):\n"
     "=Microestrutura: esferoidite (particulas esfericas de Fe3C em ferrite)\n"
     "=Fases iguais: 83.4 % alfa + 16.6 % Fe3C (so muda a forma da Fe3C)"),
    ("Fe-C+TTT 1B: forca maxima (300 MPa)", None,
     "O 1o cilindro (d = 4 cm) fica com tensao de cedencia 300 MPa. Forca maxima em N e kgf sem deformacao plastica.",
     "No limite elastico sigma = sigma_e, logo F = sigma_e A. O comprimento (50 cm) nao interessa.",
     "=A = pi (0.04)^2 / 4 = 1.257 x 10^-3 m2\n"
     "=F = 300 x 10^6 x 1.257 x 10^-3 = 3.77 x 10^5 N\n"
     "=F = 377 000 / 10 = 37 700 kgf (1 kgf = 10 N)"),
    ("Fe-C+TTT 2A: tempera + revenido", None,
     "O 2o cilindro e temperado ate a temperatura ambiente e depois revenido a 300 C durante 3 h. Fases e microestruturas apos cada tratamento.",
     "Tempera: arrefecimento mais rapido que a taxa critica -> martensite. Revenido (250-650 C) -> martensite revenida.",
     "Apos a tempera:\n"
     "=Martensite: fase unica TCC, metaestavel (solucao solida sobressaturada de C)\n"
     "Com 1.13 %C pode ficar alguma austenite retida.\n"
     "Apos o revenido (300 C, 3 h):\n"
     "=Martensite revenida: particulas muito finas de Fe3C numa matriz de ferrite\n"
     "=Fases: alfa (~83 %) + Fe3C (~17 %)"),
    ("Fe-C+TTT 2B: forca maxima (450 MPa)", None,
     "O 2o cilindro (d = 4 cm) atinge tensao de cedencia 450 MPa. Forca maxima em N e kgf.",
     "F = sigma_e A com a mesma area.",
     "=F = 450 x 10^6 x 1.257 x 10^-3 = 5.65 x 10^5 N\n"
     "=F = 565 500 / 10 = 56 550 kgf (1 kgf = 10 N)"),
    ("Fe-C+TTT: questao final", None,
     "Porque e que os diferentes tratamentos resultam em acos com capacidades tao diferentes?",
     "Mesma composicao e mesmas fases (alfa + Fe3C): o que muda e a microestrutura.",
     "A composicao e as fases sao as mesmas; muda a forma, o tamanho e a distribuicao da Fe3C (microestrutura).\n"
     "Os limites alfa/Fe3C travam o movimento das discordancias.\n"
     "Esferoidite: pouca area de limite -> macia e ductil (sigma_e 300 MPa).\n"
     "Martensite revenida: particulas de Fe3C muito finas e muitas -> mais resistente (450 MPa), mantendo alguma ductilidade."),
]

CALC = [
    ("Ponto no diagrama Fe-C", lambda: form("Fe-C: fases num ponto", [
        ("C0", "%C", "composicao do aco/ferro"), ("T", "C", "726 = logo abaixo de 727")], c_fec, d_fec)),
    ("Microconstituintes de um aco", lambda: form("Proeutetoide + perlite", [
        ("C0", "%C", "0.022 a 2.14")], c_micro, None, [
        ex_pr(PR, 1, ["0.38"]), ex_pr(PR, 2, ["1.4"]), ex_pr(PR, 3, ["1.13"])])),
    ("Forca maxima (sigma_e, d)", lambda: form("Forca maxima elastica", [
        ("sigma_e", "MPa", "tensao de cedencia"), ("d", "mm", "diametro do cilindro")], c_forca, None, [
        ex_pr(PR, 4, ["300", "40"]), ex_pr(PR, 6, ["450", "40"])])),
]


AJUDA = {
    "Ponto no diagrama Fe-C": ((0, 1, 2),
        "1. Escreve a composicao C0 (%C) e a temperatura T (C).\n"
        "2. EXE: diz que fases ha nesse ponto, a composicao de cada uma e a quantidade (regra da alavanca).\n"
        "3. Para o que se ve logo abaixo de 727 C usa T = 726.\n"
        "E o mesmo que a mao: ponto, linha de ligacao, alavanca."),
    "Microconstituintes de um aco": ((6, 4, 5),
        "1. Escreve o %C do aco (0.022 a 2.14).\n"
        "2. EXE: da as fases (alfa + Fe3C) e os microconstituintes (proeutetoide + perlite).\n"
        "=Microconstituintes: alavanca logo acima de 727 C, com 0.76 numa ponta\n"
        "=Fases: alavanca alfa-Fe3C entre 0.022 e 6.70\n"
        "!Menos de 0.76 %C: ferrite proeutetoide. Mais de 0.76: cementite proeutetoide."),
    "Forca maxima (sigma_e, d)": ((),
        "1. Escreve a tensao de cedencia sigma_e (MPa) e o diametro d do cilindro (mm).\n"
        "2. EXE: area A = pi d^2 / 4 e F = sigma_e x A.\n"
        "3. F e a maior forca sem deformacao plastica.\n"
        "=1 MPa = 1 N/mm2 ; 1 kgf = 10 N"),
}


def main():
    chapter("MM2 Diagrama Fe-C e acos", TEORIA, PR, CALC, AJUDA)
