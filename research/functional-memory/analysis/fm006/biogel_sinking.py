"""Read the latest common hourly observation in Alcolombri et al., figure 1B.

Run with the unmodified Source Data 1 XLSX as the sole argument. A run follows
one sinking particle. The relative speed is normalised to its first hourly mean.
"""
import argparse
import hashlib
from pathlib import Path
from statistics import mean, stdev
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "fm002"))
from empirical_reanalysis import workbook


def trajectories(sheet, label_col, time_col, speed_col):
    runs = {}
    label = None
    for row in range(1, 108):
        cell = sheet.get(f"{label_col}{row}")
        if isinstance(cell, str) and cell.startswith("Exp "):
            label = cell
            runs[label] = {}
        time = sheet.get(f"{time_col}{row}")
        if isinstance(time, (int, float)):
            runs[label][time] = sheet[f"{speed_col}{row}"]
    return runs


def report(path):
    checksum = "f6df75cb92df41ef40cd1775ad2609bbc2abd2a29dfe12345bba943e6c88dfab"
    if hashlib.sha256(path.read_bytes()).hexdigest() != checksum:
        raise ValueError("Expected the published Alcolombri Source Data 1 workbook")
    sheet = workbook(path)["Fig.1B,C"]
    arms = {
        sheet["A1"]: trajectories(sheet, "A", "B", "K"),
        sheet["N1"]: trajectories(sheet, "N", "O", "X"),
    }
    runs = [run for arm in arms.values() for run in arm.values()]
    common_times = set.intersection(*(set(run) for run in runs))
    time = max(common_times)
    print(f"Latest shared hourly midpoint: {time:g} h")
    for arm, paths in arms.items():
        speeds = [run[time] for run in paths.values()]
        print(f"{arm} (n={len(speeds)}):", ", ".join(f"{v:.4f}" for v in speeds))
        print(f"  mean={mean(speeds):.4f}, between-run sample SD={stdev(speeds):.4f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_workbook", type=Path)
    report(parser.parse_args().source_workbook)
