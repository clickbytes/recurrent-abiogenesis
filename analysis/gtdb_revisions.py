#!/usr/bin/env python3
"""When the taxonomy of bacteria was rebuilt from genomes, did it divide what had been joined, or join what
had been divided? (question Q-037, its last step)

Q-037 counted this for the catalogue of viruses, release by release. For bacteria one comparison exists in
public: the Genome Taxonomy Database files every genome twice, under the taxonomy it carried at NCBI and
under its own, built from a tree of 120 proteins. Its first release, number 80, is the one its paper
describes (Parks et al. 2018).

THE DESIGN, THE FLOOR AND THE READING RULE BELOW WERE WRITTEN IN VERSION 5.154, ON 2 DECEMBER 2026, BEFORE
THE FILE WAS FETCHED. Question Q-037 holds the prediction made with them.

Input
    bac_metadata_r80.tsv of release 80, 115 MB, not committed:
    https://data.gtdb.ecogenomic.org/releases/release80/80.0/bac_metadata_r80.tsv
    Two of its columns are read, `ncbi_taxonomy` and `gtdb_taxonomy`, each a string of seven ranks.

What is counted, at each of four ranks: phylum, class, order, family
  * A genome is followed at a rank when it has a named taxon there in both taxonomies.
  * A division: the followed genomes of one NCBI taxon lie in two or more taxa of the database.
  * A union: the followed genomes of one taxon of the database come from two or more NCBI taxa.
    These are the definitions of analysis/ictv_revisions.py, with a genome in the place of a species.
  * THE FLOOR. A genome filed under a wrong name at NCBI makes a division and a union by itself, and among
    94,759 genomes there are many. So a receiving taxon, or a contributing one, is counted only when it
    holds at least FLOOR of the followed genomes of the taxon in question and at least MIN_GENOMES of them.
    The counts without the floor are printed beside, and are not read.

The reading rule, on the counts with the floor
  * Divisions exceed unions at three of the four ranks or more, and in the sum: the taxonomy by genome
    divides more than it joins, as the catalogue of viruses does.
  * Unions exceed divisions in the same way: it joins more than it divides.
  * Otherwise: neither.

What the count cannot show, said before it is run
  * The database says of itself that it removes polyphyletic groups. A division is then what the method
    makes, and the count says how often the older taxonomy had joined what a protein tree keeps apart.
  * The taxonomy at NCBI is not one made by phenotype alone. It is what the genomes were filed under.
  * A taxon that is both divided and joined is counted under both.
  * Nothing here bears on beginnings. The common descent of bacteria is not in question (Section 13.1).

Added in version 5.155, after the result had been seen
    How many parts the divided taxa went to and the joined ones came from, and the names at the rank of
    phylum. Printed under a line that says it is not part of the test.

Usage
    python analysis/gtdb_revisions.py FILE.tsv     the count
    python analysis/gtdb_revisions.py --self-test  constructed cases, labelled as such
"""
import hashlib
import io
import sys
from collections import Counter, defaultdict

RANKS = ["phylum", "class", "order", "family"]
LETTER = {"p": "phylum", "c": "class", "o": "order", "f": "family", "g": "genus", "s": "species", "d": "domain"}
FLOOR = 0.05
MIN_GENOMES = 2
ADDRESS = "https://data.gtdb.ecogenomic.org/releases/release80/80.0/bac_metadata_r80.tsv"


def parse(taxonomy):
    """{rank: name} from a string such as d__Bacteria;p__Firmicutes;c__Bacilli;...; an empty rank is ''."""
    out = dict((r, "") for r in LETTER.values())
    for part in taxonomy.strip().split(";"):
        part = part.strip()
        if len(part) >= 3 and part[1:3] == "__" and part[0] in LETTER:
            out[LETTER[part[0]]] = part[3:].strip()
    return out


def pairs_at(genomes, rank):
    """[(NCBI taxon, database taxon)] for the genomes followed at a rank."""
    return [(b[rank], a[rank]) for b, a in genomes if b[rank] and a[rank]]


def count(pairs, floor=FLOOR, min_genomes=MIN_GENOMES):
    """(taxa before, divisions, taxa after, unions) for one rank."""
    forward, backward = defaultdict(Counter), defaultdict(Counter)
    for before, after in pairs:
        forward[before][after] += 1
        backward[after][before] += 1

    def split(table):
        n = 0
        for _, parts in table.items():
            total = sum(parts.values())
            big = [k for k, v in parts.items() if v >= min_genomes and v >= floor * total]
            if len(big) >= 2:
                n += 1
        return n

    return len(forward), split(forward), len(backward), split(backward)


