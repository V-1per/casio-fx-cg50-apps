import pathlib
import sys
import unittest
from math import sqrt

_R = pathlib.Path(__file__).resolve().parents[2]
for _p in ("pxemu", "px"):
    if str(_R / _p) not in sys.path:
        sys.path.insert(0, str(_R / _p))

import c01  # noqa: E402


def txt(L):
    return "\n".join(L)


class TestC01(unittest.TestCase):
    def test_ex1_lumped(self):
        tp, T, r = c01.lumped(3, 1e8, 20e6)
        self.assertAlmostEqual(tp, 30e-9)
        self.assertAlmostEqual(T, 50e-9)
        self.assertGreater(r, 0.5)
        self.assertIn("NAO valido", txt(c01.c_lumped([3, 1e8, 20e6])))
        tp, T, r = c01.lumped(3, 1e8, 2e6)
        self.assertAlmostEqual(T, 500e-9)
        self.assertLess(r, 0.1)
        self.assertIn("VALIDO", txt(c01.c_lumped([3, 1e8, 2e6])))
        self.assertIn("30 ns", txt(c01.c_lumped([3, 1e8, 2e6])))

    def test_ex3_charge(self):
        self.assertEqual(c01.charge(None, 5, 10)[0], 50)
        self.assertEqual(c01.charge(50, None, 10)[1], 5)
        self.assertEqual(c01.charge(50, 5, None)[2], 10)
        self.assertIn("q = 50 C", txt(c01.c_charge([None, 5, 10])))
        self.assertIn("I = 5 A", txt(c01.c_charge([50, None, 10])))
        self.assertIn("t = 10 s", txt(c01.c_charge([50, 5, None])))
        with self.assertRaises(ValueError):
            c01.c_charge([None, None, 10])

    def test_sine(self):
        imax, ipp, irms, f, w, T = c01.sine(1, 10, 1, 50)
        self.assertAlmostEqual(irms, 10 / sqrt(2))
        self.assertAlmostEqual(ipp, 20)
        self.assertAlmostEqual(T, 0.02)
        self.assertAlmostEqual(c01.sine(3, irms, 3, T)[0], 10)
        L = txt(c01.c_sine([None, None, 7.0710678, None, None, 0.02, None]))
        self.assertIn("Imax = 10", L)
        self.assertIn("f = 50 Hz", L)
        self.assertIn("Ipp = 20", txt(c01.c_sine([None, 20, None, None, 314.159265, None, None])))
        with self.assertRaises(ValueError):
            c01.c_sine([10, 20, None, 50, None, None, None])

    def test_energy(self):
        self.assertEqual(c01.energy(None, 10, 2)[0], 5)
        self.assertEqual(c01.energy(5, None, 2)[1], 10)
        self.assertEqual(c01.energy(5, 10, None)[2], 2)
        self.assertIn("U = 5 V", txt(c01.c_energy([None, 10, 2])))


def calc_examples(mod):
    """[(calc, tit, campos, fn, ex)] apanhando os argumentos de form() de cada calculadora."""
    import cel as _cel
    cap = []
    f0 = mod.form
    mod.form = lambda tit, campos, fn, draw=None, ex=None: cap.append((tit, campos, fn, ex))
    try:
        out = []
        for t, f in mod.CALC:
            del cap[:]
            f()
            out.append((t,) + cap[0])
    finally:
        mod.form = f0
    return out


def run_example(campos, fn, vals, raw=False):
    import cel as _cel
    x = [(s if raw else _cel.val(s)) if s.strip() else None for s in vals]
    return "\n".join(fn(x + [None] * (len(campos) - len(x))))


class TestEx01(unittest.TestCase):
    """Cada exemplo (ex=) das calculadoras: OPTN preenche dados que calculam sem erro."""
    EXP = {
        ("Parametros concentrados", "Ex1 a 20 MHz"): ["tp = 30 ns", "T = 50 ns", "NAO valido"],
        ("Parametros concentrados", "Ex1 a 2 MHz"): ["T = 500 ns", "VALIDO"],
        ("q = I x t", "Ex3 Carga com I = 5 A"): ["q = 50 C"],
    }

    def test_examples(self):
        seen = set()
        for t, tit, campos, fn, ex in calc_examples(c01):
            for et, txt, vals in ex or []:
                txt.encode("ascii")
                et.encode("ascii")
                self.assertTrue(txt and et)
                if vals is None:
                    continue
                self.assertLessEqual(len(vals), len(campos), (t, et))
                L = run_example(campos, fn, vals, fn.__name__ == "c_reqx")
                self.assertNotIn("!Dados", L)
                for s in self.EXP.get((t, et), []):
                    self.assertIn(s, L, (t, et))
                seen.add((t, et))
        for k in self.EXP:
            self.assertIn(k, seen)


if __name__ == "__main__":
    unittest.main()
