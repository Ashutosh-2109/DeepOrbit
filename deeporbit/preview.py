from . import Snapshot


def describe(state: Snapshot) -> str:
    if not state.opened:
        return "Editor is closed."
    return f"Editor is open with {len(state.text)} characters."


def hint(state: Snapshot, draft: str) -> str:
    if not state.opened:
        return "Open the demo editor."
    if state.text == draft:
        return "Draft already matches."
    if state.text:
        return "Choose an empty editor to preserve existing text."
    return "Enter the draft in the blank editor."
