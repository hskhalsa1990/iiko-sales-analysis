"""Smoke test for python/make_diagrams.py: every diagram file is written and non-empty."""
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.abspath(__file__))


class DiagramTests(unittest.TestCase):
    def test_all_diagrams_written(self):
        expected = {"3d_mesh_surface.png", "3d_wireframe.png", "3d_wiring.png",
                    "3d_voxel_blocks.png", "3d_surface_contours.png", "2d_network.png"}
        with tempfile.TemporaryDirectory() as d:
            subprocess.run([sys.executable, os.path.join(ROOT, "make_diagrams.py"),
                            os.path.join(ROOT, "sales_train.csv"), d],
                           check=True, capture_output=True)
            written = set(os.listdir(d))
            self.assertTrue(expected <= written, expected - written)
            for name in expected:
                self.assertGreater(os.path.getsize(os.path.join(d, name)), 1000)


if __name__ == "__main__":
    unittest.main()
