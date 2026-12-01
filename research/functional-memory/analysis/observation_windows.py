"""Reproduce the two measurement comparisons in the December synthesis."""

import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "fm006"))
import reanalyse as fm006


def droplet_windows():
    workbook = fm006.ROOT / "sources" / "machatzke-source.xlsx"
    cells = fm006.sheet_cells(fm006.read_sheet(workbook), "Figure 6 ")
    # Check labelled times, preparation identities and the published cadence.
    fm006.figure6(cells)
    print("C09: window (min), sampling interval (min), OD threshold, "
          "traces crossing / 9")
    for stop in (10, 15, 20):
        for step in (1, 2, 4):
            rows = range(2, 3 + 2 * stop, step)
            for threshold in (0.12, 0.20):
                hits = sum(any(float(cells[f"{col}{row}"]) < threshold for row in rows)
                           for col in "CDEHIJMNO")
                print(stop, step / 2, threshold, hits)


def fram_area():
    print("Fram: station, depth (m), stain, count/ml at 2000 m and deepest,"
          " area (um2/ml) at 2000 m and deepest")
    for path in sorted((HERE / "marine-gels").glob("PANGAEA.*.tab")):
        table = path.read_text(encoding="utf-8").split("*/", 1)[1]
        rows = list(csv.DictReader(table.strip().splitlines(), delimiter="\t"))
        by_depth = {int(r["Depth water [m]"]): r for r in rows}
        deepest = max(by_depth)
        for stain in ("TEP", "CSP"):
            count = f"{stain} [#/ml] (Microscopy)"
            area = f"{stain} [µm**2/ml] (total area, Microscopy)"
            print(path.stem, deepest, stain, by_depth[2000][count],
                  by_depth[deepest][count], by_depth[2000][area], by_depth[deepest][area])


if __name__ == "__main__":
    droplet_windows()
    fram_area()
