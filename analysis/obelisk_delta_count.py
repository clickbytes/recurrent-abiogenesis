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

Added in version 5.123, for the question of whether the appearance is an artefact of preparation: the
cohort's metadata table names, for each metatranscriptome, the order it was processed under and the date
the sample was received.

  obelisk-appearance/reads-delta/batch.tsv        five columns of that table, every metatranscriptome
  obelisk-appearance/reads-delta/neighbours.tsv   the other donors' samples received on the same date under
                                                  the same order as the sample of the appearance

    python analysis/obelisk_delta_count.py --batch                 what the table says of the ten runs; writes neighbours.tsv
    python analysis/obelisk_delta_count.py --reduce-batch FILE.csv write batch.tsv from the cohort's metadata table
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


BATCH = os.path.join(DATA, "batch.tsv")
NEIGHBOURS = os.path.join(DATA, "neighbours.tsv")
BATCH_COLUMNS = ("site_sub_coll", "Participant ID", "External ID", "date_of_receipt", "PDO Number")
THE_APPEARANCE = "SRR5949419"   # donor 4022, 23 December 2014
ITS_PAIR = "SRR5949418"         # donor 4016, the same date
MOST = 12                       # at most this many neighbours are fetched, drawn by a seeded rule if there are more
SEED = 20261202


def reduce_batch(csv_path):
    """Write batch.tsv from the cohort's metadata table: for every metatranscriptome, the sample, the
    participant, the laboratory's identifier, the date the sample was received and the number of the order
    it was processed under."""
    import csv
    with io.open(csv_path, encoding="utf-8", errors="replace", newline="") as fh:
        rows = list(csv.reader(fh))
    head = rows[0]
    at = [head.index(c) for c in BATCH_COLUMNS]
    kind = head.index("data_type")
    out = sorted(tuple(r[i].strip() for i in at) for r in rows[1:] if r[kind] == "metatranscriptomics")
    io.open(BATCH, "w", encoding="utf-8", newline="\n").write(
        "\t".join(BATCH_COLUMNS) + "\n" + "\n".join("\t".join(r) for r in out) + "\n")
    print("wrote %d rows to %s" % (len(out), os.path.relpath(BATCH, os.path.dirname(HERE))))
    return 0


def batches():
    """{run: (order, date received, donor, date collected)} for the cohort's metatranscriptomes, and the runs
    the metadata table has no row for. A run's sample is its alias without the suffix _MTX."""
    import obelisk_appearance as oa
    with io.open(BATCH, encoding="utf-8") as fh:
        rows = [l.rstrip("\n").split("\t") for l in fh if l.strip()]
    by_sample = {}
    for r in rows[1:]:
        by_sample.setdefault(r[0], set()).add((r[4], r[3]))
    out, missing = {}, []
    for r in oa.read_tsv(os.path.join(oa.DATA, "ena_read_run.tsv")):
        if r["library_source"] != "METATRANSCRIPTOMIC":
            continue
        sample = r["sample_alias"].split("_")[0]
        found = by_sample.get(sample, set())
        if len(found) != 1:
            missing.append(r["run_accession"])
            continue
        order, received = list(found)[0]
        out[r["run_accession"]] = (order, received, oa.donor_of(r["sample_alias"]), r["collection_date"])
    return out, missing


def neighbours_of(table, run, exclude_donors):
    """The other runs processed under the same order and received on the same date as `run`, of other donors."""
    key = table[run][:2]
    return sorted(r for r, v in table.items() if v[:2] == key and v[2] not in exclude_donors and r != run)


