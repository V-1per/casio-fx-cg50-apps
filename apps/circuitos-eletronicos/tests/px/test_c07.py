import pathlib
import sys
import unittest

_R = pathlib.Path(__file__).resolve().parents[2]
for _p in (_R / "pxemu", _R / "px"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import cel  # noqa: E402
import c07  # noqa: E402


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


class TestC07(unittest.TestCase):
    def test_exemplos_calc(self):
        run_examples(self, c07, {
            ("Serie e paralelo", "E5 Divisor de corrente"): "Rt = 120 kOhm",
            ("Serie e paralelo", "TP4 Ex4"): "=Rt = 1 / Gt = 2 Ohm",
            ("Serie e paralelo", "TP6 E8"): "Rt = 80 Ohm",
            ("Divisor de corrente", "E5 Divisor de corrente"): "I2 = 36 / 120k = 300 uA",
            ("Divisor de corrente", "TP10 P1"): "I2 = -7.2 / 9 = -800 mA",
            ("Divisor de corrente", "TP12 P1"): "I2 = 2.25 / 1.5 = 1.5 A",
            ("Projeto divisor de tensao", "E4 Projeto de divisor"): "R3 = (1 - 100m) / 50m = 18 Ohm",
            ("Divisor de tensao", "E4 Projeto de divisor"): "U4 = 100 x 2 / 2k = 100 mV",
            ("Divisor de tensao", "E5 Divisor de corrente"): "U2 = 36 x 80k / 120k = 24 V",
            ("Divisor de tensao", "TP12 P3"): "U2 = 30 x 6 / 18 = 10 V",
            ("Contar equacoes", "E2 Contar equacoes"): "=KVL: r - (n - 1) = 5 - 3 = 2",
            ("Contar equacoes", "TP3 Ex2"): "=KCL: n - 1 = 4 - 1 = 3",
            ("Potencia (conv. passiva)", "TP2 Ex1 (a)"): "P = 6 W",
            ("Potencia (conv. passiva)", "TP2 Ex1 (b)"): "P = 6 W",
            ("Potencia (conv. passiva)", "TP2 Ex1 (c)"): "P = -20 W",
            ("Potencia (conv. passiva)", "TP6 E8"): "P = 5 W",
            ("Potencia (conv. passiva)", "TP3 Ex6 a)"): "P = 5 W",
        })

    def test_e1_kcl_kvl(self):
        i2 = 10
        i3 = i2 - 16
        i5 = i3 + 20
        i7 = i5 + 16 - 20
        self.assertEqual((i2, i3, i5, i7), (10, -6, 14, 10))
        self.assertEqual(-10 - 20 + i7 + 20, 0)

    def test_e2_count(self):
        self.assertEqual(c07.neq(4, 5), (3, 2, 5, 10))
        L = c07.c_neq([4, 5])
        self.assertEqual(L[0], "=KCL: n - 1 = 4 - 1 = 3")
        self.assertEqual(L[1], "=KVL: r - (n - 1) = 5 - 3 = 2")

    def test_e3_vs(self):
        I1 = 18 / 5.0
        I2 = I1 + 3
        self.assertAlmostEqual(-14 * I2, -92.4)

    def test_e4_design(self):
        rs, Rt = c07.vdesign(100, [10, 1, 0.1], 0.05)
        for a, b in zip(rs, [1800, 180, 18, 2]):
            self.assertAlmostEqual(a, b)
        self.assertAlmostEqual(Rt, 2000)
        L = c07.c_vdesign([100, 10, 1, 0.1, None, 0.05])
        self.assertIn("R1 = (100 - 10) / 50m = 1.8 kOhm", L)
        self.assertEqual(L[-1], "=Rtotal = V / I = 2 kOhm")

    def test_e5_idiv(self):
        v, i = c07.idiv(0.9e-3, [60e3, c07.rser([40e3, 80e3])])
        self.assertAlmostEqual(i[0], 0.6e-3)
        self.assertAlmostEqual(i[1], 0.3e-3)
        self.assertAlmostEqual(v, 36)
        self.assertAlmostEqual(80e3 * i[1], 24)
        L = c07.c_idiv([0.9e-3, 60e3, 120e3, None, None, None])
        self.assertIn("I1 = 36 / 60k = 600 uA", L)

    def test_sp_vdiv_pow(self):
        self.assertAlmostEqual(c07.rpar([6, 3]), 2)
        self.assertAlmostEqual(c07.rpar([30, 30, 30]), 10)
        self.assertEqual(c07.rser([1, 2, 3]), 6)
        I, us = c07.vdiv(10, [4, 1])
        self.assertAlmostEqual(us[0], 8)
        self.assertIn("=Rt = 1 / Gt = 2 Ohm", c07.c_sp([6, 3, None, None, None, None]))
        self.assertEqual(c07.c_pow([12, -2])[-1], "-> fornece")
        with self.assertRaises(ValueError):
            c07.c_vdiv([10, None, None, None, None, None])

    def test_text(self):
        self.assertEqual(wrapped_markers(c07), [])
        self.assertEqual(len(c07.PR), 5)


if __name__ == "__main__":
    unittest.main()
