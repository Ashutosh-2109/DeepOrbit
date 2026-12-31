from dataclasses import replace

from . import Action, Operation, Snapshot


class Editor:
    def __init__(self):
        self.state = Snapshot("demo", 0, False, "")

    def observe(self):
        return self.state

    def apply(self, action: Action):
        s = self.state
        if action.before != s:
            raise ValueError("stale observation")
        if action.operation is Operation.OPEN and not s.opened:
            self.state = replace(s, opened=True, revision=s.revision + 1)
        elif action.operation is Operation.WRITE and s.opened and not s.text:
            self.state = replace(s, text=action.text, revision=s.revision + 1)
        else:
            raise ValueError("invalid transition")
