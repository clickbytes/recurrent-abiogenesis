#!/usr/bin/env python3
"""Where the single own fragments of Obelisk-alpha's first detections fall, and whether each is alpha's own (T-0313).

The whole-cohort count calls twelve of fifteen first detections of alpha single-fragment. Whether a single fragment is
a true relative of alpha, and not a fragment of another element that shares a 31-mer, was not read; this prints, for
each of them, both mates of the fragment aligned to the 1,167-nucleotide reference by their first exact 31-mer: the
position, the strand, and the mismatches over the whole mate. A first detection is a donor's first run with an own
fragment, preceded by at least one counted run with none (obelisk_cohort_count.py's rule, in its by_run.tsv).

    python analysis/obelisk_single_fragments.py [--reads DIR]    DIR holds by_run.tsv and matching/ (default: the
                                                                  committed analysis/obelisk-appearance/reads-cohort)

Input: the kept reads of the first-detection runs. A run whose file is absent is named and not counted; the committed
folder holds only some of them, the complete set is in the checkout of integration/unify-research. Positions are on
the reference as stored, 0-based, and a mate on the minus strand is given by the position of its reverse complement.
Mismatches are counted on the ungapped alignment at the offset the first exact 31-mer implies, so an insertion or a
deletion would show as many; none was looked for. This is a reading of twelve fragments and tests nothing.
"""
import argparse
import collections
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import obelisk_read_count as orc  # noqa: E402

DEFAULT = os.path.join(HERE, "obelisk-appearance", "reads-cohort")


def first_detections(rows):
    """[(donor, row)] for the donors whose first run with an own fragment follows a run with none."""
    by = collections.defaultdict(list)
    for r in rows:
        by[r["donor"]].append(r)
    out = []
    for donor in sorted(by):
        runs = sorted(by[donor], key=lambda r: r["date"])
        for i, r in enumerate(runs):
            if int(r["alpha_own"]) > 0:
                if i > 0 and all(int(x["alpha_own"]) == 0 for x in runs[:i]):
                    out.append((donor, r))
                break
    return out


def align(read, ref):
    """(strand, position, mismatches) from the first exact 31-mer of the read on the circle, or None."""
    circle = ref + ref[:len(read)]
    for strand, q in (("+", read), ("-", orc.reverse_complement(read))):
        for i in range(len(q) - orc.K + 1):
            j = circle.find(q[i:i + orc.K])
            if j >= 0:
                start = (j - i) % len(ref)
                seg = (ref + ref + ref)[start:start + len(q)]
                return strand, start, sum(1 for a, b in zip(q, seg) if a != b)
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reads", default=DEFAULT)
    args = ap.parse_args()
    with open(os.path.join(args.reads, "by_run.tsv"), encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    ref = orc.reference()
    firsts = first_detections(rows)
    single = [(d, r) for d, r in firsts if int(r["alpha_own"]) == 1]
    print("Folder read: %s" % os.path.relpath(args.reads, os.path.dirname(HERE)).replace(os.sep, "/"))
    print("%d first detections of alpha, %d of them on one own fragment. Element length %d." % (len(firsts), len(single), len(ref)))
    seeds = orc.seeds_of(ref)
    print("donor  run         date        mate strand  pos  mismatches/length   (own fragments only; others counted below)")
    starts = []
    other = 0
    for donor, r in single:
        path = os.path.join(args.reads, "matching", "%s_1.txt" % r["run"])
        if not os.path.exists(path):
            print("%-6s %-11s %s  file absent, not counted" % (donor, r["run"], r["date"]))
            continue
        frags = collections.OrderedDict()
        for header, seq in orc.kept_reads(path):
            frags.setdefault(orc.fragment(header), []).append((header, seq))
        for name, mates in frags.items():
            own = any(2 * orc.element_kmers(q, seeds) >= max(1, len(q) - orc.K + 1) for _, q in mates)
            if not own:
                other += 1
                continue
            for header, seq in mates:
                a = align(seq, ref)
                mate = header[-1]
                if a is None:
                    print("%-6s %-11s %s  /%s   no exact 31-mer of alpha on either strand" % (donor, r["run"], r["date"], mate))
                    continue
                print("%-6s %-11s %s  /%s   %s  %4d  %d/%d" % (donor, r["run"], r["date"], mate, a[0], a[1], a[2], len(seq)))
                if mate == "1":
                    starts.append(a[1])
    print("Fragments in those runs' kept files that hold a 31-mer of alpha and are not its own: %d" % other)
    if starts:
        starts.sort()
        print("Positions of mate 1 on the element, in order: %s" % ", ".join(str(s) for s in starts))


if __name__ == "__main__":
    main()
