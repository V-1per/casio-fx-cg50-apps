"""c15 (TP15 Revisoes): math of the calculators with the problem values."""
import pathlib
import sys
import unittest
from math import sqrt, pi

_R = pathlib.Path(__file__).resolve().parents[2]
for _p in ("pxemu", "px"):
    if str(_R / _p) not in sys.path:
        sys.path.insert(0, str(_R / _p))

import c15 as m  # noqa: E402


def par(a, b):
    return a * b / (a + b)


class TestC15(unittest.TestCase):
    def close(self, got, exp, places=3):
        for g, e in zip(got, exp):
            self.assertAlmostEqual(g, e, places)

    def test_p1_rho(self):
        A = m.rla(12, 1.678e-8, 12, None)[3]
        self.assertAlmostEqual(A / 1.678e-8, 1)
        self.assertAlmostEqual(sqrt(4 * A / pi) * 1e3, 0.146, 3)
        self.assertAlmostEqual(m.rla(None, 1.678e-8, 12, A)[0], 12)
        self.assertAlmostEqual(m.rla(12, None, 12, A)[1] / 1.678e-8, 1)
        self.assertAlmostEqual(m.rla(12, 1.678e-8, None, A)[2], 12)
        L = m.c_rho([12, 1.678e-8, 12, None, None])
        self.assertIn("A = 1.678e-08 m^2", L)
        self.assertIn("A = 0.01678 mm^2", L)
        # A from the diameter
        L = m.c_rho([None, 1.678e-8, 12, None, sqrt(4 * A / pi)])
        self.assertIn("R = 12 Ohm", L)
        with self.assertRaises(ValueError):
            m.rla(None, None, 12, 1)

    def test_p1_rt(self):
        self.assertAlmostEqual(m.rt(12, 0.00391, -2, None)[3], 10.968, 3)
        self.assertAlmostEqual(m.rt(12, 0.00391, None, 10.96776)[2], -2, 3)
        self.assertAlmostEqual(m.rt(None, 0.00391, -2, 10.96776)[0], 12, 3)
        self.assertAlmostEqual(m.rt(12, None, -2, 10.96776)[1], 0.00391, 6)
        L = m.c_rt([12, 0.00391, -2, None])
        self.assertIn("T - 20 = -2 - 20 = -22", L)
        self.assertIn("RT = 10.97 Ohm", L)
        for x in ([None, 0.00391, -2, 10.96776], [12, None, -2, 10.96776], [12, 0.00391, None, 10.96776]):
            self.assertTrue(m.c_rt(x))

    def test_p1_power(self):
        P, V, I, R = m.pw(1, None, None, 12)
        self.close([V, I, R], [3.464, 0.2887, 12])
        for x in ([None, 10, 2, None], [20, None, 2, None], [20, 10, None, None],
                  [None, 10, None, 5], [None, None, 2, 5], [20, None, None, 5]):
            self.close(m.pw(*x), [20, 10, 2, 5])
            self.assertIn("P = 20 W", m.c_pw(list(x)))
        self.assertIn("V = 3.464 V", m.c_pw([1, None, None, 12]))
        with self.assertRaises(ValueError):
            m.pw(1, None, None, None)

    def test_p2_bridge(self):
        Req, It, Vc, Vn, ip = m.bridge(12.5, 15, 10, 20, 5, 30, 120)
        self.close([Vc, Vn], [8640 / 122., 9120 / 122.])
        self.close([It, Req, ip], [12.459, 9.632, 8.459])
        self.assertAlmostEqual(m.bridge(12.5, 15, 10, 20, 5, None, 120)[0], 14.186, 3)
        L = m.c_bridge([12.5, 15, 10, 20, 5, 30, 120])
        self.assertIn("Req = 9.632 Ohm", L)
        self.assertIn("I = Iponte + Ip = 12.46 A", L)
        self.assertIn("!-> NAO equilibrada: nos", L)
        self.assertIn("Req = 9.632 Ohm", m.c_bridge([12.5, 15, 10, 20, 5, 30, None]))
        # balanced bridge: R5 carries no current
        Req, It, Vc, Vn, ip = m.bridge(10, 20, 5, 10, 7, None, 30)
        self.assertAlmostEqual(Vc, Vn)
        self.assertAlmostEqual(Req, par(30, 15))
        self.assertIn("-> equilibrada: I5 = 0", m.c_bridge([10, 20, 5, 10, 7, None, 30]))

    def test_p2_delta_star(self):
        ra, rc, rn = m.d2y(12.5, 5, 10)     # Rac, Rcn, Rna
        self.close([ra, rc, rn], [4.545, 2.273, 1.818])
        self.assertAlmostEqual(ra + par(rc + 15, rn + 20), 14.186, 3)
        self.close(m.y2d(ra, rc, rn), [12.5, 5, 10], 9)
        self.assertIn("Ra = 4.545 Ohm", m.c_d2y([12.5, 5, 10]))
        self.assertIn("Rab = 12.5 Ohm", m.c_y2d([ra, rc, rn]))

    def test_p3_p4_p5_numbers(self):
        # P3: KCL system from the resolution
        A = [[31, -12, -15], [5, 4, -19], [2, -5, 2]]
        b = [90, 66, 22]
        det = (A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1]) - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
               + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0]))
        self.assertEqual(det, -1626)
        VB, VC, VD = -3.100, -8.032, -5.980
        for row, bi in zip(A, b):
            self.assertAlmostEqual(row[0] * VB + row[1] * VC + row[2] * VD, bi, 1)
        # P4 / P5
        self.assertAlmostEqual(par(par(3, 6) + 2 + 4, 8), 4)
        self.assertAlmostEqual(par(20, 5), 4)
        self.assertAlmostEqual((2 + 12 / 4) / (1 / 16 + 1 / 4), 16)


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
        a = ["A = 0.01678 mm^2"]
        self.check(m.E_RHO, m.c_rho, 5, [a, a, ["R = 3.374 Ohm"]])
        self.check(m.E_RT, m.c_rt, 4, [["RT = 10.97 Ohm"], ["RT = 10.97 Ohm"], ["RT = 15.52 Ohm"]])
        a = ["V = 3.464 V"]
        self.check(m.E_PW, m.c_pw, 4, [a, a, ["P = 5 W", "R = 200 kOhm"], ["V = 40 V", "R = 533.3 Ohm"],
                                        ["I = 40 mA", "V = 12 V"], ["I = 2 A"]])
        a = ["Req = 9.632 Ohm", "I = Iponte + Ip = 12.46 A"]
        self.check(m.E_BR, m.c_bridge, 7, [a, a, ["Req = 8.663 Ohm", "I = Iponte + Ip = 2.886 A"],
                                            ["-> equilibrada: I5 = 0", "Req = 6 Ohm"]])
        a = ["Ra = 4.545 Ohm", "Rb = 2.273 Ohm", "Rc = 1.818 Ohm"]
        self.check(m.E_D2Y, m.c_d2y, 3, [a, a, ["Ra = 2 Ohm", "Rb = 2 Ohm", "Rc = 4 Ohm"],
                                          ["Ra = 2.5 Ohm", "Rb = 6.25 Ohm", "Rc = 12.5 Ohm"]])
        self.check(m.E_Y2D, m.c_y2d, 3, [["Rab = 11 Ohm", "Rbc = 22 Ohm", "Rca = 27.5 Ohm"]])


if __name__ == "__main__":
    unittest.main()
