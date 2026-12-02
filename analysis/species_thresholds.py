"""Are the boundaries between named viroids in the data, or in the threshold? A sweep and a test for a gap.

Section: question Q-013 (version 5.132 for the design and what is expected, version 5.133 for the result),
and through it Line 13, the catalogue as an instrument.

Input
  calibration/viroids.tsv.gz   the viroid records of the calibration of Q-049 (source and checksum in
                               calibration/README.md): accession, family, name of organism, sequence

What is computed
  1. a sample: up to PER_NAME records of each name of organism, drawn by a seeded rule;
  2. for every pair of the sample, an estimate of how alike the two sequences are, from the words of
     WORD letters they share. Each sequence is read as a circle and on both strands. If a share J of the
     words of two sequences is common to both (common words over all words of either), the likeness is
     taken as (2J / (1 + J)) ** (1 / WORD): the estimate used for comparing genomes by their words. It is
     an estimate, it is not an alignment, and under about 65 in a hundred it cannot tell one value from
     another; the self-test says how far it is from a known answer;
  3. the sweep: at each threshold from 70 to 99 in a hundred, the sample is joined into groups by single
     links (two records are in one group if a chain of pairs at or above the threshold joins them), and
     the groups are counted, with how many names are split over groups and how many groups hold two names;
  4. the gap: for every name with at least MIN_RECORDS records in the sample, the least likeness between
     two of its own records and the greatest likeness between one of its records and a record of another
     name. A name has a gap if the first is above the second.

    python analysis/species_thresholds.py              the result
    python analysis/species_thresholds.py --self-test  constructed sequences, labelled as such
"""
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

WORD = 10
PER_NAME = 30
MIN_RECORDS = 5
SEED = 20261202
THRESHOLDS = (0.70, 0.75, 0.80, 0.85, 0.88, 0.90, 0.92, 0.95, 0.97, 0.99)
COMPLEMENT = {"A": "T", "C": "G", "G": "C", "T": "A"}


def words(sequence, k=WORD):
    """The words of a circular sequence, each taken with its other strand as one."""
    circle = sequence + sequence[:k - 1]
    out = set()
    for i in range(len(sequence)):
        w = circle[i:i + k]
        r = "".join(COMPLEMENT[c] for c in reversed(w))
        out.add(w if w <= r else r)
    return out


def likeness(a, b, k=WORD):
    """The estimate from two sets of words."""
    common = len(a & b)
    if common == 0:
        return 0.0
    j = common / float(len(a) + len(b) - common)
    return (2.0 * j / (1.0 + j)) ** (1.0 / k)


def groups(n, pairs, threshold):
    """Single-link groups of n items from [(i, j, likeness)]: a list giving each item's group."""
    parent = list(range(n))

    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for i, j, s in pairs:
        if s >= threshold:
            parent[root(i)] = root(j)
    return [root(i) for i in range(n)]


def sweep(names, pairs, thresholds=THRESHOLDS):
    """[(threshold, groups, names split over groups, groups holding two names or more)]."""
    out = []
    for t in thresholds:
        g = groups(len(names), pairs, t)
        of_name, of_group = {}, {}
        for i, name in enumerate(names):
            of_name.setdefault(name, set()).add(g[i])
            of_group.setdefault(g[i], set()).add(name)
        out.append((t, len(of_group), sum(1 for v in of_name.values() if len(v) > 1), sum(1 for v in of_group.values() if len(v) > 1)))
    return out


def gaps(names, pairs, least=MIN_RECORDS):
    """{name: (least likeness within the name, greatest likeness to another name)} for names with enough records."""
    count = {}
    for name in names:
        count[name] = count.get(name, 0) + 1
    within, across = {}, {}
    for i, j, s in pairs:
        if names[i] == names[j]:
            within[names[i]] = min(within.get(names[i], 1.0), s)
        else:
            for name in (names[i], names[j]):
                across[name] = max(across.get(name, 0.0), s)
    return dict((name, (within.get(name, 1.0), across.get(name, 0.0))) for name in count if count[name] >= least)


