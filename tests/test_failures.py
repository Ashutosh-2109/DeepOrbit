import unittest
from threading import Event
from unittest.mock import Mock

from deeporbit import Mode, Snapshot
from deeporbit.policy import Grant
from deeporbit.report import Status
from deeporbit.session import run


class FailureTests(unittest.TestCase):
    def test_no_retry(self):
        for outcome, status in [
            (Snapshot("demo", 1, True, ""), Status.MISMATCH),
            (Snapshot("other", 2, True, "ok"), Status.MISMATCH),
            (OSError("offline"), Status.ERROR),
        ]:
            driver = Mock()
            driver.observe.side_effect = [Snapshot("demo", 1, True, ""), outcome]
            result = run(driver, Grant(Mode.ACT, "demo", "ok"), Event())
            self.assertEqual(result.status, status)
            driver.apply.assert_called_once()
            self.assertEqual(result.verified, ())
