# Diagram patterns

Use the smallest diagram that answers the question. Validate syntax in the target renderer.

## Flowchart (Mermaid)
```mermaid
flowchart TD
    A[Request received] --> B{Input valid?}
    B -- Yes --> C[Process request]
    B -- No --> D[Return validation error]
    C --> E{Completed?}
    E -- Yes --> F[Confirm outcome]
    E -- No --> G[Record exception and route for recovery]
```

## Sequence diagram (Mermaid)
```mermaid
sequenceDiagram
    actor User
    participant App
    participant Service
    User->>App: Submit request
    App->>Service: Validate and process
    alt Success
        Service-->>App: Confirmed result
        App-->>User: Show confirmation
    else Failure or unknown outcome
        Service-->>App: Error or no response
        App-->>User: Show safe status and next action
    end
```

## State diagram (Mermaid)
```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Submitted
    Submitted --> Processing
    Processing --> Completed
    Processing --> Failed
    Failed --> RecoveryPending
    RecoveryPending --> Processing
    Completed --> [*]
```

Do not copy example states into a real process without validating that they exist.
