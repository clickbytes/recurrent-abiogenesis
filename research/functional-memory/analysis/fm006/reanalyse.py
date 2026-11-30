"""Print FM-006 results from pinned local inputs. Python standard library only."""
import csv
import hashlib
import json
from pathlib import Path
from statistics import mean, stdev
import sys

ROOT = Path(__file__).resolve().parent
# Reuse the branch's read-only OOXML reader. In this pinned workbook sheet
# relationships match worksheet numbering, including trailing spaces in names.
sys.path.insert(0, str(ROOT.parent / "fm002" / "sdas"))
from fetch_and_inspect import read_sheet


def table(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def verify_inputs():
    for record in json.loads((ROOT / "source-manifest.json").read_text()):
        if "local" in record:
            raw = (ROOT / record["local"]).read_bytes()
            if len(raw) != record["bytes"] or hashlib.sha256(raw).hexdigest() != record["sha256"]:
                raise ValueError(f"Source bytes differ: {record['local']}")


def first_fall(times, values, threshold):
    """An observed first below-threshold reading brackets a crossing."""
    if len(times) != len(values) or not times or values[0] < threshold:
        raise ValueError("Expected paired observations starting above the threshold")
    for i in range(1, len(times)):
        if values[i] < threshold:
            return {"interval_min": [times[i - 1], times[i]]}
    return {"right_censored_at_min": times[-1]}


def figure6(cells):
    # Only 0–20 min have explicit common time labels. Use both paper thresholds.
    labelled_times = [float(cells[f"B{row}"]) for row in range(2, 43)]
    if labelled_times != [i / 2 for i in range(41)] or cells.get("B43"):
        raise ValueError("Figure 6 time axis changed")
    groups = {"G8N14G8": "CDE", "G10A20": "HIJ", "N30": "MNO"}
    result = {}
    for label, columns in groups.items():
        replicates = []
        for run, column in enumerate(columns, 1):
            if cells[f"{column}1"].strip() != f"{label}_{run}":
                raise ValueError("Unexpected trace label")
            values = [float(cells[f"{column}{row}"]) for row in range(2, 43)]
            replicates.append({str(t): first_fall(labelled_times, values, t) for t in (0.12, 0.2)})
        result[label] = replicates

    # Sensitivity for only the three G8 traces with complete rows through 62.
    # Beyond minute 20, time assignments depend on the Methods' 30-second cadence.
    times = [i / 2 for i in range(61)]
    extended = {}
    for col in groups["G8N14G8"]:
        values = [float(cells[f"{col}{row}"]) for row in range(2, 63)]
        extended[cells[f"{col}1"]] = {
            "final_OD600": values[-1],
            **{str(t): first_fall(times, values, t) for t in (0.12, 0.2)},
        }
    return {"explicit_time_axis": result, "cadence_sensitivity": extended}


def figure5(cells):
    if cells["BT2"] != "Timepoints where 0.12 is reached":
        raise ValueError("Lifetime table label changed")
    times = [float(cells[f"B{row}"]) for row in range(3, 44)]
    if times != [i / 2 for i in range(41)]:
        raise ValueError("Figure 5 time axis changed")
    groups = {"edge": (["AL", "AM", "AN"], 11), "centre": (["AP", "AQ", "AR"], 6)}
    result = {}
    for label, (columns, summary_row) in groups.items():
        reported = [float(cells[f"{col}{summary_row}"]) for col in ("BT", "BU", "BV")]
        first_below = {}
        for threshold in (0.12, 0.2):
            times_below = []
            for col in columns:
                values = [float(cells[f"{col}{row}"]) for row in range(3, 44)]
                event = first_fall(times, values, threshold)
                times_below.append(event["interval_min"][1])
            first_below[str(threshold)] = {
                "first_below_min": times_below, "mean_min": mean(times_below),
                "sample_SD_min": stdev(times_below),
            }
        result[label] = {
            "first_below": first_below, "listed_replicates_min": reported,
            "listed_mean_min": mean(reported), "cached_mean_min": float(cells[f"BR{summary_row}"]),
        }
    return result


def microgels():
    records = []
    for row in table(ROOT / "baltar-fig4.csv"):
        scale = 60 / (int(row["y_zero"]) - int(row["y_sixty"]))
        ambient = (int(row["y_zero"]) - int(row["y_in_situ"])) * scale
        low = (int(row["y_zero"]) - int(row["y_reduced_pH"])) * scale
        records.append({"panel": row["panel"], "station": int(row["station"]),
                        "in_situ_pct": ambient, "reduced_pH_pct": low, "increase_pp": low - ambient})
    panels = {}
    for panel in ("A", "C"):
        changes = [r["increase_pp"] for r in records if r["panel"] == panel]
        panels[panel] = {"station_visits": len(changes), "mean_increase_pp": mean(changes),
                         "between_station_SD_pp": stdev(changes), "range_pp": [min(changes), max(changes)]}
    return {"station_visits": records, "surface_panels": panels}


def mineral_transfer():
    # 0.6 mL at 35 mM DHA in de Jong SI §1.3. Assume no loss/new synthesis.
    target_umol = 0.6 * 35
    result = []
    for row in table(ROOT / "vinogradoff-S1.csv"):
        concentration = float(row["DHA_uM"])
        result.append({"column": row["column"], "day": int(row["day"]), "DHA_uM": concentration,
                       "analytical_SD_uM": float(row["analytical_SD_uM"]),
                       "standard_to_source_ratio": 35000 / concentration,
                       "source_mL_for_21_umol_at_full_recovery": target_umol * 1000 / concentration})
    return result


def fissure_ratios(cells):
    if (cells["A1"], cells["B1"]) != ("[I]_rel", "[N]_rel"):
        raise ValueError("Fig4b solute labels changed")
    isoleucine = {row: float(cells[f"A{row}"]) for row in range(2, 38)}
    asparagine = {row: float(cells[f"B{row}"]) for row in isoleucine}
    results = {}
    for label, numerator, denominator in (("I_over_N", isoleucine, asparagine),
                                          ("N_over_I", asparagine, isoleucine)):
        ratios = {row: numerator[row] / denominator[row] for row in numerator}
        row = max(ratios, key=ratios.get)
        results[label] = {"max_ratio": ratios[row], "sheet_row": row,
                          "I_relative": isoleucine[row], "N_relative": asparagine[row]}
    return results


def sheet_cells(sheets, name):
    return {key: val for row in sheets[name] for key, val in row.items() if val != ""}


def main():
    verify_inputs()
    sheets = read_sheet(ROOT / "sources" / "machatzke-source.xlsx")
    fissures = read_sheet(ROOT / "sources" / "matreux-fig4.xlsx")
    results = {"figure6": figure6(sheet_cells(sheets, "Figure 6 ")),
               "figure5": figure5(sheet_cells(sheets, "Figure 5")),
               "K02": microgels(), "K06": mineral_transfer(),
               "Matreux_Fig4b": fissure_ratios(sheet_cells(fissures, "Fig4b"))}
    print(json.dumps(results, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
