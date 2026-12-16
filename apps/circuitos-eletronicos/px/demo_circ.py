from cel import *
from celdraw import *

P4 = [("V", (0, 2), (0, 0), "12V"), ("R", (0, 0), (1, 0), "3"), ("N", (1, 0), (1, 0), "1"),
      ("R", (1, 0), (1, 2), "6"), ("R", (1, 0), (3, 0), "2"), ("N", (3, 0), (3, 0), "2"),
      ("I", (3, 2), (3, 0), "2A"), ("R", (3, 0), (5, 0), "4"), ("N", (5, 0), (5, 0), "3"),
      ("R", (5, 0), (5, 2), "8"), ("W", (0, 2), (5, 2)), ("W", (5, 0), (6, 0)), ("T", (6, 0), (6, 0), "Vo")]


@sized(118)
def d_p4(x, y, w, h):
    circ(P4, 40, y + 14, 48)


PR = [("P4 Thevenin", d_p4,
       "Determina o equivalente de Thevenin visto da saida Vo.\nDados: 12 V, 3, 6, 2 Ohm, fonte 2 A, 4, 8 Ohm.",
       "Pedem o 'equivalente' visto de 2 terminais -> Thevenin.\n=Vth = tensao em aberto (metodo dos nos)\n=Rth = R vista com fontes anuladas\nFonte de tensao -> curto; fonte de corrente -> aberto.",
       "=No1: (V1-12)/3 + V1/6 + (V1-V2)/2 = 0\n=No2: (V2-V1)/2 - 2 + (V2-V3)/4 = 0\n=No3: (V3-V2)/4 + V3/8 = 0\nV1=10 V, V2=12 V, V3=8 V\nVth = 8 V\nRth: 3//6=2; +2=4; +4=8; 8//8=4 -> Rth = 4 Ohm")]


def main():
    problems("Problemas", PR)
