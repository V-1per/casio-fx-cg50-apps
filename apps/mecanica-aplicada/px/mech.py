# mech: solver de mecanismos planos (velocidades e aceleracoes, com passos).
# Modelo:
#  P: [(nome, x, y), ...]
#  B: [(nome, [i, j, ...]), ...]        corpos rigidos (indices de pontos)
#  J: [(i, tipo, par), ...]             "F" articulacao fixa; "G" guia reta (par = angulo graus);
#                                       "R" ponto de contacto de rolamento (par = indice do centro)
#  IN: ("w", corpo, w, alfa) ou ("v", ponto, v, a[, angulo])  (v, a ao longo da guia/angulo)
# Sinais: anti-horario +, k para fora do ecra.
from math import sqrt, sin, cos, atan2

PI = 3.141592653589793


def lsolve(A, b):
    """Resolve A x = b (m >= n) por eliminacao de Gauss com pivot parcial.
    Erro se o sistema for indeterminado ou impossivel."""
    m = len(A)
    n = len(A[0]) if m else 0
    M = [A[i][:] + [b[i]] for i in range(m)]
    sc = 0.0
    for row in M:
        for v in row[:n]:
            if abs(v) > sc:
                sc = abs(v)
    tol = 1e-9 * (sc or 1)
    r = 0
    piv = []
    for c in range(n):
        p = max(range(r, m), key=lambda i: abs(M[i][c])) if r < m else -1
        if p < 0 or abs(M[p][c]) < tol:
            raise ValueError("Sistema indeterminado: faltam ligacoes ou a entrada "
                             "(ou posicao singular/ponto morto).")
        M[r], M[p] = M[p], M[r]
        pv = M[r][c]
        for i in range(m):
            if i != r and M[i][c] != 0:
                f = M[i][c] / pv
                Mi = M[i]
                Mr = M[r]
                for k in range(c, n + 1):
                    Mi[k] -= f * Mr[k]
        piv.append(r)
        r += 1
    bs = max([abs(x) for x in b] + [1.0])
    for i in range(r, m):
        if abs(M[i][n]) > 1e-6 * bs:
            raise ValueError("Sistema impossivel: ligacoes incompativeis com a entrada.")
    return [M[i][n] / M[i][i] for i in range(n)]


def _u(ang):
    a = ang * PI / 180
    return (cos(a), sin(a))


def _f(x):
    if abs(x) < 1e-9:
        x = 0.0
    return "%.4g" % x


def _vf(v):
    return "(" + _f(v[0]) + ", " + _f(v[1]) + ")"


def _sent(w):
    if abs(w) < 1e-12:
        return ""
    return " (anti-horario)" if w > 0 else " (horario)"


def _disc_of(M, p, c):
    for bi in range(len(M["B"])):
        pts = M["B"][bi][1]
        if p in pts and c in pts:
            return bi
    raise ValueError("Rolamento: o contacto e o centro tem de estar no mesmo corpo.")


def _system(M, acc, w=None, vel=None):
    P = M["P"]
    N = len(P)
    nb = len(M["B"])
    n = 2 * N + nb
    A = []
    b = []

    def row():
        return [0.0] * n
    for bi in range(nb):
        pts = M["B"][bi][1]
        p0 = pts[0]
        for pk in pts[1:]:
            rx = P[pk][1] - P[p0][1]
            ry = P[pk][2] - P[p0][2]
            R = row()
            R[2 * pk] = 1.0
            R[2 * p0] = -1.0
            R[2 * N + bi] = ry
            A.append(R)
            b.append(-w[bi] * w[bi] * rx if acc else 0.0)
            R = row()
            R[2 * pk + 1] = 1.0
            R[2 * p0 + 1] = -1.0
            R[2 * N + bi] = -rx
            A.append(R)
            b.append(-w[bi] * w[bi] * ry if acc else 0.0)
    for (i, t, par) in M["J"]:
        if t == "F" or t == "R":
            rhs = (0.0, 0.0)
            if t == "R" and acc:
                d = _disc_of(M, i, int(par))
                c = int(par)
                rhs = (w[d] * w[d] * (P[c][1] - P[i][1]), w[d] * w[d] * (P[c][2] - P[i][2]))
            for k in (0, 1):
                R = row()
                R[2 * i + k] = 1.0
                A.append(R)
                b.append(rhs[k])
        elif t == "G":
            ux, uy = _u(par)
            R = row()
            R[2 * i] = -uy
            R[2 * i + 1] = ux
            A.append(R)
            b.append(0.0)
        else:
            raise ValueError("Tipo de ligacao desconhecido: " + str(t))
    IN = M["IN"]
    R = row()
    if IN[0] == "w":
        R[2 * N + IN[1]] = 1.0
        A.append(R)
        b.append(IN[3] if acc else IN[2])
    else:
        ang = IN[4] if len(IN) > 4 and IN[4] is not None else None
        if ang is None:
            for (i, t, par) in M["J"]:
                if i == IN[1] and t == "G":
                    ang = par
        if ang is None:
            raise ValueError("Entrada v: o ponto tem de estar numa guia (ou da o angulo).")
        ux, uy = _u(ang)
        R[2 * IN[1]] = ux
        R[2 * IN[1] + 1] = uy
        A.append(R)
        b.append(IN[3] if acc else IN[2])
    return A, b


