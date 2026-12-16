# mpre: mecanismos dos slides prontos para o solver (geometria no instante pedido).
from math import sqrt, sin, cos

PI = 3.141592653589793


def r(g):
    return g * PI / 180


def ex3():
    s3 = sqrt(3) / 2
    return ("Ex3 Biela com guia (cm)", {
        "P": [("O", 0.0, 0.0), ("A", 0.0, -10.0), ("B", -30.0, -10 - 60 * s3), ("C", -10.0, -10 - 20 * s3)],
        "B": [("OA", [0, 1]), ("AB", [1, 2, 3])],
        "J": [(0, "F", 0), (2, "G", 90)],
        "IN": ("w", 0, 1.5, -2.0)})


def p15_38(th=40.0, vb=150.0):
    B = (500 * sin(r(th)), -500 * cos(r(th)))
    return ("15.38 Barra em 2 fendas (mm)", {
        "P": [("A", 0.0, 0.0), ("B", B[0], B[1])],
        "B": [("AB", [0, 1])],
        "J": [(0, "G", 90), (1, "G", 165)],
        "IN": ("v", 1, vb, 0.0)})


def p15_39():
    t, m = p15_38(30.0)
    m["IN"] = ("v", 0, -250.0, 0.0)
    return ("15.39 Barra em 2 fendas (mm)", m)


def crank_h(th, w, rr=150.0, l=500.0, h=300.0, nm="15.55"):
    B = (rr * cos(r(th)), rr * sin(r(th)))
    dx = sqrt(l * l - (h - B[1]) ** 2)
    D = (B[0] + dx, h)
    G = ((B[0] + D[0]) / 2, (B[1] + D[1]) / 2)
    return (nm + " Manivela-colar (mm)", {
        "P": [("A", 0.0, 0.0), ("B", B[0], B[1]), ("D", D[0], D[1]), ("G", G[0], G[1])],
        "B": [("AB", [0, 1]), ("BD", [1, 2, 3])],
        "J": [(0, "F", 0), (2, "G", 0)],
        "IN": ("w", 0, w, 0.0)})


def crank_v(th, w, b=60.0, l=160.0, nm="15.57"):
    # motor: A em baixo, manivela AB, theta medido a partir da vertical (B para a direita)
    B = (b * sin(r(th)), b * cos(r(th)))
    D = (0.0, B[1] + sqrt(l * l - B[0] ** 2))
    return (nm + " Biela-manivela (mm)", {
        "P": [("A", 0.0, 0.0), ("B", B[0], B[1]), ("D", D[0], D[1])],
        "B": [("AB", [0, 1]), ("BD", [1, 2])],
        "J": [(0, "F", 0), (2, "G", 90)],
        "IN": ("w", 0, w, 0.0)})


def p15_82():
    return ("15.82 Quatro barras (m)", {
        "P": [("A", 0.6, 0.45), ("B", 0.6, 0.25), ("D", 0.0, 0.0), ("E", 0.2, 0.0), ("M", 0.3, 0.125)],
        "B": [("AB", [0, 1]), ("BD", [1, 2, 4]), ("DE", [2, 3])],
        "J": [(0, "F", 0), (3, "F", 0)],
        "IN": ("w", 0, -15.0, 0.0)})


def p15_84():
    b = r(60)
    return ("15.84 Barra ABD em 2 pistas (mm)", {
        "P": [("A", 0.0, 0.0), ("B", 400 * sin(b), 400 * cos(b)), ("D", 800 * sin(b), 800 * cos(b))],
        "B": [("ABD", [0, 1, 2])],
        "J": [(0, "G", 0), (1, "G", 90)],
        "IN": ("v", 1, -1000.0, 0.0)})


def p15_118():
    u = (cos(r(20)), sin(r(20)))
    n = (-u[1], u[0])
    C = (0.0, 0.0)
    P = (-40 * n[0], -40 * n[1])
    return ("15.118 Volante a rolar (mm)", {
        "P": [("C", C[0], C[1]), ("P", P[0], P[1]), ("A", 0.0, 500.0), ("B", 0.0, -500.0)],
        "B": [("volante", [0, 1, 2, 3])],
        "J": [(1, "R", 0)],
        "IN": ("v", 0, -32.0, -10.0, 20.0)})


def p15_129():
    return ("15.129 Barras AB, BDE, CD (mm)", {
        "P": [("A", 0.0, 0.0), ("B", 0.0, 90.0), ("C", 225.0, 0.0), ("D", 225.0, 180.0), ("E", 450.0, 270.0)],
        "B": [("AB", [0, 1]), ("BDE", [1, 3, 4]), ("CD", [2, 3])],
        "J": [(0, "F", 0), (2, "F", 0)],
        "IN": ("w", 0, -6.0, 0.0)})


def lista():
    return [ex3, p15_38, p15_39,
            lambda: crank_h(0, 160 * PI / 30, nm="15.55a"),
            lambda: crank_h(90, 160 * PI / 30, nm="15.55b"),
            lambda: crank_h(60, 160 * PI / 30, nm="15.56"),
            lambda: crank_v(0, -1000 * PI / 30, nm="15.57a"),
            lambda: crank_v(90, -1000 * PI / 30, nm="15.57b"),
            lambda: crank_v(60, -1000 * PI / 30, nm="15.58"),
            p15_82, p15_84, p15_118,
            lambda: crank_h(0, 16.0, 75.0, 250.0, 150.0, "15.122"),
            lambda: crank_v(60, -900 * PI / 30, 50.0, 150.0, "15.125"),
            lambda: crank_v(120, -900 * PI / 30, 50.0, 150.0, "15.126"),
            p15_129]
