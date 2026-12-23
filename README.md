![FrayFuse supply network with a highlighted dependency path](docs/assets/banner.svg)

# FrayFuse

**Which supplier would you fund first if a major buyer started paying late?** FrayFuse traces payment pressure through a supply network, ranks vulnerable suppliers and lets you test a funding decision against the same starting conditions.

[![Build workflow](https://img.shields.io/badge/GitHub_Actions-Verify-234736)](https://github.com/Rohit7606/FrayFuse/actions)
[![Python 3.12](https://img.shields.io/badge/Python-3.12-234736)](requirements.txt)
[![React 19](https://img.shields.io/badge/React-19-234736)](web/package.json)
[![Local checks](https://img.shields.io/badge/local_tests-218_passed-d2ff5c)](docs/VERIFICATION.md)

[Walkthrough](docs/assets/walkthrough.gif) · [Showcase](#product-showcase) · [Model](#how-stress-spreads) · [Architecture](#architecture) · [Run locally](#run-locally) · [Verification](#verification) · [Docs](#documentation)

Team TechNix built this hackathon prototype for supply-chain analysts and procurement teams. The examples use a synthetic network. All amounts are in Indian rupees, expressed in crore. No payment takes place.

## Product showcase

Select any image to open the full console capture. Follow the [eight-screen walkthrough](docs/assets/walkthrough.gif) or try the [guided scenario](docs/DEMO.md) locally.

| Network across four tiers | Stress from buyer to supplier |
| --- | --- |
| [![Unscored network](docs/assets/network-preview.webp)](docs/assets/network.webp) | [![Cascade across two hops](docs/assets/stress-preview.webp)](docs/assets/stress.webp) |
| **Suppliers ranked by risk** | **Where the budget goes** |
| [![Ranked intervention targets](docs/assets/ranking-preview.webp)](docs/assets/ranking.webp) | [![Five suppliers sharing ₹4.10 crore](docs/assets/allocation-preview.webp)](docs/assets/allocation.webp) |

<details>
<summary>Inspect the evidence, supplier path and intervention</summary>

| Two years of synthetic filings | A dependency on the selected path |
| --- | --- |
| [![Compare disclosures](docs/assets/evidence-preview.webp)](docs/assets/evidence.webp) | [![Trace N042 through N007](docs/assets/supplier-preview.webp)](docs/assets/supplier.webp) |
| **Proposed funding** | **Result after rescoring** |
| [![Inspect the ₹2.04 crore proposal](docs/assets/decision-preview.webp)](docs/assets/decision.webp) | [![Compare the resulting risk bands](docs/assets/intervention-preview.webp)](docs/assets/intervention.webp) |

</details>

## Why trace payment stress?

A year-end statement can show few overdue invoices even when a buyer paid late throughout the year. The buyer may catch up before the reporting date. A small supplier waiting for that cash may already have delayed payments to its own suppliers.

A manufacturer sees another problem. A low-value part from a sole supplier can interrupt deliveries across a much larger network. Sorting invoices by size misses that dependency.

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

[![Three scenarios on five nodes. Raising N007 stress affects N042 and N118. Funding N042 relieves both.](docs/assets/stress-flow.svg)](docs/assets/stress-static.svg)

[Static diagram](docs/assets/stress-static.svg) · [Scoring equations and complexity](docs/ALGORITHMS.md)

In this seed-42 example, setting N007’s own stress to zero clears the five displayed scores. At the baseline of 0.75, N042 reaches 0.3498 fragility and N118 reaches 0.1721. N042 supplies a hydraulic seal kit. Its position and sole-source relationship put it first in the intervention ranking.

<details>
<summary>Why the highest stress and highest funding priority can differ</summary>

**Risk = fragility × criticality.** Fragility includes the firm’s own evidence and pressure from buyers. Criticality combines directed betweenness, sole sourcing and trade flow relative to peers. The ranking excludes the origins of stress and stable firms. The goal is to find exposed suppliers where a disruption could spread.

Funding N042 with ₹2.04 crore in the model reduces its inherited pressure. Its own stress is zero, so its resulting fragility falls to zero. Eight nodes improve in the rerun. The originating buyer’s behavior stays unchanged.

</details>

### A constrained budget

The allocator tests each shortlisted supplier separately, compares the reduction in anchor inflow at risk per rupee, then rescores the selected group together. Two suppliers can protect the same delivery path. Adding their individual benefits would count some relief twice.

[![A ₹5 crore API scenario reduces modeled annual anchor inflow at risk from ₹1,378.54 crore to ₹464.52 crore](docs/assets/funding.svg)](docs/assets/funding.svg)

This example uses the API’s ₹5 crore budget. The gallery shows a separate ₹4.10 crore run from the live slider. Both measure changes in simulated supply exposure. The greedy ordering has no global optimality guarantee.

## Architecture

[![Live scoring request through FastAPI, graph construction, payment stress, ranking, intervention and React](docs/assets/architecture.svg)](docs/assets/architecture.svg)

The API loads a default network at startup. For a custom network, the browser sends the transformed data with each scenario. That keeps scenarios independent across users and increases request size. The console can also replay saved responses with the API switched off.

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

## Sustainability and social impact

The exercise connects supplier liquidity to continuity of work ([SDG 8](https://sdgs.un.org/goals/goal8)) and manufacturing resilience ([SDG 9](https://sdgs.un.org/goals/goal9)). Whether an intervention protects jobs or maintains production would require field evidence.

## Documentation

[Architecture](docs/ARCHITECTURE.md) · [Algorithms](docs/ALGORITHMS.md) · [Data and assumptions](docs/DATA_AND_ASSUMPTIONS.md) · [API](docs/API.md) · [Demo](docs/DEMO.md) · [Verification](docs/VERIFICATION.md) · [Limitations](docs/LIMITATIONS.md)

## Contributors

| Contributor | Selected contributions |
| --- | --- |
| [Rohit A](https://github.com/Rohit7606) | Graph and stress scoring, data transformation, intervention and allocation logic, tests and console integration |
| [Monish](https://github.com/monish1929) | API models, adapters, validation, endpoint tests, preflight checks and sidebar integration |
| [Amrithaa](https://github.com/Amrithaa-M) | Network dashboard, graph interaction, edge parsing and scenario controls |

The repository contains no project license. Contact the contributors before reuse or redistribution.
