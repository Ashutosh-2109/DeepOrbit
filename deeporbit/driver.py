from typing import Protocol

from . import Action, Snapshot


class Driver(Protocol):
    def observe(self) -> Snapshot:
        """Return a fresh observation of the selected editor."""
        ...

    def apply(self, action: Action) -> None:
        """Reject stale state at dispatch. Never retry a write."""
        ...
