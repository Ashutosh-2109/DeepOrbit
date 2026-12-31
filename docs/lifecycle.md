# Task lifecycle

```mermaid
stateDiagram-v2
  [*] --> Observe
  Observe --> Plan
  Plan --> Check
  Check --> Execute: permitted and current
  Check --> Halt: denied or stale
  Execute --> Verify
  Verify --> Observe: verified step
  Verify --> Halt: mismatch
  Plan --> Done: goal verified
  Observe --> Halt: cancelled or budget spent
  Halt --> [*]
  Done --> [*]
```

Check the stop signal just before dispatch. An in-flight operation can finish after cancellation. Inspect the app before resuming. Never replay a write on timeout.

A new instruction gets a new session. Discard delayed responses from the previous session. Native integrations should use bounded calls and an independent local stop listener.
