"""Build the publication artwork from the demo responses. See docs/VERIFICATION.md."""

import base64
import json
import os
from html import escape
from pathlib import Path

OUT = Path("docs/assets")
FONTS = Path(os.environ["FRAYFUSE_FONTS"])
PAPER, SHEET, ALT = "#F3F1E5", "#F8F7F2", "#F7F4EB"
INK, MID, DIM, RULE = "#141414", "#4A473E", "#6B675B", "#CFCDBF"
LIME, FOREST = "#D2FF5C", "#012F13"
BAND = {
    "stable": "#6E7A5E",
    "watch": "#BC7413",
    "high": "#B8431A",
    "critical": "#8E1230",
}


def load(name):
    return json.loads(Path(f"web/src/mocks/{name}.json").read_text(encoding="utf8"))


BASE = load("simulate")
CALM = load("simulate-sweep")["steps"][0]
FUNDED = load("intervene")
PLAN = next(a for a in load("allocate") if a["budget_cr"] == 5)
EDGES = {
    (e["buyer_id"], e["supplier_id"]): e
    for e in BASE["edges"]
    if e["confidence"] == "confirmed"
}
TIERS = {n["node_id"]: n["tier"] for n in BASE["nodes"]}


def scores(state):
    return {n["node_id"]: n for n in state["scores"]}


S = scores(BASE)


def encode(file):
    return base64.b64encode(file.read_bytes()).decode("ascii")


def typefaces():
    rules, notices = [], []
    for family, key, weight in (
        ("Inter", "inter", 600),
        ("JetBrains Mono", "jetbrains-mono", 500),
    ):
        folder = FONTS / key
        assert json.loads((folder / "package.json").read_text())["version"] == (
            "5.3.2" if key == "inter" else "5.3.1"
        )
        notices.append((folder / "LICENSE").read_text(encoding="utf8"))
        data = encode(folder / "files" / f"{key}-latin-{weight}-normal.woff2")
        rules.append(
            f"@font-face{{font-family:'{family}';font-weight:{weight};src:url(data:font/woff2;base64,{data}) format('woff2')}}"
        )
    return (
        "<metadata>"
        + escape("\n".join(notices))
        + "</metadata>\n<style>"
        + "\n".join(rules)
        + "</style>"
    )


FACES = typefaces()


def box(x, y, w, h, fill=SHEET, r=0, stroke="none"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}"/>'


def dot(x, y, r, fill, stroke="none", sw=1):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def path(d, color=INK, sw=2, extra=""):
    return (
        f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" '
        f'stroke-linecap="round" stroke-linejoin="round" {extra}/>'
    )


def arrow(d, color=MID, sw=2):
    return path(d, color, sw, 'marker-end="url(#arrow)"')


def label(x, y, t, size=24, color=INK, anchor="start", mono=False, tracking=0):
    font = (
        "JetBrains Mono,Consolas,monospace"
        if mono
        else "Inter,Segoe UI,Arial,sans-serif"
    )
    return (
        f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-family="{font}" '
        f'font-weight="{500 if mono else 600}" letter-spacing="{tracking}" text-anchor="{anchor}">'
        f"{escape(str(t))}</text>"
    )


def num(x, y, t, size=21, color=MID, anchor="start"):
    return label(x, y, t, size, color, anchor, True)


def write(name, title, w, h, items, fonts=True):
    head = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title">
<title id="title">{escape(title)}</title>
<defs>
<marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
<path d="M0 0L10 5L0 10Z" fill="#4A473E"/></marker>
</defs>"""
    file = OUT / (name + ".svg")
    file.write_text(
        "\n".join([head, FACES if fonts else "", *items, "</svg>", ""]),
        encoding="utf8",
        newline="\n",
    )


def mark(x, y, size):
    # Source: BrandMark, web/src/v2/Console.tsx
    return f"""<g transform="translate({x} {y}) scale({size / 24})">
