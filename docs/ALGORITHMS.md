# How a network becomes a decision

[Project](../README.md) · [Constants](../engine/config.py) · [Data definitions](DATA_AND_ASSUMPTIONS.md) · [Verification](VERIFICATION.md)

## Graph and evidence

[Graph construction](../engine/graph.py) inserts sorted IDs into a NetworkX DiGraph. Edge i → j means i supplies j. Only confirmed edges propagate. The exposure fraction xᵢⱼ represents the share of supplier i’s revenue associated with buyer j. It differs from the buyer’s share of purchases. Confirmed outgoing exposure above 1.02 fails validation. The tolerance allows rounding. Duplicate IDs, dangling confirmed endpoints and repeated confirmed pairs are rejected. The [CSV transform](../engine/transform.py) first consolidates rows referring to one pair.

[Own stress](../engine/stress.py) compares the last two usable observations. Series breaks, basis changes and inconsistent ageing clocks can invalidate comparison. For each available row of the table, the indicator is one when the condition holds and zero otherwise.

| Weight | Condition |
| ---: | --- |
| 0.45 | The largest disclosed MSMED interest measure rose. |
| 0.25 | Under-one-year dues divided by the sum of not-due and under-one-year dues rose by more than 20 percentage points. Both years need a separate not-due column and a positive denominator. |
| 0.20 | Total trade payables divided by revenue rose. |
| 0.10 | The sum of disclosed one-to-two, two-to-three and over-three-year buckets divided by revenue rose. Despite the internal name `nonmsme_ageing`, the function reads `msme_*` fields. |

Compute `s = Σ(weight × indicator) / Σ(available weight)`. Missing terms drop out. A disclosed zero remains data. No usable evidence gives zero own stress, which can hide vulnerability. Users can override more than one origin in a scenario.

## Two directions of transmission

[Contagion](../engine/contagion.py) uses synchronous updates from the prior vector. Without funding,

```text
buffer(i) = min(0.35, max(0, cash_days(i) / 90))
incoming(i) = 0.75 × (1 − buffer(i)) × Σ_j x(i,j) × F(j)
F_next(i) = min(1, s(i) + incoming(i))
```

Unknown cash days use 60, 12, 10 and 8 for tiers 0–3 respectively. A supplier with no buyers inherits nothing. Multi-source breadth-first search from stressed origins visits predecessors to record shortest hop distance. A disconnected cluster cannot inherit from that origin. A visited set prevents cycling. Numerical updates stop when the largest absolute change drops below 0.001 or after ten passes. The cap bounds work even when a cyclic graph has residual error.

[Supply disruption](../engine/disruption.py) travels toward buyers. A sole-source part gets impact 1. Otherwise use its fraction of buyer inbound value, with zero fallback for no inbound value. Undisclosed exclusivity can understate importance. Initialize halt with the nonnegative excess of fragility over own stress. Recompute over all suppliers i of buyer j.

```text
seed(j) = max(0, F(j) − s(j))
D(j) = 1 − Π_i (1 − halt(i) × impact(i,j))
halt_next(j) = 1 − (1 − seed(j)) × (1 − D(j))
```

The product keeps the result bounded. It does not establish statistical independence. Anchor inflow at risk sums annual inbound edge value times supplier halt across anchors. This is a value-weighted proxy, distinct from the disruption index D.

## Criticality and ranking

[Criticality](../engine/criticality.py) uses exact directed, unweighted shortest-path betweenness and outgoing annual trade. Divide each measure by its tier maximum, using zero where there is no positive scale. Compute `C = 0.45 × betweenness + 0.35 × soleSource + 0.20 × flow`. Any confirmed sole-source edge sets the flag. When no flags are known, drop the term and renormalize.

[Ranking](../engine/ranking.py) multiplies F by C. Thresholds of 0.20, 0.06 and 0.012 separate critical, high and watch from stable. Scores are banded before display rounding. Exclude origins and stable firms. Sort by descending stored score then ID. [Triage](../engine/triage.py) handles origins separately, clears F below 0.02 and monitors below 0.10. At or above 0.10 it suggests funding when C ≥ 0.30 and de-risking otherwise.

[Substitution](../engine/substitution.py) considers incumbents with criticality ≤ 0.04 and an explicit zero sole-source score. It searches same-tier firms supplying that component elsewhere, excluding the incumbent and current suppliers of the same part to this buyer. Health contributes 60% and tier-normalized headroom coverage 40%. Headroom uses positive spare revenue after committed outflow, divided by edge demand for coverage. A zero-value edge uses coverage one. Missing revenue drops the coverage term. At most three alternatives are returned per relationship. Supplier qualification remains external.

## Funding and overlapping effects

[Intervention](../engine/intervention.py) estimates full cost as one quarter of annual outgoing value times fragility. Coverage is capped at one. Positive funding pins a target using its own stress plus its baseline incoming pressure scaled by uncovered share. The engine then propagates again. Zero funding leaves a node free to benefit from another payment. The incoming field still describes underlying pressure. A funded result can therefore have lower fragility than the sum of its displayed inputs.

For one firm, two breadth-first traversals find reachable edges leading to tier-zero anchors. Count each such edge once for this firm, multiply value by 3/12 and by risk. Other firms can share those edges. The ₹278.66 crore change in aggregate estimated exposure for N042 funding is a model delta with possible overlap. It cannot be added to the anchor figure.

[Allocation](../engine/allocation.py) floors budget precision to 0.01 crore. It probes full funding for shortlisted candidates, normally eight, keeping individual anchor benefits of at least ₹0.01 crore. Sort by benefit/cost, then benefit, then ID. Partial funding must cover at least 5%. A short budget may leave money unused. The final basket gets one joint rerun. Marginal benefits are not refreshed after each choice, so complementary targets can be missed and overlapping ones overvalued.

## Cost of a run

Let V and E count companies and confirmed links, T the iteration cap, k the shortlist, and P the candidate pairings. Bounds below separate adjacency scanning from deterministic sorting.

| Stage | Work |
| --- | --- |
| Build | O(V log V + E log E) for sorting, O(V + E) graph storage |
| Wave depth and propagation | O(V + E) BFS and O(T(V + E)) scans per direction, plus ordering neighbors |
| Exact betweenness and exposure | O(V(V + E)) unweighted traversals for each family before ordering costs. Per-firm visited sets avoid enumerating all paths. |
| Ranking | O(V log V) |
| Substitute search | Up to E incumbent links scanning V candidates and their outgoing links, O(E(V + E)) scans plus ordering, with O(P) pairing storage |
| Budget | At most k + 2 scoring passes including baseline and joint result, plus O(k log k) ordering |

Repeated exact scoring is the main scaling concern. Reusing topology-only results across probes is a candidate improvement if keyed by a validated graph revision.
