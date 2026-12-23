"""Build the diagrams from seed-42 responses. Run from the repository root."""

import itertools
import json
from html import escape
from pathlib import Path

OUT = Path("docs/assets")
OUT.mkdir(parents=True, exist_ok=True)
INK, CREAM, LIME, MUTED, HOT = "#141714", "#f3f1e5", "#d2ff5c", "#b5c6b8", "#ff916e"
FONT = "Segoe UI,Helvetica,Arial,sans-serif"
MONO = "Consolas,Menlo,monospace"


def fixture(name):
    return json.loads(Path(f"web/src/mocks/{name}.json").read_text(encoding="utf-8"))


def text(x, y, value, size=26, color=CREAM, weight=500, anchor="start", font=FONT):
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{font}" '
        f'font-size="{size}" font-weight="{weight}" fill="{color}">{escape(value)}</text>'
    )


def rect(x, y, w, h, fill, r=18, stroke="none"):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
    )


def dot(x, y, r, color):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>'


def line(path, color=LIME, width=3, arrow=False):
    end = ' marker-end="url(#tip)"' if arrow else ""
    return (
        f'<path d="{path}" fill="none" stroke="{color}" stroke-width="{width}"{end}/>'
    )


def save(name, title, w, h, body):
    header = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title">
<title id="title">{escape(title)}</title>
<defs>
<radialGradient id="field" cx="76%" cy="48%" r="68%">
<stop stop-color="#234736"/><stop offset=".57" stop-color="#14231d"/><stop offset="1" stop-color="#111411"/>
</radialGradient>
<radialGradient id="halo">
<stop stop-color="#d2ff5c" stop-opacity=".38"/><stop offset="1" stop-color="#d2ff5c" stop-opacity="0"/>
</radialGradient>
<marker id="tip" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M0 0L10 5L0 10Z" fill="#d2ff5c"/></marker>
</defs>"""
    (OUT / (name + ".svg")).write_text(
        "\n".join([header, rect(0, 0, w, h, "url(#field)", 24), *body, "</svg>", ""]),
        encoding="utf-8",
        newline="\n",
    )


def banner():
    offsets = iter(
        [
            -20,
            -31,
            1,
            -3,
            -6,
            -17,
            -21,
            -23,
            20,
            -30,
            -31,
            -23,
            -7,
            -5,
            30,
            -31,
            -9,
            19,
            -6,
            23,
            1,
            -34,
            -14,
            20,
            9,
            1,
            -15,
            -7,
            9,
        ]
    )
    layers = [
        [(x + next(offsets), round(337 + (i - (n - 1) / 2) * gap)) for i in range(n)]
        for x, n, gap in [
            (890, 5, 92),
            (1080, 9, 68),
            (1320, 5, 107),
            (1510, 7, 89),
            (1690, 3, 140),
        ]
    ]
    body = []
    for a, b in itertools.pairwise(layers):
        for x, y in a:
            for u, v in b:
                if abs(y - v) < 208:
                    body.append(line(f"M{x} {y}L{u} {v}", "#426452", 1.7))
    for layer in layers:
        for x, y in layer:
            body += [dot(x, y, 10, "#72927e"), dot(x, y, 7, "#183325")]
    chain = [layers[i][j] for i, j in enumerate([3, 4, 1, 3, 0])]
    for (x, y), (u, v) in itertools.pairwise(chain):
        body.append(line(f"M{x} {y}L{u} {v}", LIME, 5))
    for i, (x, y) in enumerate(chain):
        color = HOT if i == 2 else LIME
        body += [
            dot(x, y, 105, "url(#halo)"),
            dot(x, y, 25, color),
            dot(x, y, 22, INK),
            dot(x, y, 13, color),
        ]
    body += [
        text(94, 176, "SUPPLY CHAIN   /   RISK SIMULATION", 30, LIME, 600, font=MONO),
        text(82, 368, "FrayFuse", 156, CREAM, 700),
        text(94, 466, "Trace payment stress.", 50),
        text(94, 531, "Test where funding helps.", 50, LIME),
    ]
    save(
        "banner",
        "FrayFuse · Trace payment stress. Test where funding helps.",
        1800,
        675,
        body,
    )


def architecture():
    body = [
        text(48, 66, "From filings to a funding decision", 40, CREAM, 700),
        text(48, 111, "FrayFuse   /   Live request path", 24, LIME, font=MONO),
    ]
    # Serpentine reading order. The response returns to the same browser.
    rows = [
        (
            "01   DATA",
            "02   API",
            "Network input",
            "Seed file or CSV transform",
            "FastAPI",
            "Validate scenario + graph",
        ),
        (
            "04   ENGINE",
            "03   GRAPH",
            "Payment stress",
            "Buyer → supplier · iterate",
            "NetworkX",
            "Confirmed supplier → buyer",
        ),
        (
            "05   SCORING",
            "06   SCENARIOS",
            "Rank and trace",
            "Fragility × criticality",
            "Fund and rescore",
            "Compare anchor inflow",
        ),
        (
            "08   BROWSER",
            "07   RESPONSE",
            "React + Canvas",
            "Explore tiers and paths",
            "Typed JSON",
            "Scores, deltas or allocation",
        ),
    ]
    for i, (left, right, first, sub, second, info) in enumerate(rows):
        y = 150 + i * 192
        for x, label, headline, caption in [
            (48, left, first, sub),
            (576, right, second, info),
        ]:
            body += [
                rect(x, y + 5, 456, 142, "#101912"),
                rect(x, y, 456, 142, "#202f28", 18, "#4d6958"),
                text(
                    x + 24,
                    y + 35,
                    label,
                    20,
                    LIME if i in (0, 3) else HOT,
                    600,
                    font=MONO,
                ),
                text(x + 24, y + 79, headline, 32, CREAM, 700),
                text(x + 24, y + 117, caption, 25, MUTED),
            ]
        body.append(
            line(
                f"M{572 if i % 2 else 508} {y + 71}h{-62 if i % 2 else 62}", arrow=True
            )
        )
        if i < 3:
            body.append(line(f"M{276 if i % 2 else 804} {y + 144}v43", arrow=True))
    save(
        "architecture",
        "Live allocation request, from a network to the React console",
        1080,
        918,
        body,
    )


def cascade():
    base, funded = fixture("simulate"), fixture("intervene")["after"]
    calm = fixture("simulate-sweep")["steps"][0]
    ids = ["N007", "N203", "N042", "N087", "N118"]
    edges = [(e["buyer_id"], e["supplier_id"]) for e in base["edges"]]
    assert all((ids[i], ids[j]) in edges for i, j in [(0, 1), (0, 2), (0, 3), (2, 4)])
    body = [
        text(46, 64, "Payment stress travels against goods", 38, CREAM, 700),
        text(
            46, 108, "Seed 42  /  Selected links  /  Values show fragility", 24, MUTED
        ),
    ]
    for y, label, state in [
        (150, "01   Trigger off", calm),
        (342, "02   Baseline", base),
        (534, "03   Fund N042", funded),
    ]:
        scores = {v["node_id"]: v["fragility"] for v in state["scores"]}
        body += [
            text(44, y + 72, label, 25, LIME, 600),
            text(
                44,
                y + 109,
                {150: "N007 at zero", 342: "N042 critical", 534: "₹2.04 crore"}[y],
                23,
                MUTED,
            ),
        ]
        for yy in (y + 20, y + 81, y + 142):
            body.append(
                line(f"M459 {y + 81}C518 {y + 81} 510 {yy} 573 {yy}", arrow=True)
            )
        body.append(line(f"M773 {y + 81}H847", arrow=True))
        for i, (x, cy) in enumerate(
            [(260, y + 81), (579, y + 20), (579, y + 81), (579, y + 142), (853, y + 81)]
        ):
            value = scores[ids[i]]
            emph = i == 2 and y != 150
            fill = (HOT if value else LIME) if emph else "#263d32"
            body += [
                rect(x, cy - 24, 193, 48, fill, 12),
                text(
                    x + 96,
                    cy + 8,
                    f"{ids[i]} {value:.4f}",
                    23,
                    INK if emph else CREAM,
                    600,
                    "middle",
                    MONO,
                ),
            ]
    save(
        "stress-static",
        "Three synthetic scenarios. Funding N042 also relieves N118.",
        1080,
        742,
        body,
    )
    # Permanent content is complete even in renderers that disable animation.
    body += [
        (
            "<style>@media (prefers-reduced-motion:no-preference){.pulse{animation:travel 4s infinite linear}}"
            "@keyframes travel{to{stroke-dashoffset:-384}}</style>"
        ),
        (
            '<path class="pulse" d="M459 423H563M773 423H837" stroke="#ff916e" '
            'stroke-width="6" fill="none" stroke-dasharray="16 80"/>'
        ),
    ]
    save(
        "stress-flow",
        "Buyer to supplier stress paths and the funded counterfactual",
        1080,
        742,
        body,
    )


def funding():
    case = next(a for a in fixture("allocate") if a["budget_cr"] == 5)
    objective = case["objective"]
    body = [
        text(46, 66, "A ₹5 crore constraint", 41, CREAM, 700),
        text(46, 111, "Seed 42  /  Greedy selection order", 24, MUTED, font=MONO),
    ]
    for i, row in enumerate(case["allocations"]):
        x = 46 + i * 201
        body += [
            rect(x, 150, 184, 103, "#243d30", 14),
            text(x + 20, 188, row["node_id"], 25, MUTED),
            text(x + 20, 229, f"₹{row['amount_cr']:.2f} cr", 29, LIME, 700),
        ]
    body.append(text(46, 322, "Modeled annual anchor inflow at risk", 30, CREAM, 600))
    for i, (name, key, color) in enumerate(
        [("Before", "before_cr", HOT), ("After", "after_cr", LIME)]
    ):
        v, y = objective[key], 360 + 74 * i
        body += [
            text(46, y + 29, name, 27),
            rect(180, y, 593, 36, "#304139", 8),
            rect(180, y, 593 * v / objective["before_cr"], 36, color, 8),
            text(1034, y + 29, f"₹{v:,.2f} cr", 30, color, 700, "end"),
        ]
    body.append(
        text(
            46,
            540,
            "Joint rerun  /  Synthetic scenario  /  No optimality guarantee",
            24,
            MUTED,
        )
    )
    save(
        "funding",
        "Estimated annual inflow at risk before and after a simulated allocation",
        1080,
        580,
        body,
    )


if __name__ == "__main__":
    banner()
    architecture()
    cascade()
    funding()