def report():
    import relatedness_calibration as rc
    records = rc.load()
    rng = random.Random(SEED)
    by = {}
    for r in records:
        by.setdefault(r["species"], []).append(r)
    sample = []
    for name in sorted(by):
        rows = by[name]
        sample += rows if len(rows) <= PER_NAME else rng.sample(rows, PER_NAME)
    names = [r["species"] for r in sample]
    sets = [words(r["sequence"]) for r in sample]
    pairs = []
    for i in range(len(sample)):
        a = sets[i]
        for j in range(i + 1, len(sample)):
            pairs.append((i, j, likeness(a, sets[j])))
    print("Records read: %d, of %d names; sampled, at most %d of a name: %d records, %d pairs."
          % (len(records), len(by), PER_NAME, len(sample), len(pairs)))
    print("Likeness is an estimate from shared words of %d letters, not an alignment; under about 0.65 it is not to be read." % WORD)
    print()
    print("How the pairs are spread, by likeness")
    print("  from    to      pairs of one name   pairs of two names")
    edges = [0.0, 0.65, 0.70, 0.75, 0.80, 0.85, 0.88, 0.90, 0.92, 0.95, 0.97, 0.99, 1.0001]
    for lo, hi in zip(edges, edges[1:]):
        same = sum(1 for i, j, s in pairs if lo <= s < hi and names[i] == names[j])
        other = sum(1 for i, j, s in pairs if lo <= s < hi and names[i] != names[j])
        print("  %.2f    %.2f    %-19d %d" % (lo, min(hi, 1.0), same, other))
    print()
    print("The sweep: groups by single links at each threshold")
    print("  threshold   groups   names split over groups   groups holding two names or more")
    table = sweep(names, pairs)
    for t, n, split, mixed in table:
        print("  %.2f        %-8d %-25d %d" % (t, n, split, mixed))
    flat = [(a[0], b[0]) for a, b in zip(table, table[1:]) if abs(b[1] - a[1]) <= 0.10 * a[1]]
    print("Steps of the sweep over which the number of groups changes by a tenth or less: %s"
          % (", ".join("%.2f to %.2f" % f for f in flat) if flat else "none"))
    print()
    g = gaps(names, pairs)
    with_gap = sorted(name for name, (w, a) in g.items() if w > a)
    print("The gap, for the %d names with at least %d records in the sample:" % (len(g), MIN_RECORDS))
    print("  names whose records are all more like one another than any is like a record of another name: %d" % len(with_gap))
    print("  names with a record at 0.90 or more to a record of another name: %d" % sum(1 for w, a in g.values() if a >= 0.90))
    print("  names with two of their own records under 0.90: %d" % sum(1 for w, a in g.values() if w < 0.90))
    print("  names with two of their own records under 0.80: %d" % sum(1 for w, a in g.values() if w < 0.80))
    print()
    print("  name                                           least within   greatest to another name")
    for name in sorted(g):
        w, a = g[name]
        print("  %-46s %.2f           %.2f%s" % (name[:46], w, a, "   gap" if w > a else ""))
    return 0


def self_test():
    """Constructed sequences, not data."""
    rng = random.Random(5)

    def rand(n):
        return "".join(rng.choice("ACGT") for _ in range(n))

    def changed(seq, share):
        out = list(seq)
        for i in rng.sample(range(len(seq)), int(round(share * len(seq)))):
            out[i] = rng.choice([c for c in "ACGT" if c != out[i]])
        return "".join(out)
    base = rand(360)
    est = {}
    for share in (0.03, 0.10, 0.20):
        values = [likeness(words(base), words(changed(base, share))) for _ in range(20)]
        est[share] = sum(values) / len(values)
    turned = base[100:] + base[:100]
    other = "".join(COMPLEMENT[c] for c in reversed(base))
    names = ["a", "a", "b", "b", "c"]
    pairs = [(0, 1, 0.97), (2, 3, 0.96), (0, 2, 0.91), (1, 3, 0.60), (0, 4, 0.50), (1, 4, 0.5), (2, 4, 0.5), (3, 4, 0.5), (0, 3, 0.6), (1, 2, 0.6)]
    checks = [("a sequence changed at 3, 10 and 20 letters in a hundred is estimated within three points of 0.97, 0.90 and 0.80",
               abs(est[0.03] - 0.97) < 0.03 and abs(est[0.10] - 0.90) < 0.03 and abs(est[0.20] - 0.80) < 0.03),
              ("a circle cut at another place, and the other strand, are the same sequence",
               likeness(words(base), words(turned)) == 1.0 and likeness(words(base), words(other)) == 1.0),
              ("two unrelated sequences are far under what can be read", likeness(words(base), words(rand(360))) < 0.65),
              ("at 0.95 two names are two groups and a third record a third; at 0.90 a link joins the two names",
               sweep(names, pairs, (0.95, 0.90)) == [(0.95, 3, 0, 0), (0.90, 2, 0, 1)]),
              ("a name has a gap when its own records are more alike than any is to another name's",
               gaps(names, pairs, 2) == {"a": (0.97, 0.91), "b": (0.96, 0.91)})]
    for label, ok in checks:
        print("  %s  %s" % ("ok  " if ok else "FAIL", label))
    print("  the estimates were %.3f, %.3f and %.3f" % (est[0.03], est[0.10], est[0.20]))
    good = sum(1 for _, ok in checks if ok)
    print("Self-test: %d of %d constructed cases as expected." % (good, len(checks)))
    return 0 if good == len(checks) else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(self_test() if "--self-test" in sys.argv else report())