<circle cx="12" cy="4" r="2.3" fill="#012F13"/>
<g fill="#141414" opacity=".4"><circle cx="5" cy="13" r="1.7"/><circle cx="19" cy="13" r="1.7"/></g>
<circle cx="12" cy="21" r="2.1" fill="#8E1230"/>
<path d="M12 6.3 5 11.3M12 6.3l7 5" stroke="#141414" stroke-width="1" opacity=".28"/>
<path d="M5 14.7 12 18.9" stroke="#8E1230" stroke-width="1.3"/>
<path d="M19 14.7 16 16.5" stroke="#8E1230" stroke-width="1.3" opacity=".5"/></g>"""


def banner():
    # Place actual seed edges by tier. Emphasize the selected dependency.
    items = [
        box(0, 0, 1800, 675, PAPER),
        box(0, 0, 23, 675, INK),
        mark(79, 70, 85),
        num(189, 123, "SUPPLY CHAIN  /  RISK ANALYSIS", 28, INK),
        label(83, 327, "FrayFuse", 162, tracking=-4),
        label(93, 429, "Trace financial contagion.", 45, MID, tracking=-1),
        label(93, 491, "Simulate targeted interventions.", 45, MID, tracking=-1),
        path("M96 573H764", RULE, 2),
        num(96, 622, "412 COMPANIES    /    1,339 LINKS", 26),
        box(839, 42, 910, 596, "#E1DFD2", 6),
        box(835, 37, 910, 596, SHEET, 6),
        box(835, 37, 910, 74, INK, 5),
        box(835, 99, 910, 12, INK),
        box(864, 53, 180, 42, LIME, 4),
        num(954, 82, "RISK MAP", 26, FOREST, "middle"),
        num(1708, 82, "SYNTHETIC  /  SEED 42", 24, PAPER, "end"),
    ]
    pos = {}
    for tier, (y, featured) in enumerate(
        [(157, "N001"), (264, "N007"), (386, "N042"), (524, "N118")]
    ):
        nodes = sorted(k for k, v in TIERS.items() if v == tier)
        nodes.remove(featured)
        cols = [3, 15, 36, 49][tier]
        items += [
            num(865, y + 7, "T" + str(tier), 21, DIM),
            path(f"M915 {y}H1702", RULE, 1),
        ]
        for i, n in enumerate(nodes):
            # Leave a gutter for the selected supplier annotation.
            x = 951 + (i % cols) * 640 / (cols - 1)
            if x > 1250:
                x += 95
            pos[n] = (
                round(x, 1),
                y + (i // cols - ((len(nodes) - 1) // cols) / 2) * 15,
            )
        pos[featured] = (1318, y)
    items.append('<g opacity=".105">')
    for buyer, supplier in EDGES:
        x, y = pos[buyer]
        u, v = pos[supplier]
        if abs(x - u) < 270:
            items.append(path(f"M{x} {y}L{u} {v}", MID, 0.9))
    items.append("</g>")
    focus = ["N001", "N007", "N042", "N118"]
    for n, (x, y) in pos.items():
        if n not in focus:
            band = S[n]["risk_band"]
            items.append(
                dot(
                    x,
                    y,
                    4 if band == "stable" else 7,
                    "#B5B4A7" if band == "stable" else BAND[band],
                )
            )
    for i, n in enumerate(focus):
        x, y = pos[n]
        if i:
            assert (focus[i - 1], n) in EDGES
            items.append(path(f"M{x} {pos[focus[i - 1]][1] + 17}V{y - 17}", FOREST, 4))
        items += [dot(x, y, 18, SHEET, INK, 2), dot(x, y, 11, BAND[S[n]["risk_band"]])]
        if not i:
            items.append(box(x - 22, y - 22, 44, 44, "none", 2, MID))
    for x, y, w, t in [
        (1352, 264, 337, "N007   Critical"),
        (923, 386, 362, "N042   Critical"),
        (1352, 524, 337, "N118   High"),
    ]:
        items += [box(x, y - 29, w, 58, SHEET, 4, MID), num(x + 19, y + 9, t, 28, INK)]
    items += [
        num(865, 604, "N042   /   Modeled funding", 24),
        num(1707, 604, "₹2.04 cr", 28, INK, "end"),
    ]
    write(
        "banner",
        "FrayFuse · Trace financial contagion. Simulate targeted interventions.",
        1800,
        675,
        items,
    )


def showcase():
    # Unaltered full console and a detail clipped from the same capture.
    img = encode(OUT / "allocation.webp")
    items = [
        box(0, 0, 1800, 675, PAPER),
        box(0, 0, 655, 675, SHEET),
        mark(60, 80, 106),
        label(64, 292, "FrayFuse", 122, tracking=-3),
        label(70, 387, "Trace financial contagion.", 38, MID, tracking=-1),
        label(70, 443, "Simulate targeted", 38, MID, tracking=-1),
        label(70, 496, "interventions.", 38, MID, tracking=-1),
        path("M72 557H573", RULE),
        num(72, 605, "LIVE DEMO   /   SYNTHETIC DATA", 23),
        (
            f'<defs><image id="console" width="1680" height="1060" xlink:href="data:image/webp;base64,{img}"/>'
            '<clipPath id="graph"><rect width="1295" height="1002" y="58"/></clipPath><clipPath id="detail"><rect width="366" height="480" rx="5"/></clipPath></defs>'
        ),
        box(699, 79, 686, 533, "#DCDACC", 6),
        box(691, 71, 686, 533, SHEET, 5, RULE),
        '<use xlink:href="#console" clip-path="url(#graph)" transform="translate(692 41) scale(.53)"/>',
        box(1387, 117, 366, 480, "#D7D4C7", 5),
        box(1377, 107, 366, 480, SHEET, 5, RULE),
        '<g transform="translate(1377 107)" clip-path="url(#detail)"><use xlink:href="#console" x="-1296" y="-58"/></g>',
    ]
    write(
        "banner-product",
        "FrayFuse · Live synthetic allocation and budget detail",
        1800,
        675,
        items,
    )


def icon(kind, x, y):
    shapes = {
        "document": "M1 1H20L29 10V36H1ZM19 2V11H28M7 18H22M7 25H22",
        "check": "M2 3H33V34H2ZM9 18L15 24L27 10",
        "graph": "M18 4L4 21L31 32L18 4M4 21H34",
        "compare": "M2 35V4M3 34H36M10 27V11M20 27V19M30 27V5",
        "screen": "M1 2H37V27H1ZM19 28V35M9 35H29M2 10H36",
    }
    p = path(shapes[kind], PAPER, 2.4)
    if kind == "graph":
        p += "".join(
            dot(a, b, 4, PAPER) for a, b in [(18, 4), (4, 21), (31, 32), (34, 21)]
        )
    return f'<g transform="translate({x} {y})">{p}</g>'


def architecture():
    # The service accepts the default file OR a network transformed from a CSV archive.
    items = [box(0, 0, 1160, 912, PAPER), box(0, 0, 205, 912, INK)]
    for i, (y, h, name, symbol) in enumerate(
        [
            (0, 151, "Inputs", "document"),
            (151, 133, "Contract", "check"),
            (284, 264, "Engine", "graph"),
            (548, 163, "Decisions", "compare"),
            (711, 201, "Console", "screen"),
        ]
    ):
        items += [
            path(f"M0 {y}H205", "#474641", 1),
            icon(symbol, 30, y + 27),
            num(175, y + 51, f"0{i + 1}", 21, "#BCBAAD", "end"),
            label(28, y + 97, name, 25, PAPER),
        ]
        if i % 2:
            items.append(box(205, y, 955, h, SHEET))
        items.append(path(f"M205 {y}H1160", RULE, 1))
    items += [
        label(248, 60, "Default JSON", 28),
        num(248, 100, "Seeded network", 21),
        path("M543 29V118", RULE, 1.4),
        label(592, 60, "CSV archive", 28),
        num(592, 100, "POST /api/ingest", 21),
        arrow("M793 52H851"),
        label(876, 60, "Transform", 28),
        num(876, 100, "Network input", 21),
        arrow("M360 118V178"),
        arrow("M945 118V150H754V179"),
        label(248, 217, "FastAPI", 31),
        label(248, 252, "Scenario request", 22, MID),
        arrow("M497 208H569"),
        label(594, 217, "Pydantic validation", 28),
        label(594, 252, "IDs, relationships and financial inputs", 22, MID),
        arrow("M718 266V297H362V319"),
        label(281, 361, "NetworkX", 29),
        num(281, 395, "Directed graph", 21),
        label(281, 505, "Supplier to buyer", 21, MID),
        path("M300 455L365 424L435 455M300 455H435", MID, 2),
        dot(300, 455, 9, FOREST),
        dot(365, 424, 10, FOREST),
        dot(435, 455, 9, FOREST),
        arrow("M485 394H522V341H573"),
        arrow("M522 394V450H573"),
        label(596, 350, "Payment stress", 27),
        label(596, 384, "Buyer to supplier", 21, MID),
        label(596, 460, "Criticality", 27),
        label(596, 494, "Within each tier", 21, MID),
        arrow("M832 341H860V399H896"),
        path("M838 450H860V399", MID),
        box(911, 333, 210, 135, ALT, 5, MID),
        box(911, 333, 210, 42, LIME, 4),
        num(1016, 362, "RISK SCORE", 20, FOREST, "middle"),
        label(1016, 409, "Fragility", 23, INK, "middle"),
        label(1016, 440, "× criticality", 23, INK, "middle"),
        arrow("M1016 469V572"),
        label(1103, 610, "Rank suppliers", 26, INK, "end"),
        arrow("M889 601H836"),
        label(800, 610, "Test funding", 26, INK, "end"),
        arrow("M622 601H552"),
        label(250, 610, "Rescore the graph", 26),
        label(250, 658, "Compare delivery disruption", 21, MID),
        label(1103, 658, "One payment or a greedy budget allocation", 21, MID, "end"),
        arrow("M356 674V756"),
        label(248, 797, "Typed JSON", 26),
        label(248, 834, "Live API results", 21, MID),
        arrow("M481 788H558"),
        box(575, 752, 270, 105, FOREST, 5),
        label(710, 797, "React + Canvas", 26, SHEET, "middle"),
        num(710, 831, "Graph and panels", 20, SHEET, "middle"),
        arrow("M902 788H856"),
        label(932, 797, "Replay", 26),
        label(932, 834, "Saved results", 21, MID),
        num(248, 892, "LIVE REQUEST PATH   /   REPLAY BYPASSES THE SERVICE", 19, DIM),
    ]
    write(
        "architecture",
        "FrayFuse · Scoring a live scenario and replaying stored results",
        1160,
        912,
        items,
    )


def contagion(animated):
    # Only display relations present in the confirmed graph. Scores use the FULL network.
    layout = {
        "N001": (580, 210),
        "N007": (580, 340),
        "N067": (205, 470),
        "N087": (455, 470),
        "N203": (705, 470),
        "N042": (955, 470),
        "N313": (290, 602),
        "N309": (580, 602),
        "N118": (865, 602),
        "N134": (1050, 602),
    }
    links = [
        (a, b)
        for a, b in EDGES
        if a in layout and b in layout and TIERS[a] + 1 == TIERS[b]
    ]
    assert set(layout) == {n for pair in links for n in pair}
    after = scores(FUNDED["after"])
    calm = scores(CALM)
    assert all(calm[k]["fragility"] == 0 for k in layout)

    def inflow(state):
        return sum(
            e["disrupted_inflow_cr"] for e in state["summary"]["anchor_disruption"]
        )

    total, remaining = inflow(BASE), inflow(FUNDED["after"])
    items = [
        box(0, 0, 1160, 865, PAPER),
        box(0, 0, 1160, 68, INK),
        num(35, 43, "FRAYFUSE   /   PAYMENT STRESS", 23, PAPER),
        num(1124, 43, "SYNTHETIC   /   SEED 42", 21, PAPER, "end"),
    ]
    captions = [
        (
            "Start with a calm network",
            "N007 stress is zero. Goods travel up toward the anchor.",
        ),
        (
            "Introduce payment stress",
            "Set buyer N007 to its baseline own stress of 0.75.",
        ),
        (
            "Trace the pressure",
            "Suppliers inherit stress in proportion to their dependence on each buyer.",
        ),
        (
            "Identify the critical supplier",
            "N042 ranks first. Fragility 0.3498 × criticality 0.5838 gives a risk score of 0.2042.",
        ),
        (
            "Simulate a payment",
            "Fund N042 with ₹2.04 crore. Keep the buyer’s own stress unchanged.",
        ),
        (
            "Recalculate the network",
            "Eight firms improve in fragility. Only N042 and N118 cross risk bands.",
        ),
        (
            "Follow the payment shock",
            "N007 rises from 0 to 0.75. N042 ranks first with a risk score of 0.2042.",
        ),
    ]
    common = [path("M34 165H1126", RULE, 1)]
    for i, (y, t) in enumerate(
        [(210, "ANCHOR"), (340, "TIER 1"), (470, "TIER 2"), (602, "TIER 3")]
    ):
        common += [num(29, y + 7, t, 19, DIM), path(f"M122 {y}H1127", RULE, 1)]
    common += [
        arrow("M195 357V242"),
        label(220, 307, "Goods", 22, MID),
        arrow("M1004 240V355"),
        label(979, 286, "Payment", 22, MID, "end"),
        label(979, 313, "stress", 22, MID, "end"),
    ]
    items.extend(common)
    # Values in the footer are for all three anchors, not just the one pictured.
    footer = [
        box(0, 699, 1160, 166, SHEET),
        path("M0 699H1160", RULE, 1),
        num(35, 740, "MODELED ANNUAL ANCHOR INFLOW AT RISK   /   FULL NETWORK", 21),
        label(35, 798, f"₹{total:,.2f} cr", 37),
        arrow("M286 786H379"),
        label(410, 798, f"₹{remaining:,.2f} cr", 37),
        num(35, 840, "Baseline", 20),
        num(410, 840, "After ₹2.04 cr to N042", 20),
        path("M730 762V840", RULE, 1),
        label(764, 789, "8 improve in fragility", 23),
        label(764, 828, "N042 and N118 turn stable", 22, MID),
    ]

    def frame(i):
        title, description = captions[i]
        parts = [
            box(34, 91, 101, 52, LIME if i < 6 else INK, 4),
            num(
                84,
                125,
                f"0{i + 1}/06" if i < 6 else "MAP",
                23,
                FOREST if i < 6 else PAPER,
                "middle",
            ),
            label(159, 108, title, 29),
            label(159, 143, description, 21, MID),
        ]
        for a, b in links:
            x, y = layout[a]
            u, v = layout[b]
            # Use the gap between ID/band labels and the next row.
            d = f"M{x} {y + 76}C{x} {y + 91} {u} {v - 52} {u} {v - 26}"
            active = i in (2, 3, 6) and a != "N001"
            if not i or a == "N001":
                d = f"M{u} {v - 26}C{u} {v - 52} {x} {y + 91} {x} {y + 76}"
            if active or a == "N001" or i == 0:
                parts.append(arrow(d, MID, 2.4))
            else:
                parts.append(path(d, "#A8A698", 2))
            if i in (2, 3) and a != "N001":
                parts.append(path(d, FOREST, 3.5, 'class="travel"'))
        for n, (x, y) in layout.items():
            node = (
                calm if i == 0 or (i == 1 and n != "N007") else after if i == 5 else S
            )[n]
            band = node["risk_band"]
            color = BAND[band]
            if n == "N001":
                parts.append(box(x - 20, y - 20, 40, 40, "none", 1, MID))
            if n == "N042" and i >= 3:
                parts.append(dot(x, y, 20, PAPER, FOREST, 2.5))
            parts += [
                dot(x, y, 14, color),
                num(x, y + 44, n, 23, INK, "middle"),
                label(x, y + 67, band.title(), 19, MID, "middle"),
            ]
            if n == "N042" and i == 4:
                parts += [
                    box(x + 31, y - 19, 135, 39, SHEET, 3, FOREST),
                    num(x + 98, y + 8, "₹2.04 cr", 20, FOREST, "middle"),
                ]
            if n in ("N042", "N118") and i == 5:
                parts.append(path(f"M{x - 7} {y}l5 5 10-11", SHEET, 2.6))
        if i >= 5:
            parts.extend(footer)
        else:
            notes = [
                (
                    "No payment shock",
                    "All ten selected firms start in the stable band.",
                ),
                (
                    "Stress at the buyer",
                    "N007 is the origin. It is excluded from the supplier ranking.",
                ),
                ("Two hops", "The first hop reaches N042. The second reaches N118."),
                (
                    "First in the ranking",
                    "N042 is a sole source for a hydraulic seal kit.",
                ),
                (
                    "Payment to N042",
                    "Rerun the full graph to capture effects on other suppliers.",
                ),
            ]
            heading, note = notes[i]
            parts += [
                box(0, 699, 1160, 166, SHEET),
                path("M0 699H1160", RULE, 1),
                label(36, 765, heading, 32),
                label(36, 811, note, 23, MID),
            ]
        return parts

    if animated:
        # Static is the default in non-CSS readers and reduced-motion mode.
        items.append("""<style>
