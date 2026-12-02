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
  obelisk-appearance/reads-cohort/files.tsv size and MD5 of each file as fetched and as the archive gives
                                            them, copied from the work folder of the fetch
  obelisk-appearance/alpha_by_run.tsv       the survey's own relative content of Obelisk-alpha, for the 43
                                            runs of its seven donors, for a check

Rules, those of versions 5.79 and 5.119 unchanged
  a fragment     a pair of reads of which either mate holds an exact 31-mer of the element
  its own        a fragment is the element's own when at least half of the 31-mers of one of its mates are
                 the element's; the count is given both ways
  an appearance  a first sample with a fragment, preceded by a sample counted and found to hold none
  a donor        the four digits of the sample alias, as in obelisk_appearance.py

The count is made on the whole cohort or not at all. If any run lacks a file that the fetch's record lists, or
the record lacks a run, the program stops and names them. `--partial` describes what has been fetched and says
in its first line that it is not the registered count.

    python analysis/obelisk_cohort_count.py              the result, written to reads-cohort/by_run.tsv and printed
    python analysis/obelisk_cohort_count.py --partial    what has been fetched so far, labelled
    python analysis/obelisk_cohort_count.py --self-test  constructed kept files, labelled as such
"""
import csv
import io
import os
import re
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import obelisk_read_count as orc  # noqa: E402
import obelisk_delta_count as odc  # noqa: E402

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


def expected_files(files_tsv):
    """{run: set of mates} from the fetch's record of what it fetched."""
    out = {}
    with io.open(files_tsv, encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            out.setdefault(r["run"], set()).add(r["mate"])
    return out


def coverage(runs, folder, files_tsv):
    """(runs with every file, runs missing something, with what)."""
    have = expected_files(files_tsv) if os.path.exists(files_tsv) else {}
    complete, missing = [], []
    for r in runs:
        mates = have.get(r["run"], set())
        if not mates:
            missing.append((r["run"], "not in the record of the fetch"))
            continue
        absent = [m for m in sorted(mates) if not os.path.exists(os.path.join(folder, "%s_%s.txt" % (r["run"], m)))]
        if absent:
            missing.append((r["run"], "no kept file for mate " + ",".join(absent)))
        else:
            complete.append(r)
    return complete, missing


def tally(runs, folder, files_tsv, alpha, delta):
    have = expected_files(files_tsv)
    rows = []
    for r in runs:
        paths = [os.path.join(folder, "%s_%s.txt" % (r["run"], m)) for m in sorted(have[r["run"]])]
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
        for d, series in sorted(donors.items()):
            _, v = odc.verdicts([(r["date"], r[key]) for r in series])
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


def main(partial):
    runs = load_runs()
    folder = os.path.join(COHORT, "matching")
    files_tsv = os.path.join(COHORT, "files.tsv")
    complete, missing = coverage(runs, folder, files_tsv)
    alpha = orc.seeds_of(orc.reference())
    delta = odc.seeds()
    if missing and not partial:
        print("The count is not made: %d of %d runs lack something." % (len(missing), len(runs)))
        for run, why in missing[:20]:
            print("  %s: %s" % (run, why))
        return 2
    rows = tally(complete, folder, files_tsv, alpha, delta)
    title = "PARTIAL, NOT THE REGISTERED COUNT: %d of %d runs." % (len(rows), len(runs)) if partial and missing else "The count of the whole cohort."
    for line in summary(rows, title):
        print(line)
    for line in survey_check(rows)[0]:
        print(line)
    if not missing:
        out = os.path.join(COHORT, "by_run.tsv")
        with io.open(out, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("\t".join(["run", "donor", "date", "reads", "alpha_any", "alpha_own", "delta_any", "delta_own"]) + "\n")
            for r in sorted(rows, key=lambda r: (r["donor"], r["date"], r["run"])):
                fh.write("\t".join(str(r[k]) for k in ("run", "donor", "date", "reads", "alpha_any", "alpha_own", "delta_any", "delta_own")) + "\n")
        print("wrote reads-cohort/by_run.tsv")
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

    with tempfile.TemporaryDirectory() as d:
        folder = os.path.join(d, "matching")
        os.makedirs(folder)
        # run X1: one fragment of alpha in mate 1; run X2: none; run Y1: one fragment of delta in each mate, and a read that holds one 31-mer of alpha among foreign sequence
        def put(name, reads):
            with io.open(os.path.join(folder, name), "w", encoding="utf-8", newline="\n") as fh:
                for h, s in reads:
                    fh.write("%s\n%s\n--\n" % (h, s))
        put("X1_1.txt", [("@f1/1", a_ref[200:300])])
        put("X1_2.txt", [])
        put("X2_1.txt", [])
        put("X2_2.txt", [])
        put("Y1_1.txt", [("@g1/1", d_seq[100:200]), ("@g2/1", "ACGT" * 8 + a_ref[0:31] + "ACGT" * 8)])
        put("Y1_2.txt", [("@g1/2", d_seq[300:400])])
        files = os.path.join(d, "files.tsv")
        with io.open(files, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("run\tmate\n")
            for r in ("X1", "X2", "Y1"):
                for m in ("1", "2"):
                    fh.write("%s\t%s\n" % (r, m))
        runs = [{"run": "X1", "alias": "M1111C1_MTX", "donor": "1111", "date": "2015-01-01", "reads": 10},
                {"run": "X2", "alias": "M1111C2_MTX", "donor": "1111", "date": "2015-02-01", "reads": 10},
                {"run": "Y1", "alias": "M2222C1_MTX", "donor": "2222", "date": "2015-01-01", "reads": 10}]
        rows = tally(runs, folder, files, alpha, delta)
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
        complete, missing = coverage(runs, folder, files)
        case("with every file present nothing is missing", len(complete) == 3 and not missing)
        os.remove(os.path.join(folder, "Y1_2.txt"))
        complete, missing = coverage(runs, folder, files)
        case("a missing file is named and the run is not counted", len(complete) == 2 and missing == [("Y1", "no kept file for mate 2")])
        complete, missing = coverage(runs + [{"run": "Z9", "alias": "M3333C1", "donor": "3333", "date": "2015-01-01", "reads": 1}], folder, files)
        case("a run the fetch's record does not list is named", ("Z9", "not in the record of the fetch") in missing)
    case("the runs are read from the list held, 762 of them", len(load_runs()) == 762)
    case("the donor is the four digits of the alias", donor_of("C3003C17_MTX") == "3003" and donor_of("nonsense") is None)
    print("Self-test: %d of 10 constructed cases as expected." % (10 - bad))
    return 1 if bad else 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    sys.exit(main("--partial" in sys.argv))
