# mal: interface com setas (base da app de Circuitos) para o PythonExtra (fx-CG50, 396x224).
# Menus, paginas (desenho + texto) e formularios de calculo.
from gint import *

CW = 9    # largura maxima de um caractere (px): PXTESTE deu M=9, 0=8, i=5 (fonte proporcional)
LH = 14   # altura de uma linha de texto (px)
TOP = 20  # altura da barra de titulo
BOT = 16  # altura da barra de ajuda

AZUL = C_RGB(3, 10, 22)
AZULC = C_RGB(22, 26, 31)
CINZA = C_RGB(26, 26, 26)
CINZAE = C_RGB(12, 12, 12)
VERM = C_RGB(26, 4, 4)
VERDE = C_RGB(2, 18, 6)
LAR = C_RGB(31, 20, 4)


# Largura (px) de cada caractere ASCII 32..126 na fonte do PythonExtra,
# medida numa fx-CG50 real com PXFONT.py.
_FW = (6, 3, 7, 8, 9, 7, 9, 4, 5, 5, 9, 9, 4, 8, 3, 6, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 3, 4, 6, 8, 6, 7,
       9, 8, 8, 8, 8, 8, 8, 8, 8, 7, 8, 8, 8, 9, 8, 9, 8, 9, 8, 8, 9, 8, 9, 9, 9, 9, 7, 5, 6, 5, 8,
       8, 5, 8, 8, 8, 9, 9, 8, 8, 8, 5, 7, 8, 5, 9, 8, 9, 8, 8, 9, 8, 9, 8, 9, 9, 8, 8, 7, 5, 3, 5, 8)


def tw(s):
    """Largura em px do texto s, como a calculadora o desenha."""
    w = 0
    for ch in s:
        o = ord(ch) - 32
        w = w + (_FW[o] if 0 <= o < 95 else 9)
    return w


def fit(s, px):
    """Corta s para caber em px pixeis."""
    while s and tw(s) > px:
        s = s[:-1]
    return s


def wrap(t, n):
    """Parte o texto em linhas. n = numero maximo de caracteres (compatibilidade);
    a largura real usada e n*CW pixeis, medida com a tabela da fonte."""
    maxw = n * CW
    out = []
    for para in t.split("\n"):
        line = ""
        for w in para.split(" "):
            while tw(w) > maxw:
                if line:
                    out.append(line)
                    line = ""
                k = len(fit(w, maxw)) or 1
                out.append(w[:k])
                w = w[k:]
            if not line:
                line = w
            elif tw(line + " " + w) <= maxw:
                line = line + " " + w
            else:
                out.append(line)
                line = w
        out.append(line)
    return out


def wrap_styled(t, n):
    """Como wrap, mas devolve (texto, estilo). O estilo vem do 1o caractere de
    cada linha original ('=' formula, '!' aviso) e passa para as continuacoes."""
    out = []
    for para in t.split("\n"):
        st = ""
        if para[:1] in ("=", "!"):
            st, para = para[0], para[1:]
        for s in wrap(para, n):
            out.append((s, st))
    return out


def head(t, info=""):
    drect(0, 0, DWIDTH - 1, TOP - 1, AZUL)
    dtext(6, 5, C_WHITE, fit(t, DWIDTH - 60))
    if info:
        dtext(DWIDTH - 6 - tw(info), 5, AZULC, info)


def foot(t):
    drect(0, DHEIGHT - BOT, DWIDTH - 1, DHEIGHT - 1, CINZA)
    dtext(6, DHEIGHT - BOT + 3, CINZAE, t[:48])


def key():
    ev = getkey()
    return ev.key, ev.shift


