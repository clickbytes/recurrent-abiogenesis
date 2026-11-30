#!/usr/bin/env python3
"""Staged matching of RNA fragments against a host genome, for Section 23.2.

Status: the method is here and is testable; the inputs are not. See
`README.md` and Section 23.4. Running this without the inputs performs
the self-test only, which is the point — the logic can be audited today
even though the figure cannot be reproduced.

What the original analysis did, as recorded in the dossier, and what this
implements:

  stage 1  exact full-length match of the fragment in the genome
  stage 2  match allowing at most 1, then 2, then 3 substitutions
  stage 3  for anything still unmatched, allow single-nucleotide
           insertions and deletions within the same budget of 3 operations
  report   counts per stage, plus, for each newly matched fragment,
           whether every difference falls within the first or last five
           nucleotides of the fragment

Whole fragments are used throughout. Ends are never trimmed to improve a
match, which the dossier states explicitly and which this enforces by
never scoring a partial alignment.

Both strands are searched, because a fragment assembled from RNA may
correspond to either strand of the genome.

Usage:
    python retrozyme_matching.py                       # self-test only
    python retrozyme_matching.py FRAGMENTS.fa GENOME.fa
"""

import sys

COMPLEMENT = str.maketrans("ACGTN", "TGCAN")
MAX_OPERATIONS = 3
END_WINDOW = 5


def read_fasta(path):
    """Yield (name, sequence). Uppercased, U mapped to T."""
    name, chunks = None, []
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if line.startswith(">"):
                if name is not None:
                    yield name, "".join(chunks).upper().replace("U", "T")
                name, chunks = line[1:].split()[0], []
            elif line:
                chunks.append(line)
    if name is not None:
        yield name, "".join(chunks).upper().replace("U", "T")


def reverse_complement(seq):
    return seq.translate(COMPLEMENT)[::-1]


def find_with_substitutions(fragment, genome, budget):
    """Leftmost match of the whole fragment with at most `budget` mismatches.

    Returns (offset, [mismatch positions, 1-based in fragment]) or None.
    Exact search is tried first so that stage 1 is a plain substring test.
    """
    n, m = len(fragment), len(genome)
    if n > m:
        return None
    if budget == 0:
        offset = genome.find(fragment)
        return (offset, []) if offset >= 0 else None
    for offset in range(m - n + 1):
        mismatches = []
        for k in range(n):
            if genome[offset + k] != fragment[k]:
                mismatches.append(k + 1)
                if len(mismatches) > budget:
                    break
        else:
            return offset, mismatches
    return None


def find_with_gaps(fragment, genome, budget):
    """Match allowing substitutions and single-nucleotide indels.

    Fitting alignment: the whole fragment must align, the genome window is
    free. Returns (offset, operations) or None. Implemented as a banded
    edit-distance scan, which is adequate at these lengths.
    """
    n, m = len(fragment), len(genome)
    if n > m + budget:
        return None
    best = None
    # A match can start at most `budget` positions before where an exact
    # match would, and end `budget` after.
    for offset in range(max(0, m - n + budget + 1)):
        window = genome[offset:offset + n + budget]
        if not window:
            break
        rows = len(fragment) + 1
        cols = len(window) + 1
        prev = list(range(cols))
        # Free end gaps in the genome window only: the fragment is whole.
        for i in range(1, rows):
            cur = [prev[0] + 1] + [0] * (len(window))
            fi = fragment[i - 1]
            for j in range(1, cols):
                cur[j] = min(
                    prev[j - 1] + (fi != window[j - 1]),
                    prev[j] + 1,
                    cur[j - 1] + 1,
                )
            prev = cur
            if min(prev) > budget:
                break
        else:
            cost = min(prev)
            if cost <= budget and (best is None or cost < best[1]):
                best = (offset, cost)
                if cost == 0:
                    break
    return best


def classify(fragment, genome, genome_rc):
    """Return (stage, detail) for one fragment.

    stage is 'exact', 'sub1', 'sub2', 'sub3', 'indel' or 'unmatched'.
    """
    for budget, label in ((0, "exact"), (1, "sub1"), (2, "sub2"), (3, "sub3")):
        for strand, target in (("+", genome), ("-", genome_rc)):
            hit = find_with_substitutions(fragment, target, budget)
            if hit:
                offset, mismatches = hit
                if budget == 0 or len(mismatches) == budget:
                    return label, {"strand": strand, "offset": offset,
                                   "mismatches": mismatches}
    for strand, target in (("+", genome), ("-", genome_rc)):
        hit = find_with_gaps(fragment, target, MAX_OPERATIONS)
        if hit:
            offset, cost = hit
            return "indel", {"strand": strand, "offset": offset, "cost": cost}
    return "unmatched", {}


