#!/usr/bin/env python3
"""Does a difference between wells outlast the material that first carried it?

Question Q-036, the heredity column of its table of candidates. The prediction was written in the
section of version 5.84 of that question before the files were opened; this is the computation.

The experiment (Sokolskyi and Baum 2026): 96 wells of vesicles; at each of ten transfers 48 donor
wells each found two recipient wells, and all wells are read for turbidity (absorbance at 400 nm).
Donors are taken at random in the drift arm and by turbidity in the selection arm. Three series.

The question. If a well passes on only material, a difference between two wells is diluted at every
transfer, and two wells resemble each other less the further back their common ancestor lies. If
something is passed that is made again in the recipient, the difference does not dilute. So:

  1. drift arm, each transfer: slope and correlation of the recipients' mean reading on the donor's;
  2. each plate of transfers 5 to 10: for every pair of wells, the transfers back to their most
     recent common ancestor, c; the correlation of readings among the pairs of each c; pairs with no
     common ancestor in the record are the baseline;
  3. the baseline split by whether two wells are neighbours on the plate, because resemblance by
     position is not heredity; and the same split for sister wells;
  4. realised heritability: the gain of the selected line over the drift line from the first plate
     to the last, over the summed selection differential.

Input: FR1_log.xlsx, FR2_log.xlsx, FR3_log.xlsx of the Dryad deposit doi 10.5061/dryad.fbg79cp99,
version 422652 (https://datadryad.org/api/v2/versions/422652/download), not committed here. Sheets
`drdata` and `seldata` hold the readings (a column per transfer, 96 rows) and `drcode` and `selcode`
the transfer maps. The layout is the one the script `analyses/vesicles.py` of the author's second
repository reads; the spreadsheets are read here with the standard library only.

Units: absorbance at 400 nm. A correlation among pairs is the mean product of the two wells'
deviations from their plate's mean, over the plate's variance (an intraclass correlation).
Assumptions: readings of one plate are comparable with each other; a pair's c is the same whichever
of its lines is followed; pairs are not independent, since a well is in 95 of them, so no p-value is
attached to a correlation and the three series are shown side by side instead.

    python analysis/vesicle_memory.py DIR                the report, DIR holding the three files
    python analysis/vesicle_memory.py --self-test        constructed cases, labelled as such
"""
import io
import os
import re
import sys
import zipfile
from xml.etree import ElementTree as ET

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
      "p": "http://schemas.openxmlformats.org/package/2006/relationships"}
ROWS, COLS = "ABCDEFGH", range(1, 13)
WELLS = ["%s%d" % (a, n) for a in ROWS for n in COLS]


# ---- a spreadsheet read with the standard library

def column_index(ref):
    letters = re.match(r"[A-Z]+", ref).group(0)
    n = 0
    for ch in letters:
        n = n * 26 + ord(ch) - 64
    return n - 1


