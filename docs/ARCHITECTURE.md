# Live and replay architecture

[Project](../README.md) · [Editable system diagram](assets/architecture.svg) · [HTTP contract](API.md)

The browser owns the active scenario. The service loads a default network from disk. Uploads use a temporary workspace and return the transformed network to the caller. Subsequent requests carry that network explicitly. Two analysts can compare different networks without sharing an active session. Large requests and repeated graph work are the trade-off.

```mermaid
flowchart TD
  subgraph Client
    UI[React walkthrough and scenario controls] --> Adapter[TypeScript adapter]
    Adapter -->|replay| Fixture[Saved response set]
    Fixture --> Canvas[Graph and decision panels]
  end
  subgraph Service
    Adapter -->|live| API[FastAPI and Pydantic]
    API -->|ZIP| CSV[Classify CSV tables and transform]
    CSV -->|network and report| Adapter
    Default[Default JSON] --> Graph
    API -->|scenario and optional network| Graph[Confirmed directed graph]
    Graph --> Own[Disclosure stress]
    Own --> F[Iterate buyer pressure]
    Graph --> C[Structural criticality]
    F --> D[Supplier disruption]
    F --> R[Risk ranking and triage]
    C --> R
    R --> Probe[Optional funding probes]
    D --> Probe
    Probe -->|new run with relief| F
    D --> Response[Endpoint response]
    R --> Response
    Probe --> Response
  end
  Response --> Canvas
```

## Code map

| Boundary | Responsibility |
| --- | --- |
| [Console](../web/src/v2/Console.tsx) and [client](../web/src/v2/api.ts) | Select the mode at build time, coordinate requests, discard stale work after reset and display the selected scenario. |
| [Graph stage](../web/src/v2/components/GraphStage.tsx) | Pin vertical tier bands, spread companies laterally, draw confirmed edges on Canvas and refit a selected dependency path. Positions carry no financial meaning. |
| [Routes](../api/main.py) and [models](../api/models.py) | Validate incoming payloads, separate the server default from custom inputs and serialize endpoint-specific responses. |
| [Engine](../engine/pipeline.py) | Build the graph, compute risk and disruption, and compose explanatory records. [Allocation](../engine/allocation.py) invokes repeated scoring runs. |

The two directions of propagation answer different questions. The UI presents graph distance as a wave. It does not play back wall-clock time. A new scenario changes numerical scores without making the force layout a financial simulation.

For contributors, the [team contract](../AGENTS.md), [schema](../SCHEMA.md) and [JSON schema](../schema.json) document the original boundaries. Check current route models for additions beyond the initial demo.
