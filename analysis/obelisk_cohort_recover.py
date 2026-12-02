"""Prepare a fresh acquisition WORK directory from verified cohort receipts."""
import argparse
import csv
import shutil
import sys
import tempfile
from pathlib import Path

import obelisk_cohort_inputs as inputs
from obelisk_cohort_count import COHORT, load_runs
from obelisk_fetch_count import acquisition_lock, checked_work


def prepare(work, destination, runs, archive, matching):
    work = Path(work).resolve(strict=True)
    destination = Path(checked_work(destination)).resolve()
    if destination.exists() or destination.is_relative_to(work):
        raise ValueError("use a new recovery directory outside the source WORK")
    if not matching.is_dir():
        raise ValueError(f"matching directory is missing: {matching}")
    with acquisition_lock(work):
        rows = inputs.read_tsv(work / "files_new.tsv")
        picked, missing = inputs.coverage(runs, matching, archive, rows, work)
        if not missing:
            raise ValueError("all runs already verify")
        if not picked:
            raise ValueError("no verified inputs to carry forward; check WORK and matching")
        with tempfile.TemporaryDirectory(dir=destination.parent) as tmp:
            stage = Path(tmp) / "generation"
            (stage / "sra").mkdir(parents=True)
            receipt = stage / "files_new.tsv"
            with receipt.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, inputs.FIELDS, delimiter="\t", lineterminator="\n")
                writer.writeheader()
                for run, selected in picked.items():
                    for row in selected:
                        writer.writerow(row)
                        if row["bytes_archive"] == "sra":
                            marker = f"{run}_sra.done"
                            counts = Path("sra") / f"{run}.counts"
                            shutil.copy2(work / counts, stage / counts)
                        else:
                            marker = f"{run}_{row['mate']}.done"
                        shutil.copy2(work / marker, stage / marker)
            copied, remaining = inputs.coverage(runs, matching, archive, inputs.read_tsv(receipt), stage)
            if copied != picked or [r for r, _ in remaining] != [r for r, _ in missing]:
                raise ValueError("staged recovery did not reproduce the original selection")
            stage.rename(destination)
    return len(picked), len(missing)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work", required=True, type=Path)
    parser.add_argument("--destination", required=True, type=Path)
    args = parser.parse_args()
    try:
        cohort = Path(COHORT)
        carried, remaining = prepare(args.work, args.destination, load_runs(),
                                     inputs.inventory(cohort / "ena-files.tsv"), cohort / "matching")
        print(f"Carried forward {carried} verified runs; {remaining} require acquisition.")
    except (OSError, ValueError, KeyError) as error:
        sys.exit(f"Recovery was not prepared: {error}")