def parts(pairs, floor=FLOOR, min_genomes=MIN_GENOMES):
    """({NCBI taxon: [(database taxon, genomes)]} for the divided, {database taxon: [(NCBI taxon, genomes)]} for
    the joined), the parts being those above the floor, largest first."""
    forward, backward = defaultdict(Counter), defaultdict(Counter)
    for before, after in pairs:
        forward[before][after] += 1
        backward[after][before] += 1

    def big(table):
        out = {}
        for name, held in table.items():
            total = sum(held.values())
            keep = sorted(((k, v) for k, v in held.items() if v >= min_genomes and v >= floor * total), key=lambda kv: (-kv[1], kv[0]))
            if len(keep) >= 2:
                out[name] = keep
        return out

    return big(forward), big(backward)


def count_whole(pairs, most=0.5, min_genomes=MIN_GENOMES):
    """(divisions, unions) by a second rule, added after the result: a part counts when it is most of the taxon
    on its own side. A division is an NCBI taxon from which two or more taxa of the database each draw most of
    their genomes; a union is a taxon of the database to which two or more NCBI taxa each send most of theirs.
    A stray genome is most of nothing, and a taxon joined from many small ones is seen."""
    forward, backward = defaultdict(Counter), defaultdict(Counter)
    for before, after in pairs:
        forward[before][after] += 1
        backward[after][before] += 1
    size_before = dict((k, sum(v.values())) for k, v in forward.items())
    size_after = dict((k, sum(v.values())) for k, v in backward.items())
    divisions = sum(1 for held in forward.values()
                    if sum(1 for a, n in held.items() if n >= min_genomes and n >= most * size_after[a]) >= 2)
    unions = sum(1 for held in backward.values()
                 if sum(1 for b, n in held.items() if n >= min_genomes and n >= most * size_before[b]) >= 2)
    return divisions, unions


def reading(rows):
    """rows: [(rank, divisions, unions)]."""
    more_div = sum(1 for _, d, u in rows if d > u)
    more_uni = sum(1 for _, d, u in rows if u > d)
    total_d, total_u = sum(d for _, d, _ in rows), sum(u for _, _, u in rows)
    if more_div >= 3 and total_d > total_u:
        return "the taxonomy by genome divides more than it joins"
    if more_uni >= 3 and total_u > total_d:
        return "the taxonomy by genome joins more than it divides"
    return "neither"


def load(path):
    """([(NCBI ranks, database ranks)], sha256, bytes, rows)."""
    digest, size = hashlib.sha256(), 0
    genomes = []
    with open(path, "rb") as handle:
        header = handle.readline()
        digest.update(header)
        size += len(header)
        names = header.decode("utf-8").rstrip("\r\n").split("\t")
        for wanted in ("ncbi_taxonomy", "gtdb_taxonomy"):
            if wanted not in names:
                raise SystemExit("gtdb_revisions.py: %s has no column %s" % (path, wanted))
        i_ncbi, i_gtdb = names.index("ncbi_taxonomy"), names.index("gtdb_taxonomy")
        rows = 0
        for raw in handle:
            digest.update(raw)
            size += len(raw)
            cells = raw.decode("utf-8", "replace").rstrip("\r\n").split("\t")
            if len(cells) <= max(i_ncbi, i_gtdb):
                continue
            rows += 1
            genomes.append((parse(cells[i_ncbi]), parse(cells[i_gtdb])))
    return genomes, digest.hexdigest(), size, rows


def report(path):
    genomes, digest, size, rows = load(path)
    print("Divisions and unions between the taxonomy at NCBI and the taxonomy by genome (question Q-037)")
    print("Design, floor and reading rule written in version 5.154, before the file was fetched.")
    print()
    print("%s" % ADDRESS)
    print("%d bytes, sha256 %s; %d genomes" % (size, digest, rows))
    print()
    print("With the floor: a part counts when it holds at least %d percent of the taxon's followed genomes and at least %d" % (round(100 * FLOOR), MIN_GENOMES))
    print("  rank     followed  NCBI taxa  divided  database taxa  joined")
    floored = []
    for rank in RANKS:
        pairs = pairs_at(genomes, rank)
        before, divided, after, joined = count(pairs)
        floored.append((rank, divided, joined))
        print("  %-7s  %8d  %9d  %7d  %13d  %6d" % (rank, len(pairs), before, divided, after, joined))
    print("  sum                           %7d                 %6d" % (sum(d for _, d, _ in floored), sum(u for _, _, u in floored)))
    print()
    print("READING, by the rule written beforehand: %s." % reading(floored))
    print()
    print("Without the floor, printed and not read: one misfiled genome is enough for a division and a union")
    print("  rank     NCBI taxa  divided  database taxa  joined")
    for rank in RANKS:
        before, divided, after, joined = count(pairs_at(genomes, rank), 0.0, 1)
        print("  %-7s  %9d  %7d  %13d  %6d" % (rank, before, divided, after, joined))
    print()
    print("Everything below was added after the lines above had been seen (version 5.155). It is not part of the test.")
    print("How many parts: a divided taxon is counted once above, into however many taxa it was divided.")
    print("  rank     divided  parts they went to  joined  parts they came from")
    for rank in RANKS:
        divided, joined = parts(pairs_at(genomes, rank))
        print("  %-7s  %7d  %18d  %6d  %20d" % (rank, len(divided), sum(len(v) for v in divided.values()),
                                               len(joined), sum(len(v) for v in joined.values())))
    print()
    print("A second way of leaving strays out, tried because the floor cannot see a taxon joined from many small ones:")
    print("a part counts when it is most of the taxon on its own side, and at least %d genomes." % MIN_GENOMES)
    print("  rank     divided  joined")
    whole = []
    for rank in RANKS:
        d, u = count_whole(pairs_at(genomes, rank))
        whole.append((rank, d, u))
        print("  %-7s  %7d  %6d" % (rank, d, u))
    print("  sum      %7d  %6d" % (sum(d for _, d, _ in whole), sum(u for _, _, u in whole)))
    print("  By the same reading rule this would be: %s. It is not the test." % reading(whole))
    divided, joined = parts(pairs_at(genomes, "phylum"))
    print()
    print("The phyla divided, with the parts above the floor and their genomes")
    for name in sorted(divided, key=lambda n: -sum(v for _, v in divided[n])):
        print("  %s: %s" % (name, ", ".join("%s %d" % kv for kv in divided[name])))
    print("The phyla of the database joined from more than one NCBI phylum, with the parts above the floor")
    for name in sorted(joined, key=lambda n: -sum(v for _, v in joined[n])):
        print("  %s: %s" % (name, ", ".join("%s %d" % kv for kv in joined[name])))


