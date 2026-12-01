"""Recount matched single-cell wells for the three dates in Figure 2c-e.

Usage: python analysis/activity_wells.py path/to/41586_2022_5505_MOESM1_ESM.xlsx
Input: Munson-McGee et al., Nature 2022, Supplementary Table 3.
"""

import hashlib
import sys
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


def report(path):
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
            for label, group in (("classified", classified), ("unresolved", groups["unresolved"])):
                lengths = [int(r["final_assembly_length (bp)"]) for r in group]
                reads = [int(r["raw_read_count"]) for r in group]
                recovery.append((date[0], label, len(group), median(lengths), median(reads),
                                 sum(length >= 100_000 for length in lengths)))

    print("Same-day recovery: date, group, wells, median assembly (bp), median raw reads, wells >=100 kb")
    for comparison in recovery:
        print(*comparison)


if __name__ == "__main__":
    report(Path(sys.argv[1]))