def ends_only(mismatches, length):
    """True if every difference lies within END_WINDOW of either end."""
    if not mismatches:
        return True
    return all(p <= END_WINDOW or p > length - END_WINDOW for p in mismatches)


def run(fragments_path, genome_path):
    genome = "".join(seq for _, seq in read_fasta(genome_path))
    genome_rc = reverse_complement(genome)
    order = ["exact", "sub1", "sub2", "sub3", "indel", "unmatched"]
    counts = dict.fromkeys(order, 0)
    terminal, nonterminal, unmatched_names = 0, 0, []

    total = 0
    for name, fragment in read_fasta(fragments_path):
        total += 1
        stage, detail = classify(fragment, genome, genome_rc)
        counts[stage] += 1
        if stage in ("sub1", "sub2", "sub3"):
            if ends_only(detail["mismatches"], len(fragment)):
                terminal += 1
            else:
                nonterminal += 1
        if stage == "unmatched":
            unmatched_names.append(name)

    print("Fragments read: %d" % total)
    labels = {
        "exact": "exact full-length match",
        "sub1": "matched with 1 substitution",
        "sub2": "matched with 2 substitutions",
        "sub3": "matched with 3 substitutions",
        "indel": "matched once indels allowed",
        "unmatched": "no match within 3 operations",
    }
    for key in order:
        print("  %-34s %4d" % (labels[key], counts[key]))
    matched = total - counts["unmatched"]
    if total:
        print("  %-34s %4d  (%.1f%%)" % ("matched in total", matched,
                                         100.0 * matched / total))
    if terminal + nonterminal:
        print("\nOf %d fragments matched with substitutions, %d had every "
              "difference within %d nt of an end."
              % (terminal + nonterminal, terminal, END_WINDOW))
        print("This is a diagnostic, not evidence that the differences are "
              "errors: a position at the end of an assembled contig need not "
              "correspond to the end of a raw read.")
    if unmatched_names:
        print("\nUnmatched: %s" % ", ".join(unmatched_names))
    return counts


def self_test():
    """Verify each stage fires on constructed cases."""
    import random
    random.seed(11)
    genome = "".join(random.choice("ACGT") for _ in range(4000))
    genome_rc = reverse_complement(genome)

    def mutate(seq, positions):
        out = list(seq)
        for p in positions:
            out[p] = {"A": "C", "C": "G", "G": "T", "T": "A"}[out[p]]
        return "".join(out)

    cases = [
        ("exact", genome[500:620]),
        ("sub1", mutate(genome[700:820], [0])),
        ("sub2", mutate(genome[900:1020], [0, 4])),
        ("sub3", mutate(genome[1100:1220], [0, 4, 60])),
        ("indel", genome[1300:1360] + genome[1361:1420]),
        ("unmatched", "".join(random.choice("ACGT") for _ in range(150))),
        ("exact", reverse_complement(genome[1600:1700])),
    ]
    failures = []
    for expected, fragment in cases:
        stage, _ = classify(fragment, genome, genome_rc)
        mark = "ok" if stage == expected else "FAIL"
        if stage != expected:
            failures.append((expected, stage))
        print("  %-10s -> %-10s %s" % (expected, stage, mark))

    assert ends_only([1, 2], 100) and ends_only([99, 100], 100)
    assert not ends_only([50], 100)
    print("  ends_only  -> ok")
    print("\nSelf-test: %s" % ("PASSED" if not failures else "FAILED %s" % failures))
    return not failures


def main():
    if len(sys.argv) == 3:
        run(sys.argv[1], sys.argv[2])
        return
    print(__doc__.strip().split("\n\n")[0])
    print("\nNo inputs given. Running the self-test on constructed data.\n")
    ok = self_test()
    print("""
The inputs this needs, and why they are not here:

  * the 212 fragments. These were contigs assembled from public RNA-seq
    reads in an earlier iteration. The assembly was not kept, and a
    re-assembly with different software or parameters does not return the
    same contig set. So this particular set cannot be recovered, and the
    figure of 202 of 212 cannot be reproduced as a number.
  * a complete host genome, which is public.

What can be re-derived is the conclusion rather than the count: assemble
from the same reads, run this, and report the proportion matched. A
result near 95 percent would support the published reading; a much lower
one would not. Section 23.4 states this distinction.""")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
