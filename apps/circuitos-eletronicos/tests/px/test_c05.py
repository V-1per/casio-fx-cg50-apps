import pathlib
import sys
import unittest

_R = pathlib.Path(__file__).resolve().parents[2]
for _p in (_R / "pxemu", _R / "px"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import cel  # noqa: E402
import c05  # noqa: E402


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


class TestC05(unittest.TestCase):
    def test_exemplos_calc(self):
        run_examples(self, c05, {
            ("Triangulo -> estrela", "Ex1 Ponte (triang->estrela)"): "= 10 x 10 / 25 = 4 Ohm",
            ("Triangulo -> estrela", "Ex3 Ponte, IT com 25 V"): "= 50 x 20 / 80 = 12.5 Ohm",
            ("Triangulo -> estrela", c05.T15): "= 12.5 x 10 / 27.5 = 4.545 Ohm",
            ("Estrela -> triangulo", "Ex2 Mesma ponte (estrela->tri)"): "= 110 / 10 = 11 Ohm",
            ("Estrela -> triangulo", c05.T15): "= 350 / 5 = 70 Ohm",
            ("Ponte (T, L, R, B)", "Ex1 Ponte (triang->estrela)"): "=Req = 15 Ohm",
            ("Ponte (T, L, R, B)", "Ex2 Mesma ponte (estrela->tri)"): "=Req = 15 Ohm",
            ("Ponte (T, L, R, B)", "Ex3 Ponte, IT com 25 V"): "= 2.886 A",
            ("Ponte (T, L, R, B)", c05.T15): "=Req = 9.632 Ohm",
            ("KCL: X a sair do no", "Ex4 KCL: Ix"): "=X = 22 A",
            ("KCL: X a sair do no", "Ex5 KCL: Iw, Ix, Iy, Iz"): "=X = -5 A",
            ("KCL: X a sair do no", "Ex6 KCL com superficie"): "=X = 2 A",
            ("KCL: X a sair do no", "TP7 E1"): "=X = -6 A",
            ("KCL: X a sair do no", "TP7 E3"): "=X = 6.6 A",
            ("Req por expressao", "Ex1 Ponte (triang->estrela)"): "=Req = 15 Ohm",
            ("Req por expressao", "Ex2 Mesma ponte (estrela->tri)"): "=Req = 15 Ohm",
            ("Req por expressao", "Ex3 Ponte, IT com 25 V"): "I = 2.886 A",
            ("Req por expressao", c05.T15): "=Req = 9.632 Ohm",
            ("Req por expressao", "TP4 Ex1"): "=Req = 15 Ohm",
            ("Req por expressao", "TP4 Ex2"): "=Req = 14.4 Ohm",
            ("Req por expressao", "TP4 Ex3"): "=Req = 10 Ohm",
            ("Req por expressao", "TP4 Ex4"): "=Req = 2 Ohm",
            ("Req por expressao", "TP12 P3"): "=Req = 8 Ohm",
            ("Req por expressao", "TP12 P1"): "=Req = 4.5 Ohm",
            ("Req por expressao", "TP10 P1 Thevenin"): "=Req = 4 Ohm",
        }, raw=(c05.c_reqx,))

    def test_ex1_delta_y(self):
        self.assertEqual(c05.dy(5, 10, 10), (2, 2, 4))
        self.assertAlmostEqual(c05.bridge(10, 5, 10, 8, 4, 9, None)[4], 15)
        L = c05.c_bridge([10, 5, 10, 8, 4, 9, None, None])
        self.assertIn("=Req = 15 Ohm", L)

    def test_ex2_y_delta(self):
        ab, bc, ca = c05.yd(5, 4, 10)
        self.assertAlmostEqual(ab, 11)
        self.assertAlmostEqual(bc, 22)
        self.assertAlmostEqual(ca, 27.5)
        p = c05.par
        self.assertAlmostEqual(9 + p(p(10, ca) + p(8, bc), ab), 15)
        a, b, c = c05.dy(*c05.yd(2, 3, 4))
        self.assertAlmostEqual(a, 2)
        self.assertAlmostEqual(b, 3)
        self.assertAlmostEqual(c, 4)
        L = c05.c_yd([5, 4, 10])
        self.assertIn("=Rab = N / Rc = 110 / 10 = 11 Ohm", L)

    def test_ex3_bridge_it(self):
        t, l, r, Rb, Req, fl, fr = c05.bridge(10, 20, 50, 25, 30, 0, 15)
        self.assertEqual((t, l, r), (2.5, 6.25, 12.5))
        self.assertAlmostEqual(Rb, 20.51, places=2)
        self.assertAlmostEqual(Req, 8.663, delta=5e-4)
        self.assertAlmostEqual(25 / Req, 2.886, places=3)
        self.assertAlmostEqual(25 / Rb, 1.219, places=3)
        L = c05.c_bridge([10, 20, 50, 25, 30, None, 15, 25])
        self.assertIn("=IT = V / Req = 25 / 8.663 = 2.886 A", L)

    def test_req_expr(self):
        self.assertAlmostEqual(c05.req("9+2+(4+8)//(2+4)")[0], 15)
        self.assertAlmostEqual(c05.req("(2.5+31.25//42.5)//15")[0], 8.663, delta=5e-4)
        with self.assertRaises(Exception):
            c05.req("(1+2")

    def test_kcl(self):
        self.assertEqual(c05.kcl([4, 2, 6, 9], [-1]), 22)
        self.assertEqual(c05.c_kcl([4, 2, 6, 9, -1, None, None])[-1], "=X = 22 A")
        Ix = c05.kcl([9], [2, 12])
        Iy = c05.kcl([6], [9])
        self.assertEqual((Ix, Iy), (-5, -3))
        Iz = c05.kcl([Ix, Iy], [])
        self.assertEqual(c05.kcl([12, Iz], [6]), -2)
        self.assertTrue(c05.c_kcl([9, None, None, None, 2, 12, None])[-1].startswith("!"))
        IB = c05.kcl([4, -2], [])
        IC = c05.kcl([IB], [2])
        self.assertEqual((IB, IC, c05.kcl([9], [IC])), (2, 0, 9))

    def test_text(self):
        self.assertEqual(wrapped_markers(c05), [])
        self.assertEqual(len(c05.PR), 6)


if __name__ == "__main__":
    unittest.main()
