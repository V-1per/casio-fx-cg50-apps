"""MA3/MA4: formulas fechadas (biela.py) e solver (mech.py) tem de concordar nos problemas dos slides."""
import unittest
from math import sqrt, pi, sin, cos, radians

import _path  # noqa: F401
import biela
import mech
import mpre


def by_name(mod_list, prefix):
    for f in mod_list:
        t, m = f()
        if t.startswith(prefix):
            return m
    raise KeyError(prefix)


class TestCrank(unittest.TestCase):
    def cmp(self, prefix, tipo, rr, l, h, th, w):
        m = by_name(mpre.lista(), prefix)
        s = mech.solve(m)
        d, L = biela.crank(tipo, rr, l, h, th, w)
        self.assertAlmostEqual(s["w"][1], d["wBD"], places=6)
        iD = 2
        for k in (0, 1):
            self.assertAlmostEqual(s["v"][iD][k], d["vD"][k], places=5)
            self.assertAlmostEqual(s["a"][iD][k], d["aD"][k], places=3)
        self.assertAlmostEqual(s["al"][1], d["alBD"], places=5)
        return d

    def test_15_55(self):
        w = 160 * pi / 30
        d = self.cmp("15.55a", "H", 150, 500, 300, 0, w)
        self.assertAlmostEqual(d["vD"][0], 112.5 * w, places=6)           # 1885 mm/s
        d = self.cmp("15.55b", "H", 150, 500, 300, 90, w)
        self.assertAlmostEqual(d["wBD"], 0, places=9)

    def test_15_56(self):
        self.cmp("15.56", "H", 150, 500, 300, 60, 160 * pi / 30)

    def test_15_57(self):
        w = -1000 * pi / 30
        d = self.cmp("15.57a", "V", 60, 160, 0, 0, w)
        self.assertAlmostEqual(abs(d["wBD"]), 60 * abs(w) / 160, places=6)  # 39.27 rad/s
        self.assertAlmostEqual(d["vD"][1], 0, places=9)
        d = self.cmp("15.57b", "V", 60, 160, 0, 90, w)
        self.assertAlmostEqual(abs(d["vD"][1]), 60 * abs(w), places=6)      # 6283 mm/s
        self.assertAlmostEqual(d["wBD"], 0, places=9)

    def test_15_58(self):
        self.cmp("15.58", "V", 60, 160, 0, 60, -1000 * pi / 30)

    def test_15_122(self):
        d = self.cmp("15.122", "H", 75, 250, 150, 0, 16.0)
        # B=(75,0), D=(275,150): vB=(0,1200), wBD=-6, vD=900; aB=(-19200,0)
        self.assertAlmostEqual(d["wBD"], -6.0, places=9)
        self.assertAlmostEqual(d["vD"][0], 900.0, places=6)
        # aD: c = aB - 36 (200,150) = (-26400, -5400); alBD = 5400/200 = 27; aD = -26400 - 27*150 = -30450
        self.assertAlmostEqual(d["alBD"], 27.0, places=6)
        self.assertAlmostEqual(d["aD"][0], -30450.0, places=3)

    def test_15_125_126(self):
        for nm, th in (("15.125", 60), ("15.126", 120)):
            self.cmp(nm, "V", 50, 150, 0, th, -900 * pi / 30)


class TestGuias(unittest.TestCase):
    def test_15_38(self):
        m = by_name(mpre.lista(), "15.38")
        s = mech.solve(m)
        d, L = biela.guias2(500, -50, 90, 165, 2, 150)
        self.assertAlmostEqual(s["w"][0], d["w"], places=9)
        self.assertAlmostEqual(s["v"][0][1], d["sA"], places=6)

    def test_15_39(self):
        m = by_name(mpre.lista(), "15.39")
        s = mech.solve(m)
        d, L = biela.guias2(500, -60, 90, 165, 1, -250)
        self.assertAlmostEqual(s["w"][0], d["w"], places=9)
        u = (cos(radians(165)), sin(radians(165)))
        self.assertAlmostEqual(s["v"][1][0] * u[0] + s["v"][1][1] * u[1], d["sB"], places=6)

    def test_15_84(self):
        m = by_name(mpre.lista(), "15.84")
        s = mech.solve(m)
        d, L = biela.guias2(400, 30, 0, 90, 2, -1000, 800)
        self.assertAlmostEqual(s["w"][0], d["w"], places=9)
        for k in (0, 1):
            self.assertAlmostEqual(s["v"][2][k], d["vD"][k], places=6)
        self.assertAlmostEqual(d["w"], -1000 / (400 * sin(radians(60))), places=9)   # -2.887


class TestOutros(unittest.TestCase):
    def test_15_82(self):
        s = mech.solve(by_name(mpre.lista(), "15.82"))
        self.assertAlmostEqual(s["w"][1], 12.0, places=9)
        vm = s["v"][4]
        self.assertAlmostEqual(vm[0], -1.5, places=9)       # (vB + vD)/2 = ((-3,0)+(0,-7.2))/2
        self.assertAlmostEqual(vm[1], -3.6, places=9)

    def test_15_129(self):
        s = mech.solve(by_name(mpre.lista(), "15.129"))
        self.assertAlmostEqual(s["w"][1], 0, places=9)
        self.assertAlmostEqual(s["al"][1], 7.2, places=6)
        aD = s["a"][3]
        self.assertAlmostEqual(aD[0], -648, places=4)
        self.assertAlmostEqual(aD[1], -1620, places=4)
        aE = s["a"][4]
        self.assertAlmostEqual(aE[0], -1296, places=4)
        self.assertAlmostEqual(aE[1], 0, places=4)

    def test_15_118(self):
        s = mech.solve(by_name(mpre.lista(), "15.118"))
        w = s["w"][0]
        al = s["al"][0]
        self.assertAlmostEqual(abs(w), 32 / 40, places=9)
        self.assertAlmostEqual(abs(al), 10 / 40, places=9)
        # aA = aC + al k x (0,500) - w^2 (0,500)
        u = (cos(radians(20)), sin(radians(20)))
        aC = (-10 * u[0], -10 * u[1])
        aA = (aC[0] - al * 500, aC[1] - w * w * 500)
        for k in (0, 1):
            self.assertAlmostEqual(s["a"][2][k], aA[k], places=6)

    def test_ex3_matches_sheet(self):
        s = mech.solve(mpre.ex3()[1])
        self.assertAlmostEqual(abs(s["v"][2][1]), 8.66, delta=0.005)
        self.assertAlmostEqual(abs(s["al"][1]), 0.337, delta=0.0005)


if __name__ == "__main__":
    unittest.main()
