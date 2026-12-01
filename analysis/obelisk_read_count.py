#!/usr/bin/env python3
"""Reads of Obelisk-alpha counted in four runs, against the survey's table.

Question Q-001. The appearance count of analysis/obelisk_appearance.py rests on
a 0 in the survey's per-sample table being an absence, and version 5.17 showed
that one such 0 was not. This counts the reads themselves in the two runs the
two first detections rest on, and in the two positive runs that follow them as
the control. A second test, in version 5.20, counts them in the three runs the
remaining return and the losses rest on.

Inputs, under analysis/obelisk-appearance/reads/, with sources and checksums
in that directory's README:

  alpha_sanguinis.fa   the deposit's reference file; the record used is the
                       full nucleotide sequence of Obelisk-alpha, 1167 nt
  files.tsv            run, mate, bytes and MD5 of each read file as fetched,
                       beside the archive's own bytes and MD5
  matching/RUN_M.txt   every read of that file whose sequence holds an exact
                       31-mer of the element, with its header line, as
                       extracted by the command in the README

What is computed here, from those bytes alone: each kept read is checked again
against the reference (how many of its 31-mers are the element's), and the
kept reads are counted per run as mates and as pairs. A pair is one fragment;
it counts if either mate matches.

What this cannot check: that the extraction kept every matching read. That
step ran outside this script, on files too large to commit; its command and
the checksums of what it read are recorded so that it can be repeated.

    python analysis/obelisk_read_count.py              the result
    python analysis/obelisk_read_count.py --self-test  synthetic cases, labelled as such
"""

import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "obelisk-appearance", "reads")
K = 31
COMPLEMENT = {"A": "T", "C": "G", "G": "C", "T": "A", "N": "N"}

# run, donor, role, reads the survey's table implies (content x archive reads)
RUNS = [("SRR5949120", "2071", "positive, the control", 49),
        ("SRR5949435", "3034", "positive, the control", 13),
        ("SRR5949222", "2071", "the earlier sample, 0 in the table", 0),
        ("SRR5949148", "3034", "the earlier sample, 0 in the table", 0),
        # the second test, version 5.20: the zeros the return and the losses rest on
        ("SRR5949284", "2025", "0 in the table; loss and the return", 0),
        ("SRR5949586", "2071", "0 in the table; a loss", 0),
        ("SRR5950377", "3034", "0 in the table; a loss", 0)]


def reverse_complement(s):
    return "".join(COMPLEMENT[c] for c in reversed(s))


def seeds_of(sequence):
    """Every 31-mer of a circular sequence, on both strands."""
    circle = sequence + sequence[:K - 1]
    out = set()
    for i in range(len(sequence)):
        kmer = circle[i:i + K]
        out.add(kmer)
        out.add(reverse_complement(kmer))
    return out


def reference():
    with io.open(os.path.join(DATA, "alpha_sanguinis.fa"), encoding="utf-8") as fh:
        text = fh.read()
    for record in text.split(">")[1:]:
        head, _, body = record.partition("\n")
        if "alpha" in head and "full_nt" in head:
            return body.replace("\n", "").replace("\r", "").upper().replace("U", "T")
    raise SystemExit("alpha_sanguinis.fa: no record for the full sequence of alpha")


def kept_reads(path):
    """Header and sequence of each kept read. grep -B1 separates groups with a line of --."""
    reads, header = [], None
    with io.open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n").rstrip("\r")
            if not line or line == "--":
                header = None
            elif line.startswith("@") and header is None:
                header = line
            else:
                reads.append((header, line))
                header = None
    return reads


def fragment(header):
    """The fragment a mate belongs to: the header's first field without a /1 or /2."""
    name = header[1:].split()[0]
    return name[:-2] if name.endswith(("/1", "/2")) else name


def element_kmers(sequence, seeds):
    return sum(1 for i in range(len(sequence) - K + 1) if sequence[i:i + K] in seeds)


def count(run, seeds):
    mates, fragments, weakest = [], set(), None
    for mate in ("1", "2"):
        reads = kept_reads(os.path.join(DATA, "matching", "%s_%s.txt" % (run, mate)))
        good = 0
        for header, sequence in reads:
            if set(sequence) - set("ACGTN"):
                raise SystemExit("%s_%s: a kept line is not a sequence: %s" % (run, mate, sequence[:40]))
            n = element_kmers(sequence, seeds)
            if n == 0:
                raise SystemExit("%s_%s: a kept read holds no 31-mer of the element" % (run, mate))
            if header is None:
                raise SystemExit("%s_%s: a kept read has no header line" % (run, mate))
            weakest = n if weakest is None else min(weakest, n)
            fragments.add(fragment(header))
            good += 1
        mates.append(good)
    return mates, len(fragments), weakest


