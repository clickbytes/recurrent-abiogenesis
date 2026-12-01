#!/usr/bin/env python3
"""Count reads that carry the mark of an extension in cis, at the 3' end and, as a control, at the 5' end.

For question Q-016, step 5, and the section of that question added in version 5.25. The mark is the one
the authors of `rnatemplated2025` define for living cells: a stretch of at least six nucleotides past the
end of the exact genomic match whose reverse complement lies inside the match. They counted it in the
public reads of wild-type E. coli, PRJNA640168, and found about 1 in 100,000.

What is counted, and the one rule that keeps it honest. A read is a candidate at its 3' end when, for some
tail length t of 6 to 20 nucleotides, (1) the reverse complement of the last t nucleotides occurs inside the
rest of the read, (2) the rest, at least 18 nucleotides, occurs exactly in the genome of E. coli K-12 MG1655
(NC_000913.3) on either strand, and (3) the genome does NOT continue as the tail does: the first nucleotide
of the tail differs from the genomic nucleotide that follows the match. The same test applied to the 5' end
of the read, which a polymerase cannot extend on an RNA, is the control that public data allow. It controls
for what does not depend on the polarity of the end (adapters, trimming, mapping, self-complementary tails
made by the library) and NOT for a step specific to the 3' end, such as the ligation of the 3' adapter or a
template switch in reverse transcription.

Limits fixed with the definition: only reads of 25 nucleotides or more with no N; the genomic match is exact,
so reads with a sequencing error in it are not counted at either end; only the first genomic occurrence of the
match is examined, so a match inside a repeat may be missed; rule (3) discards the quarter of true
extensions whose first nucleotide agrees with the genome by chance. All five limits apply equally to the two
ends, and the ratio of the 3' count to the 5' count is the quantity the prediction of version 5.37 is about.

Usage:
    python cis_extension_count.py --self-test
    python cis_extension_count.py --fetch DIR              genome and the two runs, with sizes and checksums
    python cis_extension_count.py DIR RUN [RUN ...]        count the named runs (fastq.gz files in DIR)
"""
import gzip
import hashlib
import os
import sys
import urllib.request

GENOME_ID = "NC_000913.3"
RUNS = {  # accession: (url, reads announced by ENA, what it is)
    "SRR12047715": ("https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR120/015/SRR12047715/SRR12047715.fastq.gz",
                    12008820, "single-end, about 30 nt"),
    "SRR12047167_1": ("https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR120/067/SRR12047167/SRR12047167_1.fastq.gz",
                      18443211, "first mate of a paired run, about 83 nt"),
}
MIN_READ, MIN_HEAD, T_MIN, T_MAX = 25, 18, 6, 20
COMP = str.maketrans("ACGT", "TGCA")


def revcomp(s):
    return s.translate(COMP)[::-1]


def load_genome(path):
    seq = "".join(l.strip() for l in open(path) if not l.startswith(">")).upper()
    if set(seq) - set("ACGT"):
        raise SystemExit("the genome holds symbols other than ACGT")
    return seq


def both_strands(fwd):
    """The genome and its reverse complement joined by an N that no read contains, so that no match spans them."""
    return fwd + "N" + revcomp(fwd)


def mark_3prime(r, G):
    """Tail length t of the 3' mark carried by read r, or 0. G is both_strands(genome)."""
    n = len(r)
    if n < MIN_READ or revcomp(r[-T_MIN:]) not in r[:-T_MIN]:
        return 0
    for t in range(T_MAX, T_MIN - 1, -1):
        if n - t < MIN_HEAD:
            continue
        head, tail = r[:-t], r[-t:]
        if revcomp(tail) not in head:
            continue
        pos = G.find(head)
        if pos < 0:
            continue
        nxt = G[pos + len(head): pos + len(head) + 1]
        if nxt and nxt != tail[0]:
            return t
    return 0


def mark_5prime(r, G):
    """The same test at the 5' end: the control. Tail r[:t], the match r[t:], the genome's nucleotide before it."""
    n = len(r)
    if n < MIN_READ or revcomp(r[:T_MIN]) not in r[T_MIN:]:
        return 0
    for t in range(T_MAX, T_MIN - 1, -1):
        if n - t < MIN_HEAD:
            continue
        tail, rest = r[:t], r[t:]
        if revcomp(tail) not in rest:
            continue
        pos = G.find(rest)
        if pos <= 0:
            continue
        before = G[pos - 1]
        if before != tail[-1]:
            return t
    return 0


def count(path, G):
    total = usable = cand3 = cand5 = hit3 = hit5 = 0
    opener = gzip.open if path.endswith(".gz") else open
    with opener(path, "rt") as fh:
        for i, line in enumerate(fh):
            if i % 4 != 1:
                continue
            total += 1
            r = line.strip().upper()
            if len(r) < MIN_READ or "N" in r:
                continue
            usable += 1
            if revcomp(r[-T_MIN:]) in r[:-T_MIN]:
                cand3 += 1
            if revcomp(r[:T_MIN]) in r[T_MIN:]:
                cand5 += 1
            if mark_3prime(r, G):
                hit3 += 1
            if mark_5prime(r, G):
                hit5 += 1
    return total, usable, cand3, cand5, hit3, hit5


