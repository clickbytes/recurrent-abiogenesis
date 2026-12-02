"""Reads of a second obelisk, the survey's delta, counted in the ten metatranscriptomes of the two donors it
was assembled in.

Section: Section 4.2 and question Q-001 (version 5.119 for the design and what is expected, version 5.120
for the result).

The question: the catalogue made from assemblies (obelisk_catalogue.py, version 5.118) has two first
assemblies of this cluster, on one date in two donors of one site, and nothing held says whether the
samples before them were empty. For the first element both first assemblies that could be checked followed
samples that already held it. This counts the reads.

Inputs
  calibration/obelisks.tsv.gz               the survey's obelisks; the element is its cluster 000005, seven
                                            sequences, and the seeds are the 31-mers of all seven, on both
                                            strands of each circle
  obelisk-appearance/ena_read_run.tsv       reads of each run, donor and date
  obelisk-appearance/reads-delta/files.tsv  size and MD5 of each read file as fetched, beside the archive's
  obelisk-appearance/reads-delta/matching/  every read of each file that holds an exact 31-mer of the
                                            element, kept by obelisk_fetch_count.py --element delta

What is counted, by the rule fixed in version 5.79 for the first element
  a fragment     a pair of reads of which either mate holds an exact 31-mer of the element
  an appearance  a first sample with a fragment, preceded by a sample counted and found to hold none
  A fragment is called the element's own when at least half of the 31-mers of one of its mates are the
  element's. The cluster has a relative in another cluster (version 5.115), and a read of a relative can
  hold one of its 31-mers; the count is given both ways.

What this cannot show
  * whether one date in two donors of one site is a shared batch: no batch is in the tables held;
  * an element below one fragment in a sample. For each empty sample the script gives how many fragments
    the content of the donor's first positive sample would have put there.

    python analysis/obelisk_delta_count.py              the result
    python analysis/obelisk_delta_count.py --self-test  constructed cases, labelled as such
"""
import io
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import obelisk_read_count as orc  # noqa: E402

CLUSTER = "000005"
DATA = os.path.join(HERE, "obelisk-appearance", "reads-delta")

# run, donor, date, what the catalogue of version 5.118 has for it
RUNS = [("SRR5949389", "4016", "2014-11-12", "before the first assembly"),
        ("SRR5949418", "4016", "2014-12-23", "assembled: the first"),
        ("SRR5949451", "4016", "2015-03-17", "between the two assemblies"),
        ("SRR5949345", "4016", "2015-05-12", "between the two assemblies"),
        ("SRR5949244", "4016", "2015-07-29", "assembled: the second"),
        ("SRR5949306", "4022", "2014-11-12", "before the first assembly"),
        ("SRR5949168", "4022", "2014-12-09", "before the first assembly"),
        ("SRR5949419", "4022", "2014-12-23", "assembled: the only one"),
        ("SRR5949183", "4022", "2015-02-04", "after the assembly"),
        ("SRR5949365", "4022", "2015-05-14", "after the assembly")]


def members():
    """The sequences of the element's cluster in the survey's table."""
    import relatedness_calibration as rc
    return [r["sequence"] for r in rc.load_obelisks() if r["species"] == CLUSTER]


def seeds():
    out = set()
    for sequence in members():
        out |= orc.seeds_of(sequence)
    return out


def own(path, seed_set):
    """Fragments of one kept file of which the mate held has at least half of its 31-mers the element's."""
    out = set()
    for header, sequence in orc.kept_reads(path):
        total = max(1, len(sequence) - orc.K + 1)
        if 2 * orc.element_kmers(sequence, seed_set) >= total:
            out.add(orc.fragment(header))
    return out


def verdicts(series):
    """For one donor's samples in order of date, [(date, fragments)]: the first sample with a fragment and
    what stands before it. Returns (index of the first positive or None, 'appearance' / 'present at the
    first sample' / 'never detected')."""
    first = next((i for i, (_, n) in enumerate(series) if n > 0), None)
    if first is None:
        return None, "never detected"
    if first == 0:
        return 0, "present at the first sample"
    return first, "appearance"