def self_test():
    """Constructed cases. None of them is a genome."""
    failures = []

    def check(label, condition):
        print("  %s  %s" % ("ok  " if condition else "FAIL", label))
        if not condition:
            failures.append(label)

    p = parse("d__Bacteria;p__Firmicutes;c__Bacilli;o__;f__Bacillaceae;g__Bacillus;s__Bacillus subtilis")
    check("a string of seven ranks is read, and an empty rank is empty",
          p["phylum"] == "Firmicutes" and p["order"] == "" and p["species"] == "Bacillus subtilis")
    one = [("A", "X")] * 10 + [("B", "Y")] * 10
    check("two taxa that each go to one taxon are neither divided nor joined", count(one) == (2, 0, 2, 0))
    split = [("A", "X")] * 10 + [("A", "Y")] * 10
    check("one taxon whose genomes lie in two is one division and no union", count(split) == (1, 1, 2, 0))
    joined = [("A", "X")] * 10 + [("B", "X")] * 10
    check("two taxa whose genomes lie in one are one union and no division", count(joined) == (2, 0, 1, 1))
    stray = [("A", "X")] * 99 + [("A", "Y")] * 1 + [("B", "Y")] * 50
    check("one misfiled genome in a hundred is no division and no union with the floor, and is both without it",
          count(stray) == (2, 0, 2, 0) and count(stray, 0.0, 1) == (2, 1, 2, 1))
    small = [("A", "X")] * 3 + [("A", "Y")] * 1
    check("a part of one genome is not counted even when it is a quarter of the taxon", count(small) == (1, 0, 2, 0))
    check("a genome with no taxon at the rank in one taxonomy is not followed",
          pairs_at([(parse("p__A"), parse("p__X")), (parse("p__"), parse("p__X")), (parse("p__A"), parse("c__K"))], "phylum") == [("A", "X")])
    d, j = parts([("A", "X")] * 10 + [("A", "Y")] * 10 + [("B", "Y")] * 5 + [("A", "Z")] * 1)
    check("the parts of a divided taxon and of a joined one are named, largest first, and a part under the floor is left out",
          d == {"A": [("X", 10), ("Y", 10)]} and j == {"Y": [("A", 10), ("B", 5)]})
    many = [("P%d" % i, "U") for i in range(30) for _ in range(3)] + [("Q", "V")] * 40 + [("Q", "W")] * 40 + [("Q", "U")] * 1
    check("a taxon joined from thirty small ones is no union by the floor and is one by the second rule; a division is one by both",
          count(many)[3] == 0 and count_whole(many) == (1, 1) and count(many)[1] == 1)
    check("the reading rule has its three outcomes",
          reading([("a", 5, 1), ("b", 4, 2), ("c", 3, 0), ("d", 0, 1)]).endswith("divides more than it joins")
          and reading([("a", 1, 5), ("b", 2, 4), ("c", 0, 3), ("d", 1, 0)]).endswith("joins more than it divides")
          and reading([("a", 5, 1), ("b", 1, 5), ("c", 2, 2), ("d", 3, 1)]) == "neither")
    print()
    print("self-test: %d failed" % len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    if "--self-test" in sys.argv[1:]:
        sys.exit(self_test())
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    report(sys.argv[1])
