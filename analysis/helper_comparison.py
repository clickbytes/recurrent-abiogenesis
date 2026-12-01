#!/usr/bin/env python3
"""Compare the satellite RNA of 2009 with the three genomic RNAs of its helper virus, at the thresholds of Q-046.

Question Q-046 asks, as step 2 of the programme (Section 18.1) does, whether any stretch of the satellite deposited as
DQ975201.1 derives from the helper virus, CMV strain Fny. Its thresholds and its prediction were written down on
1 December 2026 before this was run:

  * the query is DQ975201.1 positions 11 to 328 (318 nt), the internal region of Section 23.1, on both strands;
  * the targets are D00356 (RNA 1), D00355 (RNA 2) and D10538 (RNA 3), all strain Fny;
  * local alignment, match +2, mismatch -3, gap opening -5, gap extension -2;
  * a candidate precursor is a local alignment of at least 40 columns at at least 85 percent identity (identical
    columns over all columns, gaps counted). Everything shorter or less identical is reported and not counted;
  * prediction: none.

Two things are computed against each target strand. The best local alignment by score, found by dynamic programming
with affine gaps. And, since the best-scoring alignment need not be the one that reaches the threshold, every ungapped
window of 40 columns with at least 34 identical, which is the threshold without gaps. A candidate is either.

Usage:
    python helper_comparison.py --self-test
    python helper_comparison.py           (reads the FASTA records in ./data)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
QUERY_FILE = "DQ975201.1.fasta"
TARGETS = [("D00356.1", "RNA 1"), ("D00355.1", "RNA 2"), ("D10538.1", "RNA 3")]
QUERY_FROM, QUERY_TO = 11, 328          # 1-based, inclusive
MATCH, MISMATCH, GAP_OPEN, GAP_EXTEND = 2, -3, -5, -2
MIN_COLUMNS, MIN_IDENTITY = 40, 0.85
COMP = str.maketrans("ACGT", "TGCA")


def read_fasta(path):
    with open(path, encoding="utf-8") as fh:
        seq = "".join(l.strip() for l in fh if not l.startswith(">"))
    return seq.upper().replace("U", "T")


def revcomp(s):
    return s.translate(COMP)[::-1]


def local_align(a, b):
    """Best local alignment of a and b by score, affine gaps (Gotoh). Returns (score, columns, identical, a_start, b_start)."""
    n, m = len(a), len(b)
    NEG = -10 ** 9
    H = [[0] * (m + 1) for _ in range(n + 1)]
    E = [[NEG] * (m + 1) for _ in range(n + 1)]     # gap in a (consumes b)
    F = [[NEG] * (m + 1) for _ in range(n + 1)]     # gap in b (consumes a)
    best, bi, bj = 0, 0, 0
    for i in range(1, n + 1):
        ai = a[i - 1]
        Hi, Hp, Ei, Fi, Fp = H[i], H[i - 1], E[i], F[i], F[i - 1]
        for j in range(1, m + 1):
            Ei[j] = max(Ei[j - 1] + GAP_EXTEND, Hi[j - 1] + GAP_OPEN)
            Fi[j] = max(Fp[j] + GAP_EXTEND, Hp[j] + GAP_OPEN)
            h = Hp[j - 1] + (MATCH if ai == b[j - 1] else MISMATCH)
            h = max(h, Ei[j], Fi[j], 0)
            Hi[j] = h
            if h > best:
                best, bi, bj = h, i, j
    # traceback
    i, j, cols, ident = bi, bj, 0, 0
    state = "H"
    while i > 0 and j > 0:
        if state == "H":
            h = H[i][j]
            if h == 0:
                break
            if h == H[i - 1][j - 1] + (MATCH if a[i - 1] == b[j - 1] else MISMATCH):
                cols += 1
                ident += a[i - 1] == b[j - 1]
                i, j = i - 1, j - 1
            elif h == E[i][j]:
                state = "E"
            elif h == F[i][j]:
                state = "F"
            else:
                break
        elif state == "E":
            cols += 1
            if E[i][j] == H[i][j - 1] + GAP_OPEN:
                state = "H"
            j -= 1
        else:
            cols += 1
            if F[i][j] == H[i - 1][j] + GAP_OPEN:
                state = "H"
            i -= 1
    return best, cols, ident, i, j


def ungapped_windows(a, b, width=MIN_COLUMNS, need=34):
    """Every ungapped window of `width` columns with at least `need` identical, as (a_start, b_start, identical)."""
    out = []
    n, m = len(a), len(b)
    for shift in range(-(n - width), m - width + 1):       # b index = a index + shift
        i0, i1 = max(0, -shift), min(n, m - shift)
        if i1 - i0 < width:
            continue
        match = [1 if a[i] == b[i + shift] else 0 for i in range(i0, i1)]
        run = sum(match[:width])
        for k in range(0, len(match) - width + 1):
            if k:
                run += match[k + width - 1] - match[k - 1]
            if run >= need:
                out.append((i0 + k, i0 + k + shift, run))
    return out


def is_candidate(columns, identical):
    return columns >= MIN_COLUMNS and columns and identical / columns >= MIN_IDENTITY


def compare(query, target):
    rows = []
    for strand, q in (("+", query), ("-", revcomp(query))):
        score, cols, ident, qs, ts = local_align(q, target)
        wins = ungapped_windows(q, target)
        rows.append((strand, score, cols, ident, qs, ts, wins))
    return rows


def self_test():
    import random
    random.seed(20261201)
    rnd = lambda n: "".join(random.choice("ACGT") for _ in range(n))
    target = rnd(600)
    plant = target[200:260]                      # 60 nt that occur in the target
    query = rnd(40) + plant + rnd(40)
    score, cols, ident, qs, ts = local_align(query, target)
    covers = qs <= 40 and qs + cols >= 100        # the alignment contains the planted 60
    gapped = plant[:30] + plant[32:]              # two deleted nucleotides inside the match
    score2, cols2, ident2, _, _ = local_align(rnd(30) + gapped + rnd(30), target)
    noise_q, noise_t = rnd(300), rnd(900)
    n_score, n_cols, n_ident, _, _ = local_align(noise_q, noise_t)
    checks = [
        ("synthetic: a planted exact match of 60 is the best alignment, scoring at least 60 x 2, with every column identical", score >= 120 and cols >= 60 and ident == cols and covers),
        ("synthetic: and is a candidate", is_candidate(cols, ident)),
        ("synthetic: a two-nucleotide deletion inside it is bridged, which only the whole alignment scores 109 for", score2 >= 109 and ident2 >= 58),
        ("synthetic: the ungapped screen finds the planted match", any(w[2] == 40 for w in ungapped_windows(query, target))),
        ("synthetic: random sequences share no candidate", not is_candidate(n_cols, n_ident) and not ungapped_windows(noise_q, noise_t)),
        ("synthetic: the reverse complement is its own inverse", revcomp(revcomp(query)) == query),
    ]
    bad = [n for n, ok in checks if not ok]
    for n, ok in checks:
        print("%-4s %s" % ("ok" if ok else "FAIL", n))
    return 1 if bad else 0


def main():
    q_full = read_fasta(os.path.join(HERE, "data", QUERY_FILE))
    query = q_full[QUERY_FROM - 1:QUERY_TO]
    print("Query: %s positions %d to %d, %d nt. Thresholds: local alignment, match %+d, mismatch %+d, gap open %+d, "
          "extend %+d; candidate = at least %d columns at at least %d%% identity, or an ungapped window of %d with at "
          "least 34 identical." % (QUERY_FILE[:-6], QUERY_FROM, QUERY_TO, len(query), MATCH, MISMATCH, GAP_OPEN,
                                   GAP_EXTEND, MIN_COLUMNS, int(MIN_IDENTITY * 100), MIN_COLUMNS))
    candidates = 0
    for acc, name in TARGETS:
        target = read_fasta(os.path.join(HERE, "data", acc + ".fasta"))
        for strand, score, cols, ident, qs, ts, wins in compare(query, target):
            cand = is_candidate(cols, ident) or bool(wins)
            candidates += 1 if cand else 0
            print("%s %-5s (%d nt) query strand %s: best local alignment score %3d, %3d columns, %3d identical (%.1f%%), "
                  "query from %d, target from %d; ungapped windows of 40 with >=34 identical: %d; candidate: %s"
                  % (acc, name, len(target), strand, score, cols, ident, 100.0 * ident / cols if cols else 0.0,
                     qs + 1, ts + 1, len(wins), "YES" if cand else "no"))
    print("\nCandidate precursors in the helper at these thresholds: %d" % candidates)
    return 0


if __name__ == "__main__":
    sys.exit(self_test() if "--self-test" in sys.argv else main())