def batch_report():
    """What the cohort's metadata says of the preparation of the ten runs, and which other samples were
    received on the same date under the same order as the sample of the appearance. Writes neighbours.tsv."""
    import random
    if not os.path.isfile(BATCH):
        raise SystemExit("%s is missing; make it with --reduce-batch METADATA.csv" % os.path.relpath(BATCH, os.path.dirname(HERE)))
    table, missing = batches()
    orders = {}
    for run, v in table.items():
        orders[v[0]] = orders.get(v[0], 0) + 1
    print("Metatranscriptomes of the cohort with one row in the metadata table: %d; without, or with two that differ: %d."
          % (len(table), len(missing)))
    print("Orders they were processed under: %d, holding %s samples." % (len(orders), ", ".join(str(n) for n in sorted(orders.values()))))
    print("\n  run         donor  collected   received    order")
    for run, donor, day, role in RUNS:
        v = table.get(run)
        print("  %s  %s   %s  %-10s  %-12s %s" % (run, donor, day, v[1] if v else "?", v[0] if v else "?", role))
    a, b = table.get(THE_APPEARANCE), table.get(ITS_PAIR)
    if a is None or b is None:
        raise SystemExit("the metadata table has no single row for one of the two samples of the shared date")
    print("\nThe two samples of 23 December 2014: the same order %s, the same date of receipt %s."
          % ("yes" if a[0] == b[0] else "NO", "yes" if a[1] == b[1] else "NO"))
    first = dict((r[0], table.get(r[0])) for r in RUNS if r[2] == "2014-11-12")
    pair = list(first.values())
    if len(pair) == 2 and None not in pair:
        print("The two samples of 12 November 2014: the same order %s, the same date of receipt %s."
              % ("yes" if pair[0][0] == pair[1][0] else "NO", "yes" if pair[0][1] == pair[1][1] else "NO"))
    near = neighbours_of(table, THE_APPEARANCE, {"4016", "4022"})
    print("Other donors' samples received on that date under that order: %d." % len(near))
    chosen = near if len(near) <= MOST else sorted(random.Random(SEED).sample(near, MOST))
    if len(near) > MOST:
        print("More than %d, so %d are drawn by a seeded rule." % (MOST, MOST))
    # The second design, of version 5.124, made when the first turned out to have nothing to count: the
    # other donors' samples received on that date under any other order.
    by_date = same_date_of(table, THE_APPEARANCE, {"4016", "4022"}, near)
    print("Other donors' samples received on that date under another order: %d (the second design, of version 5.124)." % len(by_date))
    chosen2 = by_date if len(by_date) <= MOST else sorted(random.Random(SEED).sample(by_date, MOST))
    if len(by_date) > MOST:
        print("More than %d, so %d are drawn by a seeded rule." % (MOST, MOST))
    listed = [(r, "the same order and date") for r in chosen] + [(r, "the same date, another order") for r in chosen2]
    io.open(NEIGHBOURS, "w", encoding="utf-8", newline="\n").write(
        "run\tdonor\tcollected\treceived\torder\tshared\n"
        + "".join("%s\t%s\t%s\t%s\t%s\t%s\n" % (r, table[r][2], table[r][3], table[r][1], table[r][0], why) for r, why in listed))
    for r, why in listed:
        print("  %s  donor %s  collected %s  order %s  %s" % (r, table[r][2], table[r][3], table[r][0], why))
    return 0


def dissimilarity(a, b):
    """Bray and Curtis's dissimilarity of two samples given as {species: share}: 0 the same, 1 nothing shared."""
    total = sum(a.values()) + sum(b.values())
    if total == 0:
        return 1.0
    return 1.0 - 2.0 * sum(min(a[s], b[s]) for s in a if s in b) / total


