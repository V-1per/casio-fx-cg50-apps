import pathlib
import sys
import unittest
from math import pi

_R = pathlib.Path(__file__).resolve().parents[2]
for _p in ("pxemu", "px"):
    if str(_R / _p) not in sys.path:
        sys.path.insert(0, str(_R / _p))

import c02  # noqa: E402


def txt(L):
    return "\n".join(L)


class TestC02(unittest.TestCase):
    def test_ex1_passive(self):
        self.assertEqual(c02.passive(2, 3, True), 6)
        self.assertEqual(c02.passive(-2, -3, True), 6)
        self.assertEqual(c02.passive(4, -5, True), -20)
        self.assertEqual(c02.passive(4, 5, False), -20)
        self.assertIn("P = 6 W", txt(c02.c_pass([2, 3, 1])))
        self.assertIn("FORNECE 20 W", txt(c02.c_pass([4, -5, 1])))
        self.assertIn("P = -20 W", txt(c02.c_pass([4, 5, 0])))

    def test_ex2_sources(self):
        self.assertIn("Soma = 9", txt(c02.c_assoc([1.5] * 6)))
        self.assertIn("Soma = 6", txt(c02.c_assoc([1.5] * 5 + [-1.5])))
        self.assertIn("Soma = 3", txt(c02.c_assoc([1, 1, 1, None, None, None])))

    def test_ex3_plate(self):
        C, eR, r, d, A = c02.plate(4e-12, 5.5, 0.0131, None)
        self.assertAlmostEqual(A, 5.391e-4, delta=1e-7)
        self.assertAlmostEqual(d, 6.56e-3, delta=0.01e-3)
        self.assertIn("d = 6.563 mm", txt(c02.c_plate([4e-12, 5.5, 0.0131, None])))
        self.assertAlmostEqual(c02.plate(None, 5.5, 0.0131, d)[0], 4e-12)
        self.assertAlmostEqual(c02.plate(4e-12, None, 0.0131, d)[1], 5.5)
        self.assertAlmostEqual(c02.plate(4e-12, 5.5, None, d)[2], 0.0131)
        self.assertAlmostEqual(8.84e-12 * 5.5 * A / 4e-12, 6.55e-3, delta=0.01e-3)

    def test_wire(self):
        R = c02.wire_r(None, 1.7e-8, 100, 1e-3)[0]
        self.assertAlmostEqual(R, 1.7e-8 * 100 / (pi * 1e-6 / 4))
        self.assertAlmostEqual(c02.wire_r(R, 1.7e-8, 100, None)[3], 1e-3)
        self.assertAlmostEqual(c02.wire_r(R, None, 100, 1e-3)[1], 1.7e-8)
        self.assertAlmostEqual(c02.wire_r(R, 1.7e-8, None, 1e-3)[2], 100)
        for k in range(4):
            x = [R, 1.7e-8, 100, 1e-3]
            x[k] = None
            self.assertTrue(len(c02.c_wire(x)) >= 6)
        with self.assertRaises(ValueError):
            c02.c_wire([None, None, 100, 1e-3])

    def test_puir(self):
        for args in ((None, 12, 2, None), (None, None, 2, 6), (24, None, None, 6), (24, 12, None, None),
                     (24, None, 2, None), (None, 12, None, 6)):
            P, U, I, R = c02.puir(*args)
            self.assertAlmostEqual(P, 24)
            self.assertAlmostEqual(U, 12)
            self.assertAlmostEqual(I, 2)
            self.assertAlmostEqual(R, 6)
            L = txt(c02.c_puir(list(args)))
            self.assertNotIn("!", L)
        with self.assertRaises(ValueError):
            c02.c_puir([24, 12, 2, None])

    def test_energy(self):
        E, kwh, c = c02.energy([(1000, 2), (500, 2)], 0.2)
        self.assertAlmostEqual(kwh, 3)
        self.assertAlmostEqual(E, 3 * 3.6e6)
        self.assertAlmostEqual(c, 0.6)
        L = txt(c02.c_energy([1000, 2, 500, 2, None, None, None]))
        self.assertIn("E = 3 kWh", L)
        self.assertIn("custo = 0.6 EUR", L)

    def test_capq(self):
        for args in ((2e-6, 10, None, None), (2e-6, None, 2e-5, None), (None, 10, None, 1e-4),
                     (None, None, 2e-5, 1e-4), (2e-6, None, None, 1e-4), (None, 10, 2e-5, None)):
            C, V, q, E = c02.capq(*args)
            self.assertAlmostEqual(C, 2e-6)
            self.assertAlmostEqual(V, 10)
            self.assertAlmostEqual(q, 2e-5)
            self.assertAlmostEqual(E, 1e-4)
            c02.c_capq(list(args) + [None])
        self.assertIn("i = 2 mA", txt(c02.c_capq([2e-6, 10, None, None, 1000])))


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


class TestEx02(unittest.TestCase):
    """Cada exemplo (ex=) das calculadoras: OPTN preenche dados que calculam sem erro."""
    EXP = {
        ("P conv. passiva", "Ex1 (a)"): ["P = 6 W", "absorve"],
        ("P conv. passiva", "Ex1 (b)"): ["P = 6 W", "absorve"],
        ("P conv. passiva", "Ex1 (c)"): ["P = -20 W", "FORNECE 20 W"],
        ("P conv. passiva", "TP6 E8"): ["P = 5 W", "absorve"],
        ("P = UI = RI^2 = U^2/R", "TP3 Ex6 a)"): ["R = 200 kOhm", "P = 5 W"],
        ("P = UI = RI^2 = U^2/R", "TP3 Ex6 b)"): ["U = 40 V", "R = 533.3 Ohm"],
        ("P = UI = RI^2 = U^2/R", "TP3 Ex6 c)"): ["U = 12 V", "I = 40 mA"],
        ("P = UI = RI^2 = U^2/R", "TP15 P1 c)"): ["U = 3.464 V"],
        ("P = UI = RI^2 = U^2/R", "TP6 E7"): ["I = 2 A"],
        ("Fio R = rho l / A", "TP3 Ex5"): ["R = 3.374 Ohm"],
        ("Fio R = rho l / A", "TP15 P1 a)"): ["A = 1.678e-08 m2"],
        ("Condensador plano", "Ex3 Distancia das placas"): ["d = 6.563 mm"],
        ("Associacao de fontes", "Ex2 (i)"): ["Soma = 9"],
        ("Associacao de fontes", "Ex2 (ii)"): ["Soma = 6"],
        ("Associacao de fontes", "Ex2 paralelo"): ["Soma = 3"],
        ("Associacao de fontes", "TP6 E8"): ["Soma = 40"],
    }

    def test_examples(self):
        seen = set()
        for t, tit, campos, fn, ex in calc_examples(c02):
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
