import unittest
from math import sqrt

import _path  # noqa: F401
import ma5

R = 0.2
G = 9.81


class TestEx4(unittest.TestCase):
    def test_vB(self):
        L, v = ma5.energia([0.5, 0.8, 3 * sqrt(3) * R, 0, None, None, None, None])
        self.assertAlmostEqual(v, 4.59, delta=0.005)

    def test_vC(self):
        L, v = ma5.energia([0.5, 0.8, R * (2 * sqrt(3) + 1), 0, None, None, None, None])
        self.assertAlmostEqual(v, 4.26, delta=0.005)

    def test_NC(self):
        L, N = ma5.normal([0.5, 4.2611, 2 * R, 60])
        self.assertAlmostEqual(N, 25.2, delta=25.2 * 0.005)

    def test_vD(self):
        L, d = ma5.impulso([4.586, 30, 0.1, 0.1, 1])
        self.assertAlmostEqual(d["v2"], 4.01, delta=0.005)

    def test_mola(self):
        L, xi = ma5.mola([0.5, 4.010, 1000, 30, 0.1, 1])
        self.assertAlmostEqual(xi, 0.087, delta=0.0005)

    def test_energia_mola_atrito(self):
        # v2 = 0 when spring compressed xi: T1 + U_nc = V2 ... check consistency with mola()
        L, xi = ma5.mola([0.5, 4.010, 1000, 30, 0.1, 1])
        m, c = 0.5, 1000
        Unc = -0.1 * m * G * sqrt(3) / 2 * xi
        L, v = ma5.energia([m, 4.010, 0, xi * 0.5, Unc, c, 0, xi])
        self.assertAlmostEqual(v, 0, delta=1e-3)


if __name__ == "__main__":
    unittest.main()
