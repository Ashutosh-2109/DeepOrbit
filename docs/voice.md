# Voice and overlay integration

Proposed design for a Tauri shell with a Python child process. Use framed JSON messages over private child process pipes. Keep the stop handler independent of transcription and model requests.

```mermaid
sequenceDiagram
    actor User
    participant UI as Overlay
    participant STT as Transcriber
    participant Agent as Controller
    participant App as Driver
    User->>UI: Hold shortcut and speak
    UI->>STT: Consented audio frames
    STT-->>UI: Partial transcript for display
    STT-->>UI: Final transcript
    UI->>Agent: Start task with session ID and mode
    Agent-->>UI: Preview proposed edit and target
    User->>UI: Approve edit
    UI->>Agent: Grant exact edit
    Agent->>App: Check target and dispatch
    User->>UI: Escape
    UI->>Agent: Cancel session
    Agent->>Agent: Drop queued actions and late replies
    App-->>Agent: Final observation
    Agent-->>UI: Report any completed effects
```

## Message handling

Each event carries a session ID, increasing sequence number and event kind. Reject duplicates, unknown kinds and invalid payloads. Partial transcripts may update captions only. A corrected instruction cancels the prior session and needs its own grant.

Show a recording indicator while capturing. Discard audio after transcription. Require separate opt-in for remote transcription and screen context. On a disconnected pipe, stop scheduling actions and release held keys.
