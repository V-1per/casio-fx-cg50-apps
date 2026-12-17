import unittest

import _path  # noqa: F401
import mmdata
import mm0
import mm1
import mm2
import mm3
import mm4
import mm5
import mm6
import mm7


def num(L, key):
    return "\n".join(L).find(key) >= 0


class TestBases(unittest.TestCase):
    def test_conversoes(self):
        L = mm0.c_tensao([None, 1, None])
        self.assertTrue(num(L, "=10 kgf/cm2"))
        L = mm0.c_tensao([1, None, None])
        self.assertTrue(num(L, "1e-05 kgf/cm2"))
        L = mm0.c_tensao([None, None, 10])
        self.assertTrue(num(L, "=1 MPa"))

    def test_at(self):
        L = mm0.c_at([53, 58.7, 63.55])
        self.assertTrue(num(L, "54.97"))

    def test_alavanca(self):
        self.assertAlmostEqual(mmdata.lever(40, 19.5, 64.5), 20.5 / 45)
        L = mm0.c_alav([50, 10, 20])
        self.assertTrue(L[0].startswith("!"))


class TestTTT(unittest.TestCase):
    def test_slide44(self):
        f, _ = mm1.frac(350, 1e4)
        self.assertEqual(f, 1.0)                 # (a) 100% bainite
        f, _ = mm1.frac(250, 100)
        self.assertEqual(f, 0.0)                 # (b) nada -> martensite
        f, _ = mm1.frac(650, 20)
        self.assertAlmostEqual(f, 0.5, delta=0.05)   # (c) ~50% perlite
        L = mm1.c_iso([650, 20, 400, 1000, None, None])
        self.assertTrue(num(L, "% perlite fina"))
        self.assertTrue(num(L, "% bainite superior"))
        self.assertFalse(num(L, "martensite\n="))

    def test_ex1(self):
        L = mm1.c_iso([600, 10, 400, 1200, None, None])
        self.assertTrue(num(L, "=100 % perlite fina"))

    def test_ex2(self):
        L = mm1.c_iso([400, 10, 300, 1200, None, None])
        self.assertTrue(num(L, "=20 % bainite superior"))
        self.assertTrue(num(L, "=67 % bainite inferior"))
        self.assertTrue(num(L, "=13 % martensite"))

    def test_tac(self):
        self.assertTrue(num(mm1.c_tac([1200, None]), "100% perlite"))
        self.assertTrue(num(mm1.c_tac([50, None]), "martensite + perlite"))
        self.assertTrue(num(mm1.c_tac([5, None]), "100% martensite"))
        self.assertTrue(num(mm1.c_tac([None, 200]), "martensite (taxa"))

    def test_traj_4340(self):
        L = mm1.c_traj([730, 0.14, 300])
        self.assertTrue(num(L, "=500 C: t = 1643 s"))
        self.assertTrue(num(L, "=300 C: t = 3071 s"))

    def test_prop(self):
        L = mm1.c_prop([650, 50, 400])
        self.assertTrue(num(L, "1157 MPa"))
        self.assertTrue(num(L, "42 %RA"))


class TestFeC(unittest.TestCase):
    def test_eutetoide(self):
        self.assertAlmostEqual(mmdata.lever(0.76, 0.022, 6.70), 0.1105, places=3)

    def test_slide33(self):
        L = mm2.fe_c(0.38, 726)
        self.assertTrue(num(L, "W(alfa) = 94.6 %"))
        self.assertTrue(num(L, "alfa proeut. = (0.76 - 0.38)/(0.76 - 0.022) = 51.5 %"))

    def test_slide34(self):
        L = mm2.fe_c(1.4, 726)
        self.assertTrue(num(L, "W(Fe3C) = (1.4 - 0.022)/(6.7 - 0.022) = 20.6 %"))
        self.assertTrue(num(L, "= 10.8 %"))

    def test_cilindro(self):
        L = mm2.fe_c(1.13, 726)
        self.assertTrue(num(L, "W(alfa) = 83.4 %"))
        self.assertTrue(num(L, "= 6.2 %"))
        a, f = mm2.forca(300, 40)
        self.assertAlmostEqual(f, 376991, delta=1)
        a, f = mm2.forca(450, 40)
        self.assertAlmostEqual(f, 565487, delta=1)

    def test_regioes(self):
        self.assertTrue(num(mm2.fe_c(0.4, 900), "Uma so fase: gama"))
        self.assertTrue(num(mm2.fe_c(0.4, 760), "Fases: alfa + gama"))
        self.assertTrue(num(mm2.fe_c(1.2, 800), "Fases: gama + Fe3C"))
        self.assertTrue(num(mm2.fe_c(3.0, 1250), "Fases: gama + L"))
        self.assertTrue(num(mm2.fe_c(3.0, 1400), "Uma so fase: L"))
        self.assertTrue(num(mm2.fe_c(5.0, 1160), "Fases: L + Fe3C"))
        self.assertTrue(num(mm2.fe_c(0.01, 600), "Uma so fase: alfa"))



