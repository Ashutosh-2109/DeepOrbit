# Windows integration plan

1. **Inspect.** Let the user pick a window. Record its handle and process ID, inspect the focused control through UI Automation and exclude password fields. The current window command only prints the foreground title locally.
2. **Guide.** Render a click-through highlight around a selected control. Recompute bounds on movement, DPI change or monitor change. Hide the annotation on focus loss.
3. **Act.** Start with a disposable blank Notepad document. Check identity, editability and empty content immediately before the approved edit. Read back the exact value. Leave saving and sending disabled.
4. **Measure.** Track capture, planning, dispatch, verification and stop latency separately. Report median and p95 across repeated runs with no raw text in telemetry.

| Scenario | Required result |
| --- | --- |
| Another Notepad instance appears | Stay bound to the chosen document |
| User switches tabs during planning | Invalidate the pending action |
| Editor contains an unsaved draft | Preserve all text and halt |
| Driver times out after a write | Show uncertainty and avoid replay |
| Network is disconnected | Local stop and local demo still work |
| App moves between 100% and 150% displays | Recalculate highlight bounds before showing |

Run these checks in a disposable Windows session before enabling native writes.
