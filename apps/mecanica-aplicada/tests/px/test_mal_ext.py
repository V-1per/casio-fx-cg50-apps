import unittest
from math import pi

import _path  # noqa: F401
import gint
import mal


class TestMalExt(unittest.TestCase):
    def test_txt_field(self):
        got = []

        def fn(v):
            got.append(v)
            return ["ok"]
        gint.reset()
        gint.feed("2", "MUL", "XOT", "SQUARE", "DOWN", "3", "EXE", "EXIT", "EXIT")
        try:
            mal.form("T", [("x(t)", "", ""), ("t", "s", "")], fn, txt=(0,))
        except gint.OutOfKeys:
            pass
        self.assertEqual(got, [["2*t^2", 3.0]])

    def test_sin_key(self):
        got = []
        gint.reset()
        gint.feed("SIN", "XOT", "RIGHTP", "EXE", "EXIT", "EXIT")
        try:
            mal.form("T", [("x(t)", "", "")], lambda v: got.append(v) or ["ok"], txt=(0,))
        except gint.OutOfKeys:
            pass
        self.assertEqual(got, [["sin(t)"]])

    def test_units(self):
        self.assertAlmostEqual(mal.rpm(60), 2 * pi)
        self.assertAlmostEqual(mal.rad(180), pi)
        self.assertAlmostEqual(mal.deg(pi), 180)


if __name__ == "__main__":
    unittest.main()


class TestFormReturn(unittest.TestCase):
    def test_return_values(self):
        gint.reset()
        gint.feed("DEL", "5", "EXE")
        r = mal.form("T", [("x", "", ""), ("s", "", "")], None, ini=["12", "ab"], txt=(1,))
        self.assertEqual(r, [15.0, "ab"])

    def test_return_exit(self):
        gint.reset()
        gint.feed("EXIT")
        self.assertIsNone(mal.form("T", [("x", "", "")], None, ini=["1"]))


class TestLeadingZero(unittest.TestCase):
    def test_val_leading_zero(self):
        self.assertEqual(mal.val("01"), 1.0)

    def test_digit_replaces_zero(self):
        gint.reset()
        gint.feed("1", "EXE")
        self.assertEqual(mal.form("T", [("x", "", "")], None, ini=["0"]), [1.0])
