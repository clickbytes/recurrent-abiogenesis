#!/usr/bin/env python3
"""The sweep of species_thresholds.py over the viroid-like circular RNAs of lee2023 (question Q-013, second step).

The design and the expectations were committed in version 5.173 before this program was run on the table;
this is the computation. Read that section of questions/Q-013.md first.

Input: supp/S1.tsv of the Zenodo record doi 10.5281/zenodo.6859104 (Lee and colleagues, "A vast world of
viroid-like circular RNAs revealed by mining metatranscriptomes"; licence Creative Commons Attribution 4.0),
the first supplementary table of the article: one row for each circular RNA, with its sequence, its source
and the cluster at 90 percent identity that the authors assigned it. The rows whose source is `img` are the
11,378 viroid-like circular RNAs of the metatranscriptomes; the rest are reference sets and are not used.

What is computed. The words of ten letters of each sequence, read as a circle and on both strands, as in
species_thresholds.py, of which the estimate of how alike two sequences are is imported unchanged. Pairs are
found through an index from words to the records that hold them, a word held by more than POSTING_CAP records
being left out of the index, so that the pairs of a very large group are found through its other words.
  1. the sweep: at each threshold of species_thresholds.THRESHOLDS the records are joined into groups by
     single links and the groups are counted, with how many of the authors' clusters are split over groups
     and how many groups hold records of two clusters or more;
  2. the authors' clusters, for the ones with at least MIN_RECORDS records: from a sample of at most
     PER_CLUSTER records of each, the least likeness between two of its own records, a pair that shares no
     word counting as nought, and the greatest likeness of any of its records to a record of another cluster
     among all the records. A cluster has a gap if the first is above the second.

    python analysis/species_thresholds_survey.py S1.tsv     the result
    python analysis/species_thresholds_survey.py --self-test   constructed sequences, labelled as such
"""
import io
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import species_thresholds as st  # noqa: E402

POSTING_CAP = 400
FLOOR = 0.70            # pairs below this are not kept: under about 0.65 the estimate cannot tell values apart
PER_CLUSTER = 30
MIN_RECORDS = 5
SEED = 20261202


def load(path):
    """[(id, cluster, sequence)] for the rows of source img, with U read as T."""
    rows = []
    with io.open(path, encoding="utf-8", errors="replace") as fh:
        head = fh.readline().rstrip("\n").split("\t")
        ix = dict((h, i) for i, h in enumerate(head))
        for need in ("vdsearch_id", "source", "seq", "ani90_cluster"):
            if need not in ix:
                raise SystemExit("the table has no column " + need)
        for line in fh:
            r = line.rstrip("\n").split("\t")
            if len(r) <= ix["ani90_cluster"] or r[ix["source"]] != "img":
                continue
            seq = r[ix["seq"]].upper().replace("U", "T")
            if seq and set(seq) <= set("ACGT"):
                rows.append((r[ix["vdsearch_id"]], r[ix["ani90_cluster"]], seq))
    return rows


def candidate_pairs(wordsets, cap=POSTING_CAP, floor=FLOOR):
    """[(i, j, likeness)] for the pairs that share a word and are alike at `floor` or more. Words held by more than `cap` records are not indexed.
    Returns the pairs and the number of words left out of the index."""
    index = {}
    for i, ws in enumerate(wordsets):
        for w in ws:
            index.setdefault(w, []).append(i)
    left_out = 0
    shared = {}
    for w, post in index.items():
        if len(post) > cap:
            left_out += 1
            continue
        for a in range(len(post)):
            for b in range(a + 1, len(post)):
                key = (post[a], post[b])
                shared[key] = shared.get(key, 0) + 1
    pairs = []
    for (i, j), c in shared.items():
        j_ = c / float(len(wordsets[i]) + len(wordsets[j]) - c)
        s = (2.0 * j_ / (1.0 + j_)) ** (1.0 / st.WORD)
        if s >= floor:
            pairs.append((i, j, s))
    return pairs, left_out


def cluster_gaps(clusters, wordsets, pairs, rng, per=PER_CLUSTER, least=MIN_RECORDS):
    """{cluster: (least likeness within, greatest likeness to another cluster, size)} for clusters with enough records."""
    members = {}
    for i, c in enumerate(clusters):
        members.setdefault(c, []).append(i)
    across = {}
    for i, j, s in pairs:
        if clusters[i] != clusters[j]:
            for c in (clusters[i], clusters[j]):
                across[c] = max(across.get(c, 0.0), s)
    out = {}
    for c, idx in members.items():
        if len(idx) < least:
            continue
        sample = idx if len(idx) <= per else sorted(rng.sample(idx, per))
        within = 1.0
        for a in range(len(sample)):
            for b in range(a + 1, len(sample)):
                within = min(within, st.likeness(wordsets[sample[a]], wordsets[sample[b]]))
        out[c] = (within, across.get(c, 0.0), len(idx))
    return out