def report():
    files = os.path.join(DATA, "files.tsv")
    if not os.path.isfile(files):
        raise SystemExit("nothing has been fetched yet: %s is missing. See the header of this script." % os.path.relpath(files, os.path.dirname(HERE)))
    import obelisk_appearance as oa
    reads = dict((r["run_accession"], int(r["read_count"])) for r in oa.read_tsv(os.path.join(oa.DATA, "ena_read_run.tsv")))
    with io.open(files, encoding="utf-8") as fh:
        rows = [l.rstrip("\n").split("\t") for l in fh if l.strip()]
    head, rows = rows[0], [dict(zip(rows[0], r)) for r in rows[1:]]
    bad = [r for r in rows if r["bytes_fetched"] != r["bytes_archive"] or r["md5_fetched"] != r["md5_archive"]]
    have = sorted((r["run"], r["mate"]) for r in rows)
    one_file = dict((run, "the archive holds one read file for this run") for run in {r["run"] for r in rows}
                    if [m for rr, m in have if rr == run] == ["1"])
    want = sorted((run, mate) for run, _, _, _ in RUNS for mate in (("1",) if run in one_file else ("1", "2")))
    if have != want:
        raise SystemExit("files.tsv and the runs to be counted differ: %s" % sorted(set(have) ^ set(want)))
    seed_set = seeds()
    print("The element: cluster %s of the survey's table, %d sequences, %d seeds of %d nucleotides."
          % (CLUSTER, len(members()), len(seed_set), orc.K))
    print("Read files: %d, of %d runs; size and MD5 as fetched differ from the archive's for %d." % (len(rows), len(RUNS), len(bad)))
    if one_file:
        print("Counted on one read file, because the archive holds one: %s." % ", ".join(sorted(one_file)))
    print()
    print("  run         donor  date        reads      mates kept   fragments  the element's own  content    in the catalogue")
    by_donor = {}
    for run, donor, day, role in RUNS:
        mates, fragments, weakest = orc.count(run, seed_set, DATA, one_file)
        mine = set()
        for mate in ("1", "2"):
            path = os.path.join(DATA, "matching", "%s_%s.txt" % (run, mate))
            if os.path.exists(path):
                mine |= own(path, seed_set)
        content = fragments / float(reads[run])
        by_donor.setdefault(donor, []).append((day, run, fragments, len(mine), reads[run]))
        print("  %s  %s   %s  %-9d  %-11s  %-9d  %-17d  %.2e   %s"
              % (run, donor, day, reads[run], "/".join("-" if m is None else str(m) for m in mates), fragments, len(mine), content, role))
    for label, pick in (("every fragment that holds a 31-mer of the element", 2), ("only the fragments that are the element's own", 3)):
        print("\nBy the rule of version 5.79, counting %s:" % label)
        for donor in sorted(by_donor):
            series = sorted(by_donor[donor])
            first, verdict = verdicts([(s[0], s[pick]) for s in series])
            if first is None:
                print("  donor %s: never detected in %d samples." % (donor, len(series)))
                continue
            day, run, n = series[first][0], series[first][1], series[first][pick]
            line = "  donor %s: first detected %s (%s, %d fragments): %s." % (donor, day, run, n, verdict)
            if first > 0:
                rate = n / float(series[first][4])
                parts = []
                for s in series[:first]:
                    expected = rate * s[4]
                    parts.append("%s: %.1f expected at the content of the first positive, chance of none %.2f" % (s[0], expected, math.exp(-expected)))
                line += " Before it, counted and empty: " + "; ".join(parts) + "."
            print(line)
            later = [s for s in series[first + 1:]]
            print("      after it: %s" % (", ".join("%s %d" % (s[0], s[pick]) for s in later) if later else "no later sample"))
    return 0


def self_test():
    """Constructed series and a constructed file, not data."""
    import tempfile
    ref = "ACGTTGCAAGGCTTAACCGGATATCGCGTTAACCGGTTAAGGCCTTAAGGCCAATTGGCCAATTCCGGAATT" * 3
    seed_set = orc.seeds_of(ref)
    circle = ref + ref
    filler = "G" if circle[45] != "G" else "A"   # a letter the element does not continue with, so that the count is exact
    mine, mixed = circle[10:110], circle[10:45] + filler * 65
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "x_1.txt")
        io.open(path, "w", encoding="utf-8", newline="\n").write("@a/1\n%s\n--\n@b/1\n%s\n" % (mine, mixed))
        kept = own(path, seed_set)
    checks = [("a first detection after an empty sample is an appearance",
               verdicts([("2015-01-01", 0), ("2015-02-01", 3), ("2015-03-01", 0)]) == (1, "appearance")),
              ("a detection in the first sample is not", verdicts([("2015-01-01", 2), ("2015-02-01", 0)]) == (0, "present at the first sample")),
              ("no fragment in any sample is no detection", verdicts([("2015-01-01", 0), ("2015-02-01", 0)]) == (None, "never detected")),
              ("a read wholly of the element is its own, and one that shares five 31-mers with it is not",
               kept == {"a"} and orc.element_kmers(mixed, seed_set) == 5),
              ("the ten runs are five of each donor, in order of date",
               [r[1] for r in RUNS] == ["4016"] * 5 + ["4022"] * 5 and all(RUNS[i][2] < RUNS[i + 1][2] for i in (0, 1, 2, 3, 5, 6, 7, 8)))]
    for label, ok in checks:
        print("  %s  %s" % ("ok  " if ok else "FAIL", label))
    good = sum(1 for _, ok in checks if ok)
    print("Self-test: %d of %d constructed cases as expected." % (good, len(checks)))
    return 0 if good == len(checks) else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(self_test() if "--self-test" in sys.argv else report())
