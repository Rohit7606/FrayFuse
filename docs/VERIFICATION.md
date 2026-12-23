# Reproducing the checks

[Project](../README.md) · [Workflow](../.github/workflows/verify.yml) · [Regression tests](../tests/engine/test_integrity.py)

## Local observations

Windows, Python 3.12.2 and Node 24.22.3, seed 42. Baseline `f024815` versus the revised engine `7afc010` and console `b7c39cc`, checked 22–23 December 2026. The original environment also needed the HTTP test transport, now pinned directly.

| Suite | Baseline passed | Revised passed | Failed in either | Skipped in either |
| --- | ---: | ---: | ---: | ---: |
| pytest, including API | 174 | 185 | 0 | 0 |
| Vitest | 30 | 33 | 0 | 0 |

```sh
python -m pytest -q
ruff check .
python -m engine.pipeline data/mock/network.json --json
npm run lint --prefix web
npm test --prefix web
npm run build --prefix web
```

Two fresh CLI runs produced identical JSON on this host. All 412 fragilities were between 0 and 0.75 inclusive, all reason strings were populated and the baseline settled in three iterations. Tests cover invalid graphs and values, cycles, disconnected components, fractional budgets, zero payments and replay behavior. The [workflow](https://github.com/Rohit7606/FrayFuse/actions) also compares CLI outputs on Linux.

Ruff passed. The TypeScript and Vite production build succeeded. Oxlint warns about mixed exports in StoryRail, Vite flags large chunks and Starlette warns about the HTTP test transport. These are follow-up items.

## Integration

With the default API running, run `python scripts/preflight.py`, `python scripts/determinism_check.py` and `python scripts/latency_check.py`. Preflight and the repeat check passed. The latency script returned five HTTP 200 responses in a local smoke run. It does not measure concurrent load or service-level performance.

The [live walkthrough](DEMO.md) exercised the trigger slider, ranking, supplier selection, disruption view, funding, budget changes and reset during allocation. Baseline, ₹2.04 crore intervention and ₹5 crore allocation responses matched their respective committed examples. The production replay reached the second hop with the API stopped. These browser checks are separate from the automated test totals.

## Rebuild the visuals

- Run `python scripts/diagrams.py` from the root. It reads committed synthetic responses and builds standalone SVGs. [Static stress](assets/stress-static.svg) carries all values without motion.
- To recapture with Ego Lite, start the live synthetic demo on port 5173. From an Ego browser Node session import [capture.mjs](../scripts/capture.mjs) by absolute file URL. The helper prints its temporary output directory. Finish its task space after inspecting the captures. Animation timing can vary, so verify that each view has settled.
- With Sharp 0.35 available to Node, run `node scripts/gallery.cjs PATH_TO_CAPTURES`. The encoder expects eight 1680 × 1060 PNGs. It writes full-size WebP images, smaller previews and a timed sequence. The GIF is a sequence of real views, not real-time performance evidence.
