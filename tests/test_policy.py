import unittest

from deeporbit import Action, Mode, Operation, Snapshot
from deeporbit.policy import Grant


class PolicyTests(unittest.TestCase):
    def test_mode_and_target(self):
        action = Action(Operation.OPEN, Snapshot("demo", 0, False, ""))
        for mode in (Mode.ASK, Mode.GUIDE):
            self.assertFalse(Grant(mode, "demo", "ok").allows(action))
        self.assertFalse(Grant(Mode.ACT, "other", "ok").allows(action))

    def test_substitution(self):
        action = Action(Operation.WRITE, Snapshot("demo", 1, True, ""), "changed")
        self.assertFalse(Grant(Mode.ACT, "demo", "ok").allows(action))

    def test_invalid_drafts(self):
        for text in (" ", "x" * 4097):
            with self.assertRaises(ValueError):
                Grant(Mode.ACT, "demo", text)
