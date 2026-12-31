from threading import Event

from .driver import Driver
from .planner import propose
from .policy import Grant
from .report import Report, Status
from .verify import matches


def run(driver: Driver, grant: Grant, stop: Event, budget: int = 2) -> Report:
    steps = []
    try:
        while not stop.is_set():
            state = driver.observe()
            if state.target != grant.target:
                return Report(Status.DENIED, tuple(steps))
            action = propose(state, grant.draft)
            if action is None:
                return Report(Status.DONE, tuple(steps))
            if not grant.allows(action):
                return Report(Status.DENIED, tuple(steps))
            if len(steps) >= budget:
                return Report(Status.LIMIT, tuple(steps))
            if stop.is_set():
                break
            driver.apply(action)
            if not matches(action, driver.observe()):
                return Report(Status.MISMATCH, tuple(steps))
            steps.append(action.operation)
    except (ValueError, OSError):
        return Report(Status.ERROR, tuple(steps))
    return Report(Status.CANCELLED, tuple(steps))
