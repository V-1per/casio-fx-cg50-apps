# sol: solver de mecanismo plano (ecra). Pontos, corpos, ligacoes, entrada -> v, a com passos.
from gint import *
from mal import *
from madraw import *
from math import sqrt
import mech
from mview import fazer_desenho

LIG = {0: "livre", 1: "fixo", 2: "guia", 3: "rola"}
COD = {"F": 1, "G": 2, "R": 3}
LET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

S = {"M": {"P": [], "B": [], "J": [], "IN": ("w", 0, 1.0, 0.0)}, "nome": "(novo)"}


def f(x):
    if abs(x) < 1e-9:
        x = 0.0
    return "%.4g" % x


def jtxt(M, i):
    for (k, t, par) in M["J"]:
        if k == i:
            if t == "F":
                return "fixo"
            if t == "G":
                return "guia " + f(par) + "g"
            return "rola c/ " + M["P"][int(par)][0]
    return "livre"


def bnames(M, pts):
    return "".join([M["P"][i][0] for i in pts])


def parse_pts(M, s):
    """'124' ou '1 2 4' -> [0, 1, 3]; numeros de 1 ao numero de pontos."""
    s = s.replace(" ", "").replace(",", "")
    out = []
    for c in s:
        if not c.isdigit() or c == "0":
            raise ValueError("Usa os numeros dos pontos (1 = A, 2 = B, ...).")
        i = int(c) - 1
        if i >= len(M["P"]):
            raise ValueError("Nao existe o ponto " + c + ".")
        out.append(i)
    if len(out) < 2:
        raise ValueError("Um corpo precisa de 2 ou mais pontos.")
    return out


def in_txt(M):
    IN = M["IN"]
    try:
        if IN[0] == "w":
            return "w " + M["B"][IN[1]][0] + " = " + f(IN[2]) + ", alfa = " + f(IN[3])
        return "v " + M["P"][IN[1]][0] + " = " + f(IN[2]) + ", a = " + f(IN[3])
    except Exception:
        return "(por definir)"


# ------------------------------------------------------------ editores
def ed_pontos():
    M = S["M"]
    sel = 0
    while True:
        ops = []
        for i in range(len(M["P"])):
            n, x, y = M["P"][i]
            ops.append(str(i + 1) + " " + n + " (" + f(x) + ", " + f(y) + ") " + jtxt(M, i))
        ops.append("+ novo ponto")
        k = menu("Pontos (x, y e ligacao)", ops, sel)
        if k < 0:
            return
        sel = k
        ed_ponto(k)


def ed_ponto(i):
    M = S["M"]
    novo = i >= len(M["P"])
    if novo:
        usados = [p[0] for p in M["P"]]
        nome = [c for c in LET if c not in usados][0]
        ini = ["0", "0", "0", "", ""]
    else:
        nome, x, y = M["P"][i]
        t, par = 0, ""
        for (k, tt, pp) in M["J"]:
            if k == i:
                t = COD[tt]
                par = f(pp) if tt == "G" else str(int(pp) + 1)
        ini = [f(x), f(y), str(t), par, ""]
    r = form("Ponto " + nome, [
        ("x", "", "mesma unidade em tudo"), ("y", "", "y para cima"),
        ("ligacao", "", "0 livre 1 fixo 2 guia 3 rola"),
        ("angulo/centro", "", "guia: graus; rola: n. do centro"),
        ("apagar?", "", "1 = apagar este ponto")], None, None, ini=ini)
    if r is None:
        return
    if r[4] == 1 and not novo:
        apagar_ponto(i)
        return
    x, y, t, par = r[0] or 0.0, r[1] or 0.0, int(r[2] or 0), r[3]
    if novo:
        M["P"].append((nome, x, y))
    else:
        M["P"][i] = (nome, x, y)
    M["J"] = [j for j in M["J"] if j[0] != i]
    if t == 1:
        M["J"].append((i, "F", 0))
    elif t == 2:
        M["J"].append((i, "G", par or 0.0))
    elif t == 3:
        if par is None or int(par) < 1 or int(par) > len(M["P"]):
            raise ValueError("Rolamento: da o numero do ponto centro.")
        M["J"].append((i, "R", int(par) - 1))


def apagar_ponto(i):
    M = S["M"]
    del M["P"][i]

    def mp(k):
        return k - 1 if k > i else k
    M["J"] = [(mp(k), t, (mp(int(p)) if t == "R" else p)) for (k, t, p) in M["J"] if k != i and not (t == "R" and int(p) == i)]
    M["B"] = [(n, [mp(k) for k in pts if k != i]) for (n, pts) in M["B"]]
    M["B"] = [(bnames(M, pts), pts) for (n, pts) in M["B"] if len(pts) >= 2]


def ed_corpos():
    M = S["M"]
    sel = 0
    while True:
        ops = [b[0] + "  (pontos " + " ".join([str(k + 1) for k in b[1]]) + ")" for b in M["B"]]
        ops.append("+ novo corpo")
        k = menu("Corpos rigidos (barras, discos)", ops, sel)
        if k < 0:
            return
        sel = k
        novo = k >= len(M["B"])
        ini = ["", ""] if novo else ["".join([str(p + 1) for p in M["B"][k][1]]), ""]
        r = form("Corpo", [("pontos", "", "ex.: 124 = A,B,D (1o = referencia)"),
                           ("apagar?", "", "1 = apagar")], None, None, txt=(0,), ini=ini)
        if r is None:
            continue
        if r[1] == 1 and not novo:
            del M["B"][k]
            continue
        try:
            pts = parse_pts(M, r[0])
        except ValueError as e:
            pages("Erro", [("Erro", None, "!" + str(e))])
            continue
        b = (bnames(M, pts), pts)
        if novo:
            M["B"].append(b)
        else:
            M["B"][k] = b


