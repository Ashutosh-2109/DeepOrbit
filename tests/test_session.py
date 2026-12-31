import unittest
from threading import Event

from deeporbit import Mode, Operation
from deeporbit.editor import Editor
from deeporbit.policy import Grant
from deeporbit.report import Report, Status
from deeporbit.session import run


class SessionTests(unittest.TestCase):
    def setUp(self):
        self.editor = Editor()
        self.grant = Grant(Mode.ACT, "demo", "hello")

    def test_repeat(self):
        result = run(self.editor, self.grant, Event())
        self.assertEqual(result, Report(Status.DONE, (Operation.OPEN, Operation.WRITE)))
        self.assertEqual(self.editor.observe().text, "hello")
        self.assertEqual(run(self.editor, self.grant, Event()), Report(Status.DONE, ()))

    def test_budget(self):
        result = run(self.editor, self.grant, Event(), budget=1)
        self.assertEqual(result.status, Status.LIMIT)
        self.assertEqual(self.editor.observe().text, "")

    def test_preserve_existing(self):
        run(self.editor, self.grant, Event())
        result = run(self.editor, Grant(Mode.ACT, "demo", "new"), Event())
        self.assertEqual(result.status, Status.DENIED)
        self.assertEqual(self.editor.observe().text, "hello")
