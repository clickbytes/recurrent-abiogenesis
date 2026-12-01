"""Recount matched single-cell wells for the three dates in Figure 2c-e.

Usage: python analysis/activity_wells.py path/to/41586_2022_5505_MOESM1_ESM.xlsx
Input: Munson-McGee et al., Nature 2022, Supplementary Table 3.
"""

import argparse
import hashlib
import sys
from collections import Counter
from pathlib import Path
from statistics import median

sys.path.insert(0, str(Path(__file__).resolve().parents[1]
                       / "research/functional-memory/analysis/fm002/sdas"))
from fetch_and_inspect import read_sheet

SHA256 = "505d92d20ae8b3fb2c7593c10834e6fc7a373761b8b4d9df6464af8b4347525b"


def classification_source(row):
    """First source giving the previously defined assignment for this listed well."""
    if row["GTDBtk_full_classification"] != "Unclassified":
        return "GTDB"
    kingdoms = ("k__Bacteria", "k__Archaea")
    if row["checkM_classification"].startswith(kingdoms):
        return "CheckM"
    if any(row.get(field, "").startswith(kingdoms)
           for field in ("SSU_classification_1", "SSU_classification_2")):
        return "SSU"
    return "unresolved"


def recovery_factor(case, control):
    """Smallest symmetric factor covering both positive sequence-recovery measures."""
    ratios = []
    for field in ("final_assembly_length (bp)", "raw_read_count"):
        a, b = int(case[field]), int(control[field])
        if min(a, b) <= 0:
            raise ValueError(f"Matching requires positive {field} in both wells")
        ratios.append(max(a, b) / min(a, b))
    return max(ratios)


def nearest_controls(unresolved, classified):
    pairs = []
    for case in unresolved:
        factor, _, control = min((recovery_factor(case, row), row["name"], row)
                                 for row in classified)
        pairs.append((case, control, factor))
    return pairs


def ssu_status(row):
    fields = [row.get(key, "") for key in ("SSU_classification_1", "SSU_classification_2")]
    if any(value.startswith("k__") for value in fields):
        return "assigned"
    if "no SSUs were classified" in fields:
        return "unassigned"
    if "no SSU regions found" in fields:
        return "absent"
    raise ValueError(f"Unrecognized SSU result for {row['name']}: {fields}")


def longest_fraction(row):
    return int(row["max_contig_length (bp)"]) / int(row["final_assembly_length (bp)"])


def report_matches(by_date, show_pairs):
    print("Date, unresolved, eligible at factors 1.10 / 1.25 / 1.50, distinct primary controls")
    primary = []
    for date, pairs in by_date.items():
        matched = [(case, control) for case, control, factor in pairs if factor <= 1.25]
        primary.extend(matched)
        counts = [sum(factor <= limit for _, _, factor in pairs) for limit in (1.10, 1.25, 1.50)]
        print(date, len(pairs), *counts, len({control["name"] for _, control in matched}))
    if primary:
        cases, controls = zip(*primary)
        distinct_controls = {row["name"]: row for row in controls}
        print("Primary SSU results: group, absent, unassigned, assigned; median longest-contig fraction")
        for label, rows in (("unresolved", cases), ("matched control", controls),
                            ("distinct control", distinct_controls.values())):
            statuses = Counter(map(ssu_status, rows))
            print(label, statuses["absent"], statuses["unassigned"], statuses["assigned"],
                  f"{median(map(longest_fraction, rows)):.6f}")
        print("Distinct controls classified only by SSU:",
              sum(classification_source(row) == "SSU" for row in distinct_controls.values()))
        differences = [longest_fraction(case) - longest_fraction(control) for case, control in primary]
        print("Paired longest-contig fraction, unresolved minus control: median difference (percentage points), lower / equal / higher")
        print(f"{100 * median(differences):.3f}", sum(d < 0 for d in differences),
              sum(d == 0 for d in differences), sum(d > 0 for d in differences))
    if show_pairs:
        print("date\tunresolved_well\tnearest_classified_well\trequired_factor\twithin_1.25")
        for date, pairs in by_date.items():
            for case, control, factor in pairs:
                print(date, case["name"], control["name"], f"{factor:.9f}", factor <= 1.25, sep="\t")


def report(path, show_pairs=False):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA256:
        raise ValueError("Workbook differs from the archived supplement")
    sheet = read_sheet(path)["Table S3  SAG Statistics"]
    headers = {key.rstrip("0123456789"): value for key, value in sheet[0].items()}
    dates = {("181030", "181030"): [], ("190402", "190402"): [],
             ("190709", "190709"): [], ("181030", "181101"): []}
    for raw in sheet[1:]:
        row = {headers[key.rstrip("0123456789")]: value for key, value in raw.items()}
        date = (row["Sample_collection_Date (yymmdd)"], row["FACS_date (yymmdd)"])
        if (date in dates and row["gate"] == "Respiring cells (RSG-positive)"
                and row["well_type"] == "1 cell" and row["Location"] == "EBB Bigelow dock"):
            dates[date].append(row)

    print("Collection/sort    listed   above 0.004   zero reads   GTDB unclassified   CheckM kingdom   additional SSU kingdom")
    recovery = []
    by_date = {}
    for date, rows in dates.items():
        if len({r["name"] for r in rows}) != len(rows):
            raise ValueError(f"Duplicate well name on {date}")
        active = [r for r in rows if float(r["Predicted_respiration_rate_fmol_O2_per_hr"]) > 0.004]
        zero = sum(int(r["raw_read_count"]) == 0 for r in active)
        groups = {name: [] for name in ("GTDB", "CheckM", "SSU", "unresolved")}
        for row in active:
            groups[classification_source(row)].append(row)
        print("/".join(date), len(rows), len(active), zero, len(active) - len(groups["GTDB"]),
              len(groups["CheckM"]), len(groups["SSU"]))
        if date[0] == date[1]:
            classified = groups["GTDB"] + groups["CheckM"] + groups["SSU"]
            by_date[date[0]] = nearest_controls(groups["unresolved"], classified)
            for label, group in (("classified", classified), ("unresolved", groups["unresolved"])):
                lengths = [int(r["final_assembly_length (bp)"]) for r in group]
                reads = [int(r["raw_read_count"]) for r in group]
                recovery.append((date[0], label, len(group), median(lengths), median(reads),
                                 sum(length >= 100_000 for length in lengths)))

    print("Same-day recovery: date, group, wells, median assembly (bp), median raw reads, wells >=100 kb")
    for comparison in recovery:
        print(*comparison)
    report_matches(by_date, show_pairs)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    parser.add_argument("--pairs", action="store_true", help="also print each well and its closest control")
    args = parser.parse_args()
    report(args.workbook, args.pairs)
