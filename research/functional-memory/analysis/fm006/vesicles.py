"""Audit population transfers in the short fed/resuspended Dryad experiments."""
from ast import literal_eval
from hashlib import sha256
from pathlib import Path
from statistics import linear_regression, mean
import argparse
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "fm002"))
from empirical_reanalysis import workbook

HERE = Path(__file__).resolve().parent
INPUTS = {
    "FR-30min": "db313b15d62786f97843c6335c27f2177435931ea669a2b8294b1f6528a2c8d7",
    "FR-90min": "3492a958f368c8166f3472760ce7a97b4b3bbd44c7e3b992684d397c70ef7912",
    "FR-5hr": "c6fb7bbf4377148a5c3aca9ffa9246acdaa9798ff5f98b834b63a5e78ace81d4",
}
WELLS = {f"{row}{col}" for row in "ABCDEFGH" for col in range(1, 13)}


def read_source(filename, digest):
    path = HERE / filename
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Unexpected Dryad checksum for {path.name}")
    return workbook(path)


def families(code, g, arm, prefix=""):
    donor_col, child_col = "ABCDEFGHIJKLMNOPQRST"[2*g:2*g+2]
    if [code[c+"1"].upper() for c in (donor_col, child_col)] != [f"{prefix}G{g}{arm}", f"{prefix}G{g+1}{arm}"]:
        raise ValueError("Transfer map generation mismatch")
    donors, recipients = {}, set()
    for r in range(2, 50):
        donor = code[f"{donor_col}{r}"].rstrip("'")
        children = literal_eval(code[f"{child_col}{r}"])
        if donor not in WELLS or donor in donors or len(children) != 2:
            raise ValueError("Invalid or duplicate donor family")
        donors[donor] = children
        for child in children:
            if child not in WELLS or child in recipients:
                raise ValueError("Invalid or repeated recipient")
            recipients.add(child)
    if recipients != WELLS:
        raise ValueError("Incomplete transfer map")
    return donors


def transfer(data, code, g, arm):
    """One family is a donor well and its two recipient wells in the next plate."""
    well_rows = {data[f"A{r}"]: r for r in range(2, 98)}
    if well_rows.keys() != WELLS:
        raise ValueError("Plate does not identify all 96 wells")
    # Dryad specifies G0 onward in well-data columns B:G in the short experiments.
    before_col, after_col = "BCDEFG"[g:g+2]
    before, after = [], []
    for donor, children in families(code, g, arm).items():
        before.append(data[before_col + str(well_rows[donor])])
        after.append(mean(data[after_col + str(well_rows[child])] for child in children))
    return linear_regression(before, after).slope, mean(after)


def prefeed_contrasts(run, experiment, sheets, last):
    means = {}
    for tab, arm in (("drdata", "D"), ("seldata", "S")):
        cells = sheets[tab]
        if {cells[f"A{r}"] for r in range(2, 98)} != WELLS:
            raise ValueError(f"{tab} does not contain the full plate")
        for address, label in cells.items():
            if address.endswith("1") and address[:-1].isalpha() and str(label).startswith(experiment + "G"):
                col = address[:-1]
                means[arm, label] = mean(cells[col + str(r)] for r in range(2, 98))
    lines = [
        "", f"## PM and end-of-generation readings in {run}", "",
        "Each difference is the mean of 96 wells on the selection plate minus the mean on the drift plate. Only headers that match both generation and arm qualify. The final column subtracts the PM contrast from the end contrast. Dryad documents PM as pre-feed in FR2. Applying this meaning to FR3 is conditional.", "",
        "| Generation | Pre-feed difference | End difference | Change in difference (A400) |",
        "| --- | ---: | ---: | ---: |",
    ]
    for g in range(1, last + 1):
        prefix = f"{experiment}G{g}"
        end = means["S", prefix + "S"] - means["D", prefix + "D"]
        if all((arm, prefix + arm + "PM") in means for arm in "DS"):
            pre = means["S", prefix + "SPM"] - means["D", prefix + "DPM"]
            lines.append(f"| {g} | {pre:+.4f} | {end:+.4f} | {end-pre:+.4f} |")
        else:
            lines.append(f"| {g} | unverified | {end:+.4f} | — |")
    return lines


def report():
    lines = [
        "# Fed and resuspended vesicle populations",
        "",
        "Each row describes one transfer within the named run. Slopes are ordinary least squares of mean recipient A400 on donor A400 across the 48 recorded donor families in that arm. The difference is the selection plate mean minus the drift plate mean in the recipient generation, in absorbance units.",
        "",
        "| Run | Transfer | Drift slope | Selection slope | Mean difference (A400) |",
        "| --- | --- | ---: | ---: | ---: |",
    ]
    for run, digest in INPUTS.items():
        sheets = read_source(run + "_log.xlsx", digest)
        for g in range(5):
            drift, d_mean = transfer(sheets["drdata"], sheets["drcode"], g, "D")
            selection, s_mean = transfer(sheets["seldata"], sheets["selcode"], g, "S")
            lines.append(f"| {run} | {g} → {g+1} | {drift:.3f} | {selection:.3f} | {s_mean-d_mean:+.4f} |")
    founders = []
    for run, exp, digest, pm_generations in [
        ("FR1", "21", "40abcad0cf41b02c7fa2ea1d0ba36a8666fb0e5942b7edd62abbc2e59d706610", 0),
        ("FR2", "24", "fddf328c71d8b8f5afd3f4836c6923c6fcce3693ae2a6efeeb63cf8be870666b", 10),
        ("FR3", "26", "8263937ca6f465b0e0d859316d2aa4be6cb7105b79ee38c24c44f2ab97e3599a", 2),
    ]:
        sheets = read_source(run + "_log.xlsx", digest)
        if pm_generations:
            lines.extend(prefeed_contrasts(run, exp, sheets, pm_generations))
        ancestor = {well: well for well in WELLS}
        for g in range(10):
            ancestor = {child: ancestor[donor] for donor, children in
                        families(sheets["drcode"], g, "D", exp).items() for child in children}
        founders.append(f"| {run} | {len(set(ancestor.values()))} |")
    lines.extend(["", "## Founder wells represented after ten drift transfers", "",
                  "| Independent run | Founders with surviving well descendants (of 96) |",
                  "| --- | ---: |", *founders])
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare against the captured transfer table")
    args = parser.parse_args()
    table = report()
    if args.check:
        if table != (HERE / "vesicle-results.md").read_text(encoding="utf-8"):
            raise SystemExit("Transfer table differs from the archived Dryad workbooks")
        print("PASS: workbook hashes, transfer maps, population contrasts and slopes.")
    else:
        sys.stdout.reconfigure(encoding="utf-8")
        print(table, end="")