class TestFerrosFundidos(unittest.TestCase):
    def test_eutetico(self):
        L = mm3.c_fegr([4.2, 1152.9])
        self.assertTrue(num(L, "= 2.14 %") or num(L, "= 2.15 %") or num(L, "= 2.13 %"))
        self.assertAlmostEqual(mmdata.lever(4.2, 2.1, 100), 0.02145, places=4)

    def test_ferrite(self):
        L = mm3.c_fegr([3.5, 700])
        self.assertTrue(num(L, "alfa + grafite"))



class TestLigas(unittest.TestCase):
    def test_alcu(self):
        L = mm4.al_cu(4, 300)
        self.assertTrue(num(L, "W(theta) = (4 - 0.45)/(53 - 0.45) = 6.8 %"))
        self.assertTrue(num(L, "entre ~503 C (solvus) e ~581 C"))
        self.assertTrue(num(mm4.al_cu(4, 540), "So alfa"))
        self.assertTrue(num(mm4.al_cu(4, 600), "alfa + L"))
        self.assertTrue(num(mm4.al_cu(4, 680), "So liquido"))

    def test_esp(self):
        L = mm5.c_esp([900, 4.43, 1200, 7.85])
        self.assertTrue(num(L, "= 203.2 MPa"))
        self.assertTrue(num(L, "Razao 1/2 = 1.329"))

    def test_mgal(self):
        self.assertTrue(num(mm4.c_inv([2, 20]), "= 26.5 %"))



class TestIsomorfos(unittest.TestCase):
    def test_bisb(self):
        self.assertTrue(num(mm6.bisb(40, 600), "so L"))
        self.assertTrue(num(mm6.bisb(40, 400), "W(alfa) = (40 - 19.5)/(64.5 - 19.5) = 45.6 %"))
        self.assertTrue(num(mm6.c_bisb([None, 30, 500]), "W(alfa) = (70 - 45)/(85 - 45) = 62.5 %"))
        self.assertTrue(num(mm6.c_bisb([None, 20, 300]), "so alfa"))

    def test_cuni(self):
        self.assertAlmostEqual(mmdata.lever(35, 30, 43), 5 / 13)



class TestTensao(unittest.TestCase):
    def test_lista(self):
        self.assertTrue(num(mm7.c_sigma([2, 30, 2, 40000, 800, 0.27]), "= 227.4 MPa"))
        self.assertTrue(num(mm7.c_sigma([2, 30, 2, 40000, 800, 0.27]), "= 673.7 GPa"))
        L = mm7.c_sigma([1, 40, None, 340000, 300, 0.9])
        self.assertTrue(num(L, "= 270.6 MPa") and num(L, "= 90.19 GPa"))
        L = mm7.c_sigma([1, 12, None, 10780, 500, 1.5])
        self.assertTrue(num(L, "= 95.32 MPa") and num(L, "= 31.77 GPa"))

    def test_curva(self):
        L = mm7.c_curva([500, 0.5, 1000, 1])
        self.assertTrue(num(L, "= 100000 MPa"))

    def test_ex7(self):
        # E pela reta ate (0.3 %, 700 MPa)
        self.assertTrue(num(mm7.c_curva([700, 0.3, None, None]), "= 233.3 GPa"))
        # tenacidade por trapezios com os pontos da curva (passo 0.05 %)
        e = mm7.EX7
        u = sum((e[i] + e[i + 1]) / 2 * 0.0005 for i in range(len(e) - 1))
        self.assertAlmostEqual(u, 5.7, delta=0.1)
        u4 = 700 * 0.003 / 2 + (700 + 810) / 2 * 0.002 + (810 + 770) / 2 * 0.002 + (770 + 715) / 2 * 0.002
        self.assertAlmostEqual(u4, 5.6, delta=0.05)



class TestTeclas(unittest.TestCase):
    def test_val(self):
        import mal
        self.assertEqual(mal.val("sqrt(9"), 3.0)
        self.assertAlmostEqual(mal.val("2*pi"), 6.2831853, 6)
        self.assertEqual(mal.val("340k"), 340000.0)
        self.assertEqual(mal.val("200G"), 2e11)

    def test_junta(self):
        import mal
        self.assertEqual(mal.junta("2", "pi"), "2*pi")
        self.assertEqual(mal.junta("2", "sqrt("), "2*sqrt(")
        self.assertEqual(mal.junta("", "*pi/30"), "")
        self.assertEqual(mal.junta("25", "m"), "25m")
        self.assertEqual(mal.junta("2*pi", "sqrt("), "2*pi*sqrt(")
        self.assertEqual(mal.junta("4t", "pi"), "4t*pi")
        self.assertAlmostEqual(mal.val(mal.junta("300", "*pi/30")), 31.4159265, 6)


if __name__ == "__main__":
    unittest.main()
