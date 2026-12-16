# simcore: logica do simulador de circuitos (sem ecra; testavel no PC).
#
# O circuito vive numa grelha de pontos (c, l). Cada componente ocupa um
# SEGMENTO entre dois pontos vizinhos: (c, l, "h") liga (c,l)-(c+1,l) e
# (c, l, "v") liga (c,l)-(c,l+1). Pontos ligados por fios formam um NO.
#
# Componentes: {"k": "R"|"V"|"I"|"W", "v": valor, "d": +1/-1}
#   V: d=+1 -> o + esta no 2o ponto (direita/baixo)
#   I: d=+1 -> a seta aponta para o 2o ponto


def ends(seg):
    c, l, o = seg
    return (c, l), ((c + 1, l) if o == "h" else (c, l + 1))


def find(par, p):
    while par[p] != p:
        par[p] = par[par[p]]
        p = par[p]
    return p


def nodes(circ, gnd=None):
    """Devolve (mapa ponto->no, numero de nos sem a referencia, ponto da referencia).
    A referencia (no 0) e o no de `gnd`, ou por defeito o ponto mais em baixo a esquerda."""
    par = {}
    for seg in circ:
        for p in ends(seg):
            par.setdefault(p, p)
    for seg, el in circ.items():
        if el["k"] == "W":
            a, b = ends(seg)
            ra, rb = find(par, a), find(par, b)
            if ra != rb:
                par[ra] = rb
    pts = sorted(par.keys(), key=lambda p: (-p[1], p[0]))
    if not pts:
        return {}, 0, None
    if gnd is None or gnd not in par:
        gnd = pts[0]
    root0 = find(par, gnd)
    ids = {root0: 0}
    for p in sorted(par.keys(), key=lambda p: (p[1], p[0])):
        r = find(par, p)
        if r not in ids:
            ids[r] = len(ids)
    return {p: ids[find(par, p)] for p in par}, len(ids) - 1, gnd


def netlist(circ, gnd=None):
    """Lista de elementos para o MNA: (t, a, b, x, y, seg) como no ce09:
    t=1 R=x (y=0); t=2 fonte I=x de a para b; t=3 fonte V com Va-Vb=x."""
    nm, n, g = nodes(circ, gnd)
    E = []
    for seg in sorted(circ.keys()):
        el = circ[seg]
        p1, p2 = ends(seg)
        a, b = nm[p1], nm[p2]
        k = el["k"]
        if k == "R":
            E.append((1, a, b, el["v"], 0.0, seg))
        elif k == "I":
            E.append((2, a, b, el["v"], 0.0, seg) if el["d"] > 0 else (2, b, a, el["v"], 0.0, seg))
        elif k == "V":
            # + no 2o ponto se d=+1: V(p2)-V(p1)=v
            E.append((3, b, a, el["v"], 0.0, seg) if el["d"] > 0 else (3, a, b, el["v"], 0.0, seg))
    return nm, n, E


def gauss(A, b):
    n = len(b)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    s = max([abs(x) for r in M for x in r[:n]] + [1e-300])
    for c in range(n):
        p = c
        for r in range(c + 1, n):
            if abs(M[r][c]) > abs(M[p][c]):
                p = r
        if abs(M[p][c]) < 1e-12 * s:
            return None
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c:
                f = M[r][c] / M[c][c]
                for k in range(c, n + 1):
                    M[r][k] -= f * M[c][k]
    return [M[i][n] / M[i][i] for i in range(n)]


def mna(n, E):
    m = n + len([e for e in E if e[0] == 3])
    A = [[0.0] * m for i in range(m)]
    z = [0.0] * m

    def put(p, q, v):
        if p and q:
            A[p - 1][q - 1] += v
    k = n
    for e in E:
        t, a, b, x, y = e[0], e[1], e[2], e[3], e[4]
        if t == 3:
            k += 1
            z[k - 1] = x
            put(a, k, 1)
            put(k, a, 1)
            put(b, k, -1)
            put(k, b, -1)
        else:
            g = 1.0 / x if t == 1 else 0
            i = g * y if t == 1 else -x
            put(a, a, g)
            put(b, b, g)
            put(a, b, -g)
            put(b, a, -g)
            if a:
                z[a - 1] += i
            if b:
                z[b - 1] -= i
    if m == 0:
        return []
    return gauss(A, z)


