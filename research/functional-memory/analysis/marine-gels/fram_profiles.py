"""Compare gel stains at 2000 m and at the deepest sampling level of each profile."""

import csv
from pathlib import Path


PROFILES = {
    "Central": 883755,
    "West": 883758,
    "North": 883759,
    "South": 883760,
}


def main():
    print("Station | rows | deepest (m) | TEP/ml 2000 -> deepest | CSP/ml 2000 -> deepest"
          " | deepest attached bacteria/um2 (TEP, CSP)")
    for station, record in PROFILES.items():
        path = Path(__file__).with_name(f"PANGAEA.{record}.tab")
        metadata, table = path.read_text(encoding="utf-8").split("*/", maxsplit=1)
        if f"PANGAEA.{record}" not in metadata:
            raise ValueError(f"Unexpected data source in {path}")
        rows = list(csv.DictReader(table.strip().splitlines(), delimiter="\t"))
        by_depth = {int(row["Depth water [m]"]): row for row in rows}
        if len(by_depth) != len(rows) or max(by_depth) <= 2000:
            raise ValueError(f"Ambiguous or missing deep sampling level in {path}")
        deep = by_depth[max(by_depth)]
        reference = by_depth[2000]
        contrasts = []
        densities = []
        for stain in ("TEP", "CSP"):
            count = f"{stain} [#/ml] (Microscopy)"
            contrasts.append(f"{int(reference[count])} -> {int(deep[count])}")
            density = f"Bacteria [#/µm**2] (attached to {stain} density, Micr...)"
            densities.append(deep[density])
        print(" | ".join([station, str(len(rows)), str(max(by_depth)),
                          *contrasts, ", ".join(densities)]))


if __name__ == "__main__":
    main()
