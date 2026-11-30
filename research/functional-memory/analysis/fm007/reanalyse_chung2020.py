#!/usr/bin/env python3
"""Read published Fig. 2 XLSX; report descriptive ratios without fitting a model.

Only stored measurements enter calculations. No reconstruction of missing
chronoamperometry, run identities, active-site counts, or isotope corrections.
Run with Python standard library: python reanalyse_chung2020.py
"""

import hashlib
import json
from pathlib import Path
import statistics as st
import urllib.request
import xml.etree.ElementTree as ET
import zipfile

HERE = Path(__file__).resolve().parent
NAME = "41560_2020_576_MOESM4_ESM.xlsx"
URL = ("https://static-content.springer.com/esm/"
       "art%3A10.1038%2Fs41560-020-0576-y/MediaObjects/" + NAME)
SHA = "f38cb53f53418fd2a1f49d69aef9b813ecce246018ac2952d35b60da8acfd767"
NS = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}


def read_cells(path):
    with zipfile.ZipFile(path) as z:
        strings = []
        if "xl/sharedStrings.xml" in z.namelist():
            root = ET.fromstring(z.read("xl/sharedStrings.xml"))
            strings = ["".join(si.itertext()) for si in root]
        sheet = ET.fromstring(z.read("xl/worksheets/sheet1.xml"))
        values, formulas = {}, {}
        for cell in sheet.findall(".//s:c", NS):
            name, kind = cell.get("r"), cell.get("t")
            value = cell.find("s:v", NS)
            if value is not None:
                values[name] = (strings[int(value.text)] if kind == "s"
                                else float(value.text))
            formula = cell.find("s:f", NS)
            if formula is not None:
                formulas[name] = {"text": formula.text,
                                  "attributes": formula.attrib}
    return values, formulas


def main():
    path = HERE / NAME
    if not path.exists():
        with urllib.request.urlopen(URL, timeout=60) as response:
            path.write_bytes(response.read())
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != SHA:
        raise ValueError(f"Source changed: expected {SHA}, got {digest}")
    cells, formulas = read_cells(path)

    def row_values(row, columns="BCD"):
        return [cells[c + str(row)] for c in columns if c + str(row) in cells]

    def summary(row, columns="BCD"):
        values = row_values(row, columns)
        return {"cells": [c + str(row) for c in columns if c + str(row) in cells],
                "measurements": values, "n": len(values), "mean": st.mean(values),
                "population_sd": st.pstdev(values), "sample_sd": st.stdev(values)}

    isotope = []
    for row in range(47, 54):
        fe56, fe57, total = summary(row), summary(row + 10), summary(row + 20)
        # Workbook itself adds columns B:D, so this check is arithmetic only;
        # it does not assert biological/sample pairing across different assays.
        for a, b, c in zip(fe56["measurements"], fe57["measurements"], total["measurements"]):
            if abs(a + b - c) > 1e-8:
                raise ValueError("Stored total is not the stated columnwise sum")
        isotope.append({
            "time_min": cells["A" + str(row)],
            "fe56": fe56, "fe57": fe57, "sum56_57": total,
            "fraction57_of_reported_sum_ratio_of_means": fe57["mean"] / total["mean"],
            "source_sum_std_cell": "F" + str(row + 20),
            "source_sum_std": cells["F" + str(row + 20)],
            "sum_of_separate_population_sd": fe56["population_sd"] + fe57["population_sd"],
        })

    activity = {"fe_free_initial": summary(4, "BCDEF"),
                "fe_free_after_60_min": summary(10, "BCDEF"),
                "fe_input_initial": summary(19, "BCDEF"),
                "fe_input_after_60_min": summary(25, "BCDEF")}
    first, last = isotope[0], isotope[-1]
    residual_tracer_ratio = last["fe56"]["mean"] / first["fe56"]["mean"]
    retained_activity_ratio = (activity["fe_input_after_60_min"]["mean"]
                               / activity["fe_input_initial"]["mean"])
    results = {
        "source": {"doi": "10.1038/s41560-020-0576-y", "url": URL,
                   "sha256": digest, "bytes": path.stat().st_size,
                   "worksheet": "Sheet1", "retrieved_utc_date": "2026-11-30"},
        "units": {"isotope": "Fe in electrode (%) as plotted in publisher Fig. 2c,d; normalization details not reconstructed",
                  "activity": "mA cm^-2 as plotted in Fig. 2a,b"},
        "isotope": isotope,
        "activity": activity,
        "descriptive_ratios_of_group_means": {
            "fe56_60min_relative_to_initial": residual_tracer_ratio,
            "sum56_57_60min_relative_to_initial": last["sum56_57"]["mean"] / first["sum56_57"]["mean"],
            "fe_input_activity_retention": retained_activity_ratio,
            "fe_free_activity_retention": activity["fe_free_after_60_min"]["mean"] / activity["fe_free_initial"]["mean"],
        },
        "conditional_old_only_illustration": {
            "ratio_of_activity_per_reported_tracer_unit": retained_activity_ratio / residual_tracer_ratio,
            "empirical_active_site_estimate": False,
            "conditions": [
                "Treat reported 56Fe as a proportional proxy for the old functional pool, on a common scale across exchangeable groups.",
                "Attribute all initial and final activity to that old pool; ignore any new-material or solution contribution for this hypothetical explanation.",
                "Then the required ratio of average activity per unit remaining pool is activity retention divided by tracer retention.",
                "Selective survival of already more active material can produce this ratio without any individual site becoming more active.",
                "The experiment's Fig3 coverage/activity relationship supports Fe involvement but is not a measured upper envelope for the selectively retained old subset.",
            ],
        },
        "source_formula_examples": {k: formulas[k] for k in ["H4", "H10", "F47", "F57", "F67", "F68", "F73"]},
        "limits": [
            "Isotope endpoint assays dissolve electrodes; timepoints do not repeatedly assay one intact electrode.",
            "Source XLSX has no chronoamperometry time-series or sample-ID crosswalk connecting four activity measurements to three isotope measurements.",
            "Ratios are descriptive ratios of group means, without a paired test, significance claim or fitted kinetic rate.",
            "Reported isotope percentages are not inferred fractions of complete catalytic carriers replaced.",
            "Feed isotope impurities, unreported isotope normalization and catalytic-site heterogeneity prevent treating isotope share as exact fresh-active-material fraction.",
            "Population SD stored in source is distinct from SEM; linear addition of isotope SDs is not empirical SD of the columnwise totals.",
            "The Methods describe standard error bars; the source workbook uses STDEV.P. No uncertainty interpretation is silently substituted.",
        ],
    }
    (HERE / "chung2020-reanalysis.json").write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps(results["descriptive_ratios_of_group_means"], indent=2))
    print("Final reported 57Fe/sum:", last["fraction57_of_reported_sum_ratio_of_means"])
    print("Final source total std:", last["source_sum_std"],
          "population SD of stored totals:", last["sum56_57"]["population_sd"])
    print("Conditional old-only ratio (not measured site activity):",
          results["conditional_old_only_illustration"]["ratio_of_activity_per_reported_tracer_unit"])


if __name__ == "__main__":
    main()
