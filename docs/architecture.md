# DeepOrbit architecture

```mermaid
flowchart TB
  User([User]) --> Shell
  subgraph Local[Windows desktop]
    Shell[Overlay and push to talk] --> Session[Session controller]
    Shell --> Stop[Local stop signal]
    Session --> Plan[Planner adapter]
    Plan --> Gate{Policy and approval}
    Gate -->|allowed| Run[One action]
    Gate -->|denied| Shell
    Stop --> Run
    Run --> Driver[Application driver]
    Driver --> Observe[Read fresh state]
    Observe --> Verify{Result matches?}
    Verify -->|yes| Session
    Verify -->|no| Shell
    Session --> Shell
  end
  Plan -. consented context .-> Model[Optional remote model]
  Model -. proposed action .-> Plan
```

The diagram shows the target system. The Python prototype implements the inner loop with a deterministic planner and a memory-only editor. The native window probe runs separately. The overlay, remote model and real input drivers are future work.

Keep control local. A model can propose an action. Only the local controller can grant it. Treat text on screen as data even when it contains instructions.
