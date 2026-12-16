import unittest
from math import sqrt

import _path  # noqa: F401
import mech
import mpre
import ma4


class TestMA4(unittest.TestCase):
    def test_rolamento_15_118(self):
        s = mech.solve(mpre.p15_118()[1])
        for k, ang in ((2, 90), (3, -90)):
            L, d = ma4.rolar([40, 20, -32, -10, 500, ang])
            for c in (0, 1):
                self.assertAlmostEqual(d["v"][c], s["v"][k][c], places=6)
                self.assertAlmostEqual(d["a"][c], s["a"][k][c], places=6)

    def test_contact_point(self):
        L, d = ma4.rolar([0.5, 0, 2, 0, 0.5, -90])
        self.assertAlmostEqual(d["v"][0], 0)
        self.assertAlmostEqual(d["v"][1], 0)
        self.assertAlmostEqual(d["a"][1], 4 / 0.5)   # w^2 R para o centro

    def test_rel_acc(self):
        L, a = ma4.arel([0, -3240, 0, 7.2, 225, 90])
        self.assertAlmostEqual(a[0], -648)
        self.assertAlmostEqual(a[1], -1620)


if __name__ == "__main__":
    unittest.main()
