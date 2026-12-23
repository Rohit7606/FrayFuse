# Local HTTP interface

[Project](../README.md) · [Interactive OpenAPI](http://127.0.0.1:8000/docs) · [Route handlers](../api/main.py) · [Request models](../api/models.py)

Run the API from the repository root. The default base is `http://127.0.0.1:8000`. Monetary fields ending in `_cr` use INR crore. Send JSON unless stated otherwise.

| Request | Input | Result |
| --- | --- | --- |
| GET `/health` | None | Status, loaded network path and node count |
| GET `/api/network` | None | Default network for initial rendering |
| GET `/api/at-risk` | None | Ranked baseline |
| POST `/api/simulate` | `{"scenario":{}}` | Scored graph with explanations and summary |
| POST `/api/intervene` | `{"interventions":[{"node_id":"N042","amount_cr":2.04}]}` | Before, after and delta |
| POST `/api/derisk` | `{"node_id":"N042"}` | Decision plan for the selected firm |
| POST `/api/allocate` | `{"budget_cr":5}` | Allocation, joint objective, deltas and summaries |
| POST `/api/ingest` | Multipart field `file` containing a CSV ZIP | Network, scoring information and ingestion report |

Pass an optional `network` on scoring calls to override the server dataset. The simulation scenario accepts arrays of `stress_overrides` and `interventions`. De-risking accepts `scenario`. Intervention and allocation take an optional `baseline_scenario`. Overrides are bounded to [0, 1], payments are nonnegative, and the allocation budget is bounded to 100,000 crore with `max_candidates` from 1 to 20.

```json
{"scenario":{"stress_overrides":[{"node_id":"N007","own_stress":0}]}}
```

Use this request with simulate to remove the seeded trigger. Invalid request shapes and duplicate identities can return 422. Unknown scenario IDs return 400. Archive limits are 16 MiB uploaded, 64 MiB expanded and 200 entries. The service runs without authentication. Keep it on loopback.

## Configuration

`FRAYFUSE_NETWORK` selects the startup file. `FRAYFUSE_CORS_ORIGINS` replaces the comma-separated dev allowlist. Use the browser origin here. `VITE_API_BASE` points the live client at the API host. Build mode is fixed at startup or compilation. The default build replays fixtures. To build the live client use `npm run build --prefix web -- --mode live`.
