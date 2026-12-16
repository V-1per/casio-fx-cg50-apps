import pathlib
import sys
import unittest
from math import pi

_R = pathlib.Path(__file__).resolve().parents[2]
for _p in ("pxemu", "px"):
    if str(_R / _p) not in sys.path:
        sys.path.insert(0, str(_R / _p))

import c03  # noqa: E402


def txt(L):
    return "\n".join(L)


class TestC03(unittest.TestCase):
    def test_ex1_coil(self):
        L = c03.coil(None, 300, 3000, 0.03 ** 2, 0.1)[0]
        self.assertAlmostEqual(L, 30.54, places=2)
        E = c03.eb(None, L, 1)[0]
        self.assertAlmostEqual(E, 15.27, places=2)
        self.assertAlmostEqual(c03.coil(L, 300, None, 9e-4, 0.1)[2], 3000)
        self.assertAlmostEqual(c03.coil(L, None, 3000, 9e-4, 0.1)[1], 300)
        self.assertAlmostEqual(c03.coil(L, 300, 3000, None, 0.1)[3], 9e-4)
        self.assertAlmostEqual(c03.coil(L, 300, 3000, 9e-4, None)[4], 0.1)
        self.assertAlmostEqual(c03.eb(E, None, 1)[1], L)
        self.assertAlmostEqual(c03.eb(E, L, None)[2], 1)
        T = txt(c03.c_coil([None, 300, 3000, 9e-4, 0.1, 1]))
        self.assertIn("L = 30.54 H", T)
        self.assertIn("EB = 15.27 J", T)
        for k in range(5):
            x = [L, 300, 3000, 9e-4, 0.1, None]
            x[k] = None
            c03.c_coil(x)
        self.assertIn("EB = 15.27 J", txt(c03.c_eb([None, L, 1])))

    def test_ex2_topo(self):
        self.assertIn("Malhas elementares = 2", txt(c03.c_topo([4, 5])))

    def test_ex3_model(self):
        for V, I in ((-40, -10), (-20, -5), (20, 5), (40, 10)):
            self.assertEqual(V / I, 4)
        self.assertIn("R = 4 Ohm", txt(c03.c_puir([None, 40, 10, None])))

    def test_ex5_filament(self):
        R0, rho, l, d, A = c03.wire_r(None, 5.3e-8, 0.5, 1e-4)
        self.assertAlmostEqual(A, 7.854e-9, delta=1e-12)
        self.assertAlmostEqual(R0, 3.374, places=3)
        self.assertIn("R = 3.374 Ohm", txt(c03.c_wire([None, 5.3e-8, 0.5, 1e-4])))
        R1000 = c03.temp(R0, None, 0.0036, 0, 1000)[1]
        self.assertAlmostEqual(R1000, 15.52, places=2)
        self.assertIn("R2 = 15.52 Ohm", txt(c03.c_temp([R0, None, 0.0036, 0, 1000])))
        self.assertAlmostEqual(c03.temp(R0, R1000, None, 0, 1000)[2], 0.0036)
        self.assertAlmostEqual(c03.temp(R0, R1000, 0.0036, 0, None)[4], 1000)
        self.assertAlmostEqual(c03.temp(R0, R1000, 0.0036, None, 1000)[3], 0)
        self.assertAlmostEqual(c03.temp(None, R1000, 0.0036, 0, 1000)[0], R0)
        for k in range(5):
            x = [R0, R1000, 0.0036, 0, 1000]
            x[k] = None
            c03.c_temp(x)
        self.assertAlmostEqual(c03.wire_r(R0, 5.3e-8, 0.5, None)[3], 1e-4)

    def test_ex6_power(self):
        P, V, I, R = c03.puir(None, 1000, 0.005, None)
        self.assertAlmostEqual(R, 200e3)
        self.assertAlmostEqual(P, 5)
        P, V, I, R = c03.puir(3, None, 0.075, None)
        self.assertAlmostEqual(V, 40)
        self.assertAlmostEqual(R, 533.33, places=2)
        P, V, I, R = c03.puir(0.48, None, None, 300)
        self.assertAlmostEqual(I, 0.04)
        self.assertAlmostEqual(V, 12)
        T = txt(c03.c_puir([0.48, None, None, 300]))
        self.assertIn("I = 40 mA", T)
        self.assertIn("V = 12 V", T)
        self.assertIn("R = 200 kOhm", txt(c03.c_puir([None, 1000, 0.005, None])))

    def test_colors(self):
        R, lo, hi = c03.bands([1, 0], 3, 5)
        self.assertAlmostEqual(R, 10e3)
        self.assertAlmostEqual(lo, 9500)
        self.assertAlmostEqual(c03.bands([4, 7], -1, 5)[0], 4.7)
        self.assertAlmostEqual(c03.bands([1, 0, 0], 2, 1)[0], 10e3)
        T = txt(c03.c_cores([1, 0, None, 3, None]))
        self.assertIn("castanho preto laranja", T)
        self.assertIn("R = 10 kOhm", T)
        self.assertEqual(c03.tocores(10e3), (1, 0, 3))
        self.assertEqual(c03.tocores(4.7), (4, 7, -1))
        self.assertEqual(c03.tocores(470e3), (4, 7, 4))
        self.assertIn("dourado", txt(c03.c_tocores([4.7])))
        self.assertAlmostEqual(c03.smd(104), 100e3)
        self.assertAlmostEqual(c03.smd(103), 10e3)
        self.assertIn("R = 100 kOhm", txt(c03.c_smd([104])))
        with self.assertRaises(ValueError):
            c03.c_cores([1, None, None, 3, None])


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


class TestEx03(unittest.TestCase):
    """Cada exemplo (ex=) das calculadoras: OPTN preenche dados que calculam sem erro."""
    EXP = {
        ("Bobina L (+EB)", "Ex1 Bobina: energia"): ["L = 30.54 H", "EB = 15.27 J"],
        ("EB = 0.5 L I^2", "Ex1 (com L = 30.54 H)"): ["EB = 15.27 J"],
        ("Roda V, I, R, P", "Ex6 a)"): ["R = 200 kOhm", "P = 5 W"],
        ("Roda V, I, R, P", "Ex6 b)"): ["V = 40 V", "R = 533.3 Ohm"],
        ("Roda V, I, R, P", "Ex6 c)"): ["V = 12 V", "I = 40 mA"],
        ("Roda V, I, R, P", "Ex3 Modelo das medicoes"): ["R = 4 Ohm"],
        ("Roda V, I, R, P", "TP15 P1 c)"): ["V = 3.464 V"],
        ("Roda V, I, R, P", "TP6 E7"): ["I = 2 A"],
        ("Fio R = rho l / A", "Ex5 Filamento R(T)"): ["R = 3.374 Ohm"],
        ("Fio R = rho l / A", "TP15 P1 a)"): ["A = 1.678e-08 m2"],
        ("R vs temperatura", "Ex5 Filamento R(T)"): ["R2 = 15.52 Ohm"],
        ("R vs temperatura", "TP15 P1 b)"): ["R2 = 10.97 Ohm"],
        ("Topologia (malhas)", "Ex2 Topologia"): ["Malhas elementares = 2"],
        ("Topologia (malhas)", "TP7 E2"): ["Malhas elementares = 2"],
    }

    def test_examples(self):
        seen = set()
        for t, tit, campos, fn, ex in calc_examples(c03):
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