# ---------------------------------------------------------------- menu
def menu(tit, ops, sel=0):
    """Lista com setas. Devolve o indice escolhido ou -1 (EXIT)."""
    n = len(ops)
    vis = (DHEIGHT - TOP - BOT - 4) // 18
    top = 0
    while True:
        if sel < top:
            top = sel
        if sel >= top + vis:
            top = sel - vis + 1
        dclear(C_WHITE)
        head(tit, "%d/%d" % (sel + 1, n))
        for i in range(top, min(n, top + vis)):
            y = TOP + 4 + (i - top) * 18
            if i == sel:
                drect(2, y - 2, DWIDTH - 3, y + 14, AZULC)
                drect(2, y - 2, 5, y + 14, AZUL)
            dtext(12, y + 1, C_BLACK, ops[i][:46])
        if top > 0:
            dtext(DWIDTH - 14, TOP + 2, CINZAE, "^")
        if top + vis < n:
            dtext(DWIDTH - 14, DHEIGHT - BOT - 14, CINZAE, "v")
        foot("^v mover   EXE abrir   EXIT voltar")
        dupdate()
        k, sh = key()
        if k == KEY_UP:
            sel = 0 if sh else (sel - 1) % n
        elif k == KEY_DOWN:
            sel = n - 1 if sh else (sel + 1) % n
        elif k in (KEY_EXE, KEY_RIGHT):
            return sel
        elif k in (KEY_EXIT, KEY_LEFT):
            return -1
        else:
            d = keycode_digit(k)
            if 1 <= d <= n:
                return d - 1


