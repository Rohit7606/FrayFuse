# Data and assumptions

[Project](../README.md) · [Collection dictionary](../data/real/DATA_DICTIONARY.md) · [Schema](../SCHEMA.md)

## Three kinds of evidence

- **Synthetic demo.** [Mock generation](../engine/mockgen.py) uses a fixed seed and timestamp. The [default JSON](../data/mock/network.json) has 412 companies across four tiers, 1,339 edges and eight observable firms. The companies and amounts in the walkthrough are examples.
- **Collected records.** The repository also includes [collection notes](../data/real/findings.md) and CSV tables. Those tables describe reported disclosures and sourcing evidence. Checking a column or a provenance label does not independently verify a filing. A reconstructed deeper tier is synthetic even when it connects to a reported firm.
- **Derived quantities.** Stress overrides, fallback buffers, graph scores, substitute fitness and estimated amounts come from the scenario and assumptions. They are neither observed defaults nor transfers.

## Build a disposable input

```sh
python -m engine.mockgen --seed 42 --out sample-network.json
python -m engine.pipeline sample-network.json --json
```

The [ingest adapter](../engine/ingest.py) looks for company, financial and relationship CSVs by header signatures inside a ZIP. Keep the field conventions of `companies.csv`, `financials.csv` and `edges.csv`. The entity pool is optional. Use synthetic values and inspect the returned report for skipped material. Arbitrary PDF balance sheets are outside this parser.

The transform expects numeric financial amounts already expressed in INR crore. A reported source unit describes provenance. Applying that conversion again corrupts levels. Preserve blank values separately from explicit zeros. Consolidation into a simple graph sacrifices parallel-contract detail. Confirmed links determine the calculation, so missing relationships can disconnect an apparently healthy firm from the trigger.

The [fixed demo script](../DEMO_SCENARIO.md) records the original presentation. Use [the current walkthrough](DEMO.md) and the executable fixture for current numbers.
