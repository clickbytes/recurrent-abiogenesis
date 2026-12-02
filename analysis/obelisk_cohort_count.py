#!/usr/bin/env python3
"""Reads of the first and the second obelisk counted in every metatranscriptome of the cohort PRJNA398089.

Section: Section 4.2 and question Q-001 (version 5.180 for the design and what is expected; the result is
a later version's).

The question: with the survey's two elements, Obelisk-alpha and the cluster the survey calls delta, how
many of the cohort's 762 metatranscriptomes hold reads of either, in how many donors, and where in a
donor's series does an element first appear? Until version 5.179 the cohort had been read for the first
element in 16 runs and for the second in 10.

Inputs
  obelisk-appearance/ena_read_run.tsv       the 762 metatranscriptomic runs: sample alias, collection date
  obelisk-appearance/reads-cohort/matching/ every read of each read file that holds an exact 31-mer of
                                            either element, kept by obelisk_fetch_count.py --element both
  obelisk-appearance/reads-cohort/ena-files.tsv   ENA's independent inventory of the original FASTQ sets
  obelisk-appearance/reads-cohort/files.tsv       verified selection and kept-file SHA-256 for replay
  obelisk-appearance/alpha_by_run.tsv       the survey's own relative content of Obelisk-alpha, for the 43
                                            runs of its seven donors, for a check

Rules, those of versions 5.79 and 5.119 unchanged
  a fragment     a pair of reads of which either mate holds an exact 31-mer of the element
  its own        a fragment is the element's own when at least half of the 31-mers of one of its mates are
                 the element's; the count is given both ways
  an appearance  a first sample with a fragment, preceded by a sample counted and found to hold none
  a donor        the four digits of the sample alias, as in obelisk_appearance.py

The count is made on the whole cohort or not at all. Verify each complete kept set against the archive
inventory and fetch receipts. A verified SRA set replaces the entire ENA set. Status modes never count.

    python analysis/obelisk_cohort_count.py --work DIR --status   metadata-only coverage
    python analysis/obelisk_cohort_count.py --work DIR            verify the completed fetch and count it
    python analysis/obelisk_cohort_count.py                       replay from files.tsv and kept reads
    python analysis/obelisk_cohort_count.py --self-test           constructed kept files, labelled as such
"""
import argparse
import csv
import io
import os
import re
import sys
import tempfile
from pathlib import Path
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import obelisk_read_count as orc  # noqa: E402
import obelisk_delta_count as odc  # noqa: E402
import obelisk_cohort_inputs as inputs  # noqa: E402

DATA = os.path.join(HERE, "obelisk-appearance")
COHORT = os.path.join(DATA, "reads-cohort")


def donor_of(alias):
    """M2077C2_MTX -> 2077."""
    m = re.match(r"^[A-Z](\d{4})C\d+", alias)
    return m.group(1) if m else None


