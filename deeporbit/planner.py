from . import Action, Operation, Snapshot


def propose(state: Snapshot, draft: str) -> Action | None:
    if not state.opened:
        return Action(Operation.OPEN, state)
    if state.text == draft:
        return None
    return Action(Operation.WRITE, state, draft)
