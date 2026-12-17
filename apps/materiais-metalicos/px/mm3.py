# mm3: Ferros fundidos (slides "3 - Fe Fundidos" 1-14).
from gint import *
from mal import *
from mmdraw import *
from mmdata import lever


@sized(104)
def d_fegr(x, y, w, h):
    """Diagrama Fe-grafite esquematico (slide 2): 0 a 5 %C, 600 a 1600 C."""
    x0, x1, y0, y1 = 44, 330, y + 4, y + h - 14

    def X(c):
        return int(x0 + (x1 - x0) * c / 5.0)

    def Y(T):
        return int(y1 - (y1 - y0) * (T - 600) / 1000.0)

    drect_border(x0, y0, x1, y1, C_WHITE, 1, C_BLACK)
    for a, b, c, d in ((0, 1538, 4.2, 1153), (4.2, 1153, 4.9, 1450), (0.17, 1493, 2.1, 1153),
                       (2.1, 1153, 5, 1153), (0, 912, 0.65, 740), (0.65, 740, 2.1, 1153),
                       (0.02, 740, 5, 740)):
        dline(X(a), Y(b), X(c), Y(d), VM)
    lbl(X(0.3), Y(1000), "gama", AZ)
    lbl(X(2.2), Y(1350), "L", AZ)
    lbl(X(2.6), Y(950), "gama+Gr", AZ)
    lbl(X(2.6), Y(680), "alfa+Gr", AZ)
    for c, t in ((0.65, "0.65"), (2.1, "2.1"), (4.2, "4.2")):
        lbl(X(c) - 8, y1 + 2, t, CZ)
    lbl(X(4.2) - 10, Y(1153) - 13, "1153", CZ)
    lbl(X(1.5), Y(740) - 13, "740", CZ)
    lbl(338, y + 10, "Gr =", AZ)
    lbl(338, y + 24, "grafite", AZ)
    lbl(338, y + 38, "(100%C)", AZ)


TEORIA = [
    ("O que e um ferro fundido", None,
     "Liga ferrosa com mais de 2.14 %C. Na pratica 3.0 a 4.5 %C, com outros elementos, sobretudo silicio.\n"
     "Perto do eutetico (4.3 %C) a temperatura de fusao baixa muito (1147 C contra 1538 C do Fe puro): funde-se com facilidade, por isso e bom para fundicao.\n"
     "O Si promove a decomposicao da cementite (metaestavel) em ferrite alfa + grafite."),
    ("Ferro fundido vs aco", None,
     "=Aco: ate 2.14 %C; carbono na cementite (Fe3C)\n"
     "=Ferro fundido: > 2.14 %C (3-4.5 %C) e Si; carbono quase sempre como grafite\n"
     "Ferro fundido: funde a temperatura mais baixa, enche moldes complexos, mais barato, mas mais fragil (exceto nodular e maleavel).\n"
     "Aco: forjado/laminado, mais ductil e tenaz, tratavel termicamente (tempera, revenido)."),
    ("Diagrama Fe-grafite (slide 2)", d_fegr,
     "Com Si o diagrama estavel e Fe-grafite (em vez de Fe-Fe3C):\n"
     "=eutetico: 1153 C, 4.2 %C ; austenite max 2.1 %C\n"
     "=eutetoide: 740 C, 0.65 %C\n"
     "Do lado direito a fase e grafite (100 %C), nao Fe3C (6.70 %C)."),
    ("Grafitizacao", None,
     "A formacao de grafite depende da composicao e da taxa de arrefecimento.\n"
     "=Si > ~1 % favorece a grafite\n"
     "=Arrefecimento lento favorece a grafite\n"
     "Pouco Si e arrefecimento rapido: o C fica como cementite (ferro branco).\n"
     "Tipos: cinzento, nodular (ductil), branco, maleavel e vermicular."),
    ("Ferro cinzento", None,
     "2.5-4.0 %C e 1.0-3.0 %Si. Grafite em flocos numa matriz de ferrite ou perlite.\n"
     "Fratura acinzentada (dai o nome).\n"
     "Fraco e fragil a tracao: as pontas dos flocos concentram tensoes.\n"
     "Vantagens: amortece muito bem vibracoes (bases de maquinas), alta fluidez, pouca contracao, muito barato.\n"
     "Menos Si e arrefecimento mais rapido -> matriz perlitica.\n"
     "=Tracao: 120 MPa (ferritico) a 280 MPa (perlitico)"),
    ("Ferro nodular (ductil)", None,
     "Junta-se um pouco de magnesio e/ou cerio ao ferro cinzento antes de vazar.\n"
     "A grafite forma nodulos (esferas) em vez de flocos. Matriz de ferrite ou perlite (conforme o tratamento; 700 C 5 h -> ferrite).\n"
     "Propriedades perto das do aco:\n"
     "=ferritico: 380-480 MPa, alongamento 10-20 %\n"
     "=perlitico: ~680 MPa, so ~3 %\n"
     "Ex.: valvulas, corpos de bombas, cambotas, engrenagens."),
    ("Ferro branco", None,
     "Pouco Si (< 1 %) e arrefecimento rapido: o C fica como cementite em vez de grafite.\n"
     "Fratura clara (branca). Regioes claras de cementite rodeadas de perlite.\n"
     "Extremamente duro e muito fragil: quase impossivel de maquinar.\n"
     "Usa-se em superficies duras resistentes a abrasao (cilindros de laminadores) e como intermediario para o ferro maleavel."),
    ("Ferro maleavel (maleabilizacao)", None,
     "Maleabilizacao: aquecer o ferro branco entre 650 e 950 C durante muito tempo (~120 h; no resumo: ~700 C, mais de 30 h).\n"
     "A cementite decompoe-se em grafite em forma de rosetas numa matriz de ferrite (ou perlite, se arrefecido rapido).\n"
     "=Tracao 450-650 MPa ; ductilidade 6-10 %\n"
     "Ex.: barras de ligacao, engrenagens de transmissao, carters do diferencial, flanges, pecas de valvulas."),
    ("Ferro vermicular (CGI)", None,
     "Compacted graphite iron: grafite em forma de vermes (entre floco e nodulo).\n"
     "1.7-3.0 %Si, 3.1-4.0 %C. Tracao 250-450 MPa, ductilidade 1-3 %.\n"
     "Maior condutividade termica, resistencia a oxidacao e ao choque termico.\n"
     "Ex.: blocos de motores diesel, coletores de escape, discos de travao."),
    ("Resumo (slide 14)", None,
     "Na faixa comercial do ferro fundido:\n"
     "=rapido -> P + Fe3C: ferro branco\n"
     "=moderado -> P + grafite em flocos: cinzento perlitico\n"
     "=lento -> alfa + grafite em flocos: cinzento ferritico\n"
     "Com Mg/Ce: moderado -> P + nodulos (nodular perlitico); lento -> alfa + nodulos (nodular ferritico).\n"
     "Ferro branco reaquecido a ~700 C (> 30 h): rapido -> P + rosetas (maleavel perlitico); lento -> alfa + rosetas (maleavel ferritico)."),
]

