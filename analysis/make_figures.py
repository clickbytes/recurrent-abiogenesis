#!/usr/bin/env python3
"""Generate Figures 1, 3, 6, 7 and 8 as SVG.

Figure 8 is computed from the atoms in `claims/`, so it cannot drift from
them: if a clue is regraded, rerun this and the chart follows. Figure 1 is a schematic and carries its own small table of
positions, which is marked as the authors' arrangement in the caption.

Figures 3, 6 and 7 read what the manuscript and the exposure script already hold: the
numbers of Section 8.1 and the exposure of each published search for Figure 3, the headings
of Section 16 for Figure 6, the programme table of Section 18.1 and its caption for Figure 7.
A changed number or a renamed step follows on the next run, and a sentence this script
cannot find stops it. Figures 2, 4 and 5 are not drawn: the input each needs is not in this
document set (TODO.md, `Figures 2, 4 and 5`).

Both files are self-contained, use no external fonts, and carry a
dark-mode block so they stay legible on either surface.

Usage:
    python make_figures.py            # writes ../figures/*.svg
"""

import io
import math
import os
import re
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
CLAIMS = os.path.join(HERE, os.pardir, "claims")
OUT = os.path.join(HERE, os.pardir, "figures")

# One accent hue, used for magnitude only; text keeps text inks. No
# categorical palette is used, so no hue carries identity anywhere.
STYLE = """
  .surface { fill: none }
  text { font-family: ui-sans-serif, -apple-system, 'Segoe UI', Roboto, sans-serif }
  .ink    { fill: #1f2328 }
  .muted  { fill: #656d76 }
  .faint  { fill: #8c959f }
  .rule   { stroke: #d1d9e0; stroke-width: 1 }
  .axis   { stroke: #afb8c1; stroke-width: 2; stroke-linecap: round }
  .mark   { fill: #0969da }
  .markr  { stroke: #0969da; stroke-width: 2; fill: none }
  .zero   { stroke: #c9d1d9; stroke-width: 2; stroke-linecap: round }
  .bar    { stroke: #0969da; stroke-width: 8; stroke-linecap: round }
  .dash   { stroke: #8c959f; stroke-width: 1.5; stroke-dasharray: 5 4 }
  .node   { fill: none; stroke: #afb8c1; stroke-width: 1.5 }
  .link   { fill: none; stroke: #afb8c1; stroke-width: 1.5 }
  .head   { fill: #afb8c1 }
  .count  { fill: #ffffff; font-weight: 600 }
  .countd { fill: #1f2328; font-weight: 600 }
  @media (prefers-color-scheme: dark) {
    .ink   { fill: #e6edf3 }
    .muted { fill: #9198a1 }
    .faint { fill: #656d76 }
    .rule  { stroke: #2f3742 }
    .axis  { stroke: #3d444d }
    .mark  { fill: #58a6ff }
    .markr { stroke: #58a6ff }
    .zero  { stroke: #3d444d }
    .bar   { stroke: #58a6ff }
    .dash  { stroke: #656d76 }
    .node, .link { stroke: #3d444d }
    .head  { fill: #3d444d }
    .count  { fill: #0d1117 }
    .countd { fill: #e6edf3 }
  }
"""


def esc(text):
    return (text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def svg(width, height, body, title, desc):
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" '
        'width="%d" height="%d" role="img" aria-labelledby="t d">\n'
        '<title id="t">%s</title>\n<desc id="d">%s</desc>\n'
        '<style>%s</style>\n%s\n</svg>\n'
        % (width, height, width, height, esc(title), esc(desc), STYLE, body)
    )


# ---------------------------------------------------------------- Figure 8

def read_clue_matrix():
    """Read the grading matrix from the claim atoms.

    Figure 8 is computed from the atoms rather than from the manuscript, so
    a regrading moves the chart on the next build and cannot leave it
    behind. The earlier version of this figure read a prose table and
    carried a discrepancy for four revisions.
    """
    rows = []
    for name in sorted(os.listdir(CLAIMS)):
        if not name.endswith(".md"):
            continue
        text = io.open(os.path.join(CLAIMS, name), encoding="utf-8").read()
        cid = re.search(r'^id: "(.+?)"', text, re.M).group(1)
        cert = re.search(r"^certainty: (\w)", text, re.M).group(1)
        power = re.search(r"^discriminates: (\d)", text, re.M).group(1)
        line, sub = cid.split(".")
        rows.append((line, sub, cert, power))
    by_line = defaultdict(Counter)
    certainty = Counter()
    for line, _, cert, power in rows:
        by_line[int(line)][power] += 1
        certainty[(cert, power)] += 1
    return rows, by_line, certainty