def sheets(path):
    """{sheet name: list of rows, each a list of cell values (str, float or None)}."""
    out = {}
    with zipfile.ZipFile(path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", NS):
                shared.append("".join(t.text or "" for t in si.iter("{%s}t" % NS["m"])))
        rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels")).findall("p:Relationship", NS)}
        for s in ET.fromstring(z.read("xl/workbook.xml")).find("m:sheets", NS):
            target = rels[s.get("{%s}id" % NS["r"])]
            target = target.lstrip("/") if target.startswith("/") else "xl/" + target
            rows = []
            for row in ET.fromstring(z.read(target)).iter("{%s}row" % NS["m"]):
                cells = []
                for c in row.findall("m:c", NS):
                    i = column_index(c.get("r"))
                    while len(cells) <= i:
                        cells.append(None)
                    v, kind = c.find("m:v", NS), c.get("t")
                    if kind == "inlineStr":
                        cells[i] = "".join(t.text or "" for t in c.iter("{%s}t" % NS["m"]))
                    elif v is None or v.text is None:
                        cells[i] = None
                    elif kind == "s":
                        cells[i] = shared[int(v.text)]
                    elif kind in ("str", "b", "e"):
                        cells[i] = v.text
                    else:
                        cells[i] = float(v.text)
                rows.append(cells)
            out[s.get("name")] = rows
    return out


def readings(rows, arm):
    """{transfer: {well: reading}} from a data sheet: the first 96 rows under the header."""
    header = rows[0]
    out = {}
    for g in range(11):
        cols = [i for i, label in enumerate(header) if label is not None and str(label).endswith("G%d%s" % (g, arm))]
        if len(cols) != 1:
            raise SystemExit("data sheet: %d columns for transfer %d of arm %s" % (len(cols), g, arm))
        out[g] = {}
        for row in rows[1:97]:
            well = row[0]
            if well in WELLS:
                if well in out[g]:
                    raise SystemExit("duplicate well %s" % well)
                out[g][well] = float(row[cols[0]])
        if set(out[g]) != set(WELLS):
            raise SystemExit("transfer %d of arm %s: %d wells" % (g, arm, len(out[g])))
    return out


def transfer_map(rows, g, arm):
    """{donor well at transfer g: (recipient, recipient) at transfer g + 1}."""
    header = rows[0]
    cols = [i for i in range(len(header) - 1)
            if header[i] is not None and str(header[i]).endswith("G%d%s" % (g, arm))
            and header[i + 1] is not None and str(header[i + 1]).endswith("G%d%s" % (g + 1, arm))]
    if len(cols) != 1:
        raise SystemExit("code sheet: %d column pairs for transfer %d of arm %s" % (len(cols), g, arm))
    c = cols[0]
    parents, children = {}, set()
    for row in rows[1:]:
        if len(row) <= c + 1 or not row[c]:
            continue
        donor = str(row[c]).strip("' ")
        pair = re.findall(r"[A-H]\d{1,2}", str(row[c + 1]))
        if donor not in WELLS or donor in parents or len(pair) != 2 or pair[0] == pair[1] or set(pair) & children:
            raise SystemExit("transfer map %d of arm %s: a row that is not one donor and two fresh recipients: %r" % (g, arm, row[c:c + 2]))
        parents[donor] = tuple(pair)
        children.update(pair)
    if len(parents) != 48 or children != set(WELLS):
        raise SystemExit("transfer map %d of arm %s: %d donors, %d recipients" % (g, arm, len(parents), len(children)))
    return parents


# ---- the arithmetic

def mean(xs):
    return sum(xs) / len(xs)


def pearson(xs, ys):
    mx, my = mean(xs), mean(ys)
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return (sxy / (sxx * syy) ** 0.5 if sxx > 0 and syy > 0 else float("nan")), (sxy / sxx if sxx > 0 else float("nan"))


def ancestors(maps, g):
    """For each well of the plate after transfer g: its ancestor well at each earlier transfer, nearest first.
    anc[well][k - 1] is (transfer g - k, well)."""
    parent_of = {}
    for t in range(g):
        parent_of[t + 1] = {child: donor for donor, kids in maps[t].items() for child in kids}
    out = {}
    for well in WELLS:
        line, w = [], well
        for t in range(g, 0, -1):
            w = parent_of[t][w]
            line.append((t - 1, w))
        out[well] = line
    return out


def coalescence(anc, a, b):
    """Transfers back to the most recent common ancestor of two wells, or None."""
    for k, (x, y) in enumerate(zip(anc[a], anc[b]), 1):
        if x == y:
            return k
    return None


def neighbours(a, b):
    return abs(ROWS.index(a[0]) - ROWS.index(b[0])) <= 1 and abs(int(a[1:]) - int(b[1:])) <= 1


def pair_correlations(values, anc):
    """{c or None: (number of pairs, intraclass correlation)}, and the same split by neighbourhood."""
    m = mean(list(values.values()))
    var = mean([(v - m) ** 2 for v in values.values()])
    by, by_pos = {}, {}
    for i, a in enumerate(WELLS):
        for b in WELLS[i + 1:]:
            c = coalescence(anc, a, b)
            prod = (values[a] - m) * (values[b] - m)
            by.setdefault(c, []).append(prod)
            by_pos.setdefault((c, neighbours(a, b)), []).append(prod)
    icc = lambda prods: (len(prods), mean(prods) / var if var > 0 else float("nan"))
    return {c: icc(p) for c, p in by.items()}, {k: icc(p) for k, p in by_pos.items()}


def pooled(parts):
    """Pool (n, r) pairs by weighting each correlation by its number of pairs."""
    n = sum(p[0] for p in parts)
    return n, (sum(p[0] * p[1] for p in parts) / n if n else float("nan"))


def report(folder):
    print("Vesicle populations under transfer: does a difference between wells outlast its material?")
    print("Dryad doi 10.5061/dryad.fbg79cp99, version 422652. Units: absorbance at 400 nm.\n")
    summary = []
    for series in (1, 2, 3):
        book = sheets(os.path.join(folder, "FR%d_log.xlsx" % series))
        data, maps = {}, {}
        for label, arm in (("dr", "D"), ("sel", "S")):
            data[arm] = readings(book[label + "data"], arm)
            maps[arm] = [transfer_map(book[label + "code"], g, arm) for g in range(10)]
        print("=== Series FR%d" % series)
        # 1. donor to recipients, drift arm
        print("  1. Drift arm, donor reading against the mean of its two recipients, 48 donors a transfer")
        print("     transfer   correlation   slope")
        slopes = []
        for g in range(10):
            xs = [data["D"][g][d] for d in maps["D"][g]]
            ys = [mean([data["D"][g + 1][k] for k in kids]) for kids in maps["D"][g].values()]
            r, b = pearson(xs, ys)
            slopes.append(b)
            print("     %d -> %-2d     %+.3f        %+.3f" % (g, g + 1, r, b))
        print("     positive slopes: %d of 10; mean correlation over the ten transfers is printed in the summary" % sum(1 for b in slopes if b > 0))
        r1 = mean([pearson([data["D"][g][d] for d in maps["D"][g]], [mean([data["D"][g + 1][k] for k in kids]) for kids in maps["D"][g].values()])[0] for g in range(10)])
        # 2 and 3. pairs of one plate by transfers back to their common ancestor
        for arm, name in (("D", "drift"), ("S", "selection")):
            acc, acc_pos = {}, {}
            for g in range(5, 11):
                anc = ancestors(maps[arm], g)
                by, by_pos = pair_correlations(data[arm][g], anc)
                for c, v in by.items():
                    acc.setdefault(c, []).append(v)
                for k, v in by_pos.items():
                    acc_pos.setdefault(k, []).append(v)
            print("  2. %s arm, plates of transfers 5 to 10: resemblance of two wells by transfers back to their common ancestor" % name.capitalize())
            print("     transfers back   pairs    correlation")
            line = {}
            for c in sorted([k for k in acc if k is not None]) + [None]:
                n, r = pooled(acc[c])
                line[c] = r
                print("     %-14s  %6d    %+.3f" % ("none (baseline)" if c is None else c, n, r))
            if arm == "D":
                far = pooled([v for c in acc if c is not None and c >= 4 for v in acc[c]])
                summary.append((series, r1, line.get(1), line.get(2), line.get(3), far[1], far[0], line.get(None)))
                print("  3. Position, drift arm: the same correlation split by whether the two wells are neighbours on the plate")
                for c, label in ((1, "sisters"), (None, "no common ancestor")):
                    for near in (True, False):
                        if (c, near) in acc_pos:
                            n, r = pooled(acc_pos[(c, near)])
                            print("     %-20s %-14s pairs %6d   correlation %+.3f" % (label, "neighbours" if near else "not neighbours", n, r))
        # 4. realised heritability
        d0 = mean(list(data["S"][0].values())) - mean(list(data["D"][0].values()))
        d10 = mean(list(data["S"][10].values())) - mean(list(data["D"][10].values()))
        diffs = []
        for g in range(10):
            sel = [data["S"][g][d] for d in maps["S"][g]]
            diffs.append(mean(sel) - mean(list(data["S"][g].values())))
        total = sum(diffs)
        print("  4. Selection - drift at the start %+.4f and at the end %+.4f; summed selection differential %+.4f;" % (d0, d10, total))
        print("     realised heritability %+.3f" % ((d10 - d0) / total if total else float("nan")))
        # 5. ADDED AFTER THE RESULT OF PARTS 1 TO 4 WAS SEEN, so it is exploratory and not a test of a prediction.
        # If a well passes on only what one transfer carries, the selected line should sit above the drift line by
        # what that carriage gives and no more: D(t+1) = b(t) * (D(t) + S(t)), with b(t) the drift arm's slope at
        # the same transfer and S(t) the selection differential. No heredity that accumulates is in this model.
        print("  5. (exploratory, added after parts 1 to 4 were seen) Selection - drift at each transfer, observed, and as")
        print("     one transfer's carriage alone would give it: D(t+1) = slope(t) x (D(t) + selection differential(t))")
        print("     transfer   observed   carriage alone")
        model, errs, obs_late, mod_late = d0, [], [], []
        for g in range(10):
            model = slopes[g] * (model + diffs[g])
            obs = mean(list(data["S"][g + 1].values())) - mean(list(data["D"][g + 1].values()))
            errs.append(abs(obs - model))
            if g + 1 >= 5:
                obs_late.append(obs)
                mod_late.append(model)
            print("     %-2d         %+.4f    %+.4f" % (g + 1, obs, model))
        print("     mean over transfers 5 to 10: observed %+.4f, carriage alone %+.4f; mean absolute difference over all ten %.4f"
              % (mean(obs_late), mean(mod_late), mean(errs)))
        print()
    print("=== Summary, drift arm")
    print("  series  mean donor-recipient r   sisters (c=1)   c=2      c=3      c>=4 (pairs)       baseline   c>=4 over sisters")
    for series, r1, c1, c2, c3, far, nfar, base in summary:
        ratio = far / c1 if c1 else float("nan")
        print("  FR%d     %+.3f                   %+.3f          %+.3f   %+.3f   %+.3f (%5d)     %+.3f     %.2f" % (series, r1, c1, c2, c3, far, nfar, base, ratio))
    print("\nThe prediction of version 5.84, part P2: resemblance is gone by the fourth transfer back.")
    print("It fails if c>=4 is at least half of sisters in two of the three series.")
    held = sum(1 for s in summary if not (s[2] and s[5] / s[2] >= 0.5))
    print("  c>=4 below half of sisters in %d of 3 series: P2 %s" % (held, "held" if held >= 2 else "FAILED"))
    return 0


def self_test():
    """Constructed plates, not data."""
    import random
    rng = random.Random(7)
    bad = 0

    def simulate(kind):
        # ten transfers of 96 wells; `kind` is how a recipient's value is made from its donor's
        maps, values = [], {0: {w: rng.gauss(0, 1) for w in WELLS}}
        stable = {w: values[0][w] for w in WELLS}
        for g in range(10):
            donors = rng.sample(WELLS, 48)
            kids = WELLS[:]
            rng.shuffle(kids)
            m = {d: (kids[2 * i], kids[2 * i + 1]) for i, d in enumerate(donors)}
            maps.append(m)
            nxt, st = {}, {}
            for d, pair in m.items():
                for k in pair:
                    if kind == "diluted":      # half of the donor's deviation is carried, the rest is new
                        nxt[k] = 0.5 * values[g][d] + rng.gauss(0, 0.87)
                    else:                      # a stable family value, made again in every recipient
                        st[k] = stable[d]
                        nxt[k] = stable[d] + rng.gauss(0, 0.5)
            if kind != "diluted":
                stable = st
            values[g + 1] = nxt
        return maps, values

    for kind in ("diluted", "stable"):
        ratios = []
        for rep in range(6):
            maps, values = simulate(kind)
            acc = {}
            for g in range(5, 11):
                by, _ = pair_correlations(values[g], ancestors(maps, g))
                for c, v in by.items():
                    acc.setdefault(c, []).append(v)
            sis = pooled(acc[1])[1]
            far = pooled([v for c in acc if c is not None and c >= 4 for v in acc[c]])[1]
            ratios.append(far / sis)
        avg = mean(ratios)
        good = avg < 0.25 if kind == "diluted" else avg > 0.6
        print("  %s constructed %-8s wells: distant over sisters = %.2f (expected %s)" % ("ok  " if good else "FAIL", kind, avg, "below 0.25" if kind == "diluted" else "above 0.6"))
        bad += not good
    anc = {"A1": [(1, "X"), (0, "P")], "A2": [(1, "X"), (0, "P")], "B1": [(1, "Y"), (0, "P")], "C1": [(1, "Z"), (0, "Q")]}
    checks = [("sisters coalesce one transfer back", coalescence(anc, "A1", "A2") == 1),
              ("cousins coalesce two transfers back", coalescence(anc, "A1", "B1") == 2),
              ("unrelated wells have no common ancestor", coalescence(anc, "A1", "C1") is None),
              ("A1 and B2 are neighbours, A1 and A3 are not", neighbours("A1", "B2") and not neighbours("A1", "A3")),
              ("column letters to index", column_index("A1") == 0 and column_index("AB7") == 27)]
    for name, good in checks:
        print("  %s %s" % ("ok  " if good else "FAIL", name))
        bad += not good
    print("Self-test: %d of %d constructed cases as expected." % (7 - bad, 7))
    return 1 if bad else 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    sys.exit(report(sys.argv[1]))
