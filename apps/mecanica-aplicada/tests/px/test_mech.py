"""Solver de mecanismo plano: verificado com resultados independentes (folha Ex3 e formulas fechadas)."""
import unittest
from math import sqrt, sin, cos, radians, pi

import _path  # noqa: F401
import mech


def ex3_model(eps_oa=-2.0):
    # O(0,0) fixo; A(0,-10); barra AB (60) a 30 graus da vertical, B a baixo-esquerda em guia vertical.
    s3 = sqrt(3) / 2
    A = (0.0, -10.0)
    B = (A[0] - 60 * 0.5, A[1] - 60 * s3)
    C = (A[0] - 20 * 0.5, A[1] - 20 * s3)
    return {"P": [("O", 0.0, 0.0), ("A", A[0], A[1]), ("B", B[0], B[1]), ("C", C[0], C[1])],
            "B": [("OA", [0, 1]), ("AB", [1, 2, 3])],
            "J": [(0, "F", 0), (2, "G", 90)],
            "IN": ("w", 0, 1.5, eps_oa)}


class TestMech(unittest.TestCase):
    def test_ex3_velocities(self):
        r = mech.solve(ex3_model())
        self.assertAlmostEqual(r["w"][1], -1 / (2 * sqrt(3)), places=6)   # -0.2887 (horario)
        vb = r["v"][2]
        self.assertAlmostEqual(vb[0], 0, places=9)
        self.assertAlmostEqual(abs(vb[1]), 15 / sqrt(3), places=6)        # 8.66
        vc = r["v"][3]
        self.assertAlmostEqual(sqrt(vc[0] ** 2 + vc[1] ** 2), sqrt(325 / 3), places=6)  # 10.41

    def test_ex3_accelerations(self):
        r = mech.solve(ex3_model())
        self.assertAlmostEqual(abs(r["al"][1]), 7 / (12 * sqrt(3)), places=6)   # 0.337
        ab = r["a"][2]
        self.assertAlmostEqual(ab[0], 0, places=9)
        self.assertAlmostEqual(abs(ab[1]), 22.5 - 10 / sqrt(3), places=5)     # 16.73
        ac = r["a"][3]
        self.assertAlmostEqual(sqrt(ac[0] ** 2 + ac[1] ** 2), 24.52, delta=0.01)

    def crank_slider(self, th, w, r=150.0, l=500.0, h=300.0):
        B = (r * cos(radians(th)), r * sin(radians(th)))
        dx = sqrt(l * l - (h - B[1]) ** 2)
        D = (B[0] + dx, h)
        return {"P": [("A", 0.0, 0.0), ("B", B[0], B[1]), ("D", D[0], D[1])],
                "B": [("AB", [0, 1]), ("BD", [1, 2])],
                "J": [(0, "F", 0), (2, "G", 0)],
                "IN": ("w", 0, w, 0.0)}

    def test_15_55(self):
        w = 160 * pi / 30
        # (a) theta = 0: B=(150,0), D=(550,300). vB = w*150 j. Projection theorem on BD:
        r = mech.solve(self.crank_slider(0, w))
        u = (400 / 500, 300 / 500)
        vB = (0, w * 150)
        vD = (vB[0] * u[0] + vB[1] * u[1]) / u[0]
        self.assertAlmostEqual(r["v"][2][0], vD, places=6)                    # 1885 mm/s
        # w_BD from vertical component: vB_y + w_BD*(D_x-B_x) = 0
        self.assertAlmostEqual(r["w"][1], -w * 150 / 400, places=6)

    def test_15_55b(self):
        w = 160 * pi / 30
        r = mech.solve(self.crank_slider(90, w))
        # B=(0,150), D=(400,300): vB = -w*150 i; vD horizontal: w_BD*(dx)=... vertical: 0 + w_BD*400 = 0 -> w_BD = 0
        self.assertAlmostEqual(r["w"][1], 0, places=9)
        self.assertAlmostEqual(r["v"][2][0], -w * 150, places=6)

    def test_15_82(self):
        # A(0.6,0.45) fixo, B(0.6,0.25), D(0,0), E(0.2,0) fixo; w_AB = -15
        M = {"P": [("A", 0.6, 0.45), ("B", 0.6, 0.25), ("D", 0.0, 0.0), ("E", 0.2, 0.0)],
             "B": [("AB", [0, 1]), ("BD", [1, 2]), ("DE", [2, 3])],
             "J": [(0, "F", 0), (3, "F", 0)],
             "IN": ("w", 0, -15.0, 0.0)}
        r = mech.solve(M)
        # vB = w x rAB = -15 k x (0,-0.2) = (-3, 0). D moves vertically (DE horizontal) -> vD = (0, vDy).
        # vD = vB + wBD k x (-0.6,-0.25) = (-3 + 0.25 wBD, -0.6 wBD) -> wBD = 12, vD = (0, -7.2)
        self.assertAlmostEqual(r["w"][1], 12.0, places=9)
        self.assertAlmostEqual(r["v"][2][1], -7.2, places=9)

    def test_15_84(self):
        # A on horizontal track, B on vertical track, AB=400, beta=60 from vertical; vB=1000 down.
        b = radians(60)
        A = (0.0, 0.0)
        B = (400 * sin(b), 400 * cos(b))
        D = (800 * sin(b), 800 * cos(b))
        M = {"P": [("A", A[0], A[1]), ("B", B[0], B[1]), ("D", D[0], D[1])],
             "B": [("ABD", [0, 1, 2])],
             "J": [(0, "G", 0), (1, "G", 90)],
             "IN": ("v", 1, -1000.0, 0.0)}
        r = mech.solve(M)
        # vB = vA + w k x rAB ; vB=(0,-1000), vA=(vA,0): x: vA - w*400cos60 = 0 ; y: w*400 sin60 = -1000
        w = -1000 / (400 * sin(b))
        self.assertAlmostEqual(r["w"][0], w, places=6)                # -2.887 rad/s (horario)
        vD = r["v"][2]
        # independent: vA = w*400*cos60 ; vD = vA + w k x rAD
        vA = w * 400 * cos(b)
        self.assertAlmostEqual(vD[0], vA - w * 800 * cos(b), places=6)
        self.assertAlmostEqual(vD[1], w * 800 * sin(b), places=6)

    def test_singular(self):
        # bar with both ends on the same horizontal guide and nothing else fixed -> w undetermined... use input v
        M = {"P": [("A", 0.0, 0.0), ("B", 100.0, 0.0)],
             "B": [("AB", [0, 1])],
             "J": [(0, "G", 0), (1, "G", 0)],
             "IN": ("v", 0, 10.0, 0.0)}
        r = mech.solve(M)   # horizontal translation is fine: w=0
        self.assertAlmostEqual(r["w"][0], 0)
        M2 = {"P": [("A", 0.0, 0.0), ("B", 100.0, 0.0)],
              "B": [("AB", [0, 1])],
              "J": [(0, "G", 90)],
              "IN": ("v", 0, 10.0, 0.0)}
        with self.assertRaises(ValueError):
            mech.solve(M2)

    def test_steps(self):
        r = mech.solve(ex3_model())
        txt = "\n".join(r["steps"])
        self.assertIn("vB = vA + w x rAB", txt.replace("w_AB", "w"))


if __name__ == "__main__":
    unittest.main()


class TestFmt(unittest.TestCase):
    def test_tiny_is_zero(self):
        self.assertEqual(mech._f(-1e-15), "0")
        self.assertEqual(mech._f(-0.0), "0")
        self.assertEqual(mech._f(12.5), "12.5")
