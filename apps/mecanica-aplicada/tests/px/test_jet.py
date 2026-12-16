import unittest

import _path  # noqa: F401
import jet


class TestJet(unittest.TestCase):
    def close(self, a, b):
        for x, y in zip(a, b):
            self.assertAlmostEqual(x, y, places=9)

    def test_poly(self):
        self.close(jet.ev("4*t^2-1", 0.25), (-0.75, 2.0, 8.0))

    def test_trig(self):
        self.close(jet.ev("2*sin(3*t)", 0), (0, 6, 0))
        self.close(jet.ev("cos(t)", 0), (1, 0, -1))

    def test_div_sqrt(self):
        self.close(jet.ev("1/t", 2), (0.5, -0.25, 0.25))
        self.close(jet.ev("sqrt(t)", 4), (2, 0.25, -1 / 32))

    def test_implicit_mult(self):
        self.close(jet.ev("2t", 3), (6, 2, 0))
        self.close(jet.ev("3e-1*t", 1), (0.3, 0.3, 0))

    def test_const(self):
        self.close(jet.ev("5", 1), (5, 0, 0))

    def test_bad_expr(self):
        with self.assertRaises(ValueError):
            jet.ev("4*t^", 1)
        with self.assertRaises(ValueError):
            jet.ev("q+t", 1)


if __name__ == "__main__":
    unittest.main()
