import subprocess
import sys
import unittest


class CliTests(unittest.TestCase):
    def test_modes(self):
        for mode, expected in [("ask", "closed"), ("guide", "Open"),
                               ("act", "open write done")]:
            result = subprocess.run(
                [sys.executable, "-m", "deeporbit", mode],
                check=True, capture_output=True, text=True, timeout=10,
            )
            self.assertIn(expected, result.stdout)