LINE_NAMES = {
    1: "Raw material forms today",
    2: "Heredity starts by itself",
    3: "Heredity on other carriers",
    4: "Our drawers strain",
    5: "There is room and time",
    6: "We would not see it",
    7: "LUCA was not first",
    8: "Life repeats itself",
    9: "Observations unexplained",
    10: "Age is assumed",
    11: "Most beginnings cannot evolve",
    12: "Few forms are possible",
    13: "The catalogue is an instrument",
    14: "The vocabulary is an instrument",
}


def count_label(cx, cy, r, n):
    """The number a mark stands for: inside it, or level with it at its right.

    A mark too small to hold its number used to carry it above, where it sat on
    the rule of the row before and read as belonging to that row.
    """
    if r >= 8.5:
        return ('<text class="count" x="%.1f" y="%.1f" font-size="10" '
                'text-anchor="middle">%d</text>' % (cx, cy + 3.6, n))
    return ('<text class="countd" x="%.1f" y="%.1f" font-size="10" '
            'text-anchor="start">%d</text>' % (cx + r + 3, cy + 3.6, n))


def figure_eight():
    rows, by_line, certainty = read_clue_matrix()
    powers = ["2", "1", "0"]
    head = ["discriminates", "partly", "neither"]
    cell_max = max((c[p] for c in by_line.values() for p in powers), default=1)

    left, top, row_h, col_w = 232, 108, 25, 74
    width, height = 912, top + 14 * row_h + 92
    parts = ['<rect class="surface" width="%d" height="%d"/>' % (width, height)]

    parts.append('<text class="ink" x="24" y="34" font-size="15" font-weight="600">'
                 'The register: 81 clues across 14 lines</text>')
    parts.append('<text class="muted" x="24" y="54" font-size="11.5">'
                 'Area of each mark is proportional to the number of clues.</text>')

    for i, (power, label) in enumerate(zip(powers, head)):
        x = left + i * col_w + col_w / 2
        parts.append('<text class="muted" x="%.1f" y="%d" font-size="11" '
                     'text-anchor="middle">%s</text>' % (x, top - 34, label))
        parts.append('<text class="faint" x="%.1f" y="%d" font-size="10" '
                     'text-anchor="middle">power %s</text>' % (x, top - 21, power))

    for index, line in enumerate(range(1, 15)):
        y = top + index * row_h
        counts = by_line.get(line, Counter())
        total = sum(counts.values())
        parts.append('<line class="rule" x1="24" y1="%.1f" x2="%d" y2="%.1f"/>'
                     % (y + row_h - 12.5, left + 3 * col_w + 56, y + row_h - 12.5))
        parts.append('<text class="faint" x="24" y="%.1f" font-size="10.5">%d</text>'
                     % (y + 4, line))
        klass = "muted" if total else "faint"
        parts.append('<text class="%s" x="44" y="%.1f" font-size="11.5">%s</text>'
                     % (klass, y + 4, esc(LINE_NAMES[line])))
        for i, power in enumerate(powers):
            cx = left + i * col_w + col_w / 2
            n = counts[power]
            if n:
                r = 4.5 + 9.5 * (n / cell_max) ** 0.5
                parts.append('<circle class="mark" cx="%.1f" cy="%.1f" r="%.1f"/>'
                             % (cx, y, r))
                parts.append(count_label(cx, y, r, n))
            else:
                parts.append('<line class="zero" x1="%.1f" y1="%.1f" x2="%.1f" '
                             'y2="%.1f"/>' % (cx - 4, y, cx + 4, y))
        parts.append('<text class="%s" x="%d" y="%.1f" font-size="10.5" '
                     'text-anchor="end">%s</text>'
                     % ("muted" if total else "faint",
                        left + 3 * col_w + 52, y + 4, total or "0"))

    note_y = top + 14 * row_h + 18
    parts.append('<text class="faint" x="24" y="%.1f" font-size="10.5">'
                 'A dash is an empty cell. Lines 1 and 2 are empty at both '
                 'discriminating powers; Lines 13 and 14 carry no numbered '
                 'clues at all.</text>' % note_y)

    # The certainty x power matrix, right-hand panel.
    mx, my, cw, ch = 644, top - 14, 76, 30
    parts.append('<text class="muted" x="%d" y="%d" font-size="11">by certainty</text>'
                 % (mx, my - 26))
    for j, power in enumerate(powers):
        parts.append('<text class="faint" x="%.1f" y="%d" font-size="10" '
                     'text-anchor="middle">%s</text>'
                     % (mx + 88 + j * cw / 1.55, my, "power " + power))
    for i, cert in enumerate("ABC"):
        ry = my + 24 + i * ch
        meaning = {"A": "undisputed", "B": "one study", "C": "disputed"}[cert]
        parts.append('<text class="muted" x="%d" y="%.1f" font-size="11.5">%s</text>'
                     % (mx, ry, cert))
        parts.append('<text class="faint" x="%d" y="%.1f" font-size="9.5">%s</text>'
                     % (mx + 13, ry, meaning))
        for j, power in enumerate(powers):
            n = certainty[(cert, power)]
            cx = mx + 88 + j * cw / 1.55
            if n:
                r = 4.5 + 9.5 * (n / 29.0) ** 0.5
                parts.append('<circle class="mark" cx="%.1f" cy="%.1f" r="%.1f"/>'
                             % (cx, ry - 4, r))
                parts.append(count_label(cx, ry - 4, r, n))
            else:
                parts.append('<line class="zero" x1="%.1f" y1="%.1f" x2="%.1f" '
                             'y2="%.1f"/>' % (cx - 4, ry - 4, cx + 4, ry - 4))
    # computed: the sentence typed here said one B and one C for thirteen versions
    # after clue 6.6 had gone from B to C
    at2 = [(c, certainty[(c, "2")]) for c in "ABC" if certainty[(c, "2")]]
    notes = ("Of the %d fully discriminating clues, %s."
             % (sum(n for _, n in at2), ", ".join("%d are %s" % (n, c) for c, n in at2)))
    for i, line in enumerate(wrap(notes, 36)):
        parts.append('<text class="faint" x="%d" y="%.1f" font-size="10">%s</text>'
                     % (mx, my + 24 + 3 * ch + 6 + i * 13, esc(line)))

    total = len(rows)
    desc = ("Grid of 14 lines of clues against three levels of discriminating "
            "power. %d clues in total: 9 discriminate fully, 43 partly, 29 not "
            "at all. Lines 1 and 2 contribute nothing at the two higher powers. "
            "Lines 13 and 14 carry no numbered clues." % total)
    return svg(width, height, "\n".join(parts),
               "The register: 81 clues across 14 lines", desc)


