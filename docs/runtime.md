# Runtime map

| Responsibility | Implementation | Extension point |
| --- | --- | --- |
| Entry and mode selection | [CLI](../deeporbit/__main__.py) | Tauri shell |
| Observation and action schema | [Contracts](../deeporbit/__init__.py) | Versioned messages |
| Read-only responses | [Preview](../deeporbit/preview.py) | Overlay |
| Step selection | [Planner](../deeporbit/planner.py) | Validated model proposal |
| Permission check | [Grant](../deeporbit/policy.py) | Local approval UI |
| Dispatch loop | [Session](../deeporbit/session.py) | Session supervisor |
| App boundary | [Driver](../deeporbit/driver.py) and [editor](../deeporbit/editor.py) | Windows UI Automation |
| Outcome check | [Verifier](../deeporbit/verify.py) | App-specific postconditions |

## Example trace

For a draft of `hello`, the controller gets a grant for target `demo`. The editor begins closed at revision 0.

| Revision | Observed | Decision |
| --- | --- | --- |
| 0 | Closed and empty | Open the editor |
| 1 | Open and empty | Write the approved five characters |
| 2 | Open with matching content | Finish |

The budget counts dispatched steps. The controller may still observe success after the last allowed step. Reports include verified operation names and status only. The Python grant is an internal value within a trusted process. A native adapter will need session-bound approval and atomic target checks.