def files_agree():
    """Every fetched file has the archive's size and MD5."""
    with io.open(os.path.join(DATA, "files.tsv"), encoding="utf-8") as fh:
        rows = [l.rstrip("\n").split("\t") for l in fh if l.strip()]
    head, rows = rows[0], rows[1:]
    bad = [r for r in rows if dict(zip(head, r))["bytes_fetched"] != dict(zip(head, r))["bytes_archive"]
           or dict(zip(head, r))["md5_fetched"] != dict(zip(head, r))["md5_archive"]]
    return len(rows), bad


def report():
    seeds = seeds_of(reference())
    n, bad = files_agree()
    print("Reference: Obelisk-alpha, %d nt, %d distinct 31-mers on both strands of the circle."
          % (len(reference()), len(seeds)))
    print("Read files fetched: %d; size and MD5 equal to the archive's for %d." % (n, n - len(bad)))
    if bad:
        raise SystemExit("a fetched file differs from the archive's record: %s" % bad)
    print("\n  run         donor  role                                 table implies  "
          "mate 1  mate 2  pairs  fewest element 31-mers in a kept read")
    result = {}
    for run, donor, role, implied in RUNS:
        mates, pairs, weakest = count(run, seeds)
        result[run] = pairs
        print("  %s  %s   %-36s %13d  %6d  %6d  %5d  %s"
              % (run, donor, role, implied, mates[0], mates[1], pairs,
                 "-" if weakest is None else weakest))
    later = set()
    for mate in ("1", "2"):
        for _header, sequence in kept_reads(os.path.join(DATA, "matching", "SRR5949120_%s.txt" % mate)):
            for i in range(len(sequence) - K + 1):
                later.add(sequence[i:i + K])
                later.add(reverse_complement(sequence[i:i + K]))
    print("\nThe two fragments in SRR5949222, mate by mate: its 31-mers, how many are the")
    print("reference's, and how many occur in the kept reads of the same donor's sample")
    print("eleven days later (SRR5949120).")
    for mate in ("1", "2"):
        for header, sequence in kept_reads(os.path.join(DATA, "matching", "SRR5949222_%s.txt" % mate)):
            kmers = [sequence[i:i + K] for i in range(len(sequence) - K + 1)]
            print("  %-22s %3d 31-mers  %3d the reference's  %3d in the later sample"
                  % (fragment(header) + "/" + mate, len(kmers),
                     sum(k in seeds for k in kmers), sum(k in later for k in kmers)))
    print("Two of the four mates differ from the reference where the same donor's later")
    print("sample agrees with them. That is what presence in this donor predicts. It does not")
    print("exclude a stray read from another library that carries the same variants.")
    print("\nThe prediction, written in version 5.16 before any read file was opened:")
    verdicts = [("SRR5949120 within a factor of two of about 49", 24.5 <= result["SRR5949120"] <= 98),
                ("SRR5949435 within a factor of two of about 13", 6.5 <= result["SRR5949435"] <= 26),
                ("SRR5949222 shows none", result["SRR5949222"] == 0),
                ("SRR5949148 shows none, or at most two", result["SRR5949148"] <= 2)]
    for text, held in verdicts:
        print("  %-48s %s" % (text, "held" if held else "FAILED"))
    print("Counted in pairs, the unit in which the table's figure was implied. The")
    print("prediction did not name its unit; mates are shown beside it.")
    print("\nThe prediction of version 5.18, written before the three further runs were opened:")
    second = [("SRR5949284 holds at least one fragment", result["SRR5949284"] >= 1),
              ("SRR5950377 holds none", result["SRR5950377"] == 0)]
    for text, held in second:
        print("  %-48s %s" % (text, "held" if held else "FAILED"))
    print("  %-48s %d fragments" % ("SRR5949586, on which no prediction was made:",
                                    result["SRR5949586"]))
    return 0


def self_test():
    """Synthetic sequences, not data."""
    ref = "ACGTTGCAAGGCTTACCGATAGCTAGGATCCATGCAAGTCCGATTAGGCATCGA"
    seeds = seeds_of(ref)
    inside = ref[5:45]
    across = ref[-20:] + ref[:20]
    checks = [("a read from inside the sequence matches", element_kmers(inside, seeds) == 10),
              ("its reverse complement matches as often",
               element_kmers(reverse_complement(inside), seeds) == 10),
              ("a read across the join of the circle matches", element_kmers(across, seeds) == 10),
              ("a read of one base repeated does not", element_kmers("A" * 60, seeds) == 0),
              ("a read shorter than 31 cannot match", element_kmers(ref[:30], seeds) == 0),
              ("both header styles give one fragment",
               fragment("@SRR1.7/1") == fragment("@SRR1.7/2") == fragment("@SRR1.7 7 length=101"))]
    bad = 0
    for name, good in checks:
        print("  %s %s" % ("ok  " if good else "FAIL", name))
        bad += not good
    print("Self-test: %d of %d synthetic cases as expected." % (len(checks) - bad, len(checks)))
    return 1 if bad else 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    sys.exit(self_test() if "--self-test" in sys.argv else report())
