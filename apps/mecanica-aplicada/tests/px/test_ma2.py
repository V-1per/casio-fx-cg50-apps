import unittest
from math import sqrt

import _path  # noqa: F401
import ma2


class TestMA2(unittest.TestCase):
    def test_ex2_lei(self):
        c2, c1, c0 = ma2.lei2(14, 5, 2, 168)
        self.assertAlmostEqual(c0, 14)
        self.assertAlmostEqual(c1, 5)
        self.assertAlmostEqual(c2, 36)

    def test_ex2_polias(self):
        # R2, r2, R3, rM, v carga, a carga  (t=1: v=72*1+5=77, a=72)
        L, d = ma2.polias([50, 25, 65, 40, 77, 72])
        self.assertAlmostEqual(d["w3"], 2.369, places=3)
        self.assertAlmostEqual(d["e3"], 2.215, places=3)
        self.assertAlmostEqual(d["an"], 224.5, delta=0.3)
        self.assertAlmostEqual(d["at"], 88.6, delta=0.1)
        self.assertAlmostEqual(d["a"], 241.4, delta=0.3)

    def test_15_21(self):
        # raio 150 mm, correia v=400 mm/s, at=250 mm/s^2, ponto no raio 150
        L, d = ma2.correia([150, 400, 250, 150])
        self.assertAlmostEqual(d["w"], 400 / 150)
        self.assertAlmostEqual(d["al"], 250 / 150)
        self.assertAlmostEqual(d["an"], 400 ** 2 / 150)
        self.assertAlmostEqual(d["a"], sqrt(250 ** 2 + (400 ** 2 / 150) ** 2))

    def test_15_50(self):
        L, wB = ma2.engrenagem([-120, -90, 60, 90])
        self.assertAlmostEqual(wB, -70)

    def test_lei_passos(self):
        L = ma2.c_lei([14, 5, 2, 168, 1])
        self.assertTrue(any("77" in s for s in L))


if __name__ == "__main__":
    unittest.main()