.stage {opacity:0}
@media (prefers-reduced-motion:no-preference) {
 .still {display:none}
 .stage {animation:scene 30s linear infinite}
 .travel {stroke-dasharray:10 48;animation:move 1.7s linear infinite}
}
@keyframes scene {0%,16.1%{opacity:1}16.6666%,99.99%{opacity:0}100%{opacity:1}}
@keyframes move {to{stroke-dashoffset:-58}}
</style>""")
        for i in range(6):
            items += [
                f'<g class="stage" style="animation-delay:{0 if i == 0 else 5 * i - 30}s">',
                *frame(i),
                "</g>",
            ]
    items += ['<g class="still">', *frame(6), "</g>"]
    write(
        "stress-flow" if animated else "stress-static",
        "Ten synthetic firms. Pressure from N007 travels to suppliers. Funding N042 also relieves N118.",
        1160,
        865,
        items,
    )


def funding():
    objective = PLAN["objective"]
    start, end = objective["before_cr"], objective["after_cr"]
    diff = round(start - end, 2)
    limit = PLAN["budget_cr"]
    rows = PLAN["allocations"]
    assert sum(round(r["amount_cr"] * 100) for r in rows) == round(
        PLAN["allocated_cr"] * 100
    )
    assert diff == objective["reduced_cr"]
    items = [
        box(0, 0, 1160, 828, SHEET),
        box(0, 0, 1160, 85, INK),
        box(34, 21, 222, 43, LIME, 4),
        num(145, 50, "ALLOCATION", 24, FOREST, "middle"),
        num(1124, 52, "SYNTHETIC   /   SEED 42", 22, PAPER, "end"),
        label(38, 153, "Supplier funding order", 35),
        num(1120, 152, f"Budget   ₹{limit:.2f} cr", 29, INK, "end"),
        path("M38 185H1120", INK, 2),
        num(40, 221, "NO.", 20),
        num(123, 221, "SUPPLIER", 20),
        num(376, 221, "SHARE OF BUDGET", 20),
        num(890, 221, "SHARE", 20, MID, "end"),
        num(1120, 221, "ALLOCATION", 20, MID, "end"),
    ]
    for j, r in enumerate(rows):
        y = 249 + 56 * j
        value = r["amount_cr"]
        size = value / limit
        items += [
            path(f"M38 {y - 11}H1120", RULE, 1),
            num(40, y + 25, f"0{j + 1}", 23, DIM),
            num(123, y + 25, r["node_id"], 26, INK),
            box(376, y + 4, 390, 20, "#E4E2D7", 2),
            box(376, y + 4, 390 * size, 20, FOREST, 2),
            num(890, y + 25, f"{100 * size:.1f}%", 24, INK, "end"),
            num(1120, y + 25, f"₹{value:.2f} cr", 25, INK, "end"),
        ]
    items += [
        path("M38 519H1120", INK, 2),
        label(40, 563, "Total allocated", 26),
        num(890, 563, "100.0%", 25, INK, "end"),
        num(1120, 563, f"₹{PLAN['allocated_cr']:.2f} cr", 26, INK, "end"),
        box(0, 593, 1160, 235, PAPER),
        num(38, 634, "MODELED ANNUAL ANCHOR INFLOW AT RISK", 21),
        label(38, 697, f"₹{start:,.2f} cr", 36),
        arrow("M295 684H355"),
        label(388, 697, f"₹{end:,.2f} cr", 36),
        num(
            1120,
            697,
            f"−₹{diff:,.2f} cr   (−{diff / start * 100:.2f}%)",
            30,
            INK,
            "end",
        ),
        num(38, 734, "Before", 21),
        num(388, 734, "After joint rerun", 21),
        num(1120, 734, "Change from baseline", 21, MID, "end"),
        path("M38 758H1120", RULE, 1),
        label(
            38,
            801,
            "Greedy selection can miss a better mix. Benefits overlap across supply paths.",
            23,
            MID,
        ),
    ]
    write(
        "funding",
        "Budget report. Five simulated allocations and the change in annual inflow at risk.",
        1160,
        828,
        items,
    )


def goals():
    # Original pictograms. No UN emblems or third-party artwork.
    for n, color, title, detail in [
        (
            8,
            "#A21942",
            "Work and livelihoods",
            "M21 48H99V98H21ZM45 48V35H75V48M21 61L60 74L99 61M54 71V79H66V71",
        ),
        (
            9,
            "#FD6925",
            "Industry and infrastructure",
            "M18 99V60L45 43V60L72 43V60L82 56V26H96V99ZM32 78H40M54 78H62M76 78H84",
        ),
    ]:
        items = [box(0, 0, 120, 120, color, 6), path(detail, "#FFFFFF", 5)]
        write(f"goal-{n}", title, 120, 120, items, fonts=False)


if __name__ == "__main__":
    banner()
    showcase()
    architecture()
    contagion(False)
    contagion(True)
    funding()
    goals()
