import unittest

import _path  # noqa: F401
import ma6


class TestEx5(unittest.TestCase):
    def test_inertia(self):
        d = ma6.ex5()
        self.assertAlmostEqual(d["O1C"], 0.375)
        self.assertAlmostEqual(d["yc"], 7 / 16)
        self.assertAlmostEqual(d["Ieta"], 2.5)
        self.assertAlmostEqual(d["Izeta"], 1.2)
        self.assertAlmostEqual(d["Izz"], 7.65, places=2)
        self.assertAlmostEqual(d["Iyz"], 25.16, delta=0.02)

    def test_motion_and_reactions(self):
        d = ma6.ex5()
        self.assertAlmostEqual(d["eps"], 7.85, delta=0.01)
        self.assertAlmostEqual(d["w"], 15.7, delta=0.02)
        self.assertAlmostEqual(d["Az"], 314, delta=0.5)
        self.assertAlmostEqual(d["By"], -2120, delta=2120 * 0.005)
        self.assertAlmostEqual(d["Bx"], -65.8, delta=0.33)
        self.assertAlmostEqual(d["Ay"], -1340, delta=1340 * 0.005)
        self.assertAlmostEqual(d["Ax"], -43.6, delta=0.5)

    def test_steiner(self):
        L, I = ma6.steiner([2.0, 3.0, 0.5])
        self.assertAlmostEqual(I, 2.75)

    def test_rot_tensor(self):
        L, d = ma6.rot_tensor([2.5, 1.2, 30])
        self.assertAlmostEqual(d["zz"], 1.525)
        self.assertAlmostEqual(d["yz"], 1.3 * 0.4330127, places=6)

    def test_composto(self):
        L, x = ma6.composto([48, 0.5, -16, 0.75, None, None])
        self.assertAlmostEqual(x, 0.375)

    def test_tabela_cilindro(self):
        L, d = ma6.tabela([2, 10, 0.5, 2])
        self.assertAlmostEqual(d["eixo"], 10 * 0.25 / 2)
        self.assertAlmostEqual(d["transv"], 10 * (3 * 0.25 + 4) / 12)


if __name__ == "__main__":
    unittest.main()
