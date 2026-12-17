# mm5: Ligas nao ferrosas 2 - magnesio e titanio (slides "Ligas nao ferrosas 2").
from gint import *
from mal import *
from mmdraw import *


@sized(84)
def d_ti(x, y, w, h):
    cols = (("alfa", AZ), ("~alfa", AZ), ("a+b", VD), ("~beta", VM), ("beta", VM))
    bw = 72
    for i, (t, c) in enumerate(cols):
        x0 = 18 + i * bw
        drect_border(x0, y + 22, x0 + bw, y + 46, C_WHITE, 1, c)
        lbl(x0 + 8, y + 28, t, c)
    lbl(18, y + 4, "<- Al, O, N (estabilizam alfa)", AZ)
    lbl(150, y + 52, "Mo, Fe, V, Cr, Mn (estabilizam beta) ->", VM)
    lbl(18, y + 68, "Ti puro, Ti-5Al-2.5Sn", CZ)
    lbl(170, y + 68, "Ti-6Al-4V", CZ)
    lbl(290, y + 68, "Ti-13V-11Cr", CZ)


TEORIA = [
    ("Magnesio: propriedades", None,
     "Estrutura HC. Unica grande vantagem: densidade muito baixa (1.74 g/cm3), boa resistencia especifica.\n"
     "Funde a 650 C (pouco abaixo do Al).\n"
     "Boa resistencia a corrosao na atmosfera, muito fraca em ambiente marinho (forma MgCl2).\n"
     "Modulo de elasticidade muito baixo (45 GPa). Inflamavel em po fino.\n"
     "Obtido por eletrolise do MgCl2 (agua do mar, salmoura)."),
    ("Ligas de Mg: elementos", None,
     "Elementos de liga: Al, Zr, Th, Ce (e Li).\n"
     "Com Al: so ligas fundidas e encruadas.\n"
     "Com Th e Ce: ligas trataveis termicamente (endurecimento por precipitacao).\n"
     "!Agente endurecedor: precipitado gama = Al12Mg17 (uma so fase precipitada).\n"
     "Diagrama Mg-Al: eutetico a 437 C, L (32.3 %Al) -> alfa (12.7) + gama (40.2)."),
    ("Mg: forjada vs fundida", None,
     "=Liga forjada M13310 (3 %Th, 0.6 %Zr): encruada e tratada termicamente, 255 MPa, ate 320 C (aeroespacial)\n"
     "=Fundida M11916 (9 %Al, 0.15 %Mn): bruto de fundicao, 230 MPa; pecas de automovel, bagagens\n"
     "=Fundida M10600 (6 %Al, 0.13 %Mn): 220 MPa; jantes\n"
     "Forjada: trabalhada mecanicamente (laminada, forjada, extrudida), pouca liga.\n"
     "Fundida: vazada no molde com a forma final, mais liga (no Al: > 4 %)."),
    ("Mg: aplicacoes", None,
     "Mercado pequeno (~1 milhao t/ano). Substitui plasticos: caixas, bagagens, contentores, jantes.\n"
     "Elemento de liga do Al (5xxx, 6xxx), flashes, pirotecnia.\n"
     "MgO e Mg(OH)2: refratarios, aplicacoes biomedicas, medicamentos."),
    ("Titanio puro", None,
     "=densidade 4.51 g/cm3 ; Tf = 1668 C ; E = 102.7 GPa\n"
     "=alfa Ti (HC) -> beta Ti (CCC) a 883 C (transformacao alotropica)\n"
     "Destaca-se por: elevada resistencia/peso, mantem a resistencia a temperaturas elevadas e excecional resistencia a corrosao.\n"
     "9o elemento mais abundante (4o metal). Minerios: ilmenite FeTiO3 e rutilo TiO2.\n"
     "Processo Kroll: TiCl4 reduzido por Mg liquido a ~825 C -> esponja de titanio."),
    ("Ti: estabilizadores", d_ti,
     "As propriedades dependem das fases alfa e beta e da sua quantidade.\n"
     "!Estabilizam alfa (estavel): Al, O, N.\n"
     "!Estabilizam beta (metaestavel): Mo, Fe, V, Cr, Mn (promovem mecanismo martensitico).\n"
     "Al: sobe a temperatura transus (alfa-beta), dissolve-se bem nas duas fases e permite endurecimento por precipitacao."),
    ("5 tipos de ligas (slide 16)", None,
     "=alfa: so fase alfa. Ti nao ligado, Ti-5Al-2.5Sn\n"
     "=proximo de alfa: pouca beta. Ti-5Al-6Sn-2Zr-1Mo-0.2Si, Ti-6Al-2Sn-4Zr-2Mo, Ti-8Al-1Mo-1V\n"
     "=alfa + beta: as duas. Ti-6Al-4V, Ti-6Al-6V-2Sn, Ti-6Al-2Sn-4Zr-6Mo\n"
     "=proximo de beta: pouca alfa. Ti-8Mn\n"
     "=beta: so beta. Ti-8Mo-8V-2Fe-3Al, Ti-11.5Mo-6Zr-4.5Sn, Ti-13V-11Cr-3Al"),
    ("Alfa vs beta (slide 19-20)", None,
     "Mais fase beta:\n"
     "=melhor resposta ao tratamento termico, processamento/conformacao mais facil\n"
     "=mais densidade, endurecimento, forjabilidade e resistencia mecanica\n"
     "Mais fase alfa:\n"
     "=resistencia a fluencia e soldabilidade\n"
     "Tensao de cedencia: beta (Ti-13V-11Cr-3Al) > alfa+beta (Ti-6Al-4V) > alfa (Ti-5Al-2.5Sn) > Ti puro."),
    ("Ti vs acos (slide 21)", None,
     "Alem da elevada resistencia a corrosao, combina resistencia mecanica com baixa densidade.\n"
     "Nao e tao leve como o Al nem tao resistente como os acos, mas ganha aos dois na razao resistencia/peso (resistencia especifica).\n"
     "Mantem melhor a resistencia a temperatura elevada (o Al 7075 perde quase tudo acima de ~200 C).\n"
     "(Nos apontamentos: tambem resistencia ao choque termico.)"),
    ("Ti: aplicacoes", None,
     "Fuselagem de avioes militares (F-22, Rafale), protecao termica de turbinas a jato, equipamento resistente a corrosao e temperatura (industria naval e quimica), biomedica."),
]

