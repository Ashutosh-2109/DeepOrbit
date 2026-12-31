# DeepOrbit

A Windows desktop assistant designed for three levels of control.

| Mode | User experience | Authority |
| --- | --- | --- |
| Ask | Explain the current window | Read |
| Guide | Point out the next step | Read and annotate |
| Act | Carry out a bounded task | Explicit grant |

The first milestone is a verifiable draft workflow. A simulated editor lets us test planning, cancellation and permissions without touching a user's apps.

## Run locally

Use Python 3.11+ from the repository root. No API key or package installation is required.

```powershell
py -m deeporbit ask
py -m deeporbit guide
py -m deeporbit act --draft "Hello DeepOrbit"
py -m unittest discover -s tests -v
```

Each invocation starts a fresh in-memory editor. Act prints `Demo: open write done` on success. The draft disappears at exit. Use sample text because command history can retain arguments.

On Windows, `py -m deeporbit window` reads the current foreground window title once. It may show the terminal title. This probe is separate from the demo.

## Architecture

```mermaid
flowchart LR
    CLI --> Observe
    Observe --> Plan
    Plan --> Policy
    Policy -->|allow| Editor
    Editor --> Verify
    Verify -->|next step| Observe
    Policy -->|deny| Halt
    Verify -->|mismatch| Halt
    Plan -->|goal met| Done
```

- [Target architecture](docs/architecture.md) and [runtime walkthrough](docs/runtime.md)
- [Task lifecycle](docs/lifecycle.md) and [permissions](docs/permissions.md)
- [Driver selection](docs/adr/001-drivers.md) and [Windows rollout](docs/windows.md)
- [Voice and overlay design](docs/voice.md)

Voice, AI planning, screen annotations and native desktop edits are planned. The demo uses deterministic rules and makes no network calls.