def identity_report():
    """Added after the count of version 5.125 was seen: is the stool sample of the appearance the donor's own?
    The cohort's table of organisms per metagenome (obelisk-appearance/host/) is asked how unlike the
    metagenome of that sample is to the donor's other metagenomes and to those of the other donor. It can
    show a swap of stool samples, or a gross mixing of two; it says nothing of the RNA library."""
    import obelisk_cooccurrence as oc
    table, columns = oc.read_profiles()
    pairs = oc.read_pairs()
    by_sample = {}
    for species, row in table.items():
        for column, value in row.items():
            by_sample.setdefault(column, {})[species] = value

    def of(donor):
        out = {}
        for sample, ids in pairs.items():
            if sample.startswith("H" + donor + "C"):
                held = [i for i in ids if i in by_sample]
                if len(held) == 1:
                    out[sample] = by_sample[held[0]]
        return out
    mine, other = of("4022"), of("4016")
    target = "H4022C5"
    if target not in mine:
        raise SystemExit("the table of organisms has no metagenome for the sample %s" % target)
    rest = dict((k, v) for k, v in mine.items() if k != target)

    def middle(values):
        values = sorted(values)
        return values[len(values) // 2] if len(values) % 2 else (values[len(values) // 2 - 1] + values[len(values) // 2]) / 2.0
    to_own = [dissimilarity(mine[target], v) for v in rest.values()]
    to_other = [dissimilarity(mine[target], v) for v in other.values()]
    among = [dissimilarity(rest[a], rest[b]) for a in sorted(rest) for b in sorted(rest) if a < b]
    across = [dissimilarity(a, b) for a in rest.values() for b in other.values()]
    print("The metagenome of donor 4022's sample of 23 December 2014 (%s), by the cohort's table of organisms," % target)
    print("%d species in it; donor 4022's other metagenomes in the table: %d; donor 4016's: %d." % (len(mine[target]), len(rest), len(other)))
    print("Dissimilarity, 0 the same and 1 nothing shared, median and range:")
    for label, values in (("that sample to donor 4022's other samples", to_own), ("donor 4022's other samples to one another", among),
                          ("that sample to donor 4016's samples", to_other), ("donor 4022's other samples to donor 4016's", across)):
        print("  %-45s %.2f (%.2f to %.2f), %d pairs" % (label, middle(values), min(values), max(values), len(values)))
    same_day = "H4016C9"
    if same_day in other:
        print("  that sample to donor 4016's sample of the same date: %.2f" % dissimilarity(mine[target], other[same_day]))
    return 0


def same_date_of(table, run, exclude_donors, not_these):
    """The other donors' runs received on the same date as `run`, whatever their order, leaving out `not_these`."""
    day = table[run][1]
    return sorted(r for r, v in table.items() if v[1] == day and v[2] not in exclude_donors and r != run and r not in not_these)


def neighbours():
    """[(run, donor, date collected, what it shares with the sample of the appearance)] from neighbours.tsv,
    or nothing if the file is not there."""
    if not os.path.isfile(NEIGHBOURS):
        return []
    with io.open(NEIGHBOURS, encoding="utf-8") as fh:
        rows = [l.rstrip("\n").split("\t") for l in fh if l.strip()]
    return [(r[0], r[1], r[2], r[5] if len(r) > 5 else "the same order and date") for r in rows[1:]]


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
    near = neighbours()
    counted_near = [n for n in near if any(run == n[0] for run, _ in have)]
    want = sorted((run, mate) for run in [r[0] for r in RUNS] + [n[0] for n in counted_near]
                  for mate in (("1",) if run in one_file else ("1", "2")))
    if have != want:
        raise SystemExit("files.tsv and the runs to be counted differ: %s" % sorted(set(have) ^ set(want)))
    seed_set = seeds()
    print("The element: cluster %s of the survey's table, %d sequences, %d seeds of %d nucleotides."
          % (CLUSTER, len(members()), len(seed_set), orc.K))
    print("Read files: %d, of %d runs; size and MD5 as fetched differ from the archive's for %d."
          % (len(rows), len({r["run"] for r in rows}), len(bad)))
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
    if near:
        print("\nOther donors' samples received on the same date as the sample of the appearance")
        print("(neighbours.tsv, written by --batch): %d named, %d counted." % (len(near), len(counted_near)))
        print("  run         donor  collected   reads      mates kept   fragments  the element's own  shares")
        for run, donor, day, why in counted_near:
            mates, fragments, weakest = orc.count(run, seed_set, DATA, one_file)
            mine = set()
            for mate in ("1", "2"):
                path = os.path.join(DATA, "matching", "%s_%s.txt" % (run, mate))
                if os.path.exists(path):
                    mine |= own(path, seed_set)
            print("  %s  %s   %s  %-9d  %-11s  %-9d  %-17d  %s"
                  % (run, donor, day, reads[run], "/".join("-" if m is None else str(m) for m in mates), fragments, len(mine), why))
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
              ("the neighbours of a sample are the other donors' samples of the same order and date of receipt",
               neighbours_of({"a": ("P1", "d1", "1", "x"), "b": ("P1", "d1", "2", "x"), "c": ("P1", "d2", "3", "x"),
                              "d": ("P2", "d1", "4", "x"), "e": ("P1", "d1", "1", "y"), "f": ("P1", "d1", "5", "x")}, "a", {"1"}) == ["b", "f"]),
              ("and by date alone they are the other donors' samples of that date under any order, less those already named",
               same_date_of({"a": ("P1", "d1", "1", "x"), "b": ("P1", "d1", "2", "x"), "c": ("P1", "d2", "3", "x"),
                             "d": ("P2", "d1", "4", "x"), "e": ("P1", "d1", "1", "y"), "f": ("P1", "d1", "5", "x")}, "a", {"1"}, ["b", "f"]) == ["d"]),
              ("two samples with the same organisms in the same shares are not unlike, and two with none in common wholly so",
               dissimilarity({"a": 60.0, "b": 40.0}, {"a": 60.0, "b": 40.0}) == 0.0 and dissimilarity({"a": 100.0}, {"b": 100.0}) == 1.0
               and abs(dissimilarity({"a": 50.0, "b": 50.0}, {"a": 50.0, "c": 50.0}) - 0.5) < 1e-9),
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
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    if "--reduce-batch" in sys.argv:
        sys.exit(reduce_batch(sys.argv[sys.argv.index("--reduce-batch") + 1]))
    if "--batch" in sys.argv:
        sys.exit(batch_report())
    if "--identity" in sys.argv:
        sys.exit(identity_report())
    sys.exit(report())
