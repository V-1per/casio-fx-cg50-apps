"""c13 (Aula 13, commented TP15 solutions): calculators and the numbers in the resolutions."""
import pathlib
import sys
import unittest
from math import sqrt

_R = pathlib.Path(__file__).resolve().parents[2]
for _p in ("pxemu", "px"):
    if str(_R / _p) not in sys.path:
        sys.path.insert(0, str(_R / _p))

import c13 as m  # noqa: E402


def par(*r):
    return 1 / sum(1 / x for x in r)


def solve(A, b):
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c:
                f = M[r][c] / M[c][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


class TestC13(unittest.TestCase):
    def test_source_transformation(self):
        self.assertEqual(m.tf(12, None, 4), (12, 3))       # P5: 12 V + 4 Ohm -> 3 A
        self.assertEqual(m.tf(None, 5, 4), (20, 5))        # P5: 5 A // 4 Ohm -> 20 V
        self.assertIn("I = 3 A", m.c_tf([12, None, 4]))
        self.assertIn("V = 20 V", m.c_tf([None, 5, 4]))
        with self.assertRaises(ValueError):
            m.tf(1, 1, 1)
        with self.assertRaises(ValueError):
            m.tf(1, None, None)

    def test_p2_delta_star(self):
        ra, rc, rn = m.d2y(12.5, 5, 10)
        self.assertAlmostEqual(ra, 4.545, 3)
        self.assertAlmostEqual(rc, 2.273, 3)
        self.assertAlmostEqual(rn, 1.818, 3)
        L = m.c_d2y([12.5, 5, 10])
        self.assertIn("Ra = 4.545 Ohm", L)
        req = par(ra + par(rc + 15, rn + 20), 30)
        self.assertAlmostEqual(req, 9.63, places=2)
        self.assertAlmostEqual(120 / req, 12.46, places=2)

    def test_p1(self):
        self.assertAlmostEqual(1.678e-8 * 12 / 12 * 1e6, 0.01678)    # mm^2
        self.assertAlmostEqual(1 + 0.00391 * (-22), 0.914, places=3)
        self.assertAlmostEqual(12 * (1 + 0.00391 * (-22)), 10.97, places=2)
        self.assertAlmostEqual(sqrt(12), 3.46, places=2)

    def test_p3_nodes(self):
        A = [[1 + 1 / 0.8 + 1 / 3, -1, -1 / 0.8],
             [1, -1 - 1 - 0.5, 1],
             [1 / 0.8, 1, -1 / 0.8 - 1 / 0.4 - 1]]
        b = [6 / 0.8, 11, 6 / 0.8 + 8 / 0.4 - 11]
        vb, vc, vd = solve(A, b)
        self.assertAlmostEqual(vb, -3.10, places=2)
        self.assertAlmostEqual(vc, -8.03, places=2)
        self.assertAlmostEqual(vd, -5.98, places=2)
        self.assertAlmostEqual((-vd - 8) / 0.4, -5.05, places=2)
        self.assertAlmostEqual(-vb / 3, 1.03, places=2)

    def test_p4_p5(self):
        A = [[1 / 3 + 1 / 6 + 1 / 2, -1 / 2, 0], [-1 / 2, 1 / 2 + 1 / 4, -1 / 4], [0, -1 / 4, 1 / 4 + 1 / 8]]
        v1, v2, v3 = solve(A, [4, 2, 0])
        self.assertAlmostEqual(v1, 10)
        self.assertAlmostEqual(v2, 12)
        self.assertAlmostEqual(v3, 8)
        self.assertAlmostEqual(par(par(3, 6) + 2 + 4, 8), 4)
        self.assertAlmostEqual((12 / 4 + 2) * 4 / (4 + 8 + 8), 1)
        self.assertAlmostEqual(par(5, 20), 4)


def run_ex(fn, vals, n):
    """Corre a calculadora como o OPTN + EXE fariam (val(), "" -> None)."""
    from cel import val
    v = (list(vals) + [""] * n)[:n]
    return fn([val(s) if s.strip() else None for s in v])


class TestEx(unittest.TestCase):
    """Valores dos exercicios (ex=) de cada calculadora: correm e dao a resposta."""

    def check(self, E, fn, n, exp):
        self.assertEqual(len(E), len(exp))
        for (t, txt, vals), want in zip(E, exp):
            txt.encode("ascii")
            t.encode("ascii")
            self.assertIsNotNone(vals, t)
            L = run_ex(fn, vals, n)
            for w in want:
                self.assertIn(w, L, "%s: %s" % (t, w))

    def test_ex(self):
        self.check(m.E_TF, m.c_tf, 3, [["I = 3 A"], ["I = 4 A"], ["I = 3 A"], ["I = 4 A"], ["I = 8 A"]])
        a = ["Ra = 4.545 Ohm", "Rb = 2.273 Ohm", "Rc = 1.818 Ohm"]
        self.check(m.E_D2Y, m.c_d2y, 3, [a, a, ["Ra = 2 Ohm", "Rb = 2 Ohm", "Rc = 4 Ohm"],
                                          ["Ra = 2.5 Ohm", "Rb = 6.25 Ohm", "Rc = 12.5 Ohm"]])


if __name__ == "__main__":
    unittest.main()
