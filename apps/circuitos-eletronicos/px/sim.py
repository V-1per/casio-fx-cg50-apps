# sim: editor e simulador de circuitos com cursor (PythonExtra).
# Grelha "infinita" (100x100) vista por uma janela que acompanha o cursor.
from gint import *
from cel import *
from cel import _PRE, _CH
from celdraw import *
import simcore as S

G = 40                     # px por casa
VC, VR = 8, 3              # casas visiveis (pontos 0..8 x 0..3 na janela)
MAXC, MAXR = 99, 99        # tamanho total da grelha
OX, OY = 46, TOP + 22      # canto da janela: margem p/ etiquetas das fontes e das R
PY = OY + VR * G + 8       # topo do painel de informacao (2 linhas)
CUR = C_RGB(31, 14, 0)
VIEW = [0, 0]              # canto superior esquerdo da janela (em casas)


def px(p):
    return OX + (p[0] - VIEW[0]) * G, OY + (p[1] - VIEW[1]) * G


def inview(p):
    return VIEW[0] <= p[0] <= VIEW[0] + VC and VIEW[1] <= p[1] <= VIEW[1] + VR


def follow(p):
    """Desliza a janela para o ponto p ficar visivel."""
    if p[0] < VIEW[0]:
        VIEW[0] = p[0]
    elif p[0] > VIEW[0] + VC:
        VIEW[0] = p[0] - VC
    if p[1] < VIEW[1]:
        VIEW[1] = p[1]
    elif p[1] > VIEW[1] + VR:
        VIEW[1] = p[1] - VR


def short(x):
    return eng(x).strip().replace(" ", "")


def draw_el(seg, el):
    p1, p2 = S.ends(seg)
    if not (inview(p1) and inview(p2)):
        return
    x1, y1 = px(p1)
    x2, y2 = px(p2)
    k = el["k"]
    hor = seg[2] == "h"
    if k == "W":
        wire(x1, y1, x2, y2)
    elif k == "R":
        nm = short(el["v"])
        res_h(x1, y1, G, nm) if hor else res_v(x1, y1, G, nm)
    else:
        nm = short(el["v"]) + ("V" if k == "V" else "A")
        a = (seg[0], seg[1]) if el["d"] > 0 else p2
        b = p2 if el["d"] > 0 else (seg[0], seg[1])
        circ([(k, a, b, nm)], OX - VIEW[0] * G, OY - VIEW[1] * G, G)


def hilite(seg, col):
    p1, p2 = S.ends(seg)
    if not (inview(p1) and inview(p2)):
        return
    x1, y1 = px(p1)
    x2, y2 = px(p2)
    for d in (-2, -1, 0, 1, 2):
        if seg[2] == "h":
            dline(x1, y1 + d, x2, y2 + d, col)
        else:
            dline(x1 + d, y1, x2 + d, y2, col)