def load_runs(path=None):
    path = path or os.path.join(DATA, "ena_read_run.tsv")
    out = []
    with io.open(path, encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            if r["library_source"] == "METATRANSCRIPTOMIC":
                out.append({"run": r["run_accession"], "alias": r["sample_alias"], "donor": donor_of(r["sample_alias"]), "date": r["collection_date"],
                            "reads": int(r["read_count"])})
    return out


def count_files(paths, alpha, delta):
    """Fragments of kept files: {'alpha_any', 'alpha_own', 'delta_any', 'delta_own'} as counts of distinct fragments."""
    sets = dict((k, set()) for k in ("alpha_any", "alpha_own", "delta_any", "delta_own"))
    for path in paths:
        for header, sequence in orc.kept_reads(path):
            if header is None:
                raise SystemExit("%s: a kept read has no header line" % path)
            f = orc.fragment(header)
            total = max(1, len(sequence) - orc.K + 1)
            for name, seeds in (("alpha", alpha), ("delta", delta)):
                n = orc.element_kmers(sequence, seeds)
                if n > 0:
                    sets[name + "_any"].add(f)
                if 2 * n >= total:
                    sets[name + "_own"].add(f)
    return dict((k, len(v)) for k, v in sets.items())


def tally(runs, folder, picked, alpha, delta):
    rows = []
    for r in runs:
        paths = [inputs.kept_path(folder, row) for row in picked[r["run"]]]
        c = count_files(paths, alpha, delta)
        rows.append(dict(r, **c))
    return rows


def by_donor(rows):
    out = {}
    for r in rows:
        out.setdefault(r["donor"], []).append(r)
    for d in out:
        out[d].sort(key=lambda r: (r["date"], r["run"]))
    return out


def appearances(donors, key, merge_dates=False):
    """Keep the original run-order result. Merging dates is a separate sensitivity check."""
    verdicts = {}
    for donor, series in donors.items():
        if merge_dates:
            dates = {}
            for row in series:
                date = row["date"]
                dates[date] = dates.get(date, False) or row[key] > 0
            series = list(dates.items())
        else:
            series = [(r["date"], r[key]) for r in series]
        verdicts[donor] = odc.verdicts(series)[1]
    return verdicts


def summary(rows, title):
    lines = [title]
    donors = by_donor(rows)
    lines.append("Runs counted: %d, of %d donors." % (len(rows), len(donors)))
    for name in ("alpha", "delta"):
        for kind in ("any", "own"):
            key = "%s_%s" % (name, kind)
            runs_pos = [r for r in rows if r[key] > 0]
            donors_pos = set(r["donor"] for r in runs_pos)
            lines.append("  %-6s fragments %-3s: %3d runs in %2d donors; %d fragments in all" % (name, kind, len(runs_pos), len(donors_pos), sum(r[key] for r in rows)))
    for name in ("alpha", "delta"):
        key = name + "_own"
        verdicts = {}
        for v in appearances(donors, key).values():
            verdicts[v] = verdicts.get(v, 0) + 1
        lines.append("  %-6s by donor, own: %s" % (name, ", ".join("%s %d" % (k, v) for k, v in sorted(verdicts.items()))))
    return lines


def survey_check(rows):
    """The survey's own relative content of the first element, for the runs of its seven donors, against our reads."""
    path = os.path.join(DATA, "alpha_by_run.tsv")
    got = dict((r["run"], r) for r in rows)
    lines = []
    with io.open(path, encoding="utf-8") as fh:
        table = list(csv.reader(fh, delimiter="\t"))
    head, body = table[0], table[1:]
    col = [i for i, c in enumerate(head) if "alpha" in c.lower()][0]
    pos = [r[0] for r in body if r[col] not in ("", "NA") and float(r[col]) > 0]
    seen = [run for run in pos if run in got]
    found = [run for run in seen if got[run]["alpha_own"] > 0]
    lines.append("The survey's table lists %d runs with the first element above nought; %d of them are among the runs counted, and %d of those hold at least one own fragment in the reads." % (len(pos), len(seen), len(found)))
    return lines, len(pos), len(seen), len(found)


def predictions(rows, survey):
    _, total, seen, found = survey
    if (total, seen) != (28, 28):
        raise ValueError(f"C1 expected all 28 control runs; survey has {total}, tally covers {seen}")
    donors = by_donor(rows)
    repeat_dates = sum(n > 1 for n in Counter((r["donor"], r["date"]) for r in rows).values())
    alpha = [r for r in rows if r["alpha_own"] > 0]
    delta = [r for r in rows if r["delta_own"] > 0]
    alpha_donors = len({r["donor"] for r in alpha})
    delta_donors = len({r["donor"] for r in delta})

    def result(label, observation, held):
        return f"{label}: {observation} ({'held' if held else 'failed'})."

    lines = [
        result("C1", f"{found}/28 positive controls recovered with own alpha fragments", found >= 26),
        result("C2", f"{len(alpha)} runs with own alpha fragments (expected 28–80)", 28 <= len(alpha) <= 80),
        result("C3", f"{alpha_donors} donors with own alpha fragments (expected 7–12)", 7 <= alpha_donors <= 12),
        result("C4", f"{delta_donors} donors with own delta fragments (expected >2)", delta_donors > 2),
        result("C5", f"{len(delta)} runs with own delta fragments (expected at most 10)", len(delta) <= 10),
    ]
    sensitivity = [f"Separate sensitivity, not C6: {repeat_dates} donor-date groups with multiple runs. "
                   "A donor-date is positive if any run that day has an own fragment."]
    for element, ceiling in (("alpha", 3), ("delta", 2)):
        base = appearances(donors, element + "_own")
        merged = appearances(donors, element + "_own", merge_dates=True)
        first = {d for d, v in base.items() if v == "appearance"}
        after = {d for d, v in merged.items() if v == "appearance"}
        lines.append(result(f"C6 {element}", f"{len(first)} donors with a first detection after an empty run "
                            f"(expected at most {ceiling})", len(first) <= ceiling))
        sensitivity.append(f"  {element}: {len(first)} run-order first detections -> {len(after)} after merging"
                           + (f"; changed donor(s): {', '.join(sorted(first ^ after))}." if first != after else "; unchanged."))
    if found < 26:
        lines.insert(1, "C1 detection limitation: exact 31-mers miss some survey detections. "
                        "The fragment and carrier tallies are lower bounds under this detector. "
                        "Missed earlier positives can also change the classification of first detections.")
    return lines + sensitivity


def main(args):
    runs = load_runs()
    if (len(runs), len({r["run"] for r in runs}), len(by_donor(runs))) != (762, 762, 104) or any(
            not r["donor"] or not r["date"] for r in runs):
        raise ValueError("the cohort metadata must name 762 distinct runs of 104 dated donors")
    folder = os.path.join(COHORT, "matching")
    files_tsv = os.path.join(COHORT, "files.tsv")
    receipts_path = args.work / "files_new.tsv" if args.work else Path(files_tsv)
    archive = inputs.inventory(os.path.join(COHORT, "ena-files.tsv"))
    receipt_rows = inputs.read_tsv(receipts_path) if receipts_path.exists() else []
    picked, missing = inputs.coverage(runs, folder, archive, receipt_rows, args.work)
    if args.missing_runs:
        for run, _ in missing:
            print(run)
        return 2 if missing else 0
    if args.status or missing:
        print("%d/%d runs have one verified complete kept set (SRA %d, ENA %d)." % (
            len(picked), len(runs), sum(r[0]["bytes_archive"] == "sra" for r in picked.values()),
            sum(r[0]["bytes_archive"] != "sra" for r in picked.values())))
        if missing:
            print("The count is not made: %d incomplete or ambiguous runs." % len(missing))
            for run, why in missing[:20]:
                print("  %s: %s" % (run, why))
        return 2 if missing else 0
    manifest = inputs.checksums(picked, folder, replay=not args.work)
    alpha = orc.seeds_of(orc.reference())
    delta = odc.seeds()
    rows = tally(runs, folder, picked, alpha, delta)
    survey = survey_check(rows)
    report = summary(rows, "The count of the whole cohort.") + survey[0] + predictions(rows, survey)
    if args.work:
        inputs.write_manifest(files_tsv, manifest)
    out = os.path.join(COHORT, "by_run.tsv")
    with io.open(out, "w", encoding="utf-8", newline="\n") as fh:
        cols = ("run", "donor", "date", "reads", "alpha_any", "alpha_own", "delta_any", "delta_own")
        fh.write("\t".join(cols) + "\n")
        for r in sorted(rows, key=lambda r: (r["donor"], r["date"], r["run"])):
            fh.write("\t".join(str(r[k]) for k in cols) + "\n")
    with io.open(os.path.join(COHORT, "results.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(report) + "\n")
    print("\n".join(report))
    return 0


def self_test():
    alpha = orc.seeds_of(orc.reference())
    delta = odc.seeds()
    a_ref = orc.reference()
    d_seq = sorted(odc.members())[0]
    bad = 0

    def case(name, good, detail=""):
        nonlocal bad
        print("  %s %s %s" % ("ok  " if good else "FAIL", name, detail))
        bad += not good

    with tempfile.TemporaryDirectory(dir=HERE) as d:
        folder = os.path.join(d, "matching")
        os.makedirs(folder)
        # run X1: one fragment of alpha in mate 1; run X2: none; run Y1: one fragment of delta in each mate, and a read that holds one 31-mer of alpha among foreign sequence
        def put(name, reads):
            with io.open(os.path.join(folder, name), "w", encoding="utf-8", newline="\n") as fh:
                for h, s in reads:
                    fh.write("%s\n%s\n--\n" % (h, s))
        put("X1_1.txt", [("@f1/1", a_ref[200:300])])
        put("X1_2.txt", [("@unrelated-fragment/2", a_ref[400:500])])
        put("X2_1.txt", [])
        put("X2_2.txt", [])
        put("Y1_1.txt", [("@g1/1", d_seq[100:200]), ("@g2/1", "ACGT" * 8 + a_ref[0:31] + "ACGT" * 8)])
        put("Y1_2.txt", [("@g1/2", d_seq[300:400])])
        md5 = "1234567890abcdef" * 2
        work = Path(d)
        archive = {r: (10, {m: ("12", md5) for m in ("1", "2")}) for r in ("X1", "X2", "Y1")}
        ena = [dict(zip(inputs.FIELDS, (r, m, "12", md5, "12", md5, "10")))
               for r in archive for m in ("1", "2")]
        sra = dict(zip(inputs.FIELDS, ("X1", "1", "sra", "vdb-validate: consistent; X1 spots=10 records_dumped=20", "sra", "sra", "10")))
        runs = [{"run": "X1", "alias": "M1111C1_MTX", "donor": "1111", "date": "2015-01-01", "reads": 10},
                {"run": "X2", "alias": "M1111C2_MTX", "donor": "1111", "date": "2015-02-01", "reads": 10},
                {"run": "Y1", "alias": "M2222C1_MTX", "donor": "2222", "date": "2015-01-01", "reads": 10}]
        # Set unambiguous artificial ordering even on a coarse file system.
        def dated(path, second):
            stamp = (1_700_000_000 + second) * 1_000_000_000
            os.utime(path, ns=(stamp, stamp))
        for row in ena:
            marker = work / f"{row['run']}_{row['mate']}.done"
            marker.touch()
            dated(marker, 0)
            dated(inputs.kept_path(folder, row), -1)
        (work / "X1_sra.done").touch()
        (work / "sra").mkdir()
        (work / "sra" / "X1.counts").write_text("X1 spots=10 records_dumped=20\n", encoding="utf-8")
        dated(Path(folder) / "X1_1.txt", 1)
        dated(work / "X1_sra.done", 2)
        picked, missing = inputs.coverage(runs, folder, archive, ena + [sra], work)
        case("complete combined SRA and two complete ENA sets pass", len(picked) == 3 and not missing)
        case("mixed receipt selects SRA, not the residual ENA mate", picked.get("X1") == [sra])
        wrongly_ordered, _ = inputs.coverage(runs, folder, archive, [sra] + ena, work)
        case("shared-path SRA is refused when ENA has the later receipt", "X1" not in wrongly_ordered)
        dated(Path(folder) / "X1_1.txt", 3)
        overwritten, _ = inputs.coverage(runs, folder, archive, ena + [sra], work)
        case("shared-path SRA is refused after a later unmarked overwrite", "X1" not in overwritten)
        dated(Path(folder) / "X1_1.txt", 1)
        rows = tally(runs, folder, picked, alpha, delta)
        by = dict((r["run"], r) for r in rows)
        case("a read of alpha is a fragment of alpha and its own", by["X1"]["alpha_any"] == 1 and by["X1"]["alpha_own"] == 1 and by["X1"]["delta_any"] == 0)
        case("a run with empty kept files holds nothing", by["X2"]["alpha_any"] == 0 and by["X2"]["delta_any"] == 0)
        case("two mates of a fragment of delta are one fragment, and a read with one 31-mer of alpha is a fragment but not its own",
             by["Y1"]["delta_own"] == 1 and by["Y1"]["alpha_any"] == 1 and by["Y1"]["alpha_own"] == 0, "(%s)" % str((by["Y1"]["delta_own"], by["Y1"]["alpha_any"], by["Y1"]["alpha_own"])))
        donors = by_donor(rows)
        _, v1 = odc.verdicts([(r["date"], r["alpha_own"]) for r in donors["1111"]])
        case("a donor whose first sample holds a fragment is present at the first sample, not an appearance", v1 == "present at the first sample")
        reversed_rows = [dict(r) for r in rows]
        for r in reversed_rows:
            if r["run"] == "X1":
                r["date"] = "2015-03-01"
        _, v2 = odc.verdicts([(r["date"], r["alpha_own"]) for r in by_donor(reversed_rows)["1111"]])
        case("a first fragment after an empty sample is an appearance", v2 == "appearance")
        same_day = [dict(r, date="2015-01-01") for r in reversed_rows]
        for r in same_day:
            if r["run"] == "X2":
                r["run"] = "X0"
        case("same-day sensitivity leaves the registered result intact",
             appearances(by_donor(same_day), "alpha_own")["1111"] == "appearance"
             and appearances(by_donor(same_day), "alpha_own", merge_dates=True)["1111"] == "present at the first sample")
        manifest = inputs.checksums(picked, folder, replay=False)
        manifest_path = work / "files.tsv"
        inputs.write_manifest(manifest_path, manifest)
        replay, missing = inputs.coverage(runs, folder, archive, inputs.read_tsv(manifest_path))
        case("selected manifest replays with the same SHA-256 values",
             not missing and inputs.checksums(replay, folder, replay=True) == manifest)
        os.remove(os.path.join(folder, "Y1_2.txt"))
        picked, missing = inputs.coverage(runs, folder, archive, ena + [sra], work)
        case("a missing file is named and the run is incomplete", len(picked) == 2 and missing == [("Y1", "kept file missing for mate 2")])
        picked, missing = inputs.coverage(runs, folder, archive, ena[:-1] + [sra], work)
        case("a paired ENA run with only one manifest row is incomplete", "Y1" not in picked and len(missing) == 1)
        half = dict(sra, md5_fetched="vdb-validate: consistent; X1 spots=10 records_dumped=10")
        picked, missing = inputs.coverage(runs, folder, archive, ena + [half], work)
        case("a one-read-per-spot SRA export cannot replace a paired set or mix with ENA", "X1" not in picked)
        single_archive = dict(archive, X1=(10, {"1": ("12", md5)}))
        (work / "sra" / "X1.counts").write_text("X1 spots=10 records_dumped=10\n", encoding="utf-8")
        picked, missing = inputs.coverage(runs[:1], folder, single_archive, ena + [half], work)
        case("the archive's one-file exports can use the verified one-read SRA set", not missing and picked.get("X1") == [half])
        picked, missing = inputs.coverage(runs, folder, archive, ena + [sra, sra], work)
        case("duplicate SRA receipts are ambiguous", "X1" not in picked)
        put("X1_1.txt", [])
        try:
            inputs.checksums({"X1": replay["X1"]}, folder, replay=True)
        except ValueError:
            changed_detected = True
        else:
            changed_detected = False
        case("manifest replay rejects a changed kept file", changed_detected)
    case("the runs are read from the list held, 762 of them", len(load_runs()) == 762)
    case("the donor is the four digits of the alias", donor_of("C3003C17_MTX") == "3003" and donor_of("nonsense") is None)
    print("Self-test: %s." % ("passed" if not bad else f"{bad} failed"))
    return 1 if bad else 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--work", type=Path, help="directory with the live fetch receipts and markers")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--status", action="store_true", help="verify coverage without counting reads")
    mode.add_argument("--missing-runs", action="store_true", help="print incomplete accessions without counting reads")
    args = parser.parse_args()
    try:
        sys.exit(self_test() if args.self_test else main(args))
    except (OSError, ValueError, KeyError) as error:
        print(f"The count is not made: {error}", file=sys.stderr)
        sys.exit(2)