def ed_entrada():
    M = S["M"]
    IN = M["IN"]
    if IN[0] == "w":
        ini = ["1", str(IN[1] + 1), f(IN[2]), f(IN[3]), ""]
    else:
        ini = ["2", str(IN[1] + 1), f(IN[2]), f(IN[3]), f(IN[4]) if len(IN) > 4 and IN[4] is not None else ""]
    r = form("Entrada (o que e dado)", [
        ("tipo", "", "1 = w de um corpo, 2 = v de ponto"),
        ("numero", "", "corpo (1, 2..) ou ponto (1=A..)"),
        ("w ou v", "", "anti-horario +; rpm: n*pi/30"),
        ("alfa ou a", "", "vazio = 0 (w ou v constante)"),
        ("angulo de v", "graus", "vazio = da guia do ponto")], None, None, ini=ini)
    if r is None:
        return
    t, n = int(r[0] or 1), int(r[1] or 1) - 1
    if t == 1:
        M["IN"] = ("w", n, r[2] or 0.0, r[3] or 0.0)
    else:
        M["IN"] = ("v", n, r[2] or 0.0, r[3] or 0.0, r[4])


def resolver():
    M = S["M"]
    try:
        r = mech.solve(M)
    except Exception as e:
        pages("Solver", [("Nao foi possivel resolver", None,
                          "!" + str(e) + "\nVerifica: cada ponto num corpo, ligacoes (fixo/guia) e a entrada.")])
        return
    resumo = []
    for i in range(len(M["B"])):
        resumo.append("=w " + M["B"][i][0] + " = " + f(r["w"][i]) + " rad/s" + mech._sent(r["w"][i]))
    for i in range(len(M["P"])):
        v = r["v"][i]
        resumo.append("v" + M["P"][i][0] + " = " + mech._vf(v) + "  |v| = " + f(sqrt(v[0] ** 2 + v[1] ** 2)))
    resa = []
    for i in range(len(M["B"])):
        resa.append("=alfa " + M["B"][i][0] + " = " + f(r["al"][i]) + " rad/s^2" + mech._sent(r["al"][i]))
    for i in range(len(M["P"])):
        a = r["a"][i]
        resa.append("a" + M["P"][i][0] + " = " + mech._vf(a) + "  |a| = " + f(sqrt(a[0] ** 2 + a[1] ** 2)))
    pages("Solver: " + S["nome"], [
        ("Velocidades (setas vermelhas)", fazer_desenho(M, (r["v"], VM), 96), "\n".join(resumo)),
        ("Aceleracoes (setas verdes)", fazer_desenho(M, (r["a"], VD), 96), "\n".join(resa)),
        ("Passos (para copiar)", None, "\n".join(r["steps"]))])


AJUDA = ("Como usar:\n"
         "1) Pontos: x, y de cada ponto no instante pedido (mm, cm ou m - sempre a mesma). "
         "Ligacao: 1 fixo = articulacao ao chao; 2 guia = desliza numa reta (angulo em graus a partir "
         "de x); 3 rola = ponto de contacto de um disco que rola sem deslizar (da o n. do centro).\n"
         "2) Corpos: cada barra/disco com os seus pontos (ex.: 124 = A, B, D). Pontos comuns a dois "
         "corpos sao articulacoes entre eles.\n"
         "3) Entrada: w (e alfa) de um corpo, ou v (e a) de um ponto ao longo da guia.\n"
         "Anti-horario e positivo. rpm -> rad/s: n*pi/30. Horario: negativo.\n"
         "4) RESOLVER: w, alfa de cada corpo, v e a de cada ponto, CIR e todos os passos "
         "vB = vA + w x rAB e aB = aA + alfa x rAB - w^2 rAB.\n"
         "Exemplos: os mecanismos dos slides ja preparados - abre e muda os numeros.")


def exemplos():
    import mpre
    L = mpre.lista()
    nomes = []
    for g in L:
        nomes.append(g()[0])
    k = menu("Exemplos dos slides", nomes)
    if k >= 0:
        t, m = L[k]()
        S["M"] = m
        S["nome"] = t


def main():
    sel = 0
    while True:
        M = S["M"]
        ops = ["Exemplos dos slides (carregar)",
               "Pontos: " + str(len(M["P"])) + "  " + " ".join([p[0] for p in M["P"]]),
               "Corpos: " + " ".join([b[0] for b in M["B"]]),
               "Entrada: " + in_txt(M),
               ">> RESOLVER",
               "Ver desenho",
               "Ajuda",
               "Novo (limpar)"]
        k = menu("Solver: " + S["nome"], ops, sel)
        if k < 0:
            return
        sel = k
        try:
            if k == 0:
                exemplos()
            elif k == 1:
                ed_pontos()
            elif k == 2:
                ed_corpos()
            elif k == 3:
                ed_entrada()
            elif k == 4:
                resolver()
            elif k == 5:
                pages("Desenho", [(S["nome"], fazer_desenho(M, None, 150), "")])
            elif k == 6:
                pages("Ajuda do solver", [("Ajuda", None, AJUDA)])
            elif k == 7:
                S["M"] = {"P": [], "B": [], "J": [], "IN": ("w", 0, 1.0, 0.0)}
                S["nome"] = "(novo)"
        except Exception as e:
            pages("Erro", [("Erro", None, "!" + str(e))])
