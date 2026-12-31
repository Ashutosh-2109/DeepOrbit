import unittest
from threading import Event
from unittest.mock import Mock

from deeporbit import Mode
from deeporbit.editor import Editor
from deeporbit.policy import Grant
from deeporbit.report import Status
from deeporbit.session import run


class StopTests(unittest.TestCase):
    def test_before(self):
        stop = Event()
        stop.set()
        driver = Mock()
        result = run(driver, Grant(Mode.ACT, "demo", "hi"), stop)
        self.assertEqual(result.status, Status.CANCELLED)
        driver.observe.assert_not_called()

    def test_between(self):
        stop = Event()

        class Interrupted(Editor):
            def apply(self, action):
                super().apply(action)
                stop.set()

        driver = Interrupted()
        result = run(driver, Grant(Mode.ACT, "demo", "hi"), stop)
        self.assertEqual(result.status, Status.CANCELLED)
        self.assertEqual(driver.observe().text, "")
