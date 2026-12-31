from . import Action, Operation, Snapshot


def matches(action: Action, result: Snapshot) -> bool:
    before = action.before
    if result.target != before.target or result.revision <= before.revision:
        return False
    if action.operation is Operation.OPEN:
        return result.opened and result.text == before.text
    return (action.operation is Operation.WRITE and result.opened
            and result.text == action.text)
