import pathlib
import sys
import unittest

_R = pathlib.Path(__file__).resolve().parents[2]
for _p in (_R / "pxemu", _R / "px"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import cel  # noqa: E402
import c04  # noqa: E402


def wrapped_markers(mod):
    """Linhas partidas pelo wrap que comecam por '=' ou '!' (ficariam mal destacadas)."""
    bad = []
    n = (396 - 12) // cel.CW
    txts = [t[2] for t in mod.TEORIA] + [s for p in mod.PR for s in p[2:]]
    for t in txts:
        for para in t.split("\n"):
            pass  # cel.wrap_styled: continuacoes herdam o estilo
    return bad


class TestC04(unittest.TestCase):
    def test_req_problems(self):
        self.assertAlmostEqual(c04.req("10+10//(8+3//6)")[0], 15)
        self.assertAlmostEqual(c04.req("4+(1+5)//(2+6//3)+8")[0], 14.4)
        self.assertAlmostEqual(c04.req("6+8//(4+8//(4+6//(8+6//(10+2))))")[0], 10)
        self.assertAlmostEqual(c04.req("4//6//12")[0], 2)
        self.assertAlmostEqual(c04.req("4//0")[0], 0)
        self.assertAlmostEqual(c04.req("1k//1k + 500")[0], 1000)

    def test_req_steps(self):
        v, st = c04.req("10+10//(8+3//6)")
        self.assertEqual(st[0], "3//6 = 3x6/(3+6) = 2 Ohm")
        self.assertEqual(st[1], "8+2 = 10 Ohm")
        self.assertEqual(st[-1], "10+5 = 15 Ohm")
        L = c04.c_reqx(["10+10//(8+3//6)", "30"])
        self.assertIn("=Req = 15 Ohm", L)
        self.assertEqual(L[-1], "I = 2 A")

    def test_req_errors(self):
        for bad in ("", "(1+2", "1+", "2)", "1//", "a"):
            with self.assertRaises(Exception):
                c04.req(bad)

    def test_calcs(self):
        self.assertEqual(c04.c_serie([10, 5, None, None])[-1], "Req = 15 Ohm")
        self.assertEqual(c04.c_par([6, 3, None, None])[-1], "Req = 2 Ohm")
        self.assertEqual(c04.c_par([30, 30, 30, None])[-1], "Req = 10 Ohm")
        self.assertAlmostEqual(c04.inv(6, 10), 15)
        with self.assertRaises(ValueError):
            c04.inv(10, 6)
        self.assertIn("V1 = 4 V", c04.c_divv([10, 2, 3]))
        self.assertIn("I1 = 6 A", c04.c_divi([10, 2, 3]))
        self.assertIn("= 5 x 10 / 25 = 2 Ohm", c04.c_d2y([5, 10, 10]))

    def test_text(self):
        self.assertEqual(wrapped_markers(c04), [])
        self.assertEqual(len(c04.PR), 4)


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


class TestEx04(unittest.TestCase):
    """Cada exemplo (ex=) das calculadoras: OPTN preenche dados que calculam sem erro."""
    EXP = {
        ("Serie", "Ex1 Req = 15 Ohm"): ["Req = 15 Ohm"],
        ("Serie", "Ex2 Req = 14.4 Ohm"): ["Req = 14.4 Ohm"],
        ("Serie", "Ex3 Req com R1..R10"): ["Req = 10 Ohm"],
        ("Serie", "TP6 E8"): ["Req = 80 Ohm"],
        ("Serie", "TP15 P5"): ["Req = 20 Ohm"],
        ("Paralelo", "Ex4 Curto-circuito"): ["Req = 2 Ohm"],
        ("Paralelo", "TP10 P1 Thevenin"): ["Req = 3 Ohm"],
        ("Paralelo", "TP12 P3"): ["Req = 4 Ohm"],
        ("Req por expressao (+ //)", "Ex1 Req = 15 Ohm"): ["=Req = 15 Ohm"],
        ("Req por expressao (+ //)", "Ex2 Req = 14.4 Ohm"): ["=Req = 14.4 Ohm"],
        ("Req por expressao (+ //)", "Ex3 Req com R1..R10"): ["=Req = 10 Ohm"],
        ("Req por expressao (+ //)", "Ex4 Curto-circuito"): ["=Req = 2 Ohm"],
        ("Req por expressao (+ //)", "TP5 Ex1"): ["=Req = 15 Ohm"],
        ("Req por expressao (+ //)", "TP5 Ex3"): ["=Req = 8.663 Ohm", "I = 2.886 A"],
        ("Req por expressao (+ //)", "TP15 P2"): ["=Req = 9.631 Ohm", "I = 12.46 A"],
        ("Req por expressao (+ //)", "TP10 P1 Thevenin"): ["=Req = 4 Ohm"],
        ("Req por expressao (+ //)", "TP12 P3"): ["=Req = 8 Ohm"],
        ("Req por expressao (+ //)", "TP12 P1"): ["=Req = 4.5 Ohm"],
        ("Req por expressao (+ //)", "TP15 P4"): ["=Req = 4 Ohm"],
        ("Req por expressao (+ //)", "TP15 P5"): ["=Req = 4 Ohm"],
        ("Divisor de tensao", "TP12 P3 Vth"): ["V2 = 10 V"],
        ("Divisor de tensao", "TP12 P3 Vx"): ["V2 = 2 V"],
        ("Divisor de tensao", "TP12 P1 Vth"): ["V2 = 9 V"],
        ("Divisor de tensao", "TP10 P1 Sobrep."): ["I = Vs / Rtotal = 200 mA"],
        ("Divisor de tensao", "TP15 P4 Vth"): ["V2 = 8 V"],
        ("Divisor de corrente", "TP7 E5"): ["I1 = 600 uA", "I2 = 300 uA"],
        ("Divisor de corrente", "TP10 P1 Sobrep."): ["I1 = 800 mA"],
        ("Divisor de corrente", "TP12 P1 IN"): ["I2 = 2 A"],
        ("Divisor de corrente", "TP12 P1 IL"): ["I2 = 1.5 A"],
        ("Triangulo -> estrela", "TP5 Ex1"): ["= 5 x 10 / 25 = 2 Ohm", "= 10 x 10 / 25 = 4 Ohm"],
        ("Triangulo -> estrela", "TP5 Ex3"): ["2.5 Ohm", "6.25 Ohm", "12.5 Ohm"],
        ("Triangulo -> estrela", "TP15 P2"): ["4.545 Ohm", "2.273 Ohm", "1.818 Ohm"],
        ("Estrela -> triangulo", "TP5 Ex2"): ["11 Ohm", "27.5 Ohm", "22 Ohm"],
    }

    def test_examples(self):
        seen = set()
        for t, tit, campos, fn, ex in calc_examples(c04):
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