PR = [
    ("Slide 2: composicao eutetica", d_fegr,
     "No diagrama Fe-grafite, escreva a reacao eutetica com as composicoes e calcule as quantidades de austenite e grafite logo abaixo de 1153 C para a composicao eutetica.",
     "Reacao eutetica: L -> gama + grafite. Alavanca entre gama (2.1 %C) e grafite (100 %C) com C0 = 4.2.",
     "=L (4.2 %C) -> gama (2.1 %C) + grafite (100 %C) a 1153 C\n"
     "=W(grafite) = (4.2 - 2.1)/(100 - 2.1) = 2.1 %\n"
     "=W(gama) = 97.9 %\n"
     "Pouca grafite em massa, mas muito volume (a grafite e muito leve)."),
    ("Diferenca entre tipos", None,
     "Explique a diferenca de microestrutura entre ferro branco, cinzento, nodular e maleavel.",
     "Ver a forma em que o C aparece (cementite ou grafite) e a forma da grafite.",
     "=Branco: C como cementite (com perlite). Duro e fragil.\n"
     "=Cinzento: grafite em flocos. Fragil a tracao, amortece vibracoes.\n"
     "=Nodular: grafite em nodulos esfericos (Mg/Ce). Ductil, perto do aco.\n"
     "=Maleavel: grafite em rosetas, obtida por maleabilizacao do ferro branco.\n"
     "A matriz pode ser ferrite (lento) ou perlite (mais rapido)."),
]


def c_fegr(x):
    c, T = x[0], x[1]
    if T >= 1153:
        raise ValueError("so abaixo de 1153 C (abaixo do eutetico)")
    if T > 740:
        cg = 0.65 + (T - 740) / (1153 - 740) * (2.1 - 0.65)
        f1 = "gama"
    else:
        cg, f1 = 0.02, "alfa"
    if c <= cg:
        return ["Uma so fase: %s (composicao %s %%C)" % (f1, f4(c))]
    wg = lever(c, cg, 100.0)
    return ["Fases: %s + grafite (100 %%C)" % f1,
            "=C(%s) ~ %s %%C (fronteira por reta)" % (f1, f4(cg)),
            "=W(grafite) = (%s - %s)/(100 - %s) = %.2f %%" % (f4(c), f4(cg), f4(cg), wg * 100),
            "=W(%s) = %.2f %%" % (f1, (1 - wg) * 100)]


CALC = [
    ("Fe-grafite: fases (abaixo 1153)", lambda: form("Fe-grafite", [
        ("C0", "%C", ""), ("T", "C", "abaixo de 1153")], c_fegr, d_fegr)),
]


AJUDA = {
    "Fe-grafite: fases (abaixo 1153)": ((2, 3),
        "1. Escreve C0 (%C) e T (abaixo de 1153 C).\n"
        "2. EXE: diz se ha 1 fase ou fase + grafite.\n"
        "3. Com 2 fases: alavanca entre a fronteira (gama ou alfa) e a grafite (100 %C).\n"
        "=W(grafite) = (C0 - C) / (100 - C)"),
}


def main():
    chapter("MM3 Ferros fundidos", TEORIA, PR, CALC, AJUDA)