def report(path):
    rows = load(path)
    ids = [r[0] for r in rows]
    clusters = [r[1] for r in rows]
    wordsets = [st.words(r[2]) for r in rows]
    print("Rows of source img read: %d; distinct clusters of the authors at 90 percent: %d" % (len(rows), len(set(clusters))))
    pairs, left_out = candidate_pairs(wordsets)
    print("Pairs alike at %.2f or more: %d; words held by more than %d records, left out of the index: %d" % (FLOOR, len(pairs), POSTING_CAP, left_out))
    print()
    print("Threshold  groups by single links  clusters of the authors split over groups  groups holding records of two clusters or more")
    n = len(rows)
    sweep = []
    for t in st.THRESHOLDS:
        g = st.groups(n, pairs, t)
        of_cluster, of_group = {}, {}
        for i, c in enumerate(clusters):
            of_cluster.setdefault(c, set()).add(g[i])
            of_group.setdefault(g[i], set()).add(c)
        sweep.append((t, len(of_group), sum(1 for v in of_cluster.values() if len(v) > 1), sum(1 for v in of_group.values() if len(v) > 1)))
        print("  %.2f      %7d                %7d                                    %7d" % sweep[-1])
    print()
    rng = random.Random(SEED)
    gp = cluster_gaps(clusters, wordsets, pairs, rng)
    k = len(gp)
    has_gap = sum(1 for w, a, _ in gp.values() if w > a)
    joined90 = sum(1 for w, a, _ in gp.values() if a >= 0.90)
    split90 = sum(1 for w, a, _ in gp.values() if w < 0.90)
    print("Clusters of the authors with %d records or more: %d" % (MIN_RECORDS, k))
    print("  with a gap (least within above greatest across): %d" % has_gap)
    print("  with a record as like a record of another cluster as 0.90 or more: %d" % joined90)
    print("  with two of their own records under 0.90 (in the sample of at most %d): %d" % (PER_CLUSTER, split90))
    steps = []
    for (t0, g0, _, _), (t1, g1, _, _) in zip(sweep, sweep[1:]):
        if 0.75 <= t0 and t1 <= 0.97:
            steps.append((t0, t1, g0, g1, abs(g1 - g0) / float(g0) if g0 else 0.0))
    print()
    print("Steps of the sweep between 0.75 and 0.97, with the change in the number of groups:")
    for t0, t1, g0, g1, ch in steps:
        print("  %.2f to %.2f: %d to %d, %.1f percent%s" % (t0, t1, g0, g1, ch * 100, "   within a tenth" if ch <= 0.10 else ""))
    print("Groups at 0.90 by single links: %d; clusters of the authors among the same records: %d" % (dict((t, g) for t, g, _, _ in sweep)[0.90], len(set(clusters))))
    return 0


def self_test():
    rng = random.Random(5)
    base = "".join(rng.choice("ACGT") for _ in range(300))

    def mutate(s, rate):
        out = list(s)
        for i in range(len(out)):
            if rng.random() < rate:
                out[i] = rng.choice([c for c in "ACGT" if c != out[i]])
        return "".join(out)

    other = "".join(rng.choice("ACGT") for _ in range(300))
    seqs = [base, mutate(base, 0.05), mutate(base, 0.15), other, mutate(other, 0.02)]
    ws = [st.words(s) for s in seqs]
    pairs, _ = candidate_pairs(ws)
    got = dict(((i, j), s) for i, j, s in pairs)
    bad = 0

    def case(name, good, detail=""):
        nonlocal bad
        print("  %s %s %s" % ("ok  " if good else "FAIL", name, detail))
        bad += not good

    case("a sequence changed at 5 in a hundred is found at about 0.95", (0, 1) in got and abs(got[(0, 1)] - 0.95) < 0.04, "(%.3f)" % got.get((0, 1), 0.0))
    case("one changed at 15 in a hundred is found at about 0.85", (0, 2) in got and abs(got[(0, 2)] - 0.85) < 0.06, "(%.3f)" % got.get((0, 2), 0.0))
    case("two unrelated sequences are not paired", not any(i in (0, 1, 2) and j in (3, 4) for i, j, _ in pairs))
    _, left = candidate_pairs(ws, cap=1)
    case("a word held by more than the cap is left out of the index", left > 0, "(%d words)" % left)
    pairs2, _ = candidate_pairs(ws, cap=1)
    case("and then the pairs that need it are not found, which is the cost of the cap", len(pairs2) < len(pairs), "(%d against %d)" % (len(pairs2), len(pairs)))
    gp = cluster_gaps(["a", "a", "a", "a", "a", "b"], ws + [st.words(mutate(base, 0.5))], pairs, random.Random(1), least=5)
    case("a pair that shares no word counts as nought within a cluster", "a" in gp and gp["a"][0] < 0.65, "(%s)" % str(gp.get("a")))
    print("Self-test: %d of 6 constructed cases as expected." % (6 - bad))
    return 1 if bad else 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        raise SystemExit(__doc__)
    sys.exit(report(args[0]))
