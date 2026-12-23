# Replay a supplier decision

[Setup](../README.md#run-locally) · [Walkthrough GIF](assets/walkthrough.gif) · [Original stage notes](../DEMO_SCENARIO.md)

1. Open **The chain** on the seed-42 network. Confirm 412 companies, 1,339 relationships and four tiers. **What the anchor sees** identifies eight observable firms.
2. Open **Ageing vs reality**. Compare the synthetic N007 snapshot against late payments over the year. Close the evidence sheet.
3. In **Stress propagates**, move the trigger to zero. Check the origin score and reset. At the 0.75 baseline the trigger reaches suppliers two hops away. The ranking has 15 entries.
4. Open **Fragile × irreplaceable**, select N042 and inspect its path through N007. Read the reason factors and the disruption panel. The arrows in the [stress view](assets/stress-static.svg) follow payment pressure.
5. In **Fund it, then undo it**, release ₹2.04 crore. Eight firms improve. Use **Turn it off** to compare again. This is a calculation only.
6. Open **Spread a budget**. In live mode choose ₹4.1 crore and auto-allocate. The console shows five recipients and an anchor inflow estimate of roughly ₹493 crore after funding. Select another budget or reset while processing. A stale result must not restore the old choice.
7. For the [₹5 crore illustration](assets/funding.svg), send `{"budget_cr":5}` to [allocate](API.md) on the default graph. The greedy order is N118, N042, N381, N348 and N387. Their amounts are 0.39, 2.04, 0.62, 0.74 and 1.21 crore.

Replay has fixed stops, including ₹5 crore. The live slider derives its options from the network. If the API is unavailable, restart the console in replay mode and check the dataset label. Live uploads and arbitrary scenarios require the API.