# ---------------------------------------------------------------- paginas
def pages(tit, P, i=0):
    """P: lista de (titulo, desenho, texto). desenho(x, y, w, h) ou None.
    <- -> muda de pagina, ^ v desloca o texto, EXIT volta."""
    off = 0
    cache_i, L = -1, None
    while True:
        t, draw, txt = P[i]
        dclear(C_WHITE)
        head(t, "%d/%d" % (i + 1, len(P)))
        y = TOP + 4
        if draw:
            h = draw_h(draw)
            draw(0, y, DWIDTH, h)
            y = y + h + 2
            dline(8, y, DWIDTH - 9, y, CINZA)
            y = y + 4
        if cache_i != i:                    # partir o texto so quando muda de pagina
            L = wrap_styled(txt, (DWIDTH - 12) // CW)
            cache_i = i
        rows = (DHEIGHT - BOT - y) // LH
        off = max(0, min(off, len(L) - rows))
        for j in range(off, min(len(L), off + rows)):
            s, st = L[j]
            col = C_BLACK
            if st == "=":                   # linha de formula: destacada
                drect(4, y - 1, DWIDTH - 5, y + LH - 2, AZULC)
                col = AZUL
            elif st == "!":                 # aviso
                col = VERM
            dtext(8, y, col, s)
            y = y + LH
        more = "  ^v texto" if len(L) > rows else ""
        foot("<- -> paginas" + more + "   EXIT voltar")
        dupdate()
        k, sh = key()
        if k == KEY_RIGHT and i < len(P) - 1:
            i, off = i + 1, 0
        elif k == KEY_LEFT and i > 0:
            i, off = i - 1, 0
        elif k == KEY_DOWN:
            off = off + (rows if sh else 1)
        elif k == KEY_UP:
            off = max(0, off - (rows if sh else 1))
        elif k in (KEY_EXIT, KEY_EXE):
            return


def draw_h(draw):
    return getattr(draw, "h", 96)


class _Desenho:
    # O MicroPython nao deixa por atributos em funcoes (f.h = ...), por isso
    # o desenho e um objeto chamavel que guarda a sua altura.
    def __init__(self, f, h):
        self.f = f
        self.h = h

    def __call__(self, x, y, w, hh):
        self.f(x, y, w, hh)


def sized(h):
    """Decorador: diz a altura (px) que um desenho ocupa."""
    def deco(f):
        return _Desenho(f, h)
    return deco


def problems(tit, PR):
    """PR: lista de (titulo, desenho, enunciado, metodo, resolucao).
    Cada problema abre em 3 paginas: Enunciado (com o circuito), Metodo, Resolucao."""
    while True:
        j = menu(tit, [p[0] for p in PR])
        if j < 0:
            return
        t, d, e, m, r = PR[j]
        pages(t, [("Enunciado - " + t, d, e), ("Metodo - o que usar e porque", None, m),
                  ("Resolucao", None, r)])


_CTX = [None, None, ""]   # (teoria do capitulo, ajudas, calculadora aberta) para a F6


def chapter(tit, TEO, PR, CALC, AJ=None):
    """Menu padrao de um capitulo. AJ: {nome da calculadora: (indices da teoria, passos)}
    para a ajuda da F6 (sem entrada: teoria escolhida pelas palavras do nome)."""
    ops, act = [], []
    if TEO:
        ops.append("Teoria (uma ideia por pagina)")
        act.append(0)
    if PR:
        ops.append("Problemas resolvidos")
        act.append(1)
    if CALC:
        ops.append("Calculadoras com passos")
        act.append(2)
    while True:
        k = menu(tit, ops)
        if k < 0:
            return
        a = act[k]
        if a == 0:
            j = menu("Teoria", [t[0] for t in TEO])
            if j >= 0:
                pages("Teoria", TEO, j)
        elif a == 1:
            problems("Problemas", PR)
        else:
            while True:
                j = menu("Calculadoras", [c[0] for c in CALC])
                if j < 0:
                    break
                _CTX[0], _CTX[1], _CTX[2] = TEO, AJ, CALC[j][0]
                CALC[j][1]()
                _CTX[2] = ""


# ---------------------------------------------------------------- numeros
_FK = (KEY_F1, KEY_F2, KEY_F3, KEY_F4, KEY_F5, KEY_F6)
_PRE = {}
_FL = []
FB = 15        # altura da barra das teclas F1-F6 nas calculadoras


def teclas(t):
    """Escolhe o que F1..F6 fazem nas calculadoras: 6 pares (rotulo, texto).
    texto None = abre a ajuda da calculadora (teoria + como usar).
    Rotulos com pi, sqrt, ^2 ou mu aparecem como simbolos.
    Cada app chama isto no arranque (o mal.py e o mesmo em todas as apps)."""
    _PRE.clear()
    del _FL[:]
    for i in range(6):
        _PRE[_FK[i]] = t[i][1]
        _FL.append(t[i][0])


teclas((("k", "k"), ("M", "M"), ("m", "m"), ("mu", "u"), ("n", "n"), ("Teoria", None)))


# Simbolos desenhados a mao (a fonte do PythonExtra so tem ASCII): (texto, largura px)
_SIM = (("sqrt", 10), ("pi", 9), ("^2", 5), ("mu", 8))


def _sim(n, x, y, c):
    if n == "pi":
        dline(x, y + 3, x + 7, y + 3, c)
        dline(x + 2, y + 3, x + 1, y + 9, c)
        dline(x + 5, y + 3, x + 5, y + 8, c)
        dpixel(x + 6, y + 9, c)
    elif n == "sqrt":
        dline(x, y + 6, x + 1, y + 6, c)
        dline(x + 1, y + 6, x + 3, y + 10, c)
        dline(x + 3, y + 10, x + 6, y, c)
        dline(x + 6, y, x + 9, y, c)
    elif n == "^2":
        dline(x, y, x + 3, y, c)
        dline(x + 3, y, x + 3, y + 2, c)
        dline(x + 3, y + 2, x, y + 4, c)
        dline(x, y + 4, x + 3, y + 4, c)
    else:   # mu
        dline(x + 1, y + 3, x + 1, y + 11, c)
        dline(x + 5, y + 3, x + 5, y + 9, c)
        dline(x + 2, y + 9, x + 4, y + 9, c)
        dpixel(x + 6, y + 9, c)


def _partes(s):
    """Parte s em pedacos de texto e simbolos: [(texto, None) ou (nome, largura)]."""
    out, t, i = [], "", 0
    while i < len(s):
        for n, w in _SIM:
            if s.startswith(n, i):
                if t:
                    out.append((t, None))
                    t = ""
                out.append((n, w))
                i = i + len(n)
                break
        else:
            t = t + s[i]
            i = i + 1
    if t:
        out.append((t, None))
    return out


def tws(s):
    """Largura de s com simbolos."""
    return sum((tw(t) if w is None else w) for t, w in _partes(s))


def dtexts(x, y, c, s):
    """Como dtext, mas pi, sqrt, ^2 e mu aparecem como simbolos."""
    for t, w in _partes(s):
        if w is None:
            dtext(x, y, c, t)
            x = x + tw(t)
        else:
            _sim(t, x, y, c)
            x = x + w


def fbar(y):
    """Barra com o que faz cada tecla F1..F6 (como nos menus da Casio)."""
    w = DWIDTH // 6
    for i in range(6):
        x = i * w
        drect(x + 1, y, x + w - 2, y + FB - 2, AZUL)
        dtexts(x + (w - tws(_FL[i])) // 2, y + 1, C_WHITE, _FL[i])


def junta(s, t):
    """Acrescenta o texto de uma tecla F ao campo s, com * quando e preciso (2pi -> 2*pi)."""
    if t[0] == "*" and not s:
        return s
    if t not in _N and t[0].isalpha() and s and (s[-1] in "0123456789.)t" or s[-2:] == "pi"):
        t = "*" + t
    return s + t


_CH = {KEY_DOT: ".", KEY_EXP: "e", KEY_NEG: "-", KEY_SUB: "-", KEY_ADD: "+",
       KEY_MUL: "*", KEY_DIV: "/", KEY_LEFTP: "(", KEY_RIGHTP: ")", KEY_POWER: "^",
       KEY_XOT: "t", KEY_SIN: "sin(", KEY_COS: "cos(", KEY_TAN: "tan(", KEY_SQUARE: "^2", KEY_COMMA: ","}
_N = {"k": 1e3, "M": 1e6, "G": 1e9, "m": 1e-3, "u": 1e-6, "n": 1e-9, "p": 1e-12}


def val(s):
    """'4.7k' -> 4700 ; '1/(1/2+1/3)' ; '2^3' ; '10u' ; '3e-3'."""
    s = s.strip().replace("^", "**")
    o = ""
    for i in range(len(s)):
        c = s[i]
        if c in _N and i > 0 and (s[i - 1].isdigit() or s[i - 1] == "."):
            o = o + "*" + c
        else:
            o = o + c
    o = o + ")" * max(0, o.count("(") - o.count(")"))   # sqrt(9 -> sqrt(9)
    from math import pi, sqrt
    g = dict(_N)
    g["pi"] = pi
    g["sqrt"] = sqrt
    try:
        return float(eval(o, g))
    except SyntaxError:
        return float(o)


_P3 = {-12: "p", -9: "n", -6: "u", -3: "m", 0: "", 3: "k", 6: "M", 9: "G"}


def eng(x, u=""):
    # Sem log10 (nao existe no math do PythonExtra): escala por milhares.
    if x == 0:
        return "0 " + u
    if x != x or abs(x) == float("inf"):
        return str(x)
    a = abs(x)
    e = 0
    while a >= 1000 and e < 9:
        a = a / 1000
        e = e + 3
    while a < 1 and e > -12:
        a = a * 1000
        e = e - 3
    m = x / 10 ** e
    s = "%.4g" % m
    if abs(float(s)) >= 1000 and e < 9:   # arredondamento: 999.96 -> 1000 -> 1 k
        e = e + 3
        s = "%.4g" % (x / 10 ** e)
    return s + " " + _P3[e] + u


def rad(g):
    return g * 3.141592653589793 / 180


def deg(r):
    return r * 180 / 3.141592653589793


def rpm(n):
    return n * 3.141592653589793 / 30


def f4(x):
    return "%.4g" % x


# ---------------------------------------------------------------- enunciados
EXL = 3        # linhas de enunciado visiveis na caixa do topo
AMAR = C_RGB(31, 30, 24)


def ex_pr(PR, i, vals=None):
    """Exemplo tirado do problema PR[i]: (titulo, enunciado, valores p/ OPTN)."""
    return (PR[i][0], PR[i][2], vals)


def exbox(y, ex, ei, eoff, shift=False):
    """Caixa amarela com o enunciado do exercicio ex[ei] a partir da linha eoff.
    shift=True quando a troca de exercicio e SHIFT+<- -> (ex.: grelhas de matriz).
    Devolve (y por baixo da caixa, numero de linhas do enunciado)."""
    t, txt, vals = ex[ei]
    L = wrap_styled(txt, (DWIDTH - 16) // CW)
    h = 14 + EXL * 12 + 4
    drect_border(2, y, DWIDTH - 3, y + h, AMAR, 1, LAR)
    nav = ""
    if len(ex) > 1:
        nav = ("SHIFT <- %d/%d ->" if shift else "<- %d/%d ->") % (ei + 1, len(ex))
    dtext(6, y + 2, LAR, fit("Usar em: " + t, DWIDTH - 20 - tw(nav)))
    if nav:
        dtext(DWIDTH - 8 - tw(nav), y + 2, LAR, nav)
    for j in range(EXL):
        if eoff + j < len(L):
            dtext(6, y + 15 + j * 12, C_BLACK, L[eoff + j][0])
    if len(L) > EXL:
        dtext(DWIDTH - 12, y + h - 12, LAR, "v" if eoff + EXL < len(L) else "^")
    return y + h + 3, len(L)


# ---------------------------------------------------------------- formularios
def form(tit, campos, fn, draw=None, ex=None, txt=(), ini=None):
    """campos: lista de (nome, unidade, ajuda). O utilizador preenche com o
    teclado; campos vazios = incognita (se fn o aceitar).
    fn(valores) -> lista de linhas com os passos (ou levanta ValueError).
    ex: lista de exercicios onde esta calculadora se usa, cada um
    (titulo, enunciado, valores_ou_None) - ver ex_pr(). Aparecem no topo:
    <- -> muda de exercicio, SHIFT+^v le o enunciado, OPTN preenche os dados.
    txt: indices dos campos passados a fn como texto (ex.: expressoes em t).
    ini: valores iniciais (texto). fn None: EXE devolve a lista de valores, EXIT None."""
    v = list(ini) if ini else [""] * len(campos)
    sel = 0
    ei, eoff, top = 0, 0, 0
    nl = 0
    while True:
        dclear(C_WHITE)
        head(tit)
        y = TOP + 3
        if ex:
            y, nl = exbox(y, ex, ei, eoff)
        rows_free = (DHEIGHT - BOT - FB - 14 - y) // 18
        if draw and draw_h(draw) + 2 + 18 * min(len(campos), 3) <= DHEIGHT - BOT - FB - 14 - y:
            h = draw_h(draw)
            draw(0, y, DWIDTH, h)
            y = y + h + 2
            rows_free = (DHEIGHT - BOT - FB - 14 - y) // 18
        rows = max(1, min(len(campos), rows_free))
        if sel < top:
            top = sel
        if sel >= top + rows:
            top = sel - rows + 1
        for i in range(top, min(len(campos), top + rows)):
            nome, un, aj = campos[i]
            yy = y + (i - top) * 18 + 2
            if i == sel:
                drect(2, yy - 2, DWIDTH - 3, yy + 14, AZULC)
            dtext(8, yy + 1, C_BLACK, fit(nome, 110))
            drect_border(120, yy - 1, 300, yy + 13, C_WHITE, 1, AZUL if i == sel else CINZA)
            t = v[i] + ("_" if i == sel else "")
            while tws(t) > 172:
                t = t[1:]
            dtexts(124, yy + 1, C_BLACK, t)
            dtext(306, yy + 1, CINZAE, un)
        if top > 0:
            dtext(DWIDTH - 10, y, CINZAE, "^")
        if top + rows < len(campos):
            dtext(DWIDTH - 10, y + rows * 18 - 10, CINZAE, "v")
        yh = y + rows * 18 + 3
        if sel < len(campos) and campos[sel][2] and yh < DHEIGHT - BOT - FB - 11:
            dtext(8, yh, CINZAE, fit(campos[sel][2], DWIDTH - 16))
        fbar(DHEIGHT - BOT - FB)
        if ex:
            foot("^v campo  <-> exerc.  OPTN dados  EXE calc")
        else:
            foot("^v campo  F1-F5 atalhos  F6 teoria  EXE calc")
        dupdate()
        k, sh = key()
        d = keycode_digit(k)
        if k == KEY_EXIT:
            return
        elif ex and k == KEY_UP and sh:
            eoff = max(0, eoff - 1)
        elif ex and k == KEY_DOWN and sh:
            eoff = min(max(0, nl - EXL), eoff + 1)
        elif ex and k == KEY_LEFT:
            ei, eoff = (ei - 1) % len(ex), 0
        elif ex and k == KEY_RIGHT:
            ei, eoff = (ei + 1) % len(ex), 0
        elif ex and k == KEY_OPTN and ex[ei][2]:
            vals = ex[ei][2]
            v = [(vals[i] if i < len(vals) else "") for i in range(len(campos))]
        elif k == KEY_UP:
            sel = (sel - 1) % len(campos)
        elif k == KEY_DOWN:
            sel = (sel + 1) % len(campos)
        elif k == KEY_DEL:
            v[sel] = v[sel][:-1]
        elif k == KEY_ACON:
            v[sel] = ""
        elif d >= 0:
            v[sel] = (v[sel] if v[sel] != "0" else "") + str(d)
        elif k in _PRE and _PRE[k] is None:
            ajuda(tit, campos, ex)
        elif k in _PRE:
            v[sel] = junta(v[sel], _PRE[k])
        elif k in _CH:
            v[sel] = v[sel] + _CH[k]
        elif k == KEY_EXE:
            try:
                x = [(v[i] if i in txt else (val(v[i]) if v[i].strip() else None)) for i in range(len(v))]
                if fn is None:
                    return x
                L = fn(x)
            except ZeroDivisionError:
                L = ["!Divisao por zero: verifica os valores."]
            except Exception as e:
                L = ["!Dados invalidos ou em falta.", str(e)]
            pages(tit, [("Resultado com passos", None, "\n".join(L))])


# ---------------------------------------------------------------- ajuda (F6)
_NAO = ("com", "para", "dos", "das", "pelo", "pela", "uma", "vazio", "por", "entre", "num", "numa")


def _palavras(t):
    o, w = [], ""
    for ch in (t + " ").lower():
        if ch.isalpha():
            w = w + ch
        else:
            if len(w) >= 3 and w not in _NAO:
                o.append(w[:6])
            w = ""
    return o


def _teoria_de(TEO, nome, tit):
    """Indices das paginas de teoria com mais palavras em comum com a calculadora."""
    q = _palavras(nome + " " + tit)
    best = []
    for i in range(len(TEO)):
        n = 0
        for w in _palavras(TEO[i][0]):
            if w in q:
                n = n + 1
        if n:
            best.append((-n, i))
    best.sort()
    return [i for n, i in best[:2]]


def como_usar(campos, ex):
    """Passos genericos a partir dos campos da calculadora."""
    L = ["1. Preenche os dados (^v muda de campo):" if campos else
         "1. Preenche a grelha (setas para mudar de casa)."]
    for nome, un, aj in campos:
        L.append("- " + nome + (" [" + un + "]" if un else "") + (": " + aj if aj else ""))
    n = 2
    if ex:
        L.append("%d. Ou escolhe um exercicio no topo (<- ->) e OPTN poe os dados." % n)
        n = n + 1
    L.append("%d. EXE calcula e mostra o resultado com os passos." % n)
    L.append("Pode escrever-se contas: 2pi, sqrt(9), 1/(1/2+1/3), 4.7k = 4700, 3e-3.")
    return "\n".join(L)


def ajuda(tit, campos, ex):
    """F6: como usar esta calculadora + as paginas de teoria do capitulo sobre ela."""
    TEO, AJ, nome = _CTX
    idx, passos = None, None
    if AJ and nome in AJ:
        idx, passos = AJ[nome]
    if idx is None and TEO:
        idx = _teoria_de(TEO, nome, tit)
    P = []
    if passos:
        P.append(("Passos - " + (nome or tit), None, passos))
    for i in (idx or ()):
        P.append(TEO[i])
    P.append(("Como usar esta calculadora", None, como_usar(campos, ex)))
    pages(tit, P)
