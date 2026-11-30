"""Recompute the two published OD600 endpoints on Fig. 6A of Machatzke et al.

Only archived readings enter the event calculation. Fig. 6B is a separate
published summary. A time printed there cannot extend the observed series.
"""
import argparse
import hashlib
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "fm002"))
from empirical_reanalysis import workbook

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "41467_2026_71024_MOESM7_ESM.xlsx"
SHA256 = "687ee61ff9eac7f01d006924074d2ebd89df19fe5c320b7b03950f9825939f07"


def first_below(times, values, threshold):
    """Return the interval around the first sampled downward crossing, or censor."""
    if values[0] < threshold:
        raise ValueError("Trace starts below the endpoint threshold")
    for i, value in enumerate(values[1:], start=1):
        if value < threshold:
            return f"({times[i - 1]:g}, {times[i]:g}]"
    return f">{times[-1]:g}"


def report(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA256:
        raise ValueError(f"{path.name}: SHA-256 differs from the published file audited in FM-006")
    book = workbook(path)
    sheet = book["Figure 6 "]
    if (sheet["A1"], sheet["B1"], sheet["Q1"]) != ("Panel 6A", "Time (min)", "Panel 6B"):
        raise ValueError("Unexpected panel or time header in Figure 6")
    rows = sorted(int(cell[1:]) for cell in sheet if cell[0] == "B" and cell[1:].isdigit() and cell != "B1")
    times = [sheet[f"B{r}"] for r in rows]
    if times != [i / 2 for i in range(41)]:
        raise ValueError("Unexpected time grid in Figure 6A")
    lines = [
        "# C09 Fig. 6A and 6B",
        "",
        "First sampled fall below each OD600 threshold, in minutes. (a, b] brackets two consecutive readings. >20 indicates right censoring at the final sampled time. The last column transcribes the source summary in its published order.",
        "",
        "| Source trace | OD600 < 0.20 | OD600 < 0.12 | Final OD600 | Fig. 6B (min) |",
        "| --- | --- | --- | ---: | ---: |",
    ]
    for columns, summary in [("CDE", "T"), ("HIJ", "S"), ("MNO", "R")]:
        group = sheet[summary + "1"]
        for replicate, col in enumerate(columns, start=1):
            label = sheet[col + "1"]
            if label != f"{group}_{replicate}":
                raise ValueError(f"Unexpected trace label {label}")
            values = [sheet[f"{col}{r}"] for r in rows]
            crossings = [first_below(times, values, threshold) for threshold in (0.20, 0.12)]
            published = sheet[f"{summary}{replicate + 2}"]
            lines.append(f"| {label} | {crossings[0]} | {crossings[1]} | {values[-1]:.4f} | {published:g} |")

    reference = book["Figure 2"]
    for col, other in zip("MNO", "CDE"):
        if any(sheet[f"{col}{r}"] != reference[f"{other}{r}"] or
               sheet[f"B{r}"] != reference[f"B{r}"] for r in rows):
            raise ValueError("The N30 reference differs between the archived panels")
    lines.extend(["", f"The three N30 reference traces repeat all {len(times)} readings and times in the Figure 2 sheet. Each trace counts once."])
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare against the captured table")
    args = parser.parse_args()
    table = report(SOURCE)
    if args.check:
        if table != (HERE / "results.md").read_text(encoding="utf-8"):
            raise SystemExit("C09 results.md differs from the source workbook calculation")
        print("PASS: both thresholds, censoring, panel summaries and reused reference traces.")
    else:
        print(table, end="")
