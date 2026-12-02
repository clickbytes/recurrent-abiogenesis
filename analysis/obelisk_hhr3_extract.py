#!/usr/bin/env python3
"""The obelisks that carry the variant hammerhead, taken from the table that the source of clue 12.2 deposits.

Question Q-038, the step for the pair of clue 12.2 (version 5.169). This extracts; it aligns nothing and
tests nothing.

Input: Supplementary_table_1_stringent_Obelisk_clustering_011724.tsv, inside Clustered_Obelisks.tar.gz of
the Stanford Digital Repository record doi 10.25740/wb363nt3637 (Zheludev, Fire and colleagues, files and
analysis for "Viroid-like colonists of human microbiomes"; licence Creative Commons Attribution 4.0). The
table has one row per obelisk of the "stringent" set, with the column `ObV-HHR3` marking, by the authors'
own covariance model, the ones that carry their "Obelisk-variant hammerhead type-III" ribozyme, and the
column `Obelisk_seq` holding the sequence. The table does not say where in the obelisk the hammerhead
lies.

    python -I analysis/obelisk_hhr3_extract.py TABLE.tsv OUT.fa      write the sequences and print the counts
    python -I analysis/obelisk_hhr3_extract.py --self-test           constructed rows, labelled as such
"""
import hashlib
import io
import sys

EXPECTED_SHA256 = "1120f550d830d50606aa068db334b4076997517c26694c0b3f887bf7c3e0d9a6"
LETTERS = set("ACGTUN")


def select(rows, header):
    """Rows whose ObV-HHR3 column holds a mark, as (id, name, sequence)."""
    ix = dict((h, i) for i, h in enumerate(header))
    for need in ("Obelisk_ID", "Obelisk_name", "ObV-HHR3", "Obelisk_seq"):
        if need not in ix:
            raise SystemExit("the table has no column " + need)
    out = []
    for r in rows:
        if r[ix["ObV-HHR3"]] not in (".", ""):
            out.append((r[ix["Obelisk_ID"]], r[ix["Obelisk_name"]], r[ix["Obelisk_seq"]].upper(), r[ix["ObV-HHR3"]]))
    return out


def clusters(ids):
    """Distinct clusters at 80 and at 95 percent, from the name `Obelisk_X_Y_Z`: X is the 80 percent cluster, Y the 95 percent one within it."""
    c80 = set(i.split("_")[1] for i in ids)
    c95 = set("_".join(i.split("_")[1:3]) for i in ids)
    return len(c80), len(c95)


def main(table, out_path):
    raw = io.open(table, "rb").read()
    sha = hashlib.sha256(raw).hexdigest()
    lines = raw.decode("utf-8").split("\n")
    header = lines[0].rstrip("\r").split("\t")
    rows = [l.rstrip("\r").split("\t") for l in lines[1:] if l.strip()]
    picked = select(rows, header)
    marks = sorted(set(p[3] for p in picked))
    bad = [p[0] for p in picked if not set(p[2]) <= LETTERS]
    print("input %s, %d bytes, sha256 %s" % (table.replace(chr(92), "/").split("/")[-1], len(raw), sha))
    print("expected sha256 %s: %s" % (EXPECTED_SHA256, "match" if sha == EXPECTED_SHA256 else "DIFFERENT"))
    print("%d obelisks in the table; %d carry a mark in the ObV-HHR3 column (values: %s)" % (len(rows), len(picked), ", ".join(marks)))
    c80, c95 = clusters([p[0] for p in picked])
    print("in %d clusters at 80 percent identity and %d at 95 percent" % (c80, c95))
    ls = [len(p[2]) for p in picked]
    print("lengths: min %d, median %d, max %d" % (min(ls), sorted(ls)[len(ls) // 2], max(ls)))
    print("sequences with a letter outside A C G T U N: %d" % len(bad))
    if out_path:
        with io.open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            for i, name, seq, mark in picked:
                fh.write(">%s %s %s length=%d\n%s\n" % (i, name, mark, len(seq), seq))
        print("wrote %s" % out_path.replace(chr(92), "/").split("/")[-1])
    return 0 if not bad and sha == EXPECTED_SHA256 else 1


def self_test():
    header = ["Obelisk_ID", "Obelisk_name", "id80_id95", "ObV-HHR3", "Obelisk_seq"]
    rows = [["Obelisk_000001_000001_000001", "alpha", "x", ".", "ACGU"],
            ["Obelisk_000189_000001_000001", ".", "x", "Ob_HHR3", "acgu"],
            ["Obelisk_000189_000002_000001", ".", "x", "Ob_HHR3", "ACGT"],
            ["Obelisk_000302_000001_000001", ".", "x", "Ob_HHR3", "ACGUUU"]]
    got = select(rows, header)
    bad = 0
    for name, good in (("only rows with a mark are taken", [g[0] for g in got] == [r[0] for r in rows[1:]]),
                       ("a sequence is upper-cased", got[0][2] == "ACGU"),
                       ("clusters are counted at 80 and at 95 percent", clusters([g[0] for g in got]) == (2, 3)),
                       ("a row without the column is refused", _refuses(rows, ["a", "b", "c", "d", "e"]))):
        print("  %s %s" % ("ok  " if good else "FAIL", name))
        bad += not good
    print("Self-test: %d of 4 constructed cases as expected." % (4 - bad))
    return 1 if bad else 0


def _refuses(rows, header):
    try:
        select(rows, header)
    except SystemExit:
        return True
    return False


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    if len(sys.argv) not in (2, 3):
        raise SystemExit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2] if len(sys.argv) == 3 else None))