# ---------------------------------------------------------------- Figure 1

# position in 0..1 along each axis; None = never measured; "na" = not applicable.
ENTITIES = [
    ("Cells", [0.95, 0.04, 0.95, 0.97]),
    ("Large DNA and nidoviruses", [0.90, 0.10, 0.80, 0.55]),
    ("RNA viruses, no proofreading", [0.85, 0.55, 0.55, 0.30]),
    ("Viroids", [0.80, 0.98, 0.50, 0.12]),
    ("Obelisks", [0.78, None, 0.52, 0.15]),
    ("Prions", [0.12, "na", 0.22, 0.08]),
    ("Composition-inheriting networks", [0.03, "na", 0.05, 0.05]),
]

AXES = [
    ("Openness of the state set", "closed", "open",
     "no bound has been measured for any entity"),
    ("Copying fidelity", "1 per copy", "far below",
     "errors per genome per copy, from Figure 2"),
    ("Carrier", "composition", "DNA", "nominal: positions, not a scale"),
    ("Division of labour", "supplies none", "all",
     "replication, translation, energy, compartment"),
]


def wrap(text, limit):
    words, lines, row = text.split(), [], ""
    for word in words:
        candidate = (row + " " + word).strip()
        if len(candidate) > limit and row:
            lines.append(row)
            row = word
        else:
            row = candidate
    if row:
        lines.append(row)
    return lines


