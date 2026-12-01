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
    python analysis/vesicle_memory.py --all DIR          one line for every series of the deposit
    python analysis/vesicle_memory.py --plateau DIR      exploratory: the ceiling on the response to selection
    python analysis/vesicle_memory.py --fifth DIR        what is carried (FR2), and a second property (FR3)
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


def last_transfer(rows, arm):
    """The highest transfer number that has a column of readings in this data sheet."""
    header, g = rows[0], 0
    while any(label is not None and str(label).endswith("G%d%s" % (g + 1, arm)) for label in header):
        g += 1
    return g


def readings(rows, arm, last=10):
    """{transfer: {well: reading}} from a data sheet: the first 96 rows under the header."""
    header = rows[0]
    out = {}
    for g in range(last + 1):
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


def load_by_position(data_rows, code_rows):
    """Readings and transfer maps of one arm read by the position of their columns, not by their labels.

    The sixteen files of the deposit do not label alike: some data sheets have no header at all, some labels are
    in lower case, one has a typing slip, and the unfed series interleave a column of readings of the food
    vesicles (label ending -F) with each plate. The deposit's README gives the order: one column a transfer,
    starting from transfer 0. So: a data column is kept unless its label ends in -F, and the kept columns are
    transfers 0, 1, 2 ... in order; a pair of code columns is one transfer map. A series is read as far as both
    a complete plate and a valid map exist. Returns (readings, maps, a note on labels that disagree)."""
    header = data_rows[0]
    body = [r for r in data_rows[1:] if r and r[0] in WELLS][:96]
    if len({r[0] for r in body}) != 96:
        raise SystemExit("data sheet: %d distinct wells in the first block" % len({r[0] for r in body}))
    width = max(len(r) for r in body)
    # A label that ends in G<number>D or G<number>S names a plate. Columns with any other ending (readings of the
    # food vesicles, -F; readings before feeding, PM) are not plates. The first version of this reader took every
    # column in order and gave series FR2 and FR3 a sister correlation near zero, where the label-read report of
    # the same files gives 0.37 and 0.36: the extra columns had shifted every plate. Labels are used where they
    # exist; position only where a sheet has none, or after the last label when the labels agree with position.
    labelled = {}
    for i in range(1, min(width, len(header))):
        if header[i] is not None:
            m = re.search(r"[gG](\d+)[dDsS]$", str(header[i]).strip())
            if m:
                labelled[int(m.group(1))] = i
    any_label = any(h is not None for h in header[1:])
    if not any_label:
        column_of = {g: i for g, i in enumerate(range(1, width))}
        how = "; read by position, the sheet has no labels"
    else:
        column_of = dict(labelled)
        how = ""
        if labelled and all(i == g + 1 for g, i in labelled.items()) and max(labelled.values()) < width - 1 and len(header) <= max(labelled.values()) + 1:
            for i in range(max(labelled.values()) + 1, width):
                column_of[i - 1] = i
            how = "; labels end at transfer %d and the rest is read by position" % max(labelled)
    data = {}
    for g in sorted(column_of):
        if g != len(data):
            break
        i = column_of[g]
        plate = {}
        for r in body:
            v = r[i] if i < len(r) else None
            if not isinstance(v, float):
                plate = None
                break
            plate[r[0]] = v
        if plate is None:
            break
        data[g] = plate
    maps = []
    for g in range(len(code_rows[0]) // 2):
        parents, children, ok = {}, set(), True
        for row in code_rows[1:]:
            if len(row) <= 2 * g + 1 or not row[2 * g]:
                continue
            donor = re.findall(r"[A-H]\d{1,2}", str(row[2 * g]))
            pair = re.findall(r"[A-H]\d{1,2}", str(row[2 * g + 1]))
            if len(donor) != 1 or donor[0] in parents or len(pair) != 2 or pair[0] == pair[1] or set(pair) & children:
                ok = False
                break
            parents[donor[0]] = tuple(pair)
            children.update(pair)
        if not ok or len(parents) != 48 or children != set(WELLS) or g + 1 not in data:
            break
        maps.append(parents)
    return data, maps, how


def summary_all(folder):
    """One line for the drift arm of every series of the deposit, whatever its number of transfers.
    The plates used for the pairs are those of the second half of the series."""
    print("Every series of the deposit, drift arm: resemblance of two wells by transfers back to their common ancestor.")
    print("Plates of the second half of each series. Dryad doi 10.5061/dryad.fbg79cp99, version 422652.")
    print()
    print("  series        transfers  donor-recipient r  sisters   two back  three back  four or more (pairs)  baseline  four or more over sisters")
    rows_out = []
    for name in sorted(f for f in os.listdir(folder) if f.endswith("_log.xlsx")):
        label = name[:-len("_log.xlsx")]
        try:
            book = sheets(os.path.join(folder, name))
            data, maps, note = load_by_position(book["drdata"], book["drcode"])
            n = len(maps)
        except (SystemExit, KeyError, ValueError, TypeError) as e:
            print("  %-12s  NOT READ: %s" % (label, str(e)[:110]))
            continue
        if n < 4:
            print("  %-12s  %d transfers with a complete plate and map: too few to follow a difference two transfers back%s" % (label, n, note))
            continue
        r1 = mean([pearson([data[g][d] for d in maps[g]], [mean([data[g + 1][k] for k in kids]) for kids in maps[g].values()])[0] for g in range(n)])
        acc = {}
        for g in range((n + 1) // 2, n + 1):
            by, _ = pair_correlations(data[g], ancestors(maps, g))
            for c, v in by.items():
                acc.setdefault(c, []).append(v)
        get = lambda c: pooled(acc[c])[1] if c in acc else float("nan")
        far = pooled([v for c in acc if c is not None and c >= 4 for v in acc[c]])
        ratio = far[1] / get(1) if far[0] and get(1) else float("nan")
        rows_out.append((label, n, r1, get(1), get(2), get(3), far[1], far[0], get(None), ratio))
        print("  %-12s  %-9d  %+.3f             %+.3f    %+.3f    %+.3f      %+.3f (%5d)       %+.3f    %+.2f%s"
              % (label, n, r1, get(1), get(2), get(3), far[1], far[0], get(None), ratio, note))
    print()
    print("By kind of series, the mean over its series of the resemblance two transfers back:")
    kinds = {}
    for r in rows_out:
        kinds.setdefault(re.sub(r"\d+$", "", r[0]), []).append(r)
    for kind, rs in sorted(kinds.items()):
        print("  %-10s series %d   sisters %+.3f   two back %+.3f   four or more %+.3f"
              % (kind, len(rs), mean([r[3] for r in rs]), mean([r[4] for r in rs]), mean([r[6] for r in rs if r[7]]) if any(r[7] for r in rs) else float("nan")))
    return 0


def labelled_columns(rows, pattern):
    """{transfer: column index} for the columns of a data sheet whose label matches `pattern` (one group: the transfer)."""
    out = {}
    for i, label in enumerate(rows[0]):
        if label is None:
            continue
        m = re.search(pattern, str(label).strip())
        if m:
            g = int(m.group(1))
            if g in out:
                raise SystemExit("two columns for transfer %d under %s" % (g, pattern))
            out[g] = i
    return out


def plate(rows, column):
    body = [r for r in rows[1:] if r and r[0] in WELLS][:96]
    out = {r[0]: r[column] for r in body if column < len(r) and isinstance(r[column], float)}
    if set(out) != set(WELLS):
        raise SystemExit("column %d: %d wells with a reading" % (column, len(out)))
    return out


def partial(xs, ys, zs):
    """Correlation of x and y with z held fixed."""
    rxy, rxz, ryz = pearson(xs, ys)[0], pearson(xs, zs)[0], pearson(ys, zs)[0]
    d = ((1 - rxz ** 2) * (1 - ryz ** 2)) ** 0.5
    return (rxy - rxz * ryz) / d if d > 0 else float("nan")


def fifth_pass(folder):
    """What is carried, and whether a second property behaves like the first (Q-036, predicted in version 5.89)."""
    print("Fifth pass (Q-036, the prediction of version 5.89). Drift arm. Dryad doi 10.5061/dryad.fbg79cp99, version 422652.")
    print()
    # ---- FR2: the reading of each well after it receives its share and before it is fed
    book = sheets(os.path.join(folder, "FR2_log.xlsx"))
    rows = book["drdata"]
    final = {g: plate(rows, c) for g, c in labelled_columns(rows, r"[gG](\d+)[dD]$").items()}
    # the label of transfer 7 is typed with S for D in this sheet; D or S is accepted before PM
    before = {g: plate(rows, c) for g, c in labelled_columns(rows, r"[gG](\d+)[dDsS]PM$").items()}
    maps = [transfer_map(book["drcode"], g, "D") for g in range(10)]
    usable = [g for g in range(10) if g in final and g + 1 in final and g + 1 in before]
    print("Series FR2: final reading F, and reading before feeding P, at transfers %s" % ", ".join(str(g + 1) for g in usable))
    print("  transfer   Q1 r(donor F, recipients' mean P)   Q2 r(well P, well F)   Q3 r(donor F, recipient F): raw, and with P held fixed")
    q1, q2, raw, held = [], [], [], []
    for g in usable:
        m = maps[g]
        a = pearson([final[g][d] for d in m], [mean([before[g + 1][k] for k in kids]) for kids in m.values()])[0]
        b = pearson([before[g + 1][w] for w in WELLS], [final[g + 1][w] for w in WELLS])[0]
        donor_of = {k: d for d, kids in m.items() for k in kids}
        xs = [final[g][donor_of[w]] for w in WELLS]
        ys = [final[g + 1][w] for w in WELLS]
        zs = [before[g + 1][w] for w in WELLS]
        r_raw, r_held = pearson(xs, ys)[0], partial(xs, ys, zs)
        q1.append(a); q2.append(b); raw.append(r_raw); held.append(r_held)
        print("  %d -> %-2d    %+.3f                               %+.3f                  %+.3f      %+.3f" % (g, g + 1, a, b, r_raw, r_held))
    print("  mean       %+.3f                               %+.3f                  %+.3f      %+.3f" % (mean(q1), mean(q2), mean(raw), mean(held)))
    print("  Q3: with P held fixed the correlation is %.2f of its raw value on the mean" % (mean(held) / mean(raw) if mean(raw) else float("nan")))
    sis_p, sis_f = [], []
    for g in usable:
        if g + 1 < 5:
            continue
        anc = ancestors(maps, g + 1)
        sis_p.append(pair_correlations(before[g + 1], anc)[0][1])
        sis_f.append(pair_correlations(final[g + 1], anc)[0][1])
    print("  Q4: sisters on the plates of transfers 5 on: in P %+.3f, in F %+.3f" % (pooled(sis_p)[1], pooled(sis_f)[1]))
    print()
    # ---- FR3: a second property, the ratio of a dye's emission at two wavelengths
    book = sheets(os.path.join(folder, "FR3_log.xlsx"))
    rows = book["drNR"]
    lo = labelled_columns(rows, r"[gG](\d+)[dD]610$")
    hi = labelled_columns(rows, r"[gG](\d+)[dD]660$")
    maps = [transfer_map(book["drcode"], g, "D") for g in range(10)]
    ratio = {}
    for g in sorted(set(lo) & set(hi)):
        a, b = plate(rows, lo[g]), plate(rows, hi[g])
        if all(b[w] != 0 for w in WELLS):
            ratio[g] = {w: a[w] / b[w] for w in WELLS}
    plates = [g for g in sorted(ratio) if 5 <= g <= 10]
    if not plates:
        # The prediction of version 5.89 said "as in version 5.85", the plates of transfers 5 to 10. The dye was read
        # only at transfers 0 to 4, which was not known when the prediction was written. The plates of transfers
        # 2 to 4 are used instead, the latest that exist, and at most four transfers back can be followed.
        plates = [g for g in sorted(ratio) if g >= 2]
        print("NOTE: the dye was read only at transfers %s, not at 5 to 10 as the prediction assumed; the plates of transfers %s are used."
              % (", ".join(map(str, sorted(ratio))), ", ".join(map(str, plates))))
    print("Series FR3: the ratio of the dye's emission at 610 and 660 nm; plates with a reading: %s; used: %s"
          % (", ".join(map(str, sorted(ratio))), ", ".join(map(str, plates))))
    acc = {}
    for g in plates:
        by, _ = pair_correlations(ratio[g], ancestors(maps, g))
        for c, v in by.items():
            acc.setdefault(c, []).append(v)
    print("  Q5: transfers back   pairs    correlation")
    for c in sorted([k for k in acc if k is not None]) + [None]:
        n, r = pooled(acc[c])
        print("      %-14s  %6d    %+.3f" % ("none (baseline)" if c is None else c, n, r))
    # the same plates read for turbidity, so that the two properties are compared on the same wells
    data = readings(book["drdata"], "D")
    acc_t = {}
    for g in plates:
        by, _ = pair_correlations(data[g], ancestors(maps, g))
        for c, v in by.items():
            acc_t.setdefault(c, []).append(v)
    print("      turbidity on the same plates, for comparison:")
    for c in sorted([k for k in acc_t if k is not None]) + [None]:
        n, r = pooled(acc_t[c])
        print("      %-14s  %6d    %+.3f" % ("none (baseline)" if c is None else c, n, r))
    print("      correlation of the dye ratio with turbidity, well by well, on those plates: %s"
          % ", ".join("%+.3f" % pearson([ratio[g][w] for w in WELLS], [data[g][w] for w in WELLS])[0] for g in plates))
    return 0


def plateau(folder):
    """EXPLORATORY, added in version 5.86 after the results of versions 5.85 were seen.

    If a recipient keeps a fraction b of its donor's deviation and the rest is new at every transfer, then a line
    selected by a differential S at every transfer cannot move away from an unselected line without limit. Its
    lead obeys D(t+1) = b * (D(t) + S), which settles at
                                D* = S * b / (1 - b).
    With b = 1 the lead grows by S at every transfer and has no ceiling. So a transmission below one bounds
    the response to selection, and the bound can be computed from two numbers measured in the drift arm and
    the selection arm. This prints, for each series whose plates can be read in both arms: the mean slope b of
    the drift arm, the mean selection differential S, the ceiling D*, the observed lead of the selected line
    from the third transfer on, and the trend of that lead over the transfers."""
    print("EXPLORATORY (version 5.86): the ceiling that a transmission below one puts on the response to selection.")
    print("D* = S x b / (1 - b). Units: absorbance at 400 nm.")
    print()
    print("  series     plates  maps   slope b   differential S   ceiling D*   lead, transfers 3 on   trend of the lead per transfer (and its standard error)")
    for name in sorted(f for f in os.listdir(folder) if f.endswith("_log.xlsx")):
        label = name[:-len("_log.xlsx")]
        try:
            book = sheets(os.path.join(folder, name))
            dr, drmaps, _ = load_by_position(book["drdata"], book["drcode"])
            se, semaps, _ = load_by_position(book["seldata"], book["selcode"])
        except (SystemExit, KeyError, ValueError, TypeError) as e:
            print("  %-9s  NOT READ: %s" % (label, str(e)[:100]))
            continue
        last = min(max(dr), max(se))
        if len(drmaps) < 4 or len(semaps) < 4 or last < 5:
            continue
        b = mean([pearson([dr[g][d] for d in drmaps[g]], [mean([dr[g + 1][k] for k in kids]) for kids in drmaps[g].values()])[1] for g in range(len(drmaps))])
        s = mean([mean([se[g][d] for d in semaps[g]]) - mean(list(se[g].values())) for g in range(len(semaps))])
        lead = [mean(list(se[g].values())) - mean(list(dr[g].values())) for g in range(last + 1)]
        ts = list(range(3, last + 1))
        ys = [lead[t] for t in ts]
        mt, my = mean(ts), mean(ys)
        sxx = sum((t - mt) ** 2 for t in ts)
        slope = sum((t - mt) * (y - my) for t, y in zip(ts, ys)) / sxx
        resid = [y - (my + slope * (t - mt)) for t, y in zip(ts, ys)]
        se_slope = (sum(r * r for r in resid) / (len(ts) - 2) / sxx) ** 0.5 if len(ts) > 2 else float("nan")
        ceiling = s * b / (1 - b) if b < 1 else float("inf")
        print("  %-9s  %-6d  %-5d  %+.3f    %+.4f          %+.4f      %+.4f                %+.5f (%.5f)"
              % (label, last + 1, len(semaps), b, s, ceiling, my, slope, se_slope))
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
    if len(sys.argv) == 3 and sys.argv[1] == "--all":
        sys.exit(summary_all(sys.argv[2]))
    if len(sys.argv) == 3 and sys.argv[1] == "--plateau":
        sys.exit(plateau(sys.argv[2]))
    if len(sys.argv) == 3 and sys.argv[1] == "--fifth":
        sys.exit(fifth_pass(sys.argv[2]))
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    sys.exit(report(sys.argv[1]))
