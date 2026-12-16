"""c12 (TP12 Thevenin/Norton): math of the calculators with the problem values."""
import pathlib
import sys
import unittest

_R = pathlib.Path(__file__).resolve().parents[2]
for _p in ("pxemu", "px"):
    if str(_R / _p) not in sys.path:
        sys.path.insert(0, str(_R / _p))

import c12 as m  # noqa: E402


def par(a, b):
    return a * b / (a + b)


class TestC12(unittest.TestCase):
    def test_p3_ladder(self):
        V, R = m.lad(30, 12, 6, 4)
        self.assertAlmostEqual(V, 10)
        self.assertAlmostEqual(R, 8)
        L = m.c_lad([30, 12, 6, 4, 2])
        self.assertIn("Vth = 10 V", L)
        self.assertIn("Rth = 8 Ohm", L)
        self.assertIn("VL = 2 V", L)          # Vx = 2 V
        self.assertIn("IL = 1 A", L)

    def test_p1_norton(self):
        V, R = m.lad(12, 2, 6, 3)
        self.assertAlmostEqual(V, 9)
        self.assertAlmostEqual(R, 4.5)
        IN = 12 / (2 + par(6, 3)) * 6 / 9.
        self.assertAlmostEqual(IN, 2)
        L = m.c_tn([None, 2, 4.5, 1.5])
        self.assertIn("Vth = 9 V", L)
        self.assertIn("IL = 1.5 A", L)
        self.assertIn("VL = 2.25 V", L)
        L = m.c_lad([12, 2, 6, 3, 1.5])
        self.assertIn("IN = 2 A", L)

    def test_p2_thevenin(self):
        vth, rth = 793 / 185., 159 / 185.
        self.assertAlmostEqual(rth, par(par(par(1, 2) + 3, 5) + 4, 1))
        V, I, R = m.tn(vth, None, rth)
        self.assertAlmostEqual(I, 4.987, 3)     # mA (kOhm, V)
        self.assertAlmostEqual(m.tn(None, I, rth)[0], vth)
        self.assertAlmostEqual(m.tn(vth, I, None)[2], rth)

    def test_pmax(self):
        L = m.c_tn([10, None, 5, 5])
        self.assertIn("Pmax = 5 W", L)
        self.assertIn("PL = 5 W", L)            # RL = Rth -> PL = Pmax

    def test_errors(self):
        with self.assertRaises(ValueError):
            m.tn(1, None, None)
        with self.assertRaises(ValueError):
            m.c_lad([None, 1, 1, 1, None])
        with self.assertRaises(ValueError):
            m.carga(1, 0, None)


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
        self.check(m.E_LAD, m.c_lad, 5, [["Vth = 10 V", "Rth = 8 Ohm", "VL = 2 V"],
                                          ["Rth = 4.5 Ohm", "IN = 2 A", "IL = 1.5 A", "VL = 2.25 V"],
                                          ["Vth = 8 V", "Rth = 4 Ohm"]])
        self.check(m.E_TN, m.c_tn, 4, [["IN = 4.987 mA"], ["Vth = 9 V", "IL = 1.5 A"], ["IL = 3 A"],
                                        ["IN = 2 A"], ["Vth = 4 V"]])


if __name__ == "__main__":
    unittest.main()
