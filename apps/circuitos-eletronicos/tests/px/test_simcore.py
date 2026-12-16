import unittest

import simcore as S


def R(v):
    return {"k": "R", "v": v, "d": 1}


def V(v, d=1):
    return {"k": "V", "v": v, "d": d}


def I(v, d=1):
    return {"k": "I", "v": v, "d": d}


W = {"k": "W", "v": 0, "d": 1}


def p4():
    """TP15 P4 drawn on the grid (row 0 top, row 2 bottom/ground).
    12V (+ up) at column 0; 3 Ohm top 0-1; 6 Ohm down at col 1; 2 Ohm top 1-2;
    2 A up at col 2; 4 Ohm top 2-3; 8 Ohm down at col 3."""
    c = {}
    c[(0, 0, "v")] = V(12, -1)           # + at the top point (1st point of a vertical segment)
    c[(0, 1, "v")] = W
    c[(0, 0, "h")] = R(3)
    c[(1, 0, "v")] = R(6)
    c[(1, 1, "v")] = W
    c[(1, 0, "h")] = R(2)
    c[(2, 0, "v")] = I(2, -1)            # arrow pointing up (to the 1st point)
    c[(2, 1, "v")] = W
    c[(2, 0, "h")] = R(4)
    c[(3, 0, "v")] = R(8)
    c[(3, 1, "v")] = W
    for x in range(3):
        c[(x, 2, "h")] = W
    return c


class TestSim(unittest.TestCase):
    def test_nodes_merge_wires(self):
        nm, n, g = S.nodes(p4())
        self.assertEqual(nm[(0, 2)], 0)
        self.assertEqual(nm[(3, 2)], 0)
        self.assertEqual(nm[(1, 1)], 0)        # joined to ground by the wire below
        self.assertEqual(n, 4)                 # top of source, node1, node2, node3

    def test_p4_node_voltages(self):
        s = S.solve(p4())
        nm = s["map"]
        self.assertAlmostEqual(s["V"][nm[(1, 0)]], 10)
        self.assertAlmostEqual(s["V"][nm[(2, 0)]], 12)
        self.assertAlmostEqual(s["V"][nm[(3, 0)]], 8)
        self.assertAlmostEqual(s["V"][nm[(0, 0)]], 12)

    def test_p4_thevenin(self):
        vth, rth = S.thevenin(p4(), (3, 0), (3, 2))
        self.assertAlmostEqual(vth, 8)
        self.assertAlmostEqual(rth, 4)

    def test_currents_and_power_balance(self):
        c = p4()
        s = S.solve(c)
        self.assertAlmostEqual(s["I"][(0, 0, "h")], (12 - 10) / 3)     # 3 Ohm, left -> right
        self.assertAlmostEqual(s["I"][(3, 0, "v")], 1.0)              # 8 V / 8 Ohm, downwards
        total = sum(s["P"].values())
        self.assertAlmostEqual(total, 0, places=9)                    # Tellegen

    def test_need_resistor_for_voltage(self):
        # Simple divider: 10 V (+ up) with R1 top and R2 down; R2 for V=2.5 V -> R2 = R1/3
        c = {(0, 0, "v"): V(10, -1), (0, 0, "h"): R(300), (1, 0, "v"): R(100), (0, 1, "h"): W}
        r2 = S.need(c, (1, 0, "v"), ("V", (1, 0)), 2.5)
        self.assertAlmostEqual(r2, 100, places=4)
        r2 = S.need(c, (1, 0, "v"), ("V", (1, 0)), 5.0)
        self.assertAlmostEqual(r2, 300, places=4)

    def test_floating_circuit_is_singular(self):
        c = {(0, 0, "h"): R(10), (3, 3, "h"): R(5)}
        self.assertIsNone(S.solve(c))

    def test_kcl_lines(self):
        L = S.kcl_lines(p4())
        self.assertTrue(any(l.startswith("No ") for l in L))
        self.assertTrue(any("Fonte V" in l for l in L))


if __name__ == "__main__":
    unittest.main()
