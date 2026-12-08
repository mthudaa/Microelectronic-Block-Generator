"""Layout dummy gates are listed in the schematic netlist and LVS compares them."""
import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "src"))

from mbg.spice_parser import add_layout_dummies  # noqa: E402
from mbg.checks import _dummy_mode  # noqa: E402
from mbg.placement_engine import PlacementConfig  # noqa: E402

GF = (".subckt t out inn tail vss\n"
      "XM1 out inn tail vss nfet_03v3 L=1u W=2u nf=1\n"
      ".ends\n")
SKY = (".subckt t out inn tail vss\n"
       "XM1 out inn tail vss sky130_fd_pr__nfet_01v8 L=1 W=16 nf=8\n"
       ".ends\n")


def rec(name, model="nfet_03v3", w=2.0, l=1.0, net="vss", parent="XM1"):
    return {"name": name, "for": parent, "model": model, "w": w, "l": l, "net": net}


class Writer(unittest.TestCase):
    def test_gf180_units(self):
        out = add_layout_dummies(GF, [rec("XDUMMY_M1_0", w=0.5)])
        self.assertIn("XDUMMY_M1_0 vss vss vss vss nfet_03v3 L=1u W=0.5u nf=1", out)
        self.assertLess(out.index("XDUMMY_M1_0"), out.index(".ends"))

    def test_sky130_unitless(self):
        out = add_layout_dummies(SKY, [rec("XDUMMY_M1_0", model="sky130_fd_pr__nfet_01v8")])
        self.assertIn("L=1 W=2 nf=1", out)
        self.assertNotIn("W=2u", out)

    def test_idempotent(self):
        d = [rec(f"XDUMMY_M1_{k}") for k in range(4)]
        once = add_layout_dummies(GF, d)
        self.assertEqual(once.count("XDUMMY_"), 4)
        self.assertEqual(add_layout_dummies(once, d), once)
        self.assertEqual(add_layout_dummies(once, d[:2]).count("XDUMMY_"), 2)

    def test_passthrough(self):
        self.assertEqual(add_layout_dummies(GF, []), GF)


class Mode(unittest.TestCase):
    def test_mode(self):
        self.assertEqual(_dummy_mode(GF), "filtered")
        self.assertEqual(_dummy_mode(add_layout_dummies(GF, [rec("XDUMMY_M1_0")])), "explicit")


class Config(unittest.TestCase):
    def test_with_dummy_default_and_off(self):
        self.assertTrue(PlacementConfig().with_dummy)
        self.assertFalse(PlacementConfig(with_dummy=False).with_dummy)

    def test_still_rejects_with_dnwell(self):
        with self.assertRaises(ValueError):
            PlacementConfig(with_dnwell=True)


if __name__ == "__main__":
    unittest.main()