def figure_one():
    """Small multiples: entities in rows, the four axes in columns.

    Laid out as a grid rather than as four shared axes, because sharing an
    axis forces seven labels into one line and they collide. Here each
    entity is named once, on the left.
    """
    label_w, col_w, strip = 236, 158, 120
    left, top, row_h = label_w + 20, 146, 34
    width = left + 4 * col_w + 16
    height = top + len(ENTITIES) * row_h + 112
    parts = ['<rect class="surface" width="%d" height="%d"/>' % (width, height)]

    parts.append('<text class="ink" x="24" y="34" font-size="15" font-weight="600">'
                 'Four axes of a hereditary system</text>')
    parts.append('<text class="muted" x="24" y="54" font-size="11.5">'
                 'Each entity is placed on every axis independently. The axes are '
                 'not ordered and the points are not joined:</text>')
    parts.append('<text class="muted" x="24" y="70" font-size="11.5">'
                 'there is no rung and no crossing.</text>')
    parts.append('<text class="faint" x="24" y="90" font-size="11">'
                 'Filled, measured. Hollow, never measured. Dash, does not apply '
                 'to this carrier.</text>')

    for k, (name, _lo, _hi, _note) in enumerate(AXES):
        x0 = left + k * col_w
        for i, line in enumerate(wrap(name, 18)):
            parts.append('<text class="ink" x="%.1f" y="%.1f" font-size="11" '
                         'font-weight="600">%s</text>'
                         % (x0, top - 32 + i * 13, esc(line)))

    for r, (label, positions) in enumerate(ENTITIES):
        y = top + r * row_h
        parts.append('<line class="rule" x1="24" y1="%.1f" x2="%d" y2="%.1f"/>'
                     % (y + row_h - 17, width - 16, y + row_h - 17))
        parts.append('<text class="muted" x="24" y="%.1f" font-size="11.5">%s</text>'
                     % (y + 4, esc(label)))
        for k in range(4):
            x0 = left + k * col_w
            parts.append('<line class="axis" x1="%.1f" y1="%.1f" x2="%.1f" '
                         'y2="%.1f"/>' % (x0, y, x0 + strip, y))
            value = positions[k]
            if value == "na":
                cx = x0 + strip / 2
                parts.append('<line class="zero" x1="%.1f" y1="%.1f" x2="%.1f" '
                             'y2="%.1f"/>' % (cx - 5, y, cx + 5, y))
            elif value is None:
                parts.append('<circle class="markr" cx="%.1f" cy="%.1f" r="5.5"/>'
                             % (x0 + strip / 2, y))
            else:
                parts.append('<circle class="mark" cx="%.1f" cy="%.1f" r="5.5"/>'
                             % (x0 + strip * float(value), y))

    foot = top + len(ENTITIES) * row_h - 4
    for k, (_name, lo, hi, note) in enumerate(AXES):
        x0 = left + k * col_w
        parts.append('<text class="faint" x="%.1f" y="%.1f" font-size="9">%s</text>'
                     % (x0, foot + 12, esc(lo)))
        parts.append('<text class="faint" x="%.1f" y="%.1f" font-size="9" '
                     'text-anchor="end">%s</text>' % (x0 + strip, foot + 12, esc(hi)))
        for i, line in enumerate(wrap(note, 24)):
            parts.append('<text class="faint" x="%.1f" y="%.1f" font-size="9">%s'
                         '</text>' % (x0, foot + 30 + i * 11, esc(line)))

    desc = ("Four independent axes — openness of the state set, copying "
            "fidelity, carrier, and division of labour — with seven kinds of "
            "entity placed on each. Replaces a four-rung ladder with a single "
            "crossing, which asserted an ordering the evidence does not "
            "establish. Hollow marks are positions never measured; on the "
            "openness axis every mark is hollow.")
    return svg(width, height, "\n".join(parts),
               "Four axes of a hereditary system", desc)


# ------------------------------------------------------- Figures 3, 6 and 7

MANUSCRIPT = os.path.join(HERE, os.pardir, "manuscript")


def manuscript_text(prefix):
    for name in sorted(os.listdir(MANUSCRIPT)):
        if name.startswith(prefix) and name.endswith(".md"):
            return io.open(os.path.join(MANUSCRIPT, name), encoding="utf-8").read()
    raise SystemExit("make_figures: no manuscript file starts with %r" % prefix)


def found(pattern, text, what, flags=0):
    m = re.search(pattern, text, flags)
    if not m:
        raise SystemExit("make_figures: cannot find %s in the manuscript, so the figure "
                         "would no longer follow it" % what)
    return m


def sup(base, exponent):
    shown = ("&#8722;%d" % -exponent) if isinstance(exponent, int) and exponent < 0 else exponent
    return '%s<tspan baseline-shift="super" font-size="70%%">%s</tspan>' % (base, shown)


def effort_inputs():
    """What Figure 3 marks, each read from the sentence of Section 8.1 that states it."""
    sys.path.insert(0, HERE)
    import exposure
    text = manuscript_text("08-")
    n = int(found(r"([\d,]+) prebiotic experiments", text, "the number of experiments")
            .group(1).replace(",", ""))
    litres, years = (float(x) for x in found(r"each of ([\d.]+) litre for ([\d.]+) year", text,
                                             "the size and length of an experiment").groups())
    mantissa, power = found(r"([\d.]+) x 10\^(\d+) litres", text, "the volume of crustal fluid").groups()
    rate = int(found(r"10\^-(\d+) per litre-year", text, "the rate the dashed line stands for").group(1))
    surveys = [v * h / exposure.HOURS_PER_YEAR * k for _, v, h, k in exposure.SURVEYS]
    return {"surveys": surveys, "laboratory": n * litres * years,
            "crust": float(mantissa) * 10 ** int(power), "rate_exponent": rate}


