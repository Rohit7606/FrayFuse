# Reproducing the checks

[Project](../README.md) · [Workflow](../.github/workflows/verify.yml) · [Regression tests](../tests/engine/test_integrity.py)

## Local observations

Windows, Python 3.12.2 and Node 24.22.3, seed 42. Baseline `f024815` versus the revised engine `7afc010` and console with the [outcome regression](../web/src/v2/components/SidePanel.test.tsx), checked 22–23 December 2026. The original environment also needed the HTTP test transport, now pinned directly.

| Suite | Baseline passed | Revised passed | Failed in either | Skipped in either |
| --- | ---: | ---: | ---: | ---: |
| pytest, including API | 174 | 185 | 0 | 0 |
| Vitest | 30 | 34 | 0 | 0 |

The [test badge](assets/badges/tests.svg) records 185 + 34 = 219 passing tests for this revision. It is a static snapshot. When the suites change, verify the totals and update this table, the README and the badge together. See [Actions](https://github.com/Rohit7606/FrayFuse/actions) for live status.

The outcome regression renders the saved N042 intervention. Eight firms have lower fragility. Only two cross a risk threshold, so the summary takes its band count from the changed rows.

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

The [generator](../scripts/diagrams.py) uses the committed synthetic responses. It embeds Latin subsets of Inter 600 and JetBrains Mono 500 from Fontsource, with each copyright notice and SIL Open Font License in the SVG metadata. System fonts cover additional symbols such as ₹. The alternate [product banner](assets/banner-product.svg) includes two views of the same unmodified allocation capture. The goal illustrations are original. [Goal 8](https://sdgs.un.org/goals/goal8) and [Goal 9](https://sdgs.un.org/goals/goal9) provide the alignment context.

Install only the two artwork inputs outside the application. In PowerShell, from the repository root with the Python environment activated, use the following commands.

```powershell
$fonts = Join-Path $env:TEMP 'frayfuse-visual-fonts'
npm install --prefix $fonts --ignore-scripts @fontsource/inter@5.3.2 @fontsource/jetbrains-mono@5.3.1
$env:FRAYFUSE_FONTS = Join-Path $fonts 'node_modules/@fontsource'
python scripts/diagrams.py
```

To check the numbers, follow the requests in the [demo](DEMO.md). The single intervention changes the sum of the three anchor inflows from 1,378.54 to 547.16 crore. The separate all-firm exposure delta is 278.66 crore. The ₹5 crore budget uses the allocation objective and gives (1,378.54 − 464.52) / 1,378.54 = 66.30% after rounding. The six scenes run for five seconds each. The [static map](assets/stress-static.svg) carries the baseline and payment comparison without motion.

### Screenshot capture

- To recapture with Ego Lite, start the live synthetic demo on port 5173. From an Ego browser Node session import [capture.mjs](../scripts/capture.mjs) by absolute file URL. The helper prints its temporary output directory. Finish its task space after inspecting the captures. Animation timing can vary, so verify that each view has settled.
- With Sharp 0.35 available to Node, run `node scripts/gallery.cjs PATH_TO_CAPTURES`. The encoder expects eight 1680 × 1060 PNGs. It writes full-size WebP images, smaller previews and a timed sequence. The GIF is a sequence of real views, not real-time performance evidence.
