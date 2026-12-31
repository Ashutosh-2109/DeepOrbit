from dataclasses import dataclass

from . import Action, Mode, Operation


@dataclass(frozen=True)
class Grant:
    mode: Mode
    target: str
    draft: str

    def __post_init__(self):
        if not self.target or not self.draft.strip() or len(self.draft) > 4096:
            raise ValueError("Provide a target and 1-4096 characters of draft text")

    def allows(self, action: Action) -> bool:
        s = action.before
        if self.mode is not Mode.ACT or s.target != self.target or s.text:
            return False
        if action.operation is Operation.OPEN:
            return not s.opened and action.text == ""
        return (action.operation is Operation.WRITE and s.opened
                and action.text == self.draft)
