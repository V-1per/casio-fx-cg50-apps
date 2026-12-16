import pathlib
import sys
import unittest

_R = pathlib.Path(__file__).resolve().parents[2]
for _p in ("pxemu", "px"):
    if str(_R / _p) not in sys.path:
        sys.path.insert(0, str(_R / _p))

import c10  # noqa: E402


def txt(L):
    return "\n".join(L)


class TestC10(unittest.TestCase):
    def close(self, xs, ys, p=3):
        for a, b in zip(xs, ys):
            self.assertAlmostEqual(a, b, places=p)

    def test_p1_superposition(self):
        ix1 = 3 / (6 + 9.)
        ix2 = -c10.div(2, 9, 6)[1]          # 2 A only: I in 9 Ohm = 2 x 6 / 15
        self.assertAlmostEqual(ix1, 0.2)
        self.assertAlmostEqual(ix2, -0.8)
        t = txt(c10.c_sup([0.2, -0.8, None, None, 9]))
        self.assertIn("Total = -0.6", t)
        self.assertIn("3.24 W", t)
        self.assertIn("!Errado", t)
        t = txt(c10.c_div([9, 6, None, 2]))
        self.assertIn("I2 = 2 x 9 / 15 = 1.2 A", t)
        self.assertIn("I1 = 2 x 6 / 15 = 800 mA", t)
        # nodal check: (Vx-3)/6 + Vx/9 + 2 = 0
        Vx = (3 / 6. - 2) / (1 / 6. + 1 / 9.)
        self.assertAlmostEqual(Vx, -5.4)
        self.assertAlmostEqual(Vx / 9, ix1 + ix2)

    def test_p1_thevenin(self):
        self.assertAlmostEqual(4 * 12 / 16. + 1, 4)
        Vx = (32 / 4. + 2) / (1 / 4. + 1 / 12.)
        self.assertAlmostEqual(Vx, 30)
        for RL, il in ((6, 3), (16, 1.5), (36, 0.75)):
            self.assertAlmostEqual(c10.load(30, 4, RL)[0], il)
        t = txt(c10.c_thev([30, None, 4, 6]))
        self.assertIn("IN = 7.5 A", t)
        self.assertIn("IL = 30 / (4 + 6) = 3 A", t)
        self.assertIn("Pmax = 30^2 / (4 x 4) = 56.25 W", t)

    def test_p4_supernode(self):
        # 7v1-2v2-5v3=60 ; -14v1+9v2+12v3=0 ; -v2+v3=10
        A = [[7, -2, -5], [-14, 9, 12], [0, -1, 1]]
        b = [60, 0, 10]
        import c09
        self.close(c09.cramer(A, b)[2], [30, 100 / 7., 170 / 7.])

    def test_tf_thev_load(self):
        self.assertAlmostEqual(c10.tf(1, 12, 4), 3)
        self.assertAlmostEqual(c10.tf(2, 3, 4), 12)
        self.assertIn("Is = 12 / 4 = 3 A", txt(c10.c_tf([12, None, 4])))
        self.assertIn("Vs = 4 x 3 = 12 V", txt(c10.c_tf([None, 3, 4])))
        self.assertIn("R = 12 / 3 = 4 Ohm", txt(c10.c_tf([12, 3, None])))
        self.close(c10.thev(None, 2, 4.5), [9, 2, 4.5])
        self.close(c10.thev(9, None, 4.5), [9, 2, 4.5])
        self.close(c10.thev(9, 2, None), [9, 2, 4.5])
        self.close(c10.load(9, 4.5, 1.5), [1.5, 2.25, 3.375])
        self.close(c10.div(10, 1, 4), [2, 8])

    def test_errors(self):
        with self.assertRaises(ValueError):
            c10.c_tf([12, None, None])
        with self.assertRaises(ValueError):
            c10.c_thev([9, None, None, None])
        with self.assertRaises(ValueError):
            c10.c_sup([None, None, None, None, 3])
        with self.assertRaises(ValueError):
            c10.c_div([None, 2, 1, 1])


    def test_ex_values(self):
        """OPTN data of every exercise reproduces the known answers."""
        V = lambda v: [c10.val(s) if s.strip() else None for s in v]  # noqa: E731
        for (t, e, v), r in zip(c10.EXT, ["= 8 A", "= 500 mA", "= 3 A", "= 4 A", "= 10 A"]):
            self.assertIn(r, txt(c10.c_tf(V(v))), t)
        ref = ["IL = 30 / (4 + 6) = 3 A", "VL = 1 x 2 = 2 V", "IL = 9 / (4.5 + 1.5) = 1.5 A",
               "IN = 4.987 mA", "IN = 2 A", "Vth = 4 V"]
        self.assertEqual(len(c10.EXH), len(ref))
        for (t, e, v), r in zip(c10.EXH, ref):
            self.assertIn(r, txt(c10.c_thev(V(v))), t)
        ref = ["V2 = 3 x 9 / 15 = 1.8 V", "V2 = 30 x 6 / 18 = 10 V", "I2 = 3 x 6 / 9 = 2 A",
               "V2 = 20 x 5 / 25 = 4 V", "= 600 uA"]
        self.assertEqual(len(c10.EXD), len(ref))
        for (t, e, v), r in zip(c10.EXD, ref):
            self.assertIn(r, txt(c10.c_div(V(v))), t)
        self.assertIn("I1 = 2 x 9 / 15 = 1.2 A", txt(c10.c_div(V(c10.EXD[0][2]))))
        self.assertIn("Total = -0.6", txt(c10.c_sup(V(["0.2", "-0.8", "", "", ""]))))


if __name__ == "__main__":
    unittest.main()
