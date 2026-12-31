import unittest

from deeporbit import Snapshot
from deeporbit.preview import describe, hint


class PreviewTests(unittest.TestCase):
    def test_summary(self):
        state = Snapshot("demo", 2, True, "secret")
        self.assertNotIn("secret", describe(state))
        self.assertIn("preserve", hint(state, "other"))
        self.assertIn("matches", hint(state, "secret"))

    def test_empty(self):
        self.assertIn("blank", hint(Snapshot("demo", 1, True, ""), "example"))
