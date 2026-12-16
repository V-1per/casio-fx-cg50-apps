import unittest
from math import sqrt

import _path  # noqa: F401
import ma1


class TestMA1(unittest.TestCase):
    def test_ex1(self):
        r = ma1.ponto("2*t", "4*t^2-1", "4*t", 0.25)
        self.assertEqual(tuple(round(c, 9) for c in r["r"]), (0.5, -0.75, 1.0))
        self.assertAlmostEqual(r["vmod"], sqrt(24))
        self.assertAlmostEqual(r["at"], 8 / sqrt(6))
        self.assertAlmostEqual(r["an"], 4 / 3 * sqrt(30))
        self.assertAlmostEqual(r["rho"], 3 * sqrt(30) / 5)
        for a, b in zip(r["et"], (1 / sqrt(6), 1 / sqrt(6), 2 / sqrt(6))):
            self.assertAlmostEqual(a, b)
        an = r["anv"]
        for a, b in zip(an, (-4 / 3, 20 / 3, -8 / 3)):
            self.assertAlmostEqual(a, b)

    def test_passos_ponto(self):
        L = ma1.passos_ponto(["2*t", "4*t^2-1", "4*t", 0.25])
        txt = "\n".join(L)
        self.assertIn("rho", txt)

    def test_11_136(self):
        L, x = ma1.an_rho([None, 24, 3 * 9.81])
        self.assertAlmostEqual(x, sqrt(3 * 9.81 * 24))

    def test_11_135(self):
        L, x = ma1.an_rho([72 / 3.6, None, 0.7])
        self.assertAlmostEqual(x, 400 / 0.7)

    def test_an_rho_needs_one_blank(self):
        with self.assertRaises(ValueError):
            ma1.an_rho([1, 2, 3])

    def test_circular(self):
        L, d = ma1.circular([2, 3, 0.5])  # r, w, alfa
        self.assertAlmostEqual(d["v"], 6)
        self.assertAlmostEqual(d["an"], 18)
        self.assertAlmostEqual(d["at"], 1)


if __name__ == "__main__":
    unittest.main()
