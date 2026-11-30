#!/usr/bin/env python3
"""Error load per genome per copy, for Section 3.3 and Supplement B.

The 50 rows behind that section were not carried into this document set.
This script is the harness for them: fill `data/error_rates.csv` from the
cited rate tables and it recomputes the quantity, the per-class medians,
and every aggregate the manuscript asserts. Each assertion names the
claim it checks, so a filled table either reproduces Section 3.3 or says
which statement fails.

The quantity is the product of two published numbers and nothing else:

    errors per genome per copy = per-site rate x genome length

Run with no table present and it prints the expected aggregates and the
column schema, so the work needed is unambiguous.

Usage:
    python error_load.py                 # schema and expected aggregates
    python error_load.py data/error_rates.csv
"""

import csv
import os
import statistics
import sys

SCHEMA = [
    ("entity", "name as given in the source"),
    ("klass", "viroid | rna_virus | dna_virus | bacterium | phage"),
    ("per_site_rate", "substitutions per site, as published"),
    ("genome_length", "nucleotides"),
    ("unit", "per_copy | per_infection | per_generation"),
    ("source", "short citation key"),
]

# Claims made in Section 3.3 and Supplement B, each checked below.
EXPECTED = {
    "n_estimates": 50,
    "n_entities": 28,
    "median_viroid": 1.00,
    "median_rna": 0.20,
    "n_rna": 39,
    "median_dna": 0.005,
    "n_dna": 9,
    "ecoli": 0.0025,
    "above_one": 6,
    "per_copy_count": 11,
    "per_copy_max": 1.00,
    "per_copy_second": 0.70,
    "length_min": 399,
    "length_max": 4_600_000,
}

TOLERANCE = 0.005


def load(path):
    rows = []
    with open(path, encoding="utf-8", newline="") as handle:
        for raw in csv.DictReader(handle):
            if not raw.get("entity") or raw["entity"].startswith("#"):
                continue
            rate = float(raw["per_site_rate"])
            length = int(raw["genome_length"])
            rows.append({
                "entity": raw["entity"].strip(),
                "klass": raw["klass"].strip(),
                "rate": rate,
                "length": length,
                "unit": raw["unit"].strip(),
                "source": raw.get("source", "").strip(),
                "load": rate * length,
            })
    return rows


def check(label, got, want, tolerance=TOLERANCE):
    if isinstance(want, int) and isinstance(got, int):
        ok = got == want
    else:
        ok = abs(got - want) <= tolerance
    print("  %-46s got %-12s want %-12s %s"
          % (label, _fmt(got), _fmt(want), "ok" if ok else "MISMATCH"))
    return ok


def _fmt(value):
    if isinstance(value, float):
        return ("%.4f" % value).rstrip("0").rstrip(".")
    return str(value)


def report(rows):
    if not rows:
        sys.exit("No usable rows in the table.")
    by_class = {}
    for row in rows:
        by_class.setdefault(row["klass"], []).append(row["load"])

    print("Rows: %d   entities: %d\n" % (len(rows), len({r["entity"] for r in rows})))
    print("%-14s %6s %10s %12s %12s" % ("Class", "n", "median", "min", "max"))
    for klass in sorted(by_class):
        values = by_class[klass]
        print("%-14s %6d %10.4f %12.4f %12.4f"
              % (klass, len(values), statistics.median(values),
                 min(values), max(values)))

    rna = [r["load"] for r in rows if r["klass"] in ("rna_virus", "viroid")]
    above = [r for r in rows if r["load"] > 1.0]
    per_copy = sorted((r["load"] for r in rows if r["unit"] == "per_copy"),
                      reverse=True)

    print("\nChecks against the manuscript's own statements:")
    results = [
        check("50 estimates (Section 3.3)", len(rows), EXPECTED["n_estimates"]),
        check("28 distinct entities", len({r["entity"] for r in rows}),
              EXPECTED["n_entities"]),
        check("six estimates exceed one error per genome",
              len(above), EXPECTED["above_one"]),
        check("all of those are per-infection rates",
              all(r["unit"] == "per_infection" for r in above), True, 0),
        check("eleven estimates measured per strand copying",
              len(per_copy), EXPECTED["per_copy_count"]),
        check("shortest genome is 399 nt",
              min(r["length"] for r in rows), EXPECTED["length_min"]),
        check("longest genome is 4.6 Mb",
              max(r["length"] for r in rows), EXPECTED["length_max"]),
    ]
    if per_copy:
        results.append(check("highest per-copy load is the viroid at 1.00",
                             per_copy[0], EXPECTED["per_copy_max"]))
    if len(per_copy) > 1:
        results.append(check("next highest per-copy load is 0.70",
                             per_copy[1], EXPECTED["per_copy_second"]))
    if rna:
        results.append(check("RNA median across all RNA entries is 0.24",
                             statistics.median(rna), 0.24, 0.01))
    for klass, key_median, key_n in (
        ("viroid", "median_viroid", None),
        ("rna_virus", "median_rna", "n_rna"),
        ("dna_virus", "median_dna", "n_dna"),
    ):
        if klass in by_class:
            results.append(check("%s median" % klass,
                                 statistics.median(by_class[klass]),
                                 EXPECTED[key_median],
                                 0.01 if klass != "dna_virus" else 0.002))
            if key_n:
                results.append(check("%s count" % klass, len(by_class[klass]),
                                     EXPECTED[key_n]))

    failed = results.count(False)
    print("\n%d checks, %d failed." % (len(results), failed))
    if failed:
        print("A failure means the table and the manuscript disagree. Fix "
              "whichever is wrong and record which, as Supplement B requires.")
    return failed == 0


def schema_only():
    print(__doc__.strip().split("\n\n")[0])
    print("\nNo table found. Expected at data/error_rates.csv with columns:\n")
    for name, note in SCHEMA:
        print("  %-16s %s" % (name, note))
    print("\nSources to fill it from, as cited in the Data declaration:")
    print("  Sanjuan et al. 2010, virus mutation-rate compilation and the")
    print("    author's online data tables  -> 39 RNA and 9 DNA virus rows")
    print("  Gago et al. 2009                -> the viroid row")
    print("  Drake 1991                      -> phage and Escherichia coli rows")
    print("\nAggregates the filled table must reproduce:")
    for key in ("n_estimates", "n_entities", "median_viroid", "median_rna",
                "n_rna", "median_dna", "n_dna", "ecoli", "above_one",
                "per_copy_count", "per_copy_max", "per_copy_second"):
        print("  %-18s %s" % (key, _fmt(EXPECTED[key])))
    print("\nThe `unit` column is the one that matters most. Supplement B")
    print("records that the axis mixes per-copy, per-infection and")
    print("per-generation rates, and only the per-infection cases are")
    print("marked in the published figure. Fill it row by row from the")
    print("source rather than inferring it from the class.")


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "data", "error_rates.csv")
    if not os.path.exists(path):
        schema_only()
        sys.exit(0)
    sys.exit(0 if report(load(path)) else 1)


if __name__ == "__main__":
    main()
