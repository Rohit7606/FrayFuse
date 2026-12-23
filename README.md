![FrayFuse supply network with a highlighted dependency path](docs/assets/banner.svg)

# FrayFuse

**Which supplier would you fund first if a major buyer started paying late?** FrayFuse traces payment pressure through a supply network, ranks vulnerable suppliers and lets you test a funding decision against the same starting conditions.

[![Verification workflow](https://img.shields.io/badge/FrayFuse-verify-012F13?labelColor=141414)](https://github.com/Rohit7606/FrayFuse/actions)
[![Python 3.12](https://img.shields.io/badge/Python-3.12-4A473E?labelColor=141414)](requirements.txt)
[![React 19](https://img.shields.io/badge/React-19-4A473E?labelColor=141414)](web/package.json)
[![Local tests, 218 passed](https://img.shields.io/badge/local_tests-218_passed-012F13?labelColor=141414)](docs/VERIFICATION.md)

[Showcase](#product-showcase) · [Walkthrough](#guided-walkthrough) · [Model](#how-stress-spreads) · [Budget](#a-constrained-budget) · [Architecture](#architecture) · [Run locally](#run-locally) · [Verification](#verification) · [Docs](#documentation)

Team TechNix built this hackathon prototype for supply-chain analysts and procurement teams. The examples use a synthetic network. All amounts are in Indian rupees, expressed in crore. No payment takes place.

## Product showcase

[![Live synthetic scenario with N007 under stress and suppliers affected across two hops](docs/assets/stress.webp)](docs/assets/stress.webp)

**A late-paying buyer puts 15 suppliers on the risk list.** The console traces two hops from N007 across a network of 412 companies and 1,339 supply relationships.

| Which supplier ranks first? | How much of the network can we see? |
| --- | --- |
| [![N042 heads the supplier ranking](docs/assets/ranking-preview.webp)](docs/assets/ranking.webp) | [![Full four-tier network before scoring](docs/assets/network-preview.webp)](docs/assets/network.webp) |
| N042 combines vulnerability with a sole-source dependency. | Only eight companies have observable financial records. |

### Guided walkthrough

[![Eight live console captures from initial load to budget allocation](docs/assets/walkthrough.gif)](docs/assets/walkthrough.gif)

[Try the scenario](docs/DEMO.md) · [Open the timed walkthrough](docs/assets/walkthrough.gif)

<details>
<summary>Inspect the evidence, payment decision and budget comparison</summary>

| Buyer evidence | Supplier dependency |
| --- | --- |
| [![Compare two years of synthetic filings](docs/assets/evidence-preview.webp)](docs/assets/evidence.webp) | [![Trace N042 through N007 to the anchor](docs/assets/supplier-preview.webp)](docs/assets/supplier.webp) |
| **Proposed funding** | **Result after rescoring** |
| [![Inspect the ₹2.04 crore proposal](docs/assets/decision-preview.webp)](docs/assets/decision.webp) | [![Inspect the intervention panel](docs/assets/intervention-preview.webp)](docs/assets/intervention.webp) |

**Reading the result.** The console’s summary overstates the number of band changes. Eight firms improve in fragility. Only N042 and N118 change bands.

[![Live allocation for ₹4.10 crore across five suppliers](docs/assets/allocation-preview.webp)](docs/assets/allocation.webp)

The live budget control selects ₹4.10 crore. The [worked API example](#a-constrained-budget) below uses ₹5.00 crore.

</details>

## Why trace payment stress?

A buyer can settle overdue invoices just before year end. The statement looks healthy, even if late payments have already forced suppliers to delay paying their own vendors.

A missing low-cost part from a sole supplier can halt production. Sorting invoices by size misses that dependency.

FrayFuse combines changes in payment disclosures with the structure of the supply chain. You can follow a late-paying buyer to the suppliers that depend on it, then trace potential delivery interruptions back to the manufacturer, called the **anchor**.

## Key features

| Decision | What the console shows |
| --- | --- |
| What can we observe? | Companies with financial records, missing evidence and year-over-year changes. |
| Who feels the pressure? | A tiered graph, stress controls and the shortest distance from a stressed origin. |
| Who matters most? | Ranked suppliers, dependency paths, cash buffers and reasons behind a score. |
| Could another firm supply the part? | Same-tier candidates for eligible relationships, using component history and available capacity proxies. |
| Would funding help? | A supplier-level comparison and a separate budget allocation with a joint rerun. |

## How stress spreads

An edge points from the supplier to its buyer. Payment pressure moves in reverse. If a supplier earns most of its revenue from one buyer, a change at that buyer can dominate the supplier’s score. A cash buffer dampens the effect.

[![Ten selected firms across four tiers. Funding N042 relieves N118.](docs/assets/stress-flow.svg)](docs/assets/stress-flow.svg)

[Open animation](docs/assets/stress-flow.svg) · [Static diagram](docs/assets/stress-static.svg) · [Scoring equations and complexity](docs/ALGORITHMS.md)

In this seed-42 example, setting N007’s own stress to zero clears the ten displayed scores. At the baseline of 0.75, N042 reaches 0.3498 fragility and N118 reaches 0.1721. N042 supplies a hydraulic seal kit. Its position and sole-source relationship put it first in the intervention ranking.

<details>
<summary>Why the highest stress and highest funding priority can differ</summary>

**Risk = fragility × criticality.** Fragility includes the firm’s own evidence and pressure from buyers. Criticality combines directed betweenness, sole sourcing and trade flow relative to peers. The ranking excludes the origins of stress and stable firms.

Funding N042 with ₹2.04 crore in the model reduces its inherited pressure. Its own stress is zero, so its resulting fragility falls to zero. Eight nodes improve in the rerun. The buyer’s own stress stays unchanged. Across all anchors, modeled annual inflow at risk falls from ₹1,378.54 crore to ₹547.16 crore.

</details>

### A constrained budget

The allocator tests shortlisted suppliers separately, orders them by the reduction in anchor inflow at risk per rupee and rescores the selected group together. Two suppliers can protect the same delivery path. Adding their individual benefits would count some relief twice.

[![A ₹5 crore API scenario reduces modeled annual anchor inflow at risk from ₹1,378.54 crore to ₹464.52 crore](docs/assets/funding.svg)](docs/assets/funding.svg)

The ₹5.00 crore basket reduces modeled annual inflow at risk by ₹914.02 crore (66.30%). N387 receives partial coverage. The greedy ordering can miss a better combination, and the change in exposure does not measure realized returns.

## Architecture

[![Live scoring request through FastAPI, graph construction, payment stress, ranking, intervention and React](docs/assets/architecture.svg)](docs/assets/architecture.svg)

The API loads a default network at startup. For a custom network, the browser sends the transformed data with each scenario. That keeps scenarios independent across users and increases request size. The console can also replay saved responses with the API switched off.

### Engineering highlights

- **Repeatable scoring.** Sorted IDs, synchronous updates and explicit tie breaks make the [pipeline](engine/pipeline.py) reproducible. Propagation stops at a tolerance or a ten-round cap.
- **Independent scenarios.** Reset invalidates pending responses. Changing a budget cannot silently restore a previous allocation.

### Technology stack

| Layer | Implementation |
| --- | --- |
| [Simulation](engine/) | Python 3.12, NetworkX directed graphs, ordered traversals and bounded iterations |
| [HTTP service](api/) | FastAPI, Pydantic validation, Uvicorn and multipart ingestion |
| [Console](web/) | React 19, TypeScript, Vite and react-force-graph-2d on Canvas |
| [Checks](.github/workflows/verify.yml) | pytest, Ruff, Vitest, Oxlint, TypeScript and GitHub Actions |

## Run locally

Install Git, Python 3.12 and Node.js 24 with npm. Start at the repository root. The committed demo data needs no accounts or API keys.

```sh
git clone https://github.com/Rohit7606/FrayFuse.git
cd FrayFuse
python -m venv .venv
```

Activate with `.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` in Bash. Then install both sets of dependencies.

```sh
python -m pip install -r requirements.txt
npm ci --prefix web
python -m uvicorn api.main:app --host 127.0.0.1 --port 8000
```

In a second terminal at the repository root, run `npm run dev:live --prefix web`. Open [the console](http://localhost:5173/) and check [API health](http://127.0.0.1:8000/health). On Windows, [scripts/demo.ps1](scripts/demo.ps1) starts both processes from an activated environment after installation.

For replay alone, run `npm run dev --prefix web`. Replay uses fixed responses and ignores uploaded data. Use live mode for new inputs or custom scenarios.

## Verification

| Local check · 23 December 2026 | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: |
| Python engine and API | 185 | 0 | 0 |
| Frontend | 33 | 0 | 0 |

The repeated pipeline runs produced byte-identical JSON. The production build, type check and lint commands completed. See [verification notes](docs/VERIFICATION.md) for warnings, scope and reproduction commands, and [Actions](https://github.com/Rohit7606/FrayFuse/actions) for hosted runs.

## Model limitations

Scores depend on assumed buffers, fixed weights and the relationships supplied. Missing disclosures can suppress measured stress. A substitute’s revenue headroom cannot establish available factory capacity. Exposure estimates overlap across firms and do not establish actual losses, savings or default probabilities. Use synthetic inputs on a trusted local machine. This prototype has no access control or production deployment guarantee.

## Sustainability & Social Impact

| Goal | Intended alignment |
| --- | --- |
| [![SDG 8, work and livelihoods](docs/assets/goal-8.svg)](https://sdgs.un.org/goals/goal8) | **[SDG 8 · Decent Work and Economic Growth](https://sdgs.un.org/goals/goal8)**<br>Tracing delayed payments can help analysts identify smaller suppliers whose cash constraints may interrupt work. |
| [![SDG 9, manufacturing and infrastructure](docs/assets/goal-9.svg)](https://sdgs.un.org/goals/goal9) | **[SDG 9 · Industry, Innovation and Infrastructure](https://sdgs.un.org/goals/goal9)**<br>Mapping sole-source dependencies lets procurement teams explore how an interruption could reach manufacturers and where alternative sourcing might help. |

Real-world economic outcomes have not been independently validated. The illustrations are original and imply no UN endorsement.

## Documentation

| For | Guides |
| --- | --- |
| Run a scenario | [Demo](docs/DEMO.md) · [API requests](docs/API.md) · [Verification](docs/VERIFICATION.md) |
| Understand a result | [Architecture](docs/ARCHITECTURE.md) · [Algorithms](docs/ALGORITHMS.md) · [Data assumptions](docs/DATA_AND_ASSUMPTIONS.md) · [Limitations](docs/LIMITATIONS.md) |

## Contributors

| Team TechNix | Selected contributions |
| --- | --- |
| **[Rohit A](https://github.com/Rohit7606)** | Graph and stress scoring, data transformation, intervention and allocation logic, tests and console integration |
| **[Monish](https://github.com/monish1929)** | API models, adapters, validation, endpoint tests, preflight checks and sidebar integration |
| **[Amrithaa](https://github.com/Amrithaa-M)** | Network dashboard, graph interaction, edge parsing and scenario controls |

No project-wide license is included. Contact the contributors about reuse. [Font credits and artwork sources](docs/VERIFICATION.md#rebuild-the-visuals).
