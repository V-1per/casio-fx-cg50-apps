import pathlib
import sys
import unittest

_R = pathlib.Path(__file__).resolve().parents[2]
for _p in ("pxemu", "px"):
    if str(_R / _p) not in sys.path:
        sys.path.insert(0, str(_R / _p))

import c09  # noqa: E402


def txt(L):
    return "\n".join(L)


class TestC09(unittest.TestCase):
    def close(self, xs, ys, p=3):
        for a, b in zip(xs, ys):
            self.assertAlmostEqual(a, b, places=p)

    def test_tp9a_escada(self):
        G = c09.escada(1, 2, 3, 4, 5)
        ref = [[1.5, -.5, 0], [-.5, .5 + 1 / 3. + .25, -.25], [0, -.25, .45]]
        for r, s in zip(G, ref):
            self.close(r, s, 9)
        x = c09.cramer(G, [1, 0, 2])[2]
        # check G x = I
        for i, b in enumerate([1, 0, 2]):
            self.assertAlmostEqual(sum(G[i][j] * x[j] for j in range(3)), b)
        t = txt(c09.c_escada([1, 2, 3, 4, 5, 1, 2]))
        self.assertIn("G11 = 1/R1 + 1/R2 = 1.5 S", t)
        self.assertIn("V3 = ", t)

    def test_tp9b_supernode(self):
        A = [[0.5, 1 / 3., -0.5], [-1, 1, 0], [0, 0, 1]]
        x = c09.cramer(A, [-7, 2.75, -10])[2]
        self.close(x, [-15.5, -12.75, -10])

    def test_tp9c(self):
        x = c09.cramer([[4, -3], [-5, 17]], [60, -6])[2]
        self.close(x, [1002 / 53., 276 / 53.])
        self.close(x, [18.906, 5.208])

    def test_p1(self):
        x = c09.cramer([[17, -5], [-5, 6]], [100, 30])[2]
        self.close(x, [750 / 77., 1010 / 77.])
        # same with the '2 nos' form after source transformation (10 V / 1 Ohm -> 10 A, 1//5)
        G = c09.g2nos(5 / 6., 2, 10)
        self.close(c09.cramer(G, [10, 3])[2], [9.740, 13.117])
        self.assertIn("9.74 V", txt(c09.c_2nos([5 / 6., 2, 10, 10, 3])))

    def test_p2(self):
        t = txt(c09.c_2nos([10, 5, 20, 2, -6]))
        self.assertIn("V1 = ", t)
        self.assertIn("= -20 V", t)
        self.assertIn("= -40 V", t)
        self.close(c09.cramer([[3, -2], [-4, 5]], [20, -120])[2], [-20, -40])

    def test_p3(self):
        x = c09.cramer([[-3, 5], [7, -5]], [30, -150])[2]
        self.close(x, [-30, -12])
        self.assertAlmostEqual(x[1] / 6, -2)
        self.assertAlmostEqual(x[0] / 10, -3)

    def test_errors(self):
        with self.assertRaises(ValueError):
            c09.c_2nos([None, None, None, 1, 1])
        with self.assertRaises(ValueError):
            c09.c_escada([1, 2, 3, None, 5, 1, 2])
        # floating node 2 (only a current source) -> singular
        self.assertIn("singular", txt(c09.c_2nos([1, None, None, 0, 1])))


    def solve(self, vals, n):
        M = [[c09.val(s) if s.strip() else 0.0 for s in vals[i * (n + 1):(i + 1) * (n + 1)]] for i in range(n)]
        return c09.cramer([r[:n] for r in M], [r[n] for r in M])[2]

    def test_ex_grids(self):
        """OPTN data of every exercise reproduces the known answers."""
        ref2 = [[18.906, 5.208], [9.740, 13.117], [-20, -40], [-30, -12], [70.82, 74.75], [30, 14.286]]
        ref3 = [[-15.5, -12.75, -10], [30, 14.286, 24.286], [-3.100, -8.032, -5.980], [10, 12, 8]]
        self.assertEqual(len(c09.EX2), len(ref2))
        self.assertEqual(len(c09.EX3), len(ref3))
        for (t, e, v), r in zip(c09.EX2, ref2):
            self.assertEqual(len(v), 6, t)
            self.close(self.solve(v, 2), r, 2)
        for (t, e, v), r in zip(c09.EX3, ref3):
            self.assertEqual(len(v), 12, t)
            self.close(self.solve(v, 3), r, 2)
        self.assertIn("V1 = ", txt(c09.msolve(c09.EX3[0][2], 3, "V", "V")))
        ref = [[-20, -40], [9.740, 13.117], [70.82, 74.75]]
        for (t, e, v), r in zip(c09.EXN, ref):
            x = [c09.val(s) for s in v]
            self.close(c09.cramer(c09.g2nos(*x[:3]), x[3:])[2], r, 2)
            self.assertIn("V2 = ", txt(c09.c_2nos(x)))


if __name__ == "__main__":
    unittest.main()
