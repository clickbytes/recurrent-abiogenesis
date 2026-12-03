#!/usr/bin/env python3
"""Inside a group joined by its form, is the members' likeness nested or flat? The second method (Q-038).

The first method, analysis/nested_or_flat.py, failed its own gate in version 5.96: it did not see the
descent of two of four RNAs that every cell inherits. This is a second statistic, designed in version
5.164 before it was run on any family. Read that section of questions/Q-038.md first.

The idea in one paragraph. Cut the columns of an alignment at random into two halves. For every
sequence, find its nearest neighbour by the first half alone, and ask how near that neighbour is by
the second half, as a rank among all the other sequences. If each sequence reached the form on its
own, the two halves know nothing of each other and the rank is one half on the mean. If sequences
share a history, a neighbour by one half is a neighbour by the other, and the rank is small. The
statistic is the mean rank, over sequences, over both directions and over four cuts. It looks at each
sequence's nearest relative and not at all pairs, which is where the first method lost its sight.

The null is the first method's, unchanged: the residues of a column are permuted among the sequences
that have a residue there; two columns that pair in the consensus structure are one unit, in the
permutation and in the cut into halves; a residue moves only between sequences that are neighbours
in G+C content. Gaps never move.

Fixed before any family was read by this method: the level read is 80 percent; a family is NESTED if
p < 0.01; it is FLAT WITHIN POWER if p >= 0.05, at least eight in ten of the readable controls are
called nested, and known descents cut to the family's size are seen at least eight times in ten;
otherwise it CANNOT BE TOLD.

Input: Rfam.seed.gz of Rfam release 15.1 (not committed). Groups: every family whose type line holds
"ribozyme" and whose seed has at least 20 sequences, except RNase P and RNase MRP, which Rfam types as
ribozymes and which every cell inherits: the first method took those four as groups, and here they are
controls. Controls: the four of the first method, those four, and four more named before this method
was run on anything.

    python analysis/nested_split_half.py FILE           the report
    python analysis/nested_split_half.py --self-test    constructed alignments, labelled as such
"""
import bisect
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nested_or_flat as nf  # noqa: E402
import polite  # noqa: E402

OLD_CONTROLS = ("RF00001", "RF00010", "RF00023", "RF00169")
# RNase P and RNase MRP: typed as ribozymes by Rfam, inherited with the cell. The first method read them as
# groups (its saved run shows them); they are known descents and are controls here.
MOVED_CONTROLS = ("RF00009", "RF00011", "RF00030", "RF00373")
# Named in version 5.164 from memory of what each accession is, and not looked at before the run. A family is
# used as a control only if the file's own name for the accession begins as written here.
NEW_CONTROLS = {"RF00002": "5_8S_rRNA", "RF00003": "U1", "RF00004": "U2", "RF00017": "Metazoa_SRP"}
LEVELS = (("90", 0.90), ("80", 0.80), ("70", 0.70))
READ = "80"
MAX_SEQ = 100
MIN_SEQ = 12
MIN_SHARED = 8          # columns two sequences must share within a half for their distance to be read
SPLITS = 4
SHUFFLES = 300
SEED = 20261202
P_NESTED, P_FLAT = 0.01, 0.05
SENSITIVITY_NEEDED = 0.8
POWER_NEEDED, POWER_DRAWS, POWER_SHUFFLES, POWER_SLACK = 0.8, 10, 200, 0.03


# ---- the statistic

def distances(ms, valid, half):
    """Fraction of differing residues over the columns of `half` that two sequences share; 1.0 where too few."""
    n = len(ms)
    hm = [(valid[i] & half, ms[i][0] & half, ms[i][1] & half, ms[i][2] & half, ms[i][3] & half) for i in range(n)]
    d = [[1.0] * n for _ in range(n)]
    for i in range(n):
        vi, a0, a1, a2, a3 = hm[i]
        di = d[i]
        for j in range(i + 1, n):
            vj, b0, b1, b2, b3 = hm[j]
            shared = (vi & vj).bit_count()
            if shared >= MIN_SHARED:
                same = (a0 & b0).bit_count() + (a1 & b1).bit_count() + (a2 & b2).bit_count() + (a3 & b3).bit_count()
                v = (shared - same) / shared
                di[j] = v
                d[j][i] = v
    return d


