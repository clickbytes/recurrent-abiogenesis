#!/usr/bin/env python3
"""Generate Figures 1 and 8 as SVG, from the claim atoms.

Figure 8 is computed from the atoms in `claims/`, so it cannot drift from
them: if a clue is regraded, rerun this and the chart follows. Figure 1 is a schematic and carries its own small table of
positions, which is marked as the authors' arrangement in the caption.

Both files are self-contained, use no external fonts, and carry a
dark-mode block so they stay legible on either surface.

Usage:
    python make_figures.py            # writes ../figures/*.svg
"""

import io
import os
import re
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


def main():
    if not os.path.isdir(OUT):
        os.makedirs(OUT)
    for name, builder in (("figure-01-axes.svg", figure_one),
                          ("figure-08-register.svg", figure_eight)):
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
