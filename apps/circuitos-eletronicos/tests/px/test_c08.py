import pathlib
import sys
import unittest

_R = pathlib.Path(__file__).resolve().parents[2]
for _p in ("pxemu", "px"):
    if str(_R / _p) not in sys.path:
        sys.path.insert(0, str(_R / _p))

import c08  # noqa: E402


def txt(L):
    return "\n".join(L)


class TestC08(unittest.TestCase):
    def close(self, xs, ys, p=3):
        for a, b in zip(xs, ys):
            self.assertAlmostEqual(a, b, places=p)

    def test_p1_cramer(self):
        A, b = [[10, -6], [-6, 15]], [8, 22]
        D, Dk, x = c08.cramer(A, b)
        self.assertEqual((D, Dk), (114, [252, 268]))
        self.close(x, [2.211, 2.351])
        self.assertAlmostEqual(x[0] - x[1], -0.140, places=3)
        t = txt(c08.cramer_steps(A, b))
        for s in ("D = 150 - 36 = 114", "= 252", "= 268", "I1 = 252 / 114 = 2.211 A", "2.351 A"):
            self.assertIn(s, t)

    def test_p2_sarrus(self):
        A = [[20, -4, -10], [-4, 18, -11], [-10, -11, 30]]
        b = [30, -18, 20]
        D, Dk, x = c08.cramer(A, b)
        self.assertAlmostEqual(D, 5220)
        self.close(Dk, [12910, 3100, 8920], 6)
        self.close(x, [2.473, 0.594, 1.709])
        t = txt(c08.cramer_steps(A, b))
        for s in ("= 5220", "= 12910", "= 3100", "= 8920", "2.473 A", "593.9 mA", "1.709 A"):
            self.assertIn(s, t)

    def test_e3(self):
        D, Dk, x = c08.cramer([[3, 7, -5], [1, 0, 8], [2, -1, 3]], [-7, 4, 1])
        self.assertEqual(D, 120)
        self.assertEqual(Dk, [-64, -44, 68])
        self.close(x, [-0.533, -0.367, 0.567])

    def test_p3_and_e2(self):
        D, Dk, x = c08.cramer([[15, -5, 0], [0, 1, 0], [0, -20, 22]], [10, -4, 20])
        self.close(x, [-0.667, -4, -2.727])
        # E2 supermesh with I2 = 2: 2 I1 + 3 I3 = 11.25 ; -I1 + I3 = 5
        D, Dk, x = c08.cramer([[2, 3], [-1, 1]], [11.25, 5])
        self.close(x, [-0.75, 4.25])

    def test_mesh2(self):
        I1, I2, Vo = c08.mesh2(10, 20, 4, 2, 6)
        D, Dk, x = c08.cramer([[10, -6], [-6, 8]], [10, -20])
        self.close([I1, I2, Vo], [x[0], x[1], 6 * (x[0] - x[1])], 9)
        t = txt(c08.c_mesh2([10, 20, 4, 2, 6]))
        self.assertIn("Vo = ", t)
        self.assertIn("13.64 V", t)
        with self.assertRaises(ValueError):
            c08.c_mesh2([10, None, 4, 2, 6])

    def test_singular(self):
        self.assertIsNone(c08.cramer([[1, 2], [2, 4]], [3, 6])[2])
        self.assertIsNone(c08.cramer([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [1, 2, 3])[2])
        self.assertIn("singular", txt(c08.cramer_steps([[1, 2], [2, 4]], [3, 6])))


    def solve(self, vals, n):
        M = [[c08.val(s) if s.strip() else 0.0 for s in vals[i * (n + 1):(i + 1) * (n + 1)]] for i in range(n)]
        return c08.cramer([r[:n] for r in M], [r[n] for r in M])[2]

    def test_ex_grids(self):
        """OPTN data of every exercise reproduces the known answers."""
        ref2 = [[2.211, 2.351], [-0.75, 4.25], [2, 1], [2.625, 1.5]]
        ref3 = [[2.473, 0.594, 1.709], [-0.533, -0.367, 0.567], [-0.667, -4, -2.727], [-0.75, 2, 4.25],
                [-0.6865e-3, 2.962e-3, 0.2865e-3]]
        self.assertEqual(len(c08.EX2), len(ref2))
        self.assertEqual(len(c08.EX3), len(ref3))
        for (t, e, v), r in zip(c08.EX2, ref2):
            self.assertEqual(len(v), 6, t)
            self.close(self.solve(v, 2), r)
        for (t, e, v), r in zip(c08.EX3, ref3):
            self.assertEqual(len(v), 12, t)
            self.close(self.solve(v, 3), r, 6 if "TP12" in t else 3)
        self.assertIn("I1 = 252 / 114 = 2.211 A", txt(c08.msolve(c08.EX2[0][2], 2)))
        self.assertIn("2.962 mA", txt(c08.msolve(c08.EX3[4][2], 3)))
        self.assertIsNone(c08.EXM[0][2])
        self.close(c08.mesh2(*[c08.val(s) for s in c08.EXM[1][2]])[1:2], [1])   # Vx = 2 x 1 A
        self.close(c08.mesh2(*[c08.val(s) for s in c08.EXM[2][2]])[1:2], [1.5])  # IL


if __name__ == "__main__":
    unittest.main()
