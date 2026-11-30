#!/usr/bin/env python3
"""Reproduce the satellite RNA comparison reported in Section 23.1.

Implements the procedure as specified in the dossier, with no tuning:

  * global alignment minimising the total number of substitutions,
    insertions and deletions, at a cost of 1 per nucleotide;
  * ties broken in a fixed order: diagonal, then gap in the reference,
    then gap in Ky;
  * identity = identical columns / all retained columns, gaps included;
  * the internal variant retains the columns corresponding to Ky
    positions 11 to 328, together with any reference insertions falling
    inside that span, so its denominator may exceed 318.

Ky is DQ975201.1, whose first 10 and last 8 positions derive from
primers on the depositors' own statement.

Inputs are the FASTA records in ./data, fetched from NCBI. Nothing here
depends on a prior run: the only inputs are public accessions.

Usage: python satellite_comparison.py
"""

import os
import sys

KY = "DQ975201.1"
REFERENCES = ["M30588.1", "D10037.1", "D10038.1", "Z75876.1"]
LABELS = {
    "M30588.1": "WL / pWLsat47",
    "D10037.1": "metadata give isolate T73",
    "D10038.1": "Y / pUT119GG-S",
    "Z75876.1": "To/1989/20.1",
}
PRIMER_HEAD = 10          # Ky positions 1..10
PRIMER_TAIL = 8           # Ky positions 329..336
INTERNAL = (11, 328)      # inclusive, 1-based, in Ky coordinates

DIAGONAL, GAP_IN_REFERENCE, GAP_IN_KY = range(3)


def read_fasta(path):
    with open(path, encoding="utf-8") as handle:
        seq = "".join(line.strip() for line in handle if not line.startswith(">"))
    return seq.upper().replace("U", "T")


def align(query, reference):
    """Minimum-cost global alignment, unit costs, fixed tie-break order.

    Returns a list of (query_char, reference_char, query_index) columns,
    where query_index is the 1-based Ky position or None for a gap in Ky.
    """
    n, m = len(query), len(reference)
    cost = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        cost[i][0] = i
    for j in range(1, m + 1):
        cost[0][j] = j
    for i in range(1, n + 1):
        qi = query[i - 1]
        row, prev = cost[i], cost[i - 1]
        for j in range(1, m + 1):
            row[j] = min(
                prev[j - 1] + (qi != reference[j - 1]),
                prev[j] + 1,
                row[j - 1] + 1,
            )

    columns = []
    i, j = n, m
    while i > 0 or j > 0:
        here = cost[i][j]
        if (
            i > 0
            and j > 0
            and here == cost[i - 1][j - 1] + (query[i - 1] != reference[j - 1])
        ):
            step = DIAGONAL
        elif i > 0 and here == cost[i - 1][j] + 1:
            step = GAP_IN_REFERENCE
        else:
            step = GAP_IN_KY

        if step == DIAGONAL:
            columns.append((query[i - 1], reference[j - 1], i))
            i, j = i - 1, j - 1
        elif step == GAP_IN_REFERENCE:
            columns.append((query[i - 1], "-", i))
            i -= 1
        else:
            columns.append(("-", reference[j - 1], None))
            j -= 1

    columns.reverse()
    return columns, cost[n][m]


def score(columns, lo=None, hi=None):
    """Identity over retained columns. lo/hi bound Ky positions, inclusive."""
    kept = []
    if lo is None:
        kept = columns
    else:
        # A gap in Ky carries no position; keep it when it lies between two
        # retained Ky positions, which is what "reference insertions inside
        # the region" means.
        last_seen = 0
        pending = []
        for char_q, char_r, pos in columns:
            if pos is None:
                pending.append((char_q, char_r, pos))
                continue
            if lo <= pos <= hi:
                if last_seen >= lo:
                    kept.extend(pending)
                kept.append((char_q, char_r, pos))
            pending = []
            last_seen = pos
    identical = sum(1 for q, r, _ in kept if q == r and q != "-")
    return identical, len(kept)


def describe(columns):
    subs, indels = [], []
    for char_q, char_r, pos in columns:
        if char_q == "-" or char_r == "-":
            indels.append(pos)
        elif char_q != char_r:
            subs.append(pos)
    return subs, indels


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    data = os.path.join(here, "data")
    try:
        ky = read_fasta(os.path.join(data, KY + ".fasta"))
    except FileNotFoundError:
        sys.exit("Missing %s.fasta in %s; fetch the records first." % (KY, data))

    print("Ky = %s, %d nt. Primer-derived: positions 1-%d and %d-%d."
          % (KY, len(ky), PRIMER_HEAD, len(ky) - PRIMER_TAIL + 1, len(ky)))
    print("Internal region: Ky positions %d-%d (%d nt).\n"
          % (INTERNAL[0], INTERNAL[1], INTERNAL[1] - INTERNAL[0] + 1))

    header = "%-12s %-28s %6s %7s %18s %18s"
    print(header % ("Record", "Label", "Length", "Edits", "Identity, full", "Identity, internal"))
    print("-" * 95)

    results = {}
    for accession in REFERENCES:
        path = os.path.join(data, accession + ".fasta")
        if not os.path.exists(path):
            print("%-12s MISSING" % accession)
            continue
        reference = read_fasta(path)
        columns, edits = align(ky, reference)
        full_hit, full_all = score(columns)
        inner_hit, inner_all = score(columns, *INTERNAL)
        subs, indels = describe(columns)
        results[accession] = {
            "length": len(reference),
            "edits": edits,
            "full": (full_hit, full_all, 100.0 * full_hit / full_all),
            "internal": (inner_hit, inner_all, 100.0 * inner_hit / inner_all),
            "substitutions": subs,
            "indels": indels,
        }
        print(header % (
            accession,
            LABELS.get(accession, ""),
            len(reference),
            edits,
            "%d/%d = %.2f%%" % (full_hit, full_all, 100.0 * full_hit / full_all),
            "%d/%d = %.2f%%" % (inner_hit, inner_all, 100.0 * inner_hit / inner_all),
        ))

    nearest = min(results, key=lambda a: results[a]["edits"]) if results else None
    if nearest:
        detail = results[nearest]
        print("\nNearest record: %s (%s)" % (nearest, LABELS.get(nearest, "")))
        print("  substitutions: %d, at Ky positions %s"
              % (len(detail["substitutions"]), detail["substitutions"]))
        print("  indel columns: %d, at Ky positions %s"
              % (len(detail["indels"]), detail["indels"]))
        print("  total edits:   %d" % detail["edits"])

    print("\nReported in Section 23.1, for comparison:")
    print("  M30588.1  96.43%% full, 96.23%% internal, 11 substitutions + 1 indel")
    print("  D10037.1  96.13%% full, 95.91%% internal")
    print("  D10038.1  82.97%% full, 82.10%% internal")
    print("  Z75876.1  95.58%% full, 95.33%% internal")


if __name__ == "__main__":
    main()
