#!/usr/bin/env python3
"""Screen tobacco genome assemblies for the 16-nucleotide words of the satellite RNA of 2009, at the thresholds of Q-046.

Question Q-046 asks whether any stretch of the satellite deposited as DQ975201.1 derives from the genome of its host.
The method and the thresholds were written down on 1 December 2026, in version 5.36, before any comparison was made:

  * the query is DQ975201.1 positions 11 to 328 (318 nt), on both strands;
  * every overlapping word of 16 nucleotides of it, 303 per strand, is searched for exactly in each assembly;
  * each hit is extended by the local alignment of `helper_comparison.py` (match +2, mismatch -3, gap open -5,
    extend -2) against the 150 nucleotides each side of the hit;
  * a candidate precursor is an alignment of at least 40 columns at at least 85 percent identity, or an ungapped
    window of 40 with at least 34 identical. Everything shorter or less identical is reported and not counted.

How it is done. The 606 words are shared among worker processes; each worker streams the compressed assembly itself
and looks for its words with `bytes.find`, so nothing is held but a chunk of 32 million nucleotides. Chunks overlap by
800 nucleotides so that a hit near an edge has its window; each hit is processed in exactly one chunk.

What it cannot see, which belongs to any negative result: a precursor diverged below the threshold, one that does not
contain an exact run of 16, and anything that is in the cultivar of the experiment, Ky 14, and not in these assemblies.

Usage:
    python host_screen.py --self-test
    python host_screen.py ASSEMBLY.fna.gz [ASSEMBLY.fna.gz ...]
"""
import gzip
import multiprocessing as mp
import os
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import helper_comparison as hc  # noqa: E402
import polite  # noqa: E402

WORD = 16
CHUNK = 32 * 1024 * 1024
CARRY = 800
FLANK = 150
EDGE = 400


def query_words(query):
    """{word (bytes): [(strand, index in that strand's sequence)]}, every overlapping word of both strands."""
    words = {}
    for strand, q in (("+", query), ("-", hc.revcomp(query))):
        for i in range(len(q) - WORD + 1):
            words.setdefault(q[i:i + WORD].encode(), []).append((strand, i))
    return words


def records(path):
    """(contig name, sequence as upper-case bytes) for every record, one record at a time."""
    opener = gzip.open if path.endswith(".gz") else open
    name, parts = None, []
    with opener(path, "rb") as fh:
        for line in fh:
            if line.startswith(b">"):
                if name is not None:
                    yield name, b"".join(parts).upper()
                name, parts = line[1:].split(b" ", 1)[0].decode(), []
            else:
                parts.append(line.strip())
    if name is not None:
        yield name, b"".join(parts).upper()


def chunked(path):
    """(contig, start offset of the chunk, chunk, first position of it that this chunk is responsible for, end of it)."""
    for name, seq in records(path):
        n = len(seq)
        a = 0
        while True:
            b = min(n, a + CHUNK)
            first = 0 if a == 0 else a + EDGE
            last = b if b == n else b - EDGE
            yield name, a, seq[a:b], first - a, last - a
            if b == n:
                break
            a = b - CARRY


def work(args):
    path, picks, query = args
    words = query_words(query)
    todo = [w for k, w in enumerate(sorted(words)) if k % picks[1] == picks[0]]
    qs = {"+": query, "-": hc.revcomp(query)}
    hits = loose = 0
    cands = []
    length = 0
    t0 = time.time()
    for name, a, chunk, lo, hi in chunked(path):
        length += len(chunk) if a == 0 else len(chunk) - CARRY
        for w in todo:
            p = chunk.find(w, max(lo - 0, 0))
            while 0 <= p < hi:
                for strand, i in words[w]:
                    hits += 1
                    g0 = max(0, p - FLANK)
                    window = chunk[g0:p + WORD + FLANK].decode()
                    if "N" in window:
                        window = window.replace("N", "A")          # an unknown base is scored as a mismatch by A
                    q = qs[strand]
                    score, cols, ident, qpos, tpos = hc.local_align(q, window)
                    wins = hc.ungapped_windows(q, window)
                    if hc.is_candidate(cols, ident) or wins:
                        cands.append((name, a + g0 + tpos + 1, strand, score, cols, ident, len(wins)))
                    elif cols >= 30 and ident / max(cols, 1) >= 0.8:
                        loose += 1
                p = chunk.find(w, p + 1)
    return {"words": len(todo), "hits": hits, "loose": loose, "cands": cands, "length": length, "seconds": time.time() - t0}


