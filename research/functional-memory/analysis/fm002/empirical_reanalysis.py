"""Reanalyse archived figure-source values and audit a model boundary.

Standard library only. Inputs are public supplements to
DOI 10.1038/s41929-025-01409-3 and code DOI 10.5281/zenodo.15104674.
This is not a rerun of MATLAB, a fit to raw chromatograms, or an origin-of-life test.
Run: python empirical_reanalysis.py [source_directory]
"""
from pathlib import Path
import hashlib
import itertools
import json
import math
import statistics
import sys
import xml.etree.ElementTree as ET
import zipfile

NS = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"


def workbook(path):
    """Read stored numeric values; never recalculate spreadsheet formulas."""
    result = {}
    with zipfile.ZipFile(path) as z:
        strings = []
        if "xl/sharedStrings.xml" in z.namelist():
            strings = ["".join(x.itertext()) for x in ET.fromstring(z.read("xl/sharedStrings.xml"))]
        rels = {x.attrib["Id"]: x.attrib["Target"] for x in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
        for sheet in ET.fromstring(z.read("xl/workbook.xml")).find("s:sheets", NS):
            name = rels[sheet.attrib[REL + "id"]]
            name = name.lstrip("/") if name.startswith("/") else "xl/" + name
            cells = {}
            for c in ET.fromstring(z.read(name)).findall(".//s:c", NS):
                v = c.find("s:v", NS)
                val = v.text if v is not None else None
                if c.attrib.get("t") == "s":
                    val = strings[int(val)]
                elif c.attrib.get("t") == "inlineStr":
                    val = "".join(c.find("s:is", NS).itertext())
                elif val is not None and c.attrib.get("t") != "str":
                    val = float(val)
                if val is not None:
                    cells[c.attrib["r"]] = val
            result[sheet.attrib["name"]] = cells
    return result


def describe(xs):
    return {"n": len(xs), "values": xs, "mean": statistics.mean(xs),
            "sd": statistics.stdev(xs), "minimum": min(xs), "maximum": max(xs)}


def contrast(a, b):
    """Descriptive effect; permutation reference assumes independent exchangeable runs."""
    pooled = a + b
    n = len(a)
    observed = statistics.mean(a) - statistics.mean(b)
    differences = []
    for indices in itertools.combinations(range(len(pooled)), n):
        selected = set(indices)
        x = [v for i, v in enumerate(pooled) if i in selected]
        y = [v for i, v in enumerate(pooled) if i not in selected]
        differences.append(statistics.mean(x) - statistics.mean(y))
    extreme = sum(abs(x) >= abs(observed) - 1e-14 for x in differences)
    return {
        "treatment": describe(a), "control": describe(b),
        "mean_difference": observed,
        "ratio_of_means": statistics.mean(a) / statistics.mean(b),
        "ratio_of_geometric_means": math.exp(statistics.mean(map(math.log, a)) - statistics.mean(map(math.log, b))),
        "all_treatment_values_exceed_all_control_values": min(a) > max(b),
        "permutation_reference": {
            "assumption": "Unpaired, independent, exchangeable experimental-run labels; not an assertion that allocation was randomized.",
            "statistic": "two-sided absolute difference of means",
            "extreme_assignments": extreme, "assignments": len(differences),
            "p": extreme / len(differences),
        },
    }


def data_results(base):
    p4 = base / "41929_2025_1409_MOESM9_ESM.xlsx"
    p5 = base / "41929_2025_1409_MOESM10_ESM.xlsx"
    w4, w5 = workbook(p4), workbook(p5)
    def ratios(cells, rows):
        out = []
        for r in rows:
            assert cells[f"A{r}"] == "repeat " + str(len(out) + 1), "Unexpected replicate label"
            x = cells[f"B{r}"] / cells[f"C{r}"]
            assert math.isclose(x, cells[f"D{r}"], rel_tol=1e-12), "Cached ratio differs from raw peak-area ratio"
            out.append(x)
        return out
    f4 = contrast(ratios(w4["fig 4e"], range(5, 11)), ratios(w4["fig 4e"], range(15, 21)))
    f5 = contrast(ratios(w5["fig 5e"], range(4, 7)), ratios(w5["fig 5e"], range(11, 14)))
    composition = {}
    for name in ["fig 5c", "fig 5d"]:
        sheet = w5[name]
        values = [sheet[f"D{r}"] for r in range(4, 9)]
        one = sum(v * n / 6 for v, n in zip(values, [6, 5, 4, 3, 2])) / sum(values)
        composition[name] = {"selected_hexamer_peak_area_total_percent": sum(values),
                             "building_block_1_fraction_within_selected_hexamers": one,
                             "building_block_4_fraction_within_selected_hexamers": 1 - one,
                             "1_to_4_ratio": one / (1 - one)}
    composition["cofactor_to_control_1_to_4_ratio"] = composition["fig 5c"]["1_to_4_ratio"] / composition["fig 5d"]["1_to_4_ratio"]
    return {"figure4e": f4, "figure5e": f5, "figure5cd_composition": composition,
            "file_sha256": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in [p4,p5]},
            "interpretation": "Published peak-area data, experimental-run unit; no raw chromatogram reprocessing. Ratios are compositional enrichment, not replication rates or origination probability."}


def model_boundary(base):
    p = base / "FAMonomers5d.m"
    b = p.read_bytes()
    assert hashlib.md5(b).hexdigest() == "8fdd5a351dbbec8db95e70770454a5f7", "Model version differs from archived audited version"
    source = b.decode()
    for line in ["hass=c(end-2:end)/sum(c(end-2:end));", "k=kox(h)*(1+hass(h));", "k=kass*hass(h);", "Nucleation of new fibers is omitted."]:
        assert line in source, "Audited expression missing: " + line
    rows = []
    for epsilon in [1, 1e-3, 1e-6, 1e-12]:
        concentrations = [epsilon*v for v in [0.2/6/10, 8*0.2/6/10, 0.2/6/10]]
        h = [x / sum(concentrations) for x in concentrations]
        rows.append({"all_replicator_scale": epsilon,
                     "total_hexamer_mM": sum(concentrations),
                     "relative_hexamers": h,
                     "oxidation_coefficients": [.1*x*(1+y) for x,y in zip([2,1,1],h)],
                     "elongation_coefficients": [1000*x for x in h]})
    for row in rows:
        assert all(math.isclose(x,y,rel_tol=1e-12) for x,y in zip(row["elongation_coefficients"], [100.,800.,100.])), "Scale invariance not reproduced"
    assert 0.0 == sum([0.,0.,0.])
    return {"file_sha256":hashlib.sha256(b).hexdigest(), "scale_test":rows,
            "zero_seed": "Normalization is 0/0; MATLAB yields NaN. No origin-from-zero rule defined.",
            "interpretation": "Algebraic boundary audit only. Nucleation deliberately omitted; tests a composition-selection model's extrapolation boundary, not the empirical selection result. Final SI Table2 writes concentration-based elongation laws while archived code uses normalized fractions."}


def main():
    base = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent / "empirical_sources"
    result = {"date":"2026-11-30", "selection_data":data_results(base), "model_boundary":model_boundary(base)}
    print(json.dumps(result,indent=2,allow_nan=False))


if __name__ == "__main__":
    main()
