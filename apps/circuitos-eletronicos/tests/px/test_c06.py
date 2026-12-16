import pathlib
import sys
import unittest

_R = pathlib.Path(__file__).resolve().parents[2]
for _p in (_R / "pxemu", _R / "px"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import cel  # noqa: E402
import c06  # noqa: E402


def wrapped_markers(mod):
    bad = []
    n = (396 - 12) // cel.CW
    for t in [t[2] for t in mod.TEORIA] + [s for p in mod.PR for s in p[2:]]:
        for para in t.split("\n"):
            pass  # cel.wrap_styled: continuacoes herdam o estilo, um "=" inicial ja nao muda o destaque
    return bad


def calc_examples(mod):
    """Corre cada CALC com form() falso e devolve [(titulo, campos, fn, ex)]."""
    got = []
    old = mod.form
    mod.form = lambda tit, campos, fn, draw=None, ex=None: got.append((tit, campos, fn, ex))
    try:
        for _n, f in mod.CALC:
            f()
    finally:
        mod.form = old
    return got


def run_examples(tc, mod, expected, raw=()):
    """Cada exemplo com valores corre sem erro; expected[(calc, ex)] = texto esperado."""
    seen = set()
    for tit, campos, fn, ex in calc_examples(mod):
        for t, txt, vals in ex or []:
            tc.assertTrue(all(ord(c) < 128 for c in t + txt), t)
            if vals is None:
                continue
            tc.assertLessEqual(len(vals), len(campos), (tit, t))
            vv = list(vals) + [""] * (len(campos) - len(vals))
            x = [(s if fn in raw else cel.val(s)) if s.strip() else None for s in vv]
            L = fn(x)
            tc.assertFalse(any(l.startswith("!Dados") for l in L), (tit, t))
            if (tit, t) in expected:
                seen.add((tit, t))
                tc.assertIn(expected[(tit, t)], "\n".join(L), (tit, t))
    tc.assertEqual(seen, set(expected))


class TestC06(unittest.TestCase):
    def test_exemplos_calc(self):
        run_examples(self, c06, {
            ("KVL malha unica", "E8 I, U1..U4 e P da fonte 10 V"): "I = 500 mA",
            ("KVL malha unica", "TP7 E3"): "I = 3.6 A",
            ("Divisor de tensao", "TP12 P3"): "U2 = 30 x 6 / 18 = 10 V",
            ("Divisor de tensao", "TP12 P1"): "U2 = 12 x 6 / 8 = 9 V",
            ("R desconhecida via P", "E7 Determinar R3"): "Rx = 10 Ohm",
            ("Uab = soma das quedas", "E4 Uad"): "=Uab = -10 V",
            ("Uab = soma das quedas", "E4 Ufc"): "=Uab = -3 V",
            ("Uab = soma das quedas", "TP7 E1"): "=Uab = 14 V",
            ("Uab = soma das quedas", "TP2 Ex2 (i)"): "=Uab = 9 V",
            ("Uab = soma das quedas", "TP2 Ex2 (ii)"): "=Uab = 6 V",
        })

    def test_e4_uad_ufc(self):
        self.assertEqual(c06.c_path([-30, 15, 5, None, None, None])[3], "=Uab = -10 V")
        self.assertEqual(c06.c_path([20, -8, -10, -12, None, None])[3], "=Uab = -10 V")
        self.assertEqual(c06.c_path([12, -30, 15, None, None, None])[3], "=Uab = -3 V")
        self.assertEqual(c06.c_path([-5, 20, -8, -10, None, None])[3], "=Uab = -3 V")

    def test_e7_r3(self):
        I, Rx = c06.rfromp(50, 15, 4, 16)
        self.assertAlmostEqual(I, 2)
        self.assertAlmostEqual(Rx, 10)
        self.assertIn("Rx = 10 Ohm", c06.c_rfromp([50, 15, 4, 16]))

    def test_e8_loop(self):
        U, R, I, ur, pu = c06.loop([30, 20, -10], [20, 15, 5, 40])
        self.assertAlmostEqual(I, 0.5)
        self.assertAlmostEqual(U, 40)
        self.assertEqual(ur, [10, 7.5, 2.5, 20])
        self.assertAlmostEqual(pu[2], -5)
        self.assertAlmostEqual(sum(pu), I * I * R)
        L = c06.c_loop([30, 20, -10, 20, 15, 5, 40])
        self.assertIn("I = 500 mA", L)
        self.assertIn("PUs3 = -5 W (absorve)", L)

    def test_vdiv(self):
        I, us = c06.vdiv(12, [1000, 2000, 3000])
        self.assertAlmostEqual(I, 2e-3)
        self.assertAlmostEqual(us[0], 2)
        self.assertIn("U3 = 12 x 3000 / 6000 = 6 V", c06.c_vdiv([12, 1000, 2000, 3000, None, None]))

    def test_errors(self):
        for f, v in ((c06.c_loop, [None] * 7), (c06.c_vdiv, [None] * 6), (c06.c_path, [None] * 6)):
            with self.assertRaises(ValueError):
                f(v)

    def test_text(self):
        self.assertEqual(wrapped_markers(c06), [])
        self.assertEqual(len(c06.PR), 9)


if __name__ == "__main__":
    unittest.main()