def screen(path, query, workers):
    total = {"words": 0, "hits": 0, "loose": 0, "cands": [], "length": 0}
    jobs = [(path, (k, workers), query) for k in range(workers)]
    # The genome is cut into `workers` parts whatever the machine; the processes that read them are
    # as many as give way to the person at it (analysis/polite.py). The result does not depend on it.
    with polite.pool(workers) as pool:
        for r in pool.imap_unordered(work, jobs):
            for k in ("words", "hits", "loose"):
                total[k] += r[k]
            total["cands"] += r["cands"]
            total["length"] = max(total["length"], r["length"])
    return total


def self_test():
    import random
    random.seed(20261201)
    rnd = lambda n: "".join(random.choice("ACGT") for _ in range(n))
    query = rnd(318)
    # a genome of two contigs, 300 kb in all; the query planted with 4 percent substitutions in the first,
    # and a contig with nothing
    mutated = list(query)
    for k in random.sample(range(318), 12):
        mutated[k] = "A" if mutated[k] != "A" else "C"
    mutated = "".join(mutated)
    g1 = rnd(100000) + mutated + rnd(50000)
    g2 = rnd(150000)
    with tempfile.TemporaryDirectory() as d:
        planted, plain = os.path.join(d, "planted.fna.gz"), os.path.join(d, "plain.fna.gz")
        with gzip.open(planted, "wt") as f:
            for name, s in (("c1", g1), ("c2", g2)):
                f.write(">%s test\n" % name)
                for k in range(0, len(s), 80):
                    f.write(s[k:k + 80] + "\n")
        with gzip.open(plain, "wt") as f:
            f.write(">c2 test\n")
            for k in range(0, len(g2), 80):
                f.write(g2[k:k + 80] + "\n")
        a = screen(planted, query, 2)
        b = screen(plain, query, 2)
    checks = [
        ("synthetic: a planted copy with 4 percent substitutions is found as a candidate", len(a["cands"]) >= 1 and a["cands"][0][0] == "c1"),
        ("synthetic: found near its planted position", any(abs(c[1] - 100001) < 400 for c in a["cands"])),
        ("synthetic: a genome without it has no candidate", len(b["cands"]) == 0),
        ("synthetic: the length scanned is the genome's", a["length"] == 300318 and b["length"] == 150000),
        ("synthetic: every distinct word was searched, shared among the two workers", a["words"] == len(query_words(query))),
    ]
    bad = [n for n, ok in checks if not ok]
    for n, ok in checks:
        print("%-4s %s" % ("ok" if ok else "FAIL", n))
    return 1 if bad else 0


def main(paths):
    q_full = hc.read_fasta(os.path.join(HERE, "data", hc.QUERY_FILE))
    query = q_full[hc.QUERY_FROM - 1:hc.QUERY_TO]
    workers = min(12, os.cpu_count() or 2)
    print("Query DQ975201.1 positions %d to %d, %d nt, %d distinct words of %d nt on both strands; %d workers; "
          "candidate = local alignment of at least %d columns at at least %d%% identity, or an ungapped window of "
          "%d with at least 34 identical." % (hc.QUERY_FROM, hc.QUERY_TO, len(query), len(query_words(query)), WORD,
                                              workers, hc.MIN_COLUMNS, int(hc.MIN_IDENTITY * 100), hc.MIN_COLUMNS), flush=True)
    for path in paths:
        t0 = time.time()
        r = screen(path, query, workers)
        print("%s: %d nt scanned, %d word hits, %d near-misses (30 columns at 80 percent, not counted), "
              "%d candidate precursors, %.0f s" % (os.path.basename(path), r["length"], r["hits"], r["loose"],
                                                   len(r["cands"]), time.time() - t0), flush=True)
        for c in sorted(r["cands"]):
            print("    candidate: contig %s from %d, query strand %s, score %d, %d columns, %d identical, ungapped windows %d" % c, flush=True)
    return 0


if __name__ == "__main__":
    mp.freeze_support()
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1:]))
