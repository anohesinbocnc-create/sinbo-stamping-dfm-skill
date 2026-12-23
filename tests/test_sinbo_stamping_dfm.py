"""Tests for scripts/sinbo_stamping_dfm.py — python -m unittest discover -s tests"""

import io
import json
import os
import sys
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import sinbo_stamping_dfm as ssd  # noqa: E402


class TestHoleEdge(unittest.TestCase):
    def test_hole_ok(self):
        self.assertEqual(ssd.hole(2, 2.0)["verdict"], "ok")

    def test_hole_too_small(self):
        self.assertEqual(ssd.hole(2, 0.8)["verdict"], "too small")

    def test_hole_min_floor(self):
        self.assertEqual(ssd.hole(0.5, 0.9)["min_hole_mm"], 1.0)

    def test_edge_ok(self):
        self.assertEqual(ssd.edge(2, 8, 5)["verdict"], "ok")

    def test_edge_too_close(self):
        self.assertEqual(ssd.edge(2, 3, 5)["verdict"], "too close")


class TestBendReliefForm(unittest.TestCase):
    def test_bend_ok(self):
        self.assertEqual(ssd.bend(2, 2)["warnings"], [])

    def test_bend_radius_too_small(self):
        self.assertTrue(ssd.bend(2, 0.5)["warnings"])

    def test_bend_flange_too_short(self):
        self.assertTrue(ssd.bend(2, 2, flange=6)["warnings"])

    def test_relief(self):
        r = ssd.relief(2, 2)
        self.assertEqual(r["min_relief_width_mm"], 2.0)
        self.assertEqual(r["min_relief_depth_mm"], 5.0)

    def test_form_ok(self):
        self.assertEqual(ssd.form(4, 2)["verdict"], "simple bend ok")

    def test_form_too_deep(self):
        self.assertEqual(ssd.form(6, 2)["verdict"], "coining / multi-stage")


class TestCLI(unittest.TestCase):
    def test_hole_json(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = ssd.main(["hole", "--thickness", "2", "--dia", "2", "--json"])
        self.assertEqual(rc, 0)
        self.assertEqual(json.loads(buf.getvalue())["verdict"], "ok")

    def test_checklist(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = ssd.main(["checklist"])
        self.assertEqual(rc, 0)
        self.assertIn("ST-01", buf.getvalue())


if __name__ == "__main__":
    unittest.main()