def one_way(d1, d2):
    """Mean, over sequences, of the rank by d2 of the nearest neighbour by d1; 0 = nearest by both, 0.5 = chance."""
    n = len(d1)
    total = 0.0
    for i in range(n):
        row1, row2 = d1[i], d2[i]
        best = min(row1[j] for j in range(n) if j != i)
        near = [j for j in range(n) if j != i and row1[j] == best]
        others = sorted(row2[k] for k in range(n) if k != i)
        r = 0.0
        for j in near:
            v = row2[j]
            less = bisect.bisect_left(others, v)
            equal = bisect.bisect_right(others, v) - less - 1      # others that tie with j
            r += (less + 0.5 * equal) / (n - 2)
        total += r / len(near)
    return total / n


def agreement(seqs, splits):
    """The statistic: mean rank, in one half of the columns, of each sequence's nearest neighbour by the other."""
    ms = [nf.masks_of(s) for s in seqs]
    valid = [m[0] | m[1] | m[2] | m[3] for m in ms]
    total = 0.0
    for half_a, half_b in splits:
        da, db = distances(ms, valid, half_a), distances(ms, valid, half_b)
        total += one_way(da, db) + one_way(db, da)
    return total / (2 * len(splits))


def make_splits(units, rng, k=SPLITS):
    """k cuts of the units into two halves, as bit masks over columns. A base pair stays in one half."""
    out = []
    for _ in range(k):
        order = units[:]
        rng.shuffle(order)
        a = b = 0
        for u in order[:len(order) // 2]:
            for c in u:
                a |= 1 << c
        for u in order[len(order) // 2:]:
            for c in u:
                b |= 1 << c
        out.append((a, b))
    return out


def used_units(seqs, pairs):
    """Units in which at least two sequences hold a residue; the others carry nothing and are left out of the cut."""
    out = []
    for u in nf.units_of(len(seqs[0]), pairs):
        if sum(1 for s in seqs if all(s[c] >= 0 for c in u)) >= 2:
            out.append(u)
    return out


def test(seqs, pairs, rng, shuffles=SHUFFLES):
    """(observed mean rank, mean of the shuffled, p). Small ranks are structure, so p counts shuffles at or below."""
    units = nf.units_of(len(seqs[0]), pairs)
    splits = make_splits(used_units(seqs, pairs), rng)
    obs = agreement(seqs, splits)
    null = [agreement(nf.shuffled(seqs, units, rng), splits) for _ in range(shuffles)]
    p = (1 + sum(1 for v in null if v <= obs)) / (len(null) + 1.0)
    return obs, sum(null) / len(null), p


def subset(seqs, limit, rng):
    idx = nf.dereplicate(seqs, limit)
    if len(idx) > MAX_SEQ:
        idx = sorted(rng.sample(idx, MAX_SEQ))
    return [seqs[i] for i in idx]


def mean_difference(seqs):
    """Mean over pairs of the fraction of shared columns at which the residues differ."""
    fr = [d / s for s, d in nf.differences(seqs) if s >= MIN_SHARED]
    return sum(fr) / len(fr) if fr else 1.0


# ---- one family, in a worker

def read_family(job):
    acc, fid, typ, raw, ss, kind = job
    rng = random.Random(SEED + int(acc[2:]))
    seqs = nf.encode(raw)
    pairs = nf.pairs_of(ss)
    out = {"acc": acc, "id": fid, "type": typ, "kind": kind, "seed": len(seqs), "width": len(seqs[0]), "pairs": len(pairs) // 2, "levels": {}}
    for label, limit in LEVELS:
        sub = subset(seqs, limit, rng)
        if len(sub) < MIN_SEQ:
            out["levels"][label] = {"n": len(sub)}
            continue
        obs, mean_null, p = test(sub, pairs, rng)
        row = {"n": len(sub), "obs": obs, "null": mean_null, "p": p, "units": len(used_units(sub, pairs)), "diff": mean_difference(sub)}
        if label == READ:
            row["sub"] = sub
            row["ss_pairs"] = pairs
        out["levels"][label] = row
    return out


def matched_power(job):
    """How often a known descent, cut to a family's size, is called nested. Returns (accession, hits, draws made)."""
    acc, n, units_wanted, diff, controls = job
    rng = random.Random(SEED * 7 + int(acc[2:]))
    hits = made = 0
    for c_acc, c_sub, c_pairs in controls:
        c_units = used_units(c_sub, c_pairs)
        if len(c_units) < units_wanted or len(c_sub) < MIN_SEQ:
            continue
        for _ in range(POWER_DRAWS):
            draw = None
            for _try in range(10):
                rows = sorted(rng.sample(range(len(c_sub)), min(n, len(c_sub))))
                keep = set(c for u in rng.sample(c_units, units_wanted) for c in u)
                cut = [[x if c in keep else -1 for c, x in enumerate(c_sub[i])] for i in rows]
                if mean_difference(cut) >= diff - POWER_SLACK:
                    draw = cut
                    break
            if draw is None:
                continue
            made += 1
            hits += test(draw, c_pairs, rng, POWER_SHUFFLES)[2] < P_NESTED
    return acc, hits, made


# ---- the report

def report(path):
    jobs, wrong = [], []
    for acc, fid, typ, names, raw, ss in nf.families(path):
        if acc in OLD_CONTROLS:
            kind = "control"
        elif acc in MOVED_CONTROLS:
            kind = "moved control"
        elif acc in NEW_CONTROLS:
            if not fid.startswith(NEW_CONTROLS[acc]):
                wrong.append((acc, fid))
                continue
            kind = "new control"
        elif "ribozyme" in typ.lower() and len(raw) >= 20:
            kind = "ribozyme"
        else:
            continue
        jobs.append((acc, fid, typ, raw, ss, kind))
    print("Nested or flat, the second method (Q-038). Rfam seed alignments. Level read: no two sequences more than %s percent identical." % READ)
    print("Statistic: mean rank, by one half of the columns, of each sequence's nearest neighbour by the other; 0.5 is chance, smaller is structure.")
    print("%d cuts into halves, %d shuffles, at most %d sequences. Nested: p < %.2f." % (SPLITS, SHUFFLES, MAX_SEQ, P_NESTED))
    print("Flat within power: p >= %.2f, at least %.0f%% of readable controls nested, and matched descents seen in at least %.0f%% of draws."
          % (P_FLAT, SENSITIVITY_NEEDED * 100, POWER_NEEDED * 100))
    for acc, fid in wrong:
        print("NOT USED as a control: %s is %s in this file, not what it was named as" % (acc, fid))
    print()
    with polite.pool(12) as pool:  # low priority, half the processors: analysis/polite.py
        results = pool.map(read_family, jobs, 1)
        by_acc = dict((r["acc"], r) for r in results)
        controls_at_level = []
        for acc in OLD_CONTROLS:
            row = by_acc.get(acc, {}).get("levels", {}).get(READ, {})
            if "sub" in row:
                controls_at_level.append((acc, row["sub"], row["ss_pairs"]))
        ctl = [r for r in results if r["kind"] != "ribozyme" and "p" in r["levels"].get(READ, {})]
        sensitivity = sum(1 for r in ctl if r["levels"][READ]["p"] < P_NESTED) / float(len(ctl)) if ctl else 0.0
        power_jobs = []
        for r in results:
            row = r["levels"].get(READ, {})
            if r["kind"] == "ribozyme" and "p" in row and row["p"] >= P_FLAT:
                power_jobs.append((r["acc"], row["n"], row["units"], row["diff"], controls_at_level))
        powers = dict((acc, (hits, made)) for acc, hits, made in pool.map(matched_power, power_jobs, 1))
    summary = []
    for r in results:
        print("%s %s  [%s]  %d seed sequences, %d columns, %d base pairs  %s" % (r["acc"], r["id"], r["type"], r["seed"], r["width"], r["pairs"], r["kind"].upper() if r["kind"] != "ribozyme" else ""))
        for label, _ in LEVELS:
            row = r["levels"][label]
            if "p" not in row:
                print("    %-3s %3d sequences: too few to read" % (label, row["n"]))
                continue
            print("    %-3s %3d sequences, %3d units, mean difference %.2f  mean rank %.3f against %.3f shuffled  p %.4f  %s"
                  % (label, row["n"], row["units"], row["diff"], row["obs"], row["null"], row["p"], "NESTED" if row["p"] < P_NESTED else ""))
        row = r["levels"].get(READ, {})
        if "p" not in row:
            verdict = "too few sequences at the level read"
        elif row["p"] < P_NESTED:
            verdict = "NESTED"
        elif r["kind"] != "ribozyme":
            verdict = "not seen"
        else:
            verdict = "CANNOT BE TOLD"
            if r["acc"] in powers:
                hits, made = powers[r["acc"]]
                if made >= 20:
                    print("    matched power: a known descent cut to this size is called nested in %d of %d draws" % (hits, made))
                    if sensitivity >= SENSITIVITY_NEEDED and hits / float(made) >= POWER_NEEDED:
                        verdict = "FLAT WITHIN POWER"
                else:
                    print("    matched power: not measurable, %d draws could be matched" % made)
        print("    verdict at the %s percent level: %s" % (READ, verdict))
        print()
        summary.append((r, verdict))
    print("=== Summary")
    for r, verdict in summary:
        row = r["levels"].get(READ, {})
        print("  %s %-26s %-14s %-36s %s" % (r["acc"], r["id"][:26], r["kind"], verdict, ("mean rank %.3f against %.3f, p %.4f" % (row["obs"], row["null"], row["p"])) if "p" in row else ""))
    print()
    old = [(r, v) for r, v in summary if r["kind"] == "control"]
    moved = [(r, v) for r, v in summary if r["kind"] == "moved control"]
    new = [(r, v) for r, v in summary if r["kind"] == "new control"]
    rib = [(r, v) for r, v in summary if r["kind"] == "ribozyme"]
    readable = [(r, v) for r, v in rib if "p" in r["levels"].get(READ, {})]
    print("Controls of the first method called nested: %d of %d readable" % (sum(1 for r, v in old if v == "NESTED"), sum(1 for r, v in old if "p" in r["levels"].get(READ, {}))))
    print("RNase P and RNase MRP, read by the first method as groups, called nested: %d of %d readable" % (sum(1 for r, v in moved if v == "NESTED"), sum(1 for r, v in moved if "p" in r["levels"].get(READ, {}))))
    print("New controls called nested: %d of %d readable (of %d named, %d not used)" % (sum(1 for r, v in new if v == "NESTED"), sum(1 for r, v in new if "p" in r["levels"].get(READ, {})), len(NEW_CONTROLS), len(wrong)))
    print("Sensitivity on all readable controls: %.2f (flat verdicts need %.2f)" % (sensitivity, SENSITIVITY_NEEDED))
    print("Ribozyme families taken by the rule: %d; readable at the level: %d; nested %d, flat within power %d, cannot be told %d"
          % (len(rib), len(readable), sum(1 for r, v in readable if v == "NESTED"), sum(1 for r, v in readable if v == "FLAT WITHIN POWER"),
             sum(1 for r, v in readable if v == "CANNOT BE TOLD")))
    return 0


# ---- constructed alignments

def descent(n, width, height, rng, limit):
    """A constructed descent on a tree whose splits are spread through its depth, close relatives removed at `limit`."""
    base = nf.constructed(4 * n, width, rng, "flat")
    sim = nf.simulate(base, {}, height, rng, nf.pure_birth)
    kept = nf.dereplicate(sim, limit)
    if len(kept) < n:
        return None
    return [sim[i] for i in sorted(rng.sample(kept, n))]


def paired_flat(n, width, rng):
    """Independent sequences in which column 2k+1 is the complement of column 2k: a form, and no history."""
    base = nf.constructed(n, width, rng, "flat")
    for r in base:
        for c in range(0, width - 1, 2):
            r[c + 1] = 3 - r[c]
    return base, dict([(c, c + 1) for c in range(0, width - 1, 2)] + [(c + 1, c) for c in range(0, width - 1, 2)])


def self_test():
    rng = random.Random(23)
    bad = 0
    cases = 0

    def case(name, good, detail=""):
        nonlocal bad, cases
        cases += 1
        print("  %s %s %s" % ("ok  " if good else "FAIL", name, detail))
        bad += not good

    d1 = [[1.0, 0.1, 0.5, 0.9], [0.1, 1.0, 0.5, 0.9], [0.5, 0.5, 1.0, 0.2], [0.9, 0.9, 0.2, 1.0]]
    case("a neighbour by one half that is nearest by the other has rank 0", one_way(d1, d1) == 0.0)
    d2 = [[1.0, 0.9, 0.5, 0.1], [0.9, 1.0, 0.5, 0.1], [0.5, 0.5, 1.0, 0.9], [0.1, 0.1, 0.9, 1.0]]
    case("and rank 1 where it is farthest by the other", one_way(d1, d2) == 1.0)
    d3 = [[1.0, 0.5, 0.5, 0.5]] * 4
    case("ties count as half", abs(one_way(d1, d3) - 0.5) < 1e-9)
    a = [[0, 1, 2, 3, 0, 1, 2, 3, 0, 1], [0, 1, 2, 3, 0, 1, 2, 3, 1, 1], [3, 1, 2, 3, 0, 1, 2, 3, 0, 1]]
    ms = [nf.masks_of(s) for s in a]
    valid = [m[0] | m[1] | m[2] | m[3] for m in ms]
    d = distances(ms, valid, (1 << 10) - 1)
    case("distances are fractions of differing columns", abs(d[0][1] - 0.1) < 1e-9 and abs(d[1][2] - 0.2) < 1e-9)
    case("a half with too few shared columns gives no distance", distances(ms, valid, 0b111)[0][1] == 1.0)
    units = nf.units_of(6, {0: 5, 5: 0})
    splits = make_splits(units, rng, 20)
    case("a base pair is never cut across the two halves", all(((a_ >> 0) & 1) == ((a_ >> 5) & 1) for a_, b_ in splits))
    case("the two halves share no column and leave none out", all(a_ & b_ == 0 and a_ | b_ == 0b111111 for a_, b_ in splits))

    hits = sum(test(nf.constructed(30, 120, rng, "tree"), {}, rng, 200)[2] < P_NESTED for _ in range(5))
    case("an alignment evolved down a tree is called nested", hits == 5, "(%d of 5)" % hits)
    hits = sum(test(nf.constructed(30, 100, rng, "flat"), {}, rng, 200)[2] < P_NESTED for _ in range(30))
    case("independent draws from column compositions are not", hits <= 2, "(%d of 30 called nested)" % hits)
    hits = sum(test(nf.constructed(30, 100, rng, "two"), {}, rng, 200)[2] < P_NESTED for _ in range(30))
    case("nor independent sequences of two compositions", hits <= 3, "(%d of 30 called nested)" % hits)
    hits = 0
    for _ in range(20):
        al, pr = paired_flat(30, 100, rng)
        hits += test(al, pr, rng, 200)[2] < P_NESTED
    case("nor independent sequences that share base pairs, the pairs being kept as units", hits <= 2, "(%d of 20 called nested)" % hits)
    made = seen = 0
    for _ in range(10):
        al = descent(30, 100, 1.0, rng, 0.80)
        if al is not None:
            made += 1
            seen += test(al, {}, rng, 200)[2] < P_NESTED
    case("a descent is still seen once close relatives are removed", made >= 8 and seen >= 0.8 * made, "(%d of %d)" % (seen, made))
    # the statistic turned upside down must lose the tree: a check that has not been seen to fail is not a check
    al = nf.constructed(30, 120, rng, "tree")
    units = nf.units_of(120, {})
    splits = make_splits(units, rng)
    obs = 1.0 - agreement(al, splits)
    null = [1.0 - agreement(nf.shuffled(al, units, rng), splits) for _ in range(100)]
    case("the same tree is missed by the statistic turned upside down", (1 + sum(1 for v in null if v <= obs)) / 101.0 > 0.5)
    print("Self-test: %d of %d constructed cases as expected." % (cases - bad, cases))
    return 1 if bad else 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        raise SystemExit(__doc__)
    sys.exit(report(args[0]))