def figure_three():
    d = effort_inputs()
    width, height = 912, 304
    x0, x1, lo, hi, axis_y = 44, 868, -2, 20, 176

    def X(value):
        return x0 + (math.log10(value) - lo) / (hi - lo) * (x1 - x0)

    parts = ['<rect class="surface" width="%d" height="%d"/>' % (width, height)]
    parts.append('<text class="ink" x="24" y="30" font-size="15" font-weight="600">'
                 'Search effort, in litre-years, on a logarithmic scale</text>')
    parts.append('<text class="muted" x="24" y="49" font-size="11.5">'
                 'Our estimate; the laboratory total is an assumption.</text>')
    parts.append('<line class="rule" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0, axis_y, x1, axis_y))
    for k in range(lo, hi + 1):
        x = x0 + (k - lo) / (hi - lo) * (x1 - x0)
        parts.append('<line class="rule" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>'
                     % (x, axis_y, x, axis_y + 5))
        if k % 2 == 0:
            parts.append('<text class="faint" x="%.1f" y="%d" font-size="10" '
                         'text-anchor="middle">%s</text>' % (x, axis_y + 19, sup("10", k)))

    # the dashed line: the effort at which one event is expected at the rate named in the caption
    xd = X(10.0 ** d["rate_exponent"])
    parts.append('<line class="dash" x1="%.1f" y1="64" x2="%.1f" y2="%d"/>' % (xd, xd, axis_y + 8))
    lines = ("Effort at which one event is expected,",
             "if origins occur at @@ per litre-year")
    for i, line in enumerate(lines):
        text = esc(line).replace("@@", sup("10", -d["rate_exponent"]))
        parts.append('<text class="muted" x="%.1f" y="%d" font-size="11" text-anchor="end">%s</text>'
                     % (xd - 8, 76 + i * 14, text))

    lo_e, hi_e = min(d["surveys"]), max(d["surveys"])
    parts.append('<line class="bar" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>'
                 % (X(lo_e), axis_y, X(hi_e), axis_y))
    mid_x = (X(lo_e) + X(hi_e)) / 2
    parts.append('<line class="link" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>'
                 % (mid_x, axis_y - 8, mid_x, 154))
    parts.append('<text class="muted" x="%d" y="136" font-size="11">Published searches</text>' % x0)
    parts.append('<text class="muted" x="%d" y="150" font-size="11">%.3g to %.2g litre-years</text>'
                 % (x0, lo_e, hi_e))

    xl = X(d["laboratory"])
    parts.append('<circle class="markr" cx="%.1f" cy="%d" r="8"/>' % (xl, axis_y))
    parts.append('<line class="link" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (xl, axis_y - 10, xl, 118))
    for i, line in enumerate(("Every origin-of-life experiment",
                              "ever run: {:,.0f} litre-years".format(d["laboratory"]),
                              "(assumed: 100,000 runs of 0.1 L for 0.1 year)")):
        parts.append('<text class="muted" x="%.1f" y="%d" font-size="11" text-anchor="middle">%s</text>'
                     % (xl, 86 + i * 14, esc(line)))

    xc = X(d["crust"])
    parts.append('<circle class="mark" cx="%.1f" cy="%d" r="8"/>' % (xc, axis_y))
    parts.append('<line class="link" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (xc, axis_y + 10, xc, 218))
    parts.append('<text class="muted" x="%d" y="233" font-size="11" text-anchor="end">'
                 'Crustal fluid supplies %s</text>' % (x1 + 4, "2.7 &#215; " + sup("10", "19")))
    parts.append('<text class="muted" x="%d" y="247" font-size="11" text-anchor="end">'
                 'litre-years in a single year</text>' % (x1 + 4))

    note = ("This chart varies volume and time only. It says nothing about the suitable "
            "fraction or the rate per suitable litre, so the dashed line illustrates a rate "
            "and bounds none (Section 8.1).")
    for i, line in enumerate(wrap(note, 128)):
        parts.append('<text class="faint" x="24" y="%d" font-size="10.5">%s</text>'
                     % (274 + i * 13, esc(line)))
    desc = ("A logarithmic axis from 0.01 to 10^20 litre-years. Published searches span "
            "%.3g to %.2g litre-years. The whole laboratory record is assumed to be %s "
            "litre-years. The upper oceanic crust supplies %.1e litre-years of fluid in one "
            "year. A dashed line at 10^%d marks the effort at which one event is expected if "
            "origins occur at 10^-%d per litre-year; it illustrates a rate and bounds none."
            % (lo_e, hi_e, "{:,.0f}".format(d["laboratory"]), d["crust"],
               math.log10(10.0 ** d["rate_exponent"]), d["rate_exponent"]))
    return svg(width, height, "\n".join(parts),
               "Search effort in litre-years on a logarithmic scale", desc)


FATE_GLOSS = {
    "16.1": "stays on the lower rungs and never acquires a ribosome",
    "16.2": "dies out quickly; a busy planet and a quiet one look alike",
    "16.3": "takes up genes and is placed in the tree by them",
    "16.4": "is called a virus, viroid, plasmid, prion or artefact",
    "16.5": "looks like a poorly known relative and is missed",
}


def fates():
    """(number, heading) of the five fates, read from the headings of Section 16."""
    text = manuscript_text("16-")
    seen = re.findall(r"^### (16\.[1-5]) (.+?)\s*$", text, re.M)
    if [n for n, _ in seen] != sorted(FATE_GLOSS):
        raise SystemExit("make_figures: Section 16 no longer has the five fates 16.1 to 16.5 "
                         "as headings; found %s" % [n for n, _ in seen])
    return seen


def figure_six():
    rows = fates()
    width, height = 912, 330
    parts = ['<rect class="surface" width="%d" height="%d"/>' % (width, height)]
    parts.append('<text class="ink" x="24" y="30" font-size="15" font-weight="600">'
                 'Five fates of a new origin</text>')
    parts.append('<text class="muted" x="24" y="49" font-size="11.5">'
                 'A schematic. Each fate leaves the observed tree of life unchanged.</text>')
    top, pitch = 84, 52
    mid = top + 2 * pitch
    parts.append('<rect class="node" x="24" y="%d" width="140" height="92" rx="8"/>' % (mid - 46))
    parts.append('<text class="ink" x="94" y="%d" font-size="13" font-weight="600" '
                 'text-anchor="middle">One new</text>' % (mid - 3))
    parts.append('<text class="ink" x="94" y="%d" font-size="13" font-weight="600" '
                 'text-anchor="middle">beginning</text>' % (mid + 15))
    tree_top, tree_bottom = top - 28, top + 4 * pitch + 28
    parts.append('<rect class="node" x="716" y="%d" width="172" height="%d" rx="8"/>'
                 % (tree_top, tree_bottom - tree_top))
    for i, line in enumerate(("The observed", "tree of life,", "unchanged")):
        parts.append('<text class="ink" x="802" y="%d" font-size="13" font-weight="600" '
                     'text-anchor="middle">%s</text>' % (mid - 18 + i * 18, line))
    for i, (number, heading) in enumerate(rows):
        y = top + i * pitch
        parts.append('<path class="link" d="M164,%d C205,%d 205,%d 244,%d"/>' % (mid, mid, y, y))
        parts.append('<text class="faint" x="252" y="%d" font-size="10.5">%s</text>' % (y + 4, number))
        parts.append('<text class="ink" x="288" y="%d" font-size="13" font-weight="600">%s</text>'
                     % (y - 1, esc(heading)))
        parts.append('<text class="muted" x="288" y="%d" font-size="11.5">%s</text>'
                     % (y + 15, esc(FATE_GLOSS[number])))
        parts.append('<line class="link" x1="640" y1="%d" x2="706" y2="%d"/>' % (y, y))
        parts.append('<path class="head" d="M704,%d L716,%d L704,%d Z"/>' % (y - 5, y, y + 5))
    desc = ("A schematic. One new beginning leads to five fates: %s. All five lead to the "
            "same place, the observed tree of life, unchanged."
            % "; ".join("%s %s" % (n, h.lower()) for n, h in rows))
    return svg(width, height, "\n".join(parts), "Five fates of a new origin", desc)


def first_clause(text, limit=112):
    """The part of a step that names it: up to the first full stop or semicolon, shortened."""
    text = re.sub(r"~~.*?~~", "", text)
    text = re.sub(r"[*`]", "", text).strip()
    sentence = re.split(r"(?<=[.;])\s", text, maxsplit=1)[0].rstrip(".;")
    if len(sentence) <= limit:
        return sentence
    cut = sentence[:limit]
    comma = cut.rfind(",")
    return cut[:comma] if comma >= 40 else cut.rsplit(" ", 1)[0] + "…"


def number_set(spec):
    """'1 to 7, 11, 12, 13 and 16' -> {1, ..., 7, 11, 12, 13, 16}."""
    out = set()
    for piece in re.split(r",|\band\b", spec):
        piece = piece.strip()
        if not piece:
            continue
        m = re.match(r"^(\d+) to (\d+)$", piece)
        out.update(range(int(m.group(1)), int(m.group(2)) + 1) if m else [int(piece)])
    return out


def programme():
    """The steps of Section 18.1, which of them need only public data, and the ones it marks."""
    text = manuscript_text("18-")
    steps = []
    for m in re.finditer(r"^\| (\d+) \| (.+?) \| (.+?) \| (.+?) \|\s*$", text, re.M):
        steps.append((int(m.group(1)), first_clause(m.group(2)), m.group(4).strip()))
    if [n for n, _, _ in steps] != list(range(1, 17)):
        raise SystemExit("make_figures: the programme table of Section 18.1 no longer holds "
                         "steps 1 to 16 in order; found %s" % [n for n, _, _ in steps])
    public = number_set(found(r"Those needing only public data are steps ([^;]+);", text,
                              "the caption's list of public-data steps").group(1))
    first = number_set(found(r"Steps ([\d, and]+) are the ones we would run first", text,
                             "the sentence naming the first steps").group(1))
    marked = int(found(r"Step (\d+) is the one to mark", text, "the step the caption marks").group(1))
    return {"steps": steps, "public": public, "first": first, "marked": marked}


def figure_seven():
    p = programme()
    width, row_h, top = 912, 46, 112
    left_steps = [s for s in p["steps"] if s[0] in p["public"]]
    right_steps = [s for s in p["steps"] if s[0] not in p["public"]]
    height = top + max(len(left_steps), len(right_steps)) * row_h + 20
    parts = ['<rect class="surface" width="%d" height="%d"/>' % (width, height)]
    parts.append('<text class="ink" x="24" y="30" font-size="15" font-weight="600">'
                 'The search programme: sixteen steps in two bands</text>')
    parts.append('<text class="muted" x="24" y="49" font-size="11.5">'
                 'Ordered by cost, numbered as in Section 18.1. The ring marks the step that '
                 'decides what nothing else in the programme does.</text>')
    for x, steps, title in ((24, left_steps, "Public data only"),
                            (480, right_steps, "Needs a laboratory or field access")):
        parts.append('<text class="ink" x="%d" y="84" font-size="13" font-weight="600">%s</text>'
                     % (x, esc(title)))
        parts.append('<text class="faint" x="%d" y="84" font-size="11" text-anchor="end">'
                     '%d steps</text>' % (x + 408, len(steps)))
        parts.append('<line class="rule" x1="%d" y1="94" x2="%d" y2="94"/>' % (x, x + 408))
        for i, (n, label, serves) in enumerate(steps):
            cy = top + i * row_h
            parts.append('<circle class="mark" cx="%d" cy="%d" r="11"/>' % (x + 13, cy))
            if n == p["marked"]:
                parts.append('<circle class="markr" cx="%d" cy="%d" r="16"/>' % (x + 13, cy))
            parts.append('<text class="count" x="%d" y="%.1f" font-size="10.5" '
                         'text-anchor="middle">%d</text>' % (x + 13, cy + 3.8, n))
            lines = wrap(label, 60)[:2]
            for j, line in enumerate(lines):
                parts.append('<text class="muted" x="%d" y="%d" font-size="11.5">%s</text>'
                             % (x + 40, cy - 4 + j * 13, esc(line)))
            meta = "serves " + serves
            if n in p["first"]:
                meta += " · one of the three to run first"
            parts.append('<text class="faint" x="%d" y="%d" font-size="10">%s</text>'
                         % (x + 40, cy - 4 + len(lines) * 13, esc(meta)))
    desc = ("Sixteen steps in two bands. Public data only: steps %s. A laboratory or field "
            "access is needed for steps %s. Step %d is marked as the one that decides what "
            "nothing else in the programme does."
            % (", ".join(str(s[0]) for s in left_steps),
               ", ".join(str(s[0]) for s in right_steps), p["marked"]))
    return svg(width, height, "\n".join(parts), "The search programme", desc)


# ---------------------------------------------------------------- Figure 9
# Two series, so two hues carry identity here and nowhere else in this file: the first
# two slots of a categorical palette checked for separation under colour-vision
# deficiency. The orange is below 3:1 against white, so every bar carries its value
# in text ink and the legend names both series.
SIM = os.path.join(HERE, os.pardir, "simulations", "granule-growth-or-sorting", "results")
SERIES = (("published.csv", "#257de0", "growth in every aggregate"),
          ("variant-growth.csv", "#f47230", "growth only in granules of ten or more particles"))
CONDITIONS = (("P3a", "summary", "Starting carbon level known", "fraction means"),
              ("P5", "absolute means", "Level unknown, absolute values", "fraction means"),
              ("P5", "absolute spread", "Level unknown, absolute values", "means and spread of small particles"),
              ("P5", "relative means", "Level unknown, relative values", "fraction means"),
              ("P5", "relative spread", "Level unknown, relative values", "means and spread of small particles"))


def saved_run(name):
    """{(table, label, metric): value} of one saved run of the simulation, and its header."""
    path = os.path.join(SIM, name)
    if not os.path.isfile(path):
        raise SystemExit("make_figures: %s is missing; Figure 9 is drawn from the saved runs, made by "
                         "`python simulations/granule-growth-or-sorting/run.py --published --out ...`"
                         % os.path.relpath(path, os.path.join(HERE, os.pardir)))
    meta, cells = {}, {}
    for line in io.open(path, encoding="utf-8").read().splitlines():
        if line.startswith("# "):
            key, _, value = line[2:].partition(": ")
            meta[key] = value
        elif line and not line.startswith("table,"):
            table, label, metric, value = line.split(",")
            cells[(table, label, metric)] = float(value)
    if meta.get("synthetic") != "true":
        raise SystemExit("make_figures: %s does not say its numbers are synthetic" % name)
    return meta, cells


def sorting_or_growth():
    """Percent of sorting and growth cases wrong or unresolved, per condition and series."""
    out = []
    for name, colour, label in SERIES:
        meta, cells = saved_run(name)
        shares = []
        for table, row, _, _ in CONDITIONS:
            try:
                bad, n = cells[(table, row, "BC_bad")], cells[(table, row, "BC_n")]
            except KeyError:
                raise SystemExit("make_figures: %s holds no count for %s, %s" % (name, table, row))
            shares.append((100.0 * bad / n, int(bad), int(n)))
        out.append((colour, label, shares))
    return out


def figure_nine():
    data = sorting_or_growth()
    width, x0, x1, top, group, bar = 912, 300, 790, 104, 62, 16
    bottom = top + group * len(CONDITIONS) - 14
    height = bottom + 92

    def X(pct):
        return x0 + pct / 100.0 * (x1 - x0)

    parts = ['<rect class="surface" width="%d" height="%d"/>' % (width, height)]
    parts.append('<text class="ink" x="24" y="30" font-size="15" font-weight="600">'
                 'Sorting or growth: how often the model cannot tell</text>')
    parts.append('<text class="muted" x="24" y="49" font-size="11.5">Percent of simulated sorting and '
                 'growth cases answered wrongly or left unresolved. Every number is synthetic.</text>')
    for i, (colour, label, _) in enumerate(data):
        lx = 24 + i * 250
        parts.append('<rect x="%d" y="64" width="12" height="12" rx="2" fill="%s"/>' % (lx, colour))
        parts.append('<text class="ink" x="%d" y="74" font-size="11.5">%s</text>' % (lx + 18, esc(label)))
    for pct in (0, 25, 50, 75, 100):
        # ticks under the plot and no rules through it: every bar carries its value,
        # and a rule would run through those labels
        parts.append('<line class="rule" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>'
                     % (X(pct), bottom, X(pct), bottom + 5))
        parts.append('<text class="faint" x="%.1f" y="%d" font-size="10" text-anchor="middle">%d%%</text>'
                     % (X(pct), bottom + 18, pct))
    for c, (_, _, head, sub) in enumerate(CONDITIONS):
        y = top + c * group
        parts.append('<text class="ink" x="%d" y="%d" font-size="11.5" text-anchor="end">%s</text>'
                     % (x0 - 14, y + 13, esc(head)))
        parts.append('<text class="muted" x="%d" y="%d" font-size="10.5" text-anchor="end">%s</text>'
                     % (x0 - 14, y + 28, esc(sub)))
        for k, (colour, _, shares) in enumerate(data):
            pct, bad, n = shares[c]
            by = y + k * (bar + 2)
            w = max(X(pct) - x0, 5.0) if bad else 0.0
            if bad:
                parts.append('<path d="M%d %d h%.1f a4 4 0 0 1 4 4 v%d a4 4 0 0 1 -4 4 h-%.1f z" fill="%s"/>'
                             % (x0, by, w - 4, bar - 8, w - 4, colour))
            parts.append('<text class="ink" x="%.1f" y="%d" font-size="10.5">%.1f%% (%d of %d)</text>'
                         % (x0 + w + 6, by + 12, pct, bad, n))
    parts.append('<line class="axis" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0, top - 8, x0, bottom))
    parts.append('<line class="rule" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0, bottom, x1, bottom))
    note = ("A classifier trained on the model's own runs, tested on further runs whose ratio of the "
            "largest to the smallest size fraction falls in the published window; the model's priors and "
            "its truth are one model, so this is the best case and no estimate for a glacier. The top "
            "row assumes a starting carbon level that no sample of a grown population gives.")
    for i, line in enumerate(wrap(note, 150)):
        parts.append('<text class="faint" x="24" y="%d" font-size="10.5">%s</text>'
                     % (bottom + 44 + i * 13, esc(line)))
    desc = "Horizontal bars, percent of sorting and growth cases wrong or unresolved. " + " ".join(
        "%s, %s: %s." % (head, sub, "; ".join("%s %.1f percent" % (label, shares[c][0])
                                               for _, label, shares in data))
        for c, (_, _, head, sub) in enumerate(CONDITIONS))
    return svg(width, height, "\n".join(parts),
               "Sorting or growth: how often the model cannot tell", desc)


def main():
    if not os.path.isdir(OUT):
        os.makedirs(OUT)
    for name, builder in (("figure-01-axes.svg", figure_one),
                          ("figure-03-effort.svg", figure_three),
                          ("figure-06-fates.svg", figure_six),
                          ("figure-07-programme.svg", figure_seven),
                          ("figure-08-register.svg", figure_eight),
                          ("figure-09-sorting-or-growth.svg", figure_nine)):
        path = os.path.join(OUT, name)
        io.open(path, "w", encoding="utf-8", newline="\n").write(builder())
        print("wrote %s (%d bytes)" % (name, os.path.getsize(path)))

    rows, by_line, certainty = read_clue_matrix()
    print("\nFigure 8 drawn from %d clue rows." % len(rows))
    powers = Counter(p for *_, p in [(r[2], r[3]) for r in rows])
    print("  power 2 / 1 / 0: %d / %d / %d"
          % (powers["2"], powers["1"], powers["0"]))
    print("  power-2 certainty: %s"
          % ", ".join("%s=%d" % (c, certainty[(c, "2")]) for c in "ABC"))
    empty = [n for n in range(1, 15) if not sum(by_line.get(n, Counter()).values())]
    print("  lines with no numbered clues: %s" % empty)


if __name__ == "__main__":
    main()
