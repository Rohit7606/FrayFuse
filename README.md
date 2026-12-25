[![FrayFuse supply network with a highlighted dependency path](docs/assets/banner.svg)](docs/assets/banner.svg)

# FrayFuse

**Which supplier would you fund first if a major buyer started paying late?**

FrayFuse traces payment pressure through a supply network. Procurement teams can rank vulnerable suppliers and compare funding choices under the same conditions.

[![Python](docs/assets/badges/python.svg)](requirements.txt) [![FastAPI](docs/assets/badges/fastapi.svg)](docs/API.md) [![NetworkX](docs/assets/badges/networkx.svg)](docs/ALGORITHMS.md) [![React](docs/assets/badges/react.svg)](web/package.json) [![TypeScript](docs/assets/badges/typescript.svg)](web/tsconfig.app.json)

[Run locally](#run-locally) · [Try the scenario](docs/DEMO.md)

## Trace a late payment

Explore a synthetic network. Amounts are in crore rupees. No money changes hands.

[![Live synthetic scenario with N007 under stress and suppliers affected across two hops](docs/assets/stress.webp)](docs/assets/stress.webp)

**A late-paying buyer puts 15 suppliers on the risk list.** The console traces two hops from N007 across a network of 412 companies and 1,339 supply relationships.

<details>
<summary>Compare the ranking with the full network</summary>

### Identify the first supplier to review

N042 tops the ranking because it combines financial vulnerability with a sole-source dependency.

[![N042 heads the supplier ranking](docs/assets/ranking-preview.webp)](docs/assets/ranking.webp)

### Check which firms have financial records

Only eight of the 412 companies disclose financial data in this scenario. The graph shows the wider network of dependencies.

[![Full four-tier network before scoring](docs/assets/network-preview.webp)](docs/assets/network.webp)

</details>

### Guided walkthrough

[![Eight live console captures from initial load to budget allocation](docs/assets/walkthrough.gif)](docs/assets/allocation.webp)

Follow eight console views from the initial network to the allocation. The individual steps are available below.

<details>
<summary>Inspect the evidence, payment decision and budget comparison</summary>

### Inspect the buyer’s filings

Compare two years of disclosures for signs that a buyer has started taking longer to pay.

[![Compare two years of synthetic filings](docs/assets/evidence-preview.webp)](docs/assets/evidence.webp)

### Trace a dependency

Follow N042 through N007 to the manufacturer that relies on the component.

[![Trace N042 through N007 to the anchor](docs/assets/supplier-preview.webp)](docs/assets/supplier.webp)

### Test a payment

Inspect the ₹2.04 crore proposal for N042 before running the same network with funding.

[![Inspect the ₹2.04 crore proposal](docs/assets/decision-preview.webp)](docs/assets/decision.webp)

### Compare risk bands

After funding N042, fragility falls for eight companies. Only N042 and N118 change risk bands.

[![Inspect the intervention panel](docs/assets/intervention-preview.webp)](docs/assets/intervention.webp)

### Allocate a budget

The console shows ₹4.10 crore across five suppliers. The worked API example uses a separate ₹5.00 crore budget.

[![Live allocation for ₹4.10 crore across five suppliers](docs/assets/allocation-preview.webp)](docs/assets/allocation.webp)

</details>

## Why trace payment stress?

A buyer can settle overdue invoices just before year end. The statement looks healthy, even if late payments have already forced suppliers to delay paying their own vendors.

A missing low-cost part from a sole supplier can halt production. Sorting invoices by size misses that dependency.

FrayFuse combines changes in payment disclosures with the structure of the supply chain. You can follow a late-paying buyer to the suppliers that depend on it, then trace potential delivery interruptions back to the manufacturer, called the **anchor**.

## Key features

| Decision | Analysis |
| --- | --- |
| Assess coverage | Check financial records, gaps in coverage and year-over-year changes. |
| Trace exposure | Follow the tiers and shortest distances from a stressed buyer as you vary stress. |
| Prioritise a supplier | Compare ranks, dependency paths, cash buffers and the reasons behind each score. |
| Find a substitute | Compare same-tier suppliers by component history and estimated spare capacity. |
| Allocate funds | Test a single payment or rerun the network with a shared budget. |

## How stress spreads

An edge points from the supplier to its buyer. Payment pressure moves in reverse. If a supplier earns most of its revenue from one buyer, a change at that buyer can dominate the supplier’s score. A cash buffer dampens the effect.

<p align="center"><a href="docs/assets/stress-static.svg"><img src="docs/assets/stress-flow.svg" width="94%" alt="Ten selected firms across four tiers. Funding N042 relieves N118."></a></p>

In this seed-42 example, setting N007’s own stress to zero clears the ten displayed scores. At the baseline of 0.75, N042 reaches 0.3498 fragility and N118 reaches 0.1721. N042 supplies a hydraulic seal kit. Its position and sole-source relationship put it first in the intervention ranking.

<details>
<summary>Why the highest stress and highest funding priority can differ</summary>

**Risk = fragility × criticality.** Fragility includes the firm’s own evidence and pressure from buyers. Criticality combines directed betweenness, sole sourcing and trade flow relative to peers. The ranking excludes the origins of stress and stable firms.

Funding N042 with ₹2.04 crore in the model reduces its inherited pressure. Its own stress is zero, so its resulting fragility falls to zero. Eight nodes improve in the rerun. The buyer’s own stress stays unchanged. Across all anchors, modeled annual inflow at risk falls from ₹1,378.54 crore to ₹547.16 crore.

</details>

### A constrained budget

The allocator tests shortlisted suppliers separately, orders them by the reduction in anchor inflow at risk per rupee and rescores the selected group together. Two suppliers can protect the same delivery path. Adding their individual benefits would count some relief twice.

<p align="center"><a href="docs/assets/funding.svg"><img src="docs/assets/funding.svg" width="90%" alt="A ₹5 crore API scenario reduces modeled annual anchor inflow at risk from ₹1,378.54 crore to ₹464.52 crore"></a></p>

The ₹5.00 crore basket reduces modeled annual inflow at risk by ₹914.02 crore (66.30%). N387 receives partial coverage. The greedy ordering can miss a better combination, and the change in exposure does not measure realized returns.

## Architecture

<p align="center"><a href="docs/assets/architecture.svg"><img src="docs/assets/architecture.svg" width="94%" alt="Live scoring request through FastAPI, graph construction, payment stress, ranking, intervention and React"></a></p>

The API loads a default network at startup. For a custom network, the browser sends the transformed data with each scenario. That keeps scenarios independent across users and increases request size. The console can also replay saved responses with the API switched off.

### Engineering highlights

- **Repeatable scoring.** Sorted IDs, synchronous updates and explicit tie breaks make the [pipeline](engine/pipeline.py) reproducible. Propagation stops at a tolerance or a ten-round cap.
- **Independent scenarios.** Reset invalidates pending responses. Changing a budget cannot silently restore a previous allocation.

### Technology stack

- [Simulation](engine/) — Python 3.12, NetworkX directed graphs, ordered traversals and bounded iterations
- [HTTP service](api/) — FastAPI, Pydantic validation, Uvicorn and multipart ingestion
- [Console](web/) — React 19, TypeScript, Vite and react-force-graph-2d on Canvas
- [Checks](.github/workflows/verify.yml) — pytest, Ruff, Vitest, Oxlint, TypeScript and GitHub Actions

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

On 22–23 December 2026, 185 engine and API tests and 34 frontend tests passed locally. The [verification guide](docs/VERIFICATION.md) covers all 219 tests, repeatability checks, the production build, type checking and linting.

## Model limitations

Scores depend on assumed buffers, fixed weights and the relationships supplied. Missing disclosures can suppress measured stress. A substitute’s revenue headroom cannot establish available factory capacity. Exposure estimates overlap across firms and do not establish actual losses, savings or default probabilities. Use synthetic inputs on a trusted local machine. This prototype has no access control or production deployment guarantee.

## Documentation

- **[Architecture](docs/ARCHITECTURE.md)** — Request flow from the console to the simulation engine.
- **[API examples](docs/API.md)** — Requests for reproducing a scenario and comparing interventions.
- **[Scoring equations](docs/ALGORITHMS.md)** — Propagation, supplier ranking and budget allocation.
- **[Data assumptions](docs/DATA_AND_ASSUMPTIONS.md)** — Inputs and gaps in financial evidence.
- **[Model limitations](docs/LIMITATIONS.md)** — Boundaries on interpreting simulated outcomes.
- **[GitHub Actions](https://github.com/Rohit7606/FrayFuse/actions)** — Hosted verification results.

## Sustainability & Social Impact

<p><a href="https://sdgs.un.org/goals/goal8"><img src="docs/assets/goal-8.svg" alt="Briefcase" width="48" height="48" align="left"></a><strong><a href="https://sdgs.un.org/goals/goal8">SDG 8 — Decent Work and Economic Growth</a></strong><br>
Tracing payment delays can reveal smaller suppliers whose cash shortages could interrupt work.</p>

<p><a href="https://sdgs.un.org/goals/goal9"><img src="docs/assets/goal-9.svg" alt="Factory" width="48" height="48" align="left"></a><strong><a href="https://sdgs.un.org/goals/goal9">SDG 9 — Industry, Innovation and Infrastructure</a></strong><br>
Teams can trace sole-source dependencies and explore alternative suppliers.</p>

## Contributors

Team TechNix

[Rohit A](https://github.com/Rohit7606) · [Amrithaa](https://github.com/Amrithaa-M) · [Monish](https://github.com/monish1929)

## Licence

No project-wide licence is included. [Font credits and artwork sources](docs/VERIFICATION.md#rebuild-the-visuals) cover the visual assets.
