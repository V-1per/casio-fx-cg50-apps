import unittest

import _path  # noqa: F401
import gint
import mpre
import sol


def run(keys):
    gint.reset()
    gint.capture = True
    gint.feed(*keys)
    try:
        sol.main()
    except gint.OutOfKeys:
        pass
    return gint.frames


class TestSol(unittest.TestCase):
    def test_all_examples_solve_in_ui(self):
        n = len(mpre.lista())
        for k in range(n):
            sol.S["M"] = {"P": [], "B": [], "J": [], "IN": ("w", 0, 1.0, 0.0)}
            fr = run(["EXE"] + ["DOWN"] * k + ["EXE"] + ["DOWN"] * 4 + ["EXE", "RIGHT", "RIGHT", "EXIT"])
            self.assertTrue(fr)
            self.assertTrue(sol.S["M"]["P"], "exemplo %d nao carregou" % k)
            # the solver must not have shown the error page
            import mech
            mech.solve(sol.S["M"])

    def test_build_crank_by_hand(self):
        sol.S["M"] = {"P": [], "B": [], "J": [], "IN": ("w", 0, 1.0, 0.0)}
        keys = ["DOWN", "EXE"]                                   # Pontos
        keys += ["EXE", "0", "DOWN", "0", "DOWN", "1", "EXE"]     # A (0,0) fixo
        keys += ["DOWN", "EXE", "1", "5", "0", "DOWN", "0", "EXE"]  # B (150,0) livre
        keys += ["DOWN", "EXE", "5", "5", "0", "DOWN", "3", "0", "0", "DOWN", "2", "DOWN", "0", "EXE"]  # D guia 0
        keys += ["EXIT", "DOWN", "EXE"]                          # Corpos
        keys += ["EXE", "1", "2", "EXE", "DOWN", "EXE", "2", "3", "EXE", "EXIT"]
        keys += ["DOWN", "EXE", "ACON", "1", "DOWN", "ACON", "1", "DOWN", "ACON", "1", "6", "DOWN", "EXE"]   # entrada w AB = 16
        run(keys)
        M = sol.S["M"]
        self.assertEqual([p[0] for p in M["P"]], ["A", "B", "C"])
        self.assertEqual([b[0] for b in M["B"]], ["AB", "BC"])
        import mech
        r = mech.solve(M)
        self.assertAlmostEqual(r["w"][1], -16 * 150 / 400)


if __name__ == "__main__":
    unittest.main()