def draw_grid(c, cur=None, res=None, pick=None, gnd=None, tit="Simulador de circuitos"):
    dclear(C_WHITE)
    if cur:
        info = "x%d y%d" % (cur[0], cur[1])
    elif pick:
        info = "x%d y%d" % pick
    else:
        info = ""
    head(tit, info)
    for i in range(VC + 1):
        for j in range(VR + 1):
            x, y = px((VIEW[0] + i, VIEW[1] + j))
            drect(x, y, x + 1, y + 1, CINZA)
    if cur:
        hilite(cur, CUR)
    out = [0, 0, 0, 0]          # ha componentes a esquerda, direita, cima, baixo?
    for seg in c:
        p1, p2 = S.ends(seg)
        if p2[0] < VIEW[0] or p1[0] < VIEW[0]:
            out[0] = 1
        if p2[0] > VIEW[0] + VC or p1[0] > VIEW[0] + VC:
            out[1] = 1
        if p1[1] < VIEW[1]:
            out[2] = 1
        if p2[1] > VIEW[1] + VR:
            out[3] = 1
        draw_el(seg, c[seg])
    my = OY + VR * G // 2
    if out[0]:
        dtext(2, my - 5, CUR, "<")
    if out[1]:
        dtext(DWIDTH - 8, my - 5, CUR, ">")
    if out[2]:
        dtext(OX + VC * G // 2, TOP + 2, CUR, "^")
    if out[3]:
        dtext(OX + VC * G // 2, PY - 10, CUR, "v")
    nm, n, g = S.nodes(c, gnd)
    if g is not None and inview(g):
        x, y = px(g)
        dline(x - 7, y + 6, x + 7, y + 6, C_BLACK)
        dline(x - 4, y + 9, x + 4, y + 9, C_BLACK)
        dline(x - 1, y + 12, x + 1, y + 12, C_BLACK)
    if res:
        seen = {}
        for p in sorted(nm.keys(), key=lambda p: (p[1], p[0])):
            k = nm[p]
            if k in seen or k == 0 or not inview(p):
                continue
            seen[k] = 1
            x, y = px(p)
            s = short(res["V"][k]) + "V"
            drect(x + 4, y + 4, x + 6 + tw(s), y + 16, AZULC)
            dtext(x + 5, y + 5, AZUL, s)
    if pick:
        x, y = px(pick)
        dcircle(x, y, 5, C_NONE, CUR)
        dcircle(x, y, 6, C_NONE, CUR)


def panel(l1, l2, foot_t, c1=C_BLACK, c2=C_BLACK):
    drect(0, PY - 2, DWIDTH - 1, DHEIGHT - BOT - 1, C_WHITE)
    dline(0, PY - 2, DWIDTH - 1, PY - 2, CINZA)
    dtext(6, PY + 2, c1, fit(l1, DWIDTH - 12))
    dtext(6, PY + 18, c2, fit(l2, DWIDTH - 12))
    foot(foot_t)


def ask(tit, un, ini=""):
    """Caixa para escrever um valor. Devolve float ou None (EXIT)."""
    s = ini
    while True:
        drect_border(30, 60, DWIDTH - 31, 150, C_WHITE, 2, AZUL)
        drect(32, 62, DWIDTH - 33, 80, AZUL)
        dtext(38, 66, C_WHITE, fit(tit, DWIDTH - 80))
        drect_border(40, 92, 300, 110, C_WHITE, 1, AZUL)
        dtext(44, 96, C_BLACK, (s + "_")[-30:])
        dtext(306, 96, CINZAE, un)
        dtext(38, 124, CINZAE, "F1k F2M F3m F4u F5n F6p  EXE ok")
        dupdate()
        k, sh = key()
        d = keycode_digit(k)
        if k == KEY_EXIT:
            return None
        if k == KEY_EXE:
            try:
                return val(s)
            except Exception:
                s = ""
        elif k == KEY_DEL:
            s = s[:-1]
        elif k == KEY_ACON:
            s = ""
        elif d >= 0:
            s = s + str(d)
        elif k in _PRE and _PRE[k] is not None:
            s = s + _PRE[k]
        elif k in _CH:
            s = s + _CH[k]


def move(p, k, sh=False):
    c, l = p
    st = 4 if sh else 1
    if k == KEY_LEFT:
        c = max(0, c - st)
    elif k == KEY_RIGHT:
        c = min(MAXC, c + st)
    elif k == KEY_UP:
        l = max(0, l - st)
    elif k == KEY_DOWN:
        l = min(MAXR, l + st)
    return (c, l)


def fix(seg):
    c, l, o = seg
    if o == "h" and c >= MAXC:
        c = MAXC - 1
    if o == "v" and l >= MAXR:
        l = MAXR - 1
    return (c, l, o)


def step(cur, k, sh):
    """Move/roda o cursor de segmento e faz a janela acompanhar."""
    if k == KEY_OPTN:
        cur = fix((cur[0], cur[1], "v" if cur[2] == "h" else "h"))
    else:
        p = move((cur[0], cur[1]), k, sh)
        cur = fix((p[0], p[1], cur[2]))
    a, b = S.ends(cur)
    follow(b)
    follow(a)
    return cur


NOMES = {"R": "Resistencia", "V": "Fonte de tensao", "I": "Fonte de corrente", "W": "Fio"}
UN = {"R": "Ohm", "V": "V", "I": "A", "W": ""}


def describe(el):
    s = NOMES[el["k"]]
    if el["k"] != "W":
        s = s + " " + eng(el["v"], UN[el["k"]])
    return s


def pick_point(c, msg, gnd=None):
    p = (VIEW[0], VIEW[1])
    while True:
        draw_grid(c, pick=p, gnd=gnd)
        panel(msg, "", "setas mover  SHIFT+seta x4  EXE escolher  EXIT")
        dupdate()
        k, sh = key()
        if k == KEY_EXE:
            return p
        if k == KEY_EXIT:
            return None
        p = move(p, k, sh)
        follow(p)


def pick_seg(c, msg, gnd=None, start=None):
    cur = start or (VIEW[0], VIEW[1], "h")
    while True:
        draw_grid(c, cur=cur, gnd=gnd)
        el = c.get(cur)
        panel(msg, describe(el) if el else "(vazio)", "setas  OPTN rodar  EXE escolher  EXIT")
        dupdate()
        k, sh = key()
        if k == KEY_EXE and el and el["k"] != "W":
            return cur
        if k == KEY_EXIT:
            return None
        cur = step(cur, k, sh)


# ------------------------------------------------------------ analises
def seta(seg, i):
    """Sentido real da corrente num componente, em palavras."""
    if seg[2] == "h":
        return "para a direita" if i >= 0 else "para a esquerda"
    return "para baixo" if i >= 0 else "para cima"


def inspect_lines(c, s, cur):
    el = c.get(cur)
    nm = s["map"]
    if el and el["k"] != "W":
        i, u, p = s["I"][cur], s["U"][cur], s["P"][cur]
        l1 = describe(el) + ":  I = %s %s" % (eng(abs(i), "A"), seta(cur, i))
        l2 = "U = %s    P = %s %s" % (eng(abs(u), "V"), eng(abs(p), "W"), "(absorve)" if p >= 0 else "(FORNECE)")
        return l1, l2
    a, b = S.ends(cur)
    for q in (a, b):
        if q in nm:
            k = nm[q]
            l1 = ("Fio - no %d" % k) if el else ("Ponto x%d y%d - no %d" % (q[0], q[1], k))
            return l1, "Tensao do no: %s (massa = 0 V)" % eng(s["V"][k], "V")
    return "(nada aqui)", "Move o cursor para um componente ou fio."


def results(c, gnd):
    s = S.solve(c, gnd)
    if s is None:
        return None, ["!Nao consigo resolver este circuito.",
                      "Causas comuns:", "- parte do circuito solta (sem ligacao a massa);",
                      "- fontes de tensao em paralelo ou malha so de fontes;",
                      "- fonte de corrente sem caminho fechado;", "- resistencia de 0 Ohm."]
    return s, None


def table_pages(c, s):
    nm = s["map"]
    P = []
    L = []
    for k in range(1, s["n"] + 1):
        L.append("=No %d:  V = %s" % (k, eng(s["V"][k], "V")))
    L.append("Massa (no 0) = 0 V.")
    P.append(("Tensoes dos nos", None, "\n".join(L)))
    for seg in sorted(c.keys()):
        el = c[seg]
        if el["k"] == "W":
            continue
        p1, p2 = S.ends(seg)
        i, u, p = s["I"][seg], s["U"][seg], s["P"][seg]
        L = ["Entre o no %d e o no %d  (x%d y%d)" % (nm[p1], nm[p2], seg[0], seg[1]),
             "=Corrente: %s" % eng(abs(i), "A"), "  sentido: " + seta(seg, i),
             "=Tensao: %s" % eng(abs(u), "V"),
             "=Potencia: %s" % eng(abs(p), "W"),
             ("  absorve energia (recetor)" if p >= 0 else "!  FORNECE energia (gerador)")]
        P.append((describe(el), None, "\n".join(L)))
    return P


def a_inspect(c, gnd, cur):
    s, err = results(c, gnd)
    if s is None:
        pages("Analise", [("Nao foi possivel resolver", None, "\n".join(err))])
        return cur
    while True:
        draw_grid(c, cur=cur, res=s, gnd=gnd, tit="Resultados")
        l1, l2 = inspect_lines(c, s, cur)
        panel(l1, l2, "setas ver  OPTN rodar  EXE tabela  EXIT editar", AZUL, C_BLACK)
        dupdate()
        k, sh = key()
        if k == KEY_EXIT:
            return cur
        if k == KEY_EXE:
            pages("Resultados", table_pages(c, s))
        else:
            cur = step(cur, k, sh)


def a_equations(c, gnd):
    L = S.kcl_lines(c, gnd)
    s, err = results(c, gnd)
    if s:
        L += ["", "Solucao:"] + ["=V%d = %s" % (k, eng(s["V"][k], "V")) for k in range(1, s["n"] + 1)]
    else:
        L += [""] + err
    pages("Metodo dos nos", [("Equacoes do metodo dos nos", None, "\n".join(L))])


def a_thevenin(c, gnd):
    pa = pick_point(c, "Terminal A (+) do equivalente?", gnd)
    if pa is None:
        return
    pb = pick_point(c, "Terminal B?", gnd)
    if pb is None:
        return
    r = S.thevenin(c, pa, pb, gnd)
    if r is None:
        pages("Thevenin", [("Erro", None, "!Nao consegui calcular (pontos soltos ou circuito singular).")])
        return
    vth, rth = r
    P = [("1) Vth - tensao em aberto", None,
          "Tensao entre A e B sem nada ligado (carga retirada).\n=Vth = " + eng(vth, "V")),
         ("2) Rth - fontes anuladas", None,
          "Anula as fontes:\nfonte de tensao -> curto-circuito\nfonte de corrente -> circuito aberto\n"
          "R vista de A-B (calculada com 1 A de teste em A):\n=Rth = " + eng(rth, "Ohm"))]
    if abs(rth) > 1e-12:
        P.append(("3) Norton e potencia maxima", None,
                  "=IN = Vth / Rth = %s\nPotencia maxima numa carga:\n=RL = Rth = %s\n=Pmax = Vth^2/(4Rth) = %s"
                  % (eng(vth / rth, "A"), eng(rth, "Ohm"), eng(vth * vth / (4 * rth), "W"))))
    pages("Thevenin", P)


def a_need(c, gnd):
    seg = pick_seg(c, "Componente a ajustar? (EXE)", gnd)
    if seg is None:
        return
    j = menu("O que queres obter?", ["Tensao num ponto (em relacao a massa)",
                                     "Corrente num componente", "Potencia num componente"])
    if j < 0:
        return
    if j == 0:
        p = pick_point(c, "Em que ponto?", gnd)
        if p is None:
            return
        what, un = ("V", p), "V"
    else:
        t = pick_seg(c, "Em que componente? (EXE)", gnd, seg)
        if t is None:
            return
        what, un = (("I", t), "A") if j == 1 else (("P", t), "W")
    alvo = ask("Valor que queres obter", un)
    if alvo is None:
        return
    v = S.need(c, seg, what, alvo, gnd)
    el = c[seg]
    unv = UN[el["k"]]
    if v is None:
        L = ["!Nao encontrei nenhum valor positivo que de " + eng(alvo, un) + ".",
             "Experimenta outro componente ou outro objetivo."]
    else:
        c2 = dict(c)
        e = dict(el)
        e["v"] = v
        c2[seg] = e
        s = S.solve(c2, gnd)
        L = ["Para obter " + eng(alvo, un) + ":", "=" + NOMES[el["k"]] + " = " + eng(v, unv),
             "(antes: " + eng(el["v"], unv) + ")", "",
             "Verificacao com o novo valor: " + eng(S.measure(s, what), un)]
        if yes_no("Aplicar o novo valor ao circuito?"):
            c[seg] = e
    pages("Que valor preciso?", [("Resultado", None, "\n".join(L))])


def yes_no(q):
    return menu(q, ["Sim", "Nao"]) == 0


# ------------------------------------------------------------ ficheiros
def save(c, gnd):
    j = menu("Guardar em", ["Circuito 1", "Circuito 2", "Circuito 3", "Circuito 4", "Circuito 5"])
    if j < 0:
        return
    data = [(seg[0], seg[1], seg[2], el["k"], el["v"], el["d"]) for seg, el in c.items()]
    try:
        f = open("cesim%d.txt" % (j + 1), "w")
        f.write(repr([data, gnd]))
        f.close()
        msg = "Guardado em cesim%d.txt" % (j + 1)
    except Exception as e:
        msg = "!Nao consegui guardar: " + str(e)
    pages("Guardar", [("Guardar", None, msg)])


def load():
    j = menu("Abrir", ["Circuito 1", "Circuito 2", "Circuito 3", "Circuito 4", "Circuito 5"])
    if j < 0:
        return None
    try:
        f = open("cesim%d.txt" % (j + 1), "r")
        data, gnd = eval(f.read())
        f.close()
        return {(a, b, o): {"k": k, "v": v, "d": d} for a, b, o, k, v, d in data}, gnd
    except Exception:
        pages("Abrir", [("Abrir", None, "!Nao existe (ou nao consegui ler) esse circuito.")])
        return None


AJUDA = [
    ("Mover", None, "Setas: mover o cursor laranja.\nSHIFT + seta: saltar 4 casas.\n"
     "A janela acompanha o cursor: a grelha tem 100 x 100 casas.\n"
     "Setas laranja nas bordas (< > ^ v) = ha componentes fora da vista.\n"
     "O titulo mostra a posicao (x, y)."),
    ("Rodar", None, "OPTN: roda o cursor entre horizontal e vertical.\n"
     "O cursor vai do ponto atual para a DIREITA (horizontal) ou para BAIXO (vertical)."),
    ("Componentes", None, "F1 resistencia\nF2 fonte de tensao\nF3 fonte de corrente\nF4 fio\n"
     "DEL apagar\nEXE mudar o valor\nF5 inverter a fonte (+ ou seta)"),
    ("Valores", None, "Escreve o numero e usa F1..F6 para o prefixo:\n"
     "F1 k  F2 M  F3 m  F4 u (micro)  F5 n  F6 p\nEx: 4.7 F1 = 4.7 kOhm"),
    ("Ligar", None, "Liga tudo com fios (F4). Pontos ligados por fios sao o mesmo no.\n"
     "A massa (0 V) e o ponto mais em baixo a esquerda; muda em F6 > Escolher a massa."),
    ("Resultados", None, "F6 > Ver resultados: as tensoes aparecem no esquema e,\n"
     "ao passar o cursor por um componente, o painel mostra a corrente (com o sentido),\n"
     "a tensao e a potencia. EXE abre a tabela, um componente por pagina."),
]


def main():
    c = {}
    gnd = None
    VIEW[0], VIEW[1] = 0, 0
    cur = (0, 0, "h")
    while True:
        draw_grid(c, cur=cur, gnd=gnd)
        el = c.get(cur)
        panel(describe(el) if el else "Vazio. F1 R  F2 V  F3 I  F4 fio",
              "OPTN roda (agora: %s)  F6 menu" % ("horizontal" if cur[2] == "h" else "vertical"),
              "F1R F2V F3I F4fio DEL EXEvalor F5inv F6menu")
        dupdate()
        k, sh = key()
        un = {KEY_F1: ("R", "Resistencia", "Ohm"), KEY_F2: ("V", "Fonte de tensao", "V"),
              KEY_F3: ("I", "Fonte de corrente", "A")}
        if k in un:
            kind, nome, u = un[k]
            v = ask(nome, u)
            if v is not None and (kind != "R" or v > 0):
                c[cur] = {"k": kind, "v": v, "d": -1 if (kind != "R" and cur[2] == "v") else 1}
        elif k == KEY_F4:
            c[cur] = {"k": "W", "v": 0, "d": 1}
        elif k == KEY_DEL:
            c.pop(cur, None)
        elif k == KEY_F5 and el and el["k"] in ("V", "I"):
            el["d"] = -el["d"]
        elif k == KEY_EXE and el and el["k"] != "W":
            v = ask("Novo valor", UN[el["k"]], short(el["v"]))
            if v is not None and (el["k"] != "R" or v > 0):
                el["v"] = v
        elif k in (KEY_LEFT, KEY_RIGHT, KEY_UP, KEY_DOWN, KEY_OPTN):
            cur = step(cur, k, sh)
        elif k == KEY_F6:
            j = menu("Simulador", ["Ver resultados (no esquema)", "Equacoes do metodo dos nos",
                                   "Thevenin / Norton entre 2 pontos", "Que valor preciso?",
                                   "Escolher a massa (0 V)", "Ir para o inicio (x0 y0)", "Guardar circuito",
                                   "Abrir circuito", "Novo circuito (apagar tudo)", "Ajuda"])
            if j == 0:
                cur = a_inspect(c, gnd, cur)
            elif j == 1:
                a_equations(c, gnd)
            elif j == 2:
                a_thevenin(c, gnd)
            elif j == 3:
                a_need(c, gnd)
            elif j == 4:
                p = pick_point(c, "Onde fica a massa (0 V)?", gnd)
                if p is not None:
                    gnd = p
            elif j == 5:
                VIEW[0], VIEW[1] = 0, 0
                cur = (0, 0, "h")
            elif j == 6:
                save(c, gnd)
            elif j == 7:
                r = load()
                if r:
                    c, gnd = r
                    VIEW[0], VIEW[1] = 0, 0
            elif j == 8:
                if yes_no("Apagar o circuito todo?"):
                    c, gnd = {}, None
            elif j == 9:
                pages("Ajuda", AJUDA)
        elif k == KEY_EXIT:
            if not c or yes_no("Sair do simulador?"):
                return


if __name__ == "__main__":
    main()
