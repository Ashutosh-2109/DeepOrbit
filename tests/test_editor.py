import unittest

from deeporbit import Action, Operation
from deeporbit.editor import Editor


class EditorTests(unittest.TestCase):
    def test_stale(self):
        editor = Editor()
        action = Action(Operation.OPEN, editor.observe())
        editor.apply(action)
        with self.assertRaises(ValueError):
            editor.apply(action)

    def test_closed(self):
        editor = Editor()
        with self.assertRaises(ValueError):
            editor.apply(Action(Operation.WRITE, editor.observe(), "hello"))