def solve(M):
    P = M["P"]
    N = len(P)
    nb = len(M["B"])
    used = set()
    for nm, pts in M["B"]:
        if len(pts) < 2:
            raise ValueError("O corpo " + nm + " precisa de 2 ou mais pontos.")
        for p in pts:
            used.add(p)
    for i in range(N):
        if i not in used:
            raise ValueError("O ponto " + P[i][0] + " nao pertence a nenhum corpo.")
    A, b = _system(M, False)
    x = lsolve(A, b)
    v = [(x[2 * i], x[2 * i + 1]) for i in range(N)]
    w = x[2 * N:]
    A, b = _system(M, True, w, v)
    y = lsolve(A, b)
    a = [(y[2 * i], y[2 * i + 1]) for i in range(N)]
    al = y[2 * N:]
    return {"w": w, "al": al, "v": v, "a": a, "steps": steps(M, w, al, v, a)}


def steps(M, w, al, v, a):
    P = M["P"]
    L = ["Convencao: anti-horario +, eixo x para a direita, y para cima.",
         "Incognitas: v de cada ponto e w de cada corpo; equacoes:",
         "corpos (vB = vA + w x rAB), ligacoes e a entrada.",
         "VELOCIDADES:"]
    for bi in range(len(M["B"])):
        nm, pts = M["B"][bi]
        L.append("Corpo " + nm + ": w = " + _f(w[bi]) + " rad/s" + _sent(w[bi]))
        p0 = pts[0]
        A = P[p0][0]
        for pk in pts[1:]:
            B = P[pk][0]
            r = (P[pk][1] - P[p0][1], P[pk][2] - P[p0][2])
            wr = (-w[bi] * r[1], w[bi] * r[0])
            L.append("=v" + B + " = v" + A + " + w x r" + A + B + ",  r" + A + B + " = " + _vf(r))
            L.append("=w x r = (-w ry, w rx) = " + _vf(wr))
            L.append("=v" + B + " = " + _vf(v[p0]) + " + " + _vf(wr) + " = " + _vf(v[pk]))
        if abs(w[bi]) > 1e-12:
            x0, y0 = P[p0][1], P[p0][2]
            ix = x0 - v[p0][1] / w[bi]
            iy = y0 + v[p0][0] / w[bi]
            L.append("CIR de " + nm + ": I = (" + _f(ix) + ", " + _f(iy) + ")  (v = w x dist. a I)")
        else:
            L.append(nm + " em translacao instantanea (w = 0): todos os pontos com a mesma v.")
    L.append("Velocidade de cada ponto (modulo, angulo com x):")
    for i in range(len(P)):
        m = sqrt(v[i][0] ** 2 + v[i][1] ** 2)
        ang = atan2(v[i][1], v[i][0]) * 180 / PI if m > 1e-12 else 0.0
        L.append("v" + P[i][0] + " = " + _vf(v[i]) + "  |v| = " + _f(m) + "  " + _f(ang) + " graus")
    L.append("ACELERACOES:")
    for bi in range(len(M["B"])):
        nm, pts = M["B"][bi]
        L.append("Corpo " + nm + ": alfa = " + _f(al[bi]) + " rad/s^2" + _sent(al[bi]))
        p0 = pts[0]
        A = P[p0][0]
        for pk in pts[1:]:
            B = P[pk][0]
            r = (P[pk][1] - P[p0][1], P[pk][2] - P[p0][2])
            t = (-al[bi] * r[1], al[bi] * r[0])
            nn = (-w[bi] * w[bi] * r[0], -w[bi] * w[bi] * r[1])
            L.append("=a" + B + " = a" + A + " + alfa x r" + A + B + " - w^2 r" + A + B)
            L.append("=alfa x r = " + _vf(t) + ",  -w^2 r = " + _vf(nn))
            L.append("=a" + B + " = " + _vf(a[p0]) + " + " + _vf(t) + " + " + _vf(nn) + " = " + _vf(a[pk]))
    L.append("Aceleracao de cada ponto:")
    for i in range(len(P)):
        m = sqrt(a[i][0] ** 2 + a[i][1] ** 2)
        ang = atan2(a[i][1], a[i][0]) * 180 / PI if m > 1e-12 else 0.0
        L.append("a" + P[i][0] + " = " + _vf(a[i]) + "  |a| = " + _f(m) + "  " + _f(ang) + " graus")
    return L