def solve(circ, gnd=None):
    """Resolve. Devolve dict com V (tensao de cada no), I/U/P por segmento, ou None."""
    nm, n, E = netlist(circ, gnd)
    if any(e[0] == 1 and e[3] == 0 for e in E):
        return None
    x = mna(n, E)
    if x is None:
        return None
    V = [0.0] + x[:n]
    I, U, P = {}, {}, {}
    k = n
    for e in E:
        t, a, b, val, seg = e[0], e[1], e[2], e[3], e[5]
        p1, p2 = ends(seg)
        u = V[nm[p2]] - V[nm[p1]]      # tensao do 2o ponto em relacao ao 1o
        if t == 3:
            i_ab = x[k]                  # corrente de a para b dentro da fonte (convencao MNA)
            k += 1
            # sentido p1->p2 dentro do componente
            i = i_ab if (a == nm[p1]) else -i_ab
        elif t == 2:
            i = val if a == nm[p1] else -val
        else:
            i = (V[nm[p1]] - V[nm[p2]]) / val
        I[seg] = i                       # corrente de p1 para p2 atraves do componente
        U[seg] = -u                      # queda de p1 para p2: V(p1)-V(p2)
        P[seg] = (-u) * i                # >0 absorve (convencao passiva)
    return {"V": V, "map": nm, "n": n, "I": I, "U": U, "P": P}


def thevenin(circ, pa, pb, gnd=None):
    """Equivalente de Thevenin visto dos pontos pa (+) e pb. Devolve (Vth, Rth) ou None."""
    s = solve(circ, gnd)
    if s is None:
        return None
    nm = s["map"]
    if pa not in nm or pb not in nm:
        return None
    vth = s["V"][nm[pa]] - s["V"][nm[pb]]
    dead = {}
    for seg, el in circ.items():
        e = dict(el)
        if e["k"] in ("V", "I"):
            e["v"] = 0.0              # V -> curto (0 V); I -> aberto (0 A)
        dead[seg] = e
    nmd, n, E = netlist(dead, gnd)
    E = E + [(2, nmd[pb], nmd[pa], 1.0, 0.0, None)]   # injeta 1 A em pa
    x = mna(n, E)
    if x is None:
        return None
    V = [0.0] + x[:n]
    rth = V[nmd[pa]] - V[nmd[pb]]
    return vth, rth


def measure(s, what):
    """what: ("V", ponto) tensao do no; ("I", seg) corrente; ("P", seg) potencia; ("U", seg) tensao."""
    k, ref = what
    if k == "V":
        return s["V"][s["map"][ref]]
    return s[k][ref]


def need(circ, seg, what, target, gnd=None):
    """Que valor deve ter o componente `seg` para que `what` == target?
    Secante em escala logaritmica (valores positivos). Devolve o valor ou None."""
    from math import log, exp
    base = dict(circ[seg])

    def f(lv):
        c = dict(circ)
        e = dict(base)
        e["v"] = exp(lv)
        c[seg] = e
        s = solve(c, gnd)
        if s is None:
            raise ValueError("singular")
        return measure(s, what) - target

    # varrimento grosso para encontrar uma mudanca de sinal
    xs = [log(10.0 ** (e / 2.0)) for e in range(-12, 19)]
    prev = None
    for xv in xs:
        try:
            fv = f(xv)
        except ValueError:
            prev = None
            continue
        if abs(fv) < 1e-12:
            return exp(xv)
        if prev is not None and (prev[1] < 0) != (fv < 0):
            a, fa, b, fb = prev[0], prev[1], xv, fv
            for i in range(80):
                m = (a + b) / 2
                fm = f(m)
                if (fa < 0) == (fm < 0):
                    a, fa = m, fm
                else:
                    b, fb = m, fm
                if abs(b - a) < 1e-10:
                    break
            return exp((a + b) / 2)
        prev = (xv, fv)
    return None


def kcl_lines(circ, gnd=None, f4=lambda x: "%.4g" % x):
    """Equacoes do metodo dos nos escritas com os numeros (correntes a sair = +)."""
    nm, n, E = netlist(circ, gnd)
    L = ["Ref.: no 0 (massa), V0 = 0", "KCL: correntes a SAIR do no = +, soma = 0"]
    sup = [e for e in E if e[0] == 3]
    for node in range(1, n + 1):
        terms = []
        for e in E:
            t, a, b, x = e[0], e[1], e[2], e[3]
            if node not in (a, b):
                continue
            o = b if node == a else a
            vo = "V%d" % o if o else "0"
            if t == 1:
                terms.append("(V%d-%s)/%s" % (node, vo, f4(x)) if o else "V%d/%s" % (node, f4(x)))
            elif t == 2:
                terms.append(("+" if node == a else "-") + f4(x))
            else:
                terms.append("I(fonte V)")
        s = " + ".join(terms).replace("+ +", "+ ").replace("+ -", "- ")
        L.append("No %d: %s = 0" % (node, s))
    for e in sup:
        a, b, x = e[1], e[2], e[3]
        va = "V%d" % a if a else "0"
        vb = "V%d" % b if b else "0"
        L.append("Fonte V: %s - %s = %s" % (va, vb, f4(x)))
    if sup:
        L.append("(com fontes V: junta os nos da fonte num SUPER-NO e soma as KCL)")
    return L