PR = [
    ("Mg: forjada vs fundida", None,
     "Qual a diferenca entre uma liga forjada e uma liga fundida? De exemplos de ligas de magnesio.",
     "Ver como a peca ganha a forma (trabalho mecanico ou molde) e o teor de liga.",
     "Forjada: conformada no estado solido (forja, laminagem, extrusao); pouca liga, boa ductilidade; pode ser encruada e tratada termicamente.\n"
     "Ex.: M13310 (3Th-0.6Zr), 255 MPa, aeroespacial ate 320 C.\n"
     "Fundida: vazada no estado liquido num molde com a forma final; mais liga (melhor fluidez).\n"
     "Ex.: M11916 (9Al), 230 MPa; M10600 (6Al), 220 MPa, jantes."),
    ("Resistencia especifica", None,
     "Compare a resistencia especifica de uma liga Ti-6Al-4V (~900 MPa, 4.43 g/cm3) com um aco de 1200 MPa (7.85 g/cm3).",
     "Resistencia especifica = resistencia / densidade.",
     "=Ti-6Al-4V: 900 / 4.43 = 203 MPa/(g/cm3)\n"
     "=Aco: 1200 / 7.85 = 153 MPa/(g/cm3)\n"
     "O titanio aguenta ~33 % mais por unidade de massa, apesar de ser menos resistente.\n"
     "(valores tipicos de livro, para exemplo)"),
]


def c_esp(x):
    s1, r1, s2, r2 = x
    L = ["=Material 1: %s / %s = %s MPa/(g/cm3)" % (f4(s1), f4(r1), f4(s1 / r1))]
    if s2 is not None and r2:
        L.append("=Material 2: %s / %s = %s MPa/(g/cm3)" % (f4(s2), f4(r2), f4(s2 / r2)))
        L.append("=Razao 1/2 = %s" % f4((s1 / r1) / (s2 / r2)))
    L.append("Densidades: Mg 1.74 ; Al 2.7 ; Ti 4.51 ; aco 7.87 g/cm3")
    return L


CALC = [
    ("Resistencia especifica", lambda: form("Resistencia / densidade", [
        ("sigma 1", "MPa", ""), ("rho 1", "g/cm3", ""), ("sigma 2", "MPa", "opcional"),
        ("rho 2", "g/cm3", "")], c_esp, None, [ex_pr(PR, 1, ["900", "4.43", "1200", "7.85"])])),
]


AJUDA = {
    "Resistencia especifica": ((8,),
        "Compara materiais pela resistencia por unidade de massa.\n"
        "1. Escreve a resistencia sigma (MPa) e a densidade rho (g/cm3) do material 1.\n"
        "2. Opcional: o material 2, para comparar.\n"
        "3. EXE: sigma / rho de cada um e a razao. Maior = mais resistente para o mesmo peso."),
}


def main():
    chapter("MM5 Ligas de Mg e Ti", TEORIA, PR, CALC, AJUDA)