def self_test():
    """Constructed reads, labelled as such: a planted mark is found at its own end and at no other, and every
    way of not being a mark is seen to fail the test."""
    import random
    random.seed(20261201)
    genome = "".join(random.choice("ACGT") for _ in range(20000))
    G = both_strands(genome)

    def plant3(start):
        body = genome[start:start + 24]
        nxt = genome[start + 24]
        for k in range(0, 15):
            tail = revcomp(body[k:k + 7])          # its reverse complement, body[k:k+7], lies inside the match
            if tail[0] != nxt:                     # and the genome does not continue as the tail does
                return body + tail
        raise SystemExit("could not plant a 3' mark")

    def plant5(start):
        rest = genome[start:start + 24]
        prev = genome[start - 1]
        for k in range(0, 15):
            tail = revcomp(rest[k:k + 7])
            if tail[-1] != prev:
                return tail + rest
        raise SystemExit("could not plant a 5' mark")

    read3, read5 = plant3(5000), plant5(8000)
    mutated = read3[:10] + ("A" if read3[10] != "A" else "C") + read3[11:]   # one base of the match is not genomic
    plain = genome[12000:12031]
    foreign = "".join(random.choice("ACGT") for _ in range(31))
    checks = [
        ("synthetic: a planted 3' mark is found, with its tail length", mark_3prime(read3, G) == 7),
        ("synthetic: it is not found at the 5' end of the same read", mark_5prime(read3, G) == 0),
        ("synthetic: a planted 5' mark is found, with its tail length", mark_5prime(read5, G) == 7),
        ("synthetic: it is not found at the 3' end of the same read", mark_3prime(read5, G) == 0),
        ("synthetic: a read that is only genome carries no mark", mark_3prime(plain, G) == 0 and mark_5prime(plain, G) == 0),
        ("synthetic: a read of no genomic origin carries no mark", mark_3prime(foreign, G) == 0 and mark_5prime(foreign, G) == 0),
        ("synthetic: a mark whose match has one base that is not genomic is not counted", mark_3prime(mutated, G) == 0),
        ("synthetic: a read shorter than 25 is not counted", mark_3prime(read3[:24], G) == 0),
        ("synthetic: the reverse complement is its own inverse", revcomp(revcomp(read3)) == read3),
    ]
    bad = [n for n, ok in checks if not ok]
    for n, ok in checks:
        print("%-4s %s" % ("ok" if ok else "FAIL", n))
    return 1 if bad else 0


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch(d):
    os.makedirs(d, exist_ok=True)
    g = os.path.join(d, GENOME_ID + ".fasta")
    if not os.path.exists(g):
        u = ("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=%s&rettype=fasta&retmode=text"
             % GENOME_ID)
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "python-urllib"}), timeout=120) as r:
            open(g, "wb").write(r.read())
    print("%s %d bytes md5 %s" % (os.path.basename(g), os.path.getsize(g), md5(g)))
    for acc, (url, announced, what) in RUNS.items():
        p = os.path.join(d, acc + ".fastq.gz")
        if not os.path.exists(p):
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "python-urllib"}),
                                        timeout=600) as r, open(p, "wb") as out:
                while True:
                    chunk = r.read(1 << 20)
                    if not chunk:
                        break
                    out.write(chunk)
        print("%s %d bytes md5 %s (ENA announces %d reads; %s)" % (acc, os.path.getsize(p), md5(p), announced, what))


def main(d, accs):
    genome = load_genome(os.path.join(d, GENOME_ID + ".fasta"))
    print("Genome %s, %d nt, md5 of the file %s" % (GENOME_ID, len(genome), md5(os.path.join(d, GENOME_ID + ".fasta"))))
    G = both_strands(genome)
    print("Mark: a tail of %d to %d nt past an exact genomic match of at least %d nt, whose reverse complement "
          "lies inside the match, and which the genome does not continue" % (T_MIN, T_MAX, MIN_HEAD))
    print("%-14s %10s %10s %9s %9s %8s %8s %10s %10s %7s" % (
        "run", "reads", "usable", "cand 3'", "cand 5'", "3' mark", "5' mark", "3' per 1e5", "5' per 1e5", "3'/5'"))
    for acc in accs:
        total, usable, c3, c5, h3, h5 = count(os.path.join(d, acc + ".fastq.gz"), G)
        print("%-14s %10d %10d %9d %9d %8d %8d %10.2f %10.2f %7s" % (
            acc, total, usable, c3, c5, h3, h5, 1e5 * h3 / usable if usable else 0, 1e5 * h5 / usable if usable else 0,
            "%.2f" % (h3 / h5) if h5 else "inf" if h3 else "-"), flush=True)
    return 0


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    if "--fetch" in sys.argv:
        fetch(sys.argv[sys.argv.index("--fetch") + 1])
        sys.exit(0)
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1], sys.argv[2:]))
