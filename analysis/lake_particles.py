"""The readings behind the lake paper: its supplementary table recomputed, and its second experiment by treatment.

Section: question Q-036, the row of the particles of lake water (version 5.129 for what was expected, version
5.130 for the result).

Inputs, in analysis/lake-particles/ with source, licence and checksums in that folder's README:
  10533_2025_1284_MOESM2_ESM.xls   the larger lake, Hummingbird: sizes before and after a binder of calcium or
                                   of iron was added, two vials each
  10533_2025_1284_MOESM3_ESM.xls   the smaller lake, Paul: the same
  10533_2025_1284_MOESM1_ESM.xls   the second experiment: sizes over time after the binder, with calcium or
                                   iron added back, or neither
They are read with xls_cells.py, which reads numbers and texts and nothing else.

What is computed
  1. for each of the eight groups of the first experiment (lake, before or after, binder), the mean and the
     median of the readings, beside the paper's supplementary table. The table's figures are typed below
     from the supplementary document, which was read in version 5.126 and is not kept here;
  2. how the readings before a binder was added are spread: how many lie under one micrometre, between one
     and two, and above two;
  3. for the second experiment, the mean size at each time under each treatment, and at the last time how
     many of the ten readings with an ion added back lie above every reading of the control.

What a reading is, which the layout of the files shows and the paper does not say: in the first experiment
each vial has nine values, one for each of nine settings of the instrument labelled "First Delay", from 5 to
2000. Eighteen readings of a group are two vials at nine settings, not eighteen samples.

    python analysis/lake_particles.py              the result
    python analysis/lake_particles.py --self-test  constructed sheets, labelled as such
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import xls_cells  # noqa: E402

DATA = os.path.join(HERE, "lake-particles")
DELAYS = (5.0, 10.0, 20.0, 50.0, 100.0, 200.0, 500.0, 1000.0, 2000.0)
# lake, binder: file, sheet, column of the label, a second column that must also hold the label or None,
# columns read before the binder, columns read after it
FIRST = [("Hummingbird", "Ca", "10533_2025_1284_MOESM2_ESM.xls", "Ca Chelation", 1, None, (2, 3), (6, 7)),
         ("Hummingbird", "Fe", "10533_2025_1284_MOESM2_ESM.xls", "Fe Chelation", 0, None, (1, 2), (5, 6)),
         ("Paul", "Ca", "10533_2025_1284_MOESM3_ESM.xls", "Calcium-Chelation", 0, 4, (1, 5), (2, 6)),
         ("Paul", "Fe", "10533_2025_1284_MOESM3_ESM.xls", "Iron-Chelation", 0, 4, (1, 5), (2, 6))]
# the paper's supplementary Table S1: mean and median in nanometres, as printed there
PAPER = {("Hummingbird", "before", "Ca"): (3960, 4402), ("Hummingbird", "before", "Fe"): (3513, 526),
         ("Hummingbird", "after", "Ca"): (2148, 611), ("Hummingbird", "after", "Fe"): (921, 296),
         ("Paul", "before", "Ca"): (2903, 562), ("Paul", "before", "Fe"): (2347, 481),
         ("Paul", "after", "Ca"): (387, 369), ("Paul", "after", "Fe"): (501, 492)}
SECOND = ("10533_2025_1284_MOESM1_ESM.xls", "Final Data")


def middle(values):
    values = sorted(values)
    n = len(values)
    return values[n // 2] if n % 2 else (values[n // 2 - 1] + values[n // 2]) / 2.0


def before_and_after(cells, label, second, before, after):
    """The readings of one sheet of the first experiment: ([before], [after])."""
    b, a = [], []
    for row in sorted({r for r, _ in cells}):
        if cells.get((row, label)) not in DELAYS:
            continue
        if second is not None and cells.get((row, second)) not in DELAYS:
            continue
        got_b = [cells.get((row, c)) for c in before]
        got_a = [cells.get((row, c)) for c in after]
        if all(isinstance(v, float) for v in got_b + got_a):
            b += got_b
            a += got_a
    return b, a


def treatments(cells):
    """The second experiment, from the sheet of final data: {treatment: {hours: [readings]}} for the blocks
    that follow the line naming the experiment with ions."""
    out, name, started = {}, None, False
    rows = sorted({r for r, _ in cells})
    for row in rows:
        first = cells.get((row, 0))
        if isinstance(first, str) and first.strip().startswith("Experimento Cationes"):
            started = True
            continue
        if not started:
            continue
        if isinstance(first, str) and (first.strip().startswith("Control") or first.strip().startswith("Tratamiento")):
            name = first.strip().replace("Tratamiento:", "").strip()
            out[name] = {}
            continue
        if name is None:
            continue
        tag = cells.get((row, 1))
        if isinstance(tag, str) and tag.strip().startswith("Réplica 1") and isinstance(first, float):
            hours = first
            out[name][hours] = [cells.get((row, c)) for c in range(2, 7)]
        elif isinstance(tag, str) and tag.strip().startswith("Réplica 2") and out[name]:
            hours = max(out[name])
            out[name][hours] += [cells.get((row, c)) for c in range(2, 7)]
    for name in out:
        for hours in out[name]:
            out[name][hours] = [v for v in out[name][hours] if isinstance(v, float)]
    return out


def book(name):
    return dict(xls_cells.sheets(open(os.path.join(DATA, name), "rb").read()))


def report():
    books = {}
    print("The readings of the first experiment, beside the paper's supplementary table. Sizes in nanometres.")
    print("  lake         binder  when    readings  mean    median   the table's mean and median   agree to 2 in 100")
    agree, kinds = 0, []
    for lake, binder, name, sheet, label, second, before, after in FIRST:
        if name not in books:
            books[name] = book(name)
        cells = books[name][[s for s in books[name] if s.strip() == sheet][0]]
        b, a = before_and_after(cells, label, second, before, after)
        for when, values in (("before", b), ("after", a)):
            mean, med = sum(values) / len(values), middle(values)
            pm, pmed = PAPER[(lake, when, binder)]
            ok = abs(mean - pm) <= 0.02 * pm and abs(med - pmed) <= 0.02 * pmed
            agree += ok
            print("  %-12s %-7s %-7s %-9d %-7.0f %-8.0f %-5d and %-20d %s" % (lake, binder, when, len(values), mean, med, pm, pmed, "yes" if ok else "NO"))
        kinds.append((lake, binder, b))
    print("Groups that agree with the table: %d of 8." % agree)
    print()
    print("How the readings before a binder was added are spread")
    print("  lake         binder  under one micrometre   one to two   above two   values that are exact quarter-powers of ten")
    for lake, binder, b in kinds:
        grid = sum(1 for v in b if v > 0 and abs(round(4 * __import__("math").log10(v)) / 4.0 - __import__("math").log10(v)) < 0.0005)
        print("  %-12s %-7s %-22d %-12d %-11d %d of %d"
              % (lake, binder, sum(1 for v in b if v < 1000), sum(1 for v in b if 1000 <= v < 2000), sum(1 for v in b if v >= 2000), grid, len(b)))
    print()
    cells = book(SECOND[0])
    cells = cells[[s for s in cells if s.strip() == SECOND[1]][0]]
    series = treatments(cells)
    print("The second experiment, after the binder: mean size in nanometres at each time, from ten readings")
    for name in series:
        print("  %-18s %s" % (name, "   ".join("%.0f h: %.0f" % (h, sum(v) / len(v)) for h, v in sorted(series[name].items()))))
    control = [n for n in series if n.startswith("Control")][0]
    last_control = series[control][max(series[control])]
    print("At the last time of each: readings above every reading of the control at its last time (the largest of which is %.0f)" % max(last_control))
    for name in series:
        if name == control:
            continue
        last = series[name][max(series[name])]
        print("  %-18s mean %.0f against the control's %.0f; %d of %d readings above the control's largest, %d below its smallest"
              % (name, sum(last) / len(last), sum(last_control) / len(last_control), sum(1 for v in last if v > max(last_control)),
                 len(last), sum(1 for v in last if v < min(last_control))))
    return 0


def self_test():
    """Constructed sheets, not data."""
    sheet = {(0, 0): "label", (1, 0): 5.0, (1, 1): 100.0, (1, 2): 300.0, (1, 4): 10.0, (1, 5): 30.0,
             (2, 0): 10.0, (2, 1): 200.0, (2, 2): 400.0, (2, 4): 20.0, (2, 5): 40.0,
             (3, 0): "Avg size", (3, 1): 150.0, (3, 2): 350.0, (3, 4): 15.0, (3, 5): 35.0,
             (4, 0): 20.0, (4, 1): 1.0, (4, 2): "x", (4, 4): 2.0, (4, 5): 3.0}
    b, a = before_and_after(sheet, 0, None, (1, 2), (4, 5))
    twice = dict(sheet)
    twice.update({(1, 3): 5.0, (2, 3): 10.0})
    final = {(0, 0): "Experimento Inicial- Control", (1, 0): 0.0, (1, 1): "Réplica 1", (1, 2): 9.0,
             (2, 0): "Experimento Cationes", (3, 0): "Control EDTA 6 mM", (4, 0): 119.0, (4, 1): "Réplica 1",
             (4, 2): 1.0, (4, 3): 2.0, (4, 4): 3.0, (4, 5): 4.0, (4, 6): 5.0, (4, 7): 3.0,
             (5, 1): "Réplica 2", (5, 2): 6.0, (5, 3): 7.0, (5, 4): 8.0, (5, 5): 9.0, (5, 6): 10.0, (5, 7): 8.0, (5, 8): 5.5,
             (6, 0): "Tratamiento: 1 mM CaCl2", (7, 0): 142.0, (7, 1): "Réplica 1", (7, 2): 11.0, (7, 3): 12.0, (7, 4): 13.0, (7, 5): 14.0, (7, 6): 15.0,
             (8, 1): "Réplica 2", (8, 2): 16.0, (8, 3): 17.0, (8, 4): 18.0, (8, 5): 19.0}
    t = treatments(final)
    checks = [("the rows that carry a setting of the instrument are read, and the row of averages and a row with a text are not",
               b == [100.0, 300.0, 200.0, 400.0] and a == [10.0, 30.0, 20.0, 40.0]),
              ("where a second column must carry the setting too, only the rows that have it are read",
               before_and_after(twice, 0, 3, (1, 2), (4, 5))[0] == [100.0, 300.0, 200.0, 400.0] and before_and_after(sheet, 0, 3, (1, 2), (4, 5))[0] == []),
              ("the middle of an even number of values is the mean of the two in the middle", middle([4.0, 1.0, 3.0, 2.0]) == 2.5 and middle([3.0, 1.0, 2.0]) == 2.0),
              ("the blocks before the experiment with ions are left out, and the two replicates of a time are joined without their means",
               sorted(t) == ["1 mM CaCl2", "Control EDTA 6 mM"] and t["Control EDTA 6 mM"] == {119.0: [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0]}
               and t["1 mM CaCl2"][142.0] == [11.0, 12.0, 13.0, 14.0, 15.0, 16.0, 17.0, 18.0, 19.0])]
    for label, ok in checks:
        print("  %s  %s" % ("ok  " if ok else "FAIL", label))
    good = sum(1 for _, ok in checks if ok)
    print("Self-test: %d of %d constructed cases as expected." % (good, len(checks)))
    return 0 if good == len(checks) else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(self_test() if "--self-test" in sys.argv else report())
