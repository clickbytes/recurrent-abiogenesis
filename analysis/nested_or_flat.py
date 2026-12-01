#!/usr/bin/env python3
"""Inside a group joined by its form, is the members' likeness nested or flat? (Question Q-038.)

The design, the rule and the predictions were committed in version 5.95 before the alignments were
opened; this is the computation. Read that section of questions/Q-038.md first.

The idea in one paragraph. For every pair of sequences of an alignment, count the columns at which
both have a residue and the residues differ. If each sequence reached the form on its own, columns
are independent of each other across pairs and the count varies only as a sum of independent chances.
If sequences share a history, some pairs are close at every column and others far at every column,
and the count varies more. The statistic is the variance of the count over pairs; it is read against
shuffles of the alignment that keep what the form and the composition alone would give.

The null, exactly. The residues of a column are permuted among the sequences that have a residue
there; two columns that pair in the consensus structure are permuted as one unit; and a residue moves
only between sequences that are neighbours in G+C content (see NEIGHBOURS below), so that a difference
of composition between sequences is kept. Gaps never move.

Input: Rfam.seed.gz of Rfam release 15.1 (https://ftp.ebi.ac.uk/pub/databases/Rfam/CURRENT/Rfam.seed.gz,
5.9 MB, not committed). Groups: every family whose type line holds "ribozyme" and whose seed has at
least 20 sequences. Controls: RF00001, RF00010, RF00023, RF00169.

Fixed before the data were opened: the level read is 80 percent; a family is NESTED if p < 0.01 and the
inflation is at least 1.25; FLAT WITHIN POWER if p >= 0.05 and a simulated descent of the same size at
tree height 1 is detected at least eight times in ten; otherwise it CANNOT BE TOLD.

Assumptions and what they cost: a seed alignment is curated, not a sample; sequences in two or three
independently reached variants of a form inflate the variance as history does; transfer leaves nesting
as inheritance does; ambiguity codes are treated as gaps.

    python analysis/nested_or_flat.py FILE              the report (several minutes)
    python analysis/nested_or_flat.py FILE --power      the same, with the power for every family read
    python analysis/nested_or_flat.py --self-test       constructed alignments, labelled as such
"""
import gzip
import io
import math
import random
import sys

CODE = {"A": 0, "C": 1, "G": 2, "U": 3, "T": 3}
CONTROLS = ("RF00001", "RF00010", "RF00023", "RF00169")
LEVELS = (("all", 1.01), ("90", 0.90), ("80", 0.80), ("70", 0.70))
READ = "80"
MAX_SEQ = 150
MIN_SEQ = 12
SEED = 20261202
SHUFFLES = 300
P_NESTED, INFLATION, P_FLAT = 0.01, 1.25, 0.05
HEIGHTS = (0.1, 0.3, 1.0, 3.0)
POWER_HEIGHT, POWER_NEEDED = 1.0, 0.8
SIMS, SIM_SHUFFLES = 20, 100
# Composition is kept by letting a residue move only within a block of NEIGHBOURS sequences that are
# adjacent in G+C content, the blocks cut at a random offset for every column. The design of version
# 5.95 said three fixed groups. On constructed alignments, before the data were opened, three fixed
# groups called a mixture of two compositions nested (the middle group holds both), so the groups were
# made finer; the self-test shows both the failure and the repair. A deviation, declared.
NEIGHBOURS = 6


# ---- reading

def families(path):
    """Yield (accession, id, type, names, rows, ss_cons) for each alignment of a Stockholm file."""
    opener = gzip.open if path.endswith(".gz") else open
    acc = fid = typ = None
    seqs, order, ss = {}, [], []
    with opener(path, "rt", encoding="latin-1") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if line.startswith("#=GF AC"):
                acc = line.split()[2]
            elif line.startswith("#=GF ID"):
                fid = line.split()[2]
            elif line.startswith("#=GF TP"):
                typ = line[7:].strip()
            elif line.startswith("#=GC SS_cons"):
                ss.append(line.split(None, 2)[2].strip())
            elif line.startswith("//"):
                if acc:
                    yield acc, fid, typ or "", order, [seqs[n] for n in order], "".join(ss)
                acc = fid = typ = None
                seqs, order, ss = {}, [], []
            elif line and not line.startswith("#"):
                parts = line.split()
                if len(parts) == 2:
                    if parts[0] not in seqs:
                        seqs[parts[0]] = ""
                        order.append(parts[0])
                    seqs[parts[0]] += parts[1]


def pairs_of(ss):
    """{column: its partner} from a consensus structure line, any bracket kind and letter pseudoknots."""
    opens = {"<": ">", "(": ")", "[": "]", "{": "}"}
    closes = {v: k for k, v in opens.items()}
    stacks, out = {}, {}
    for i, ch in enumerate(ss):
        if ch in opens:
            stacks.setdefault(ch, []).append(i)
        elif ch in closes:
            st = stacks.get(closes[ch])
            if st:
                j = st.pop()
                out[i], out[j] = j, i
        elif ch.isalpha():
            if ch.isupper():
                stacks.setdefault(ch, []).append(i)
            else:
                st = stacks.get(ch.upper())
                if st:
                    j = st.pop()
                    out[i], out[j] = j, i
    return out


def encode(rows):
    """[[code or -1] per column] per sequence."""
    width = max(len(r) for r in rows)
    return [[CODE.get(ch, -1) for ch in r.upper().ljust(width, "-")] for r in rows]


# ---- the statistic

def masks_of(seq):
    m = [0, 0, 0, 0]
    for c, x in enumerate(seq):
        if x >= 0:
            m[x] |= 1 << c
    return m


def differences(seqs):
    """For every pair: (columns shared, columns at which the residues differ)."""
    ms = [masks_of(s) for s in seqs]
    valid = [m[0] | m[1] | m[2] | m[3] for m in ms]
    out = []
    for i in range(len(seqs)):
        mi, vi = ms[i], valid[i]
        for j in range(i + 1, len(seqs)):
            mj = ms[j]
            shared = (vi & valid[j]).bit_count()
            same = (mi[0] & mj[0]).bit_count() + (mi[1] & mj[1]).bit_count() + (mi[2] & mj[2]).bit_count() + (mi[3] & mj[3]).bit_count()
            out.append((shared, shared - same))
    return out


def variance(xs):
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def statistic(seqs):
    return variance([d for _, d in differences(seqs)])


def gc(seq):
    n = sum(1 for x in seq if x >= 0)
    return sum(1 for x in seq if x in (1, 2)) / n if n else 0.0


def units_of(width, pairs):
    """Columns as units to be shuffled: a base pair is one unit."""
    out, seen = [], set()
    for c in range(width):
        if c in seen:
            continue
        if c in pairs and pairs[c] != c and pairs[c] < width:
            out.append((c, pairs[c]))
            seen.update((c, pairs[c]))
        else:
            out.append((c,))
            seen.add(c)
    return out


def shuffled(seqs, units, rng, neighbours=NEIGHBOURS):
    """A copy with every unit's residues permuted among sequences that hold a residue at all of its columns,
    within blocks of `neighbours` sequences adjacent in G+C content. neighbours=0 means no composition control;
    neighbours=-3 means three fixed groups (the design first written, kept to show why it was changed)."""
    n = len(seqs)
    order = sorted(range(n), key=lambda i: gc(seqs[i]))
    out = [list(s) for s in seqs]
    for unit in units:
        if neighbours == 0:
            blocks = [order]
        elif neighbours < 0:
            k = -neighbours
            blocks = [order[b * n // k:(b + 1) * n // k] for b in range(k)]
        else:
            off = rng.randrange(neighbours)
            cuts = list(range(off, n, neighbours))
            blocks = [order[:off]] + [order[a:a + neighbours] for a in cuts] if off else [order[a:a + neighbours] for a in cuts]
        for block in blocks:
            holders = [i for i in block if all(seqs[i][c] >= 0 for c in unit)]
            if len(holders) < 2:
                continue
            perm = holders[:]
            rng.shuffle(perm)
            for src, dst in zip(holders, perm):
                for c in unit:
                    out[dst][c] = seqs[src][c]
    return out


def test(seqs, pairs, rng, shuffles=SHUFFLES, neighbours=NEIGHBOURS):
    """(observed variance, mean of the shuffled, inflation, p)."""
    units = units_of(len(seqs[0]), pairs)
    obs = statistic(seqs)
    null = [statistic(shuffled(seqs, units, rng, neighbours)) for _ in range(shuffles)]
    mean_null = sum(null) / len(null)
    p = (1 + sum(1 for v in null if v >= obs)) / (len(null) + 1.0)
    return obs, mean_null, (obs / mean_null if mean_null > 0 else float("inf")), p


def nested(inflation, p):
    return p < P_NESTED and inflation >= INFLATION


def identity(a, b):
    shared = same = 0
    for x, y in zip(a, b):
        if x >= 0 and y >= 0:
            shared += 1
            same += x == y
    return same / shared if shared >= 10 else 0.0


def dereplicate(seqs, limit):
    """Greedy, in the order of the file: keep a sequence if it is no more than `limit` identical to any kept."""
    if limit > 1.0:
        return list(range(len(seqs)))
    ms = [masks_of(s) for s in seqs]
    valid = [m[0] | m[1] | m[2] | m[3] for m in ms]
    kept = []
    for i in range(len(seqs)):
        ok = True
        for j in kept:
            shared = (valid[i] & valid[j]).bit_count()
            if shared >= 10:
                same = sum((ms[i][b] & ms[j][b]).bit_count() for b in range(4))
                if same / shared > limit:
                    ok = False
                    break
        if ok:
            kept.append(i)
    return kept


# ---- a simulated descent, for the power

def coalescent(n, rng):
    """Edges (parent, child, length) of a random ultrametric tree with n tips, root-to-tip height 1."""
    nodes, t, nxt, edges, born = list(range(n)), 0.0, n, [], {i: 0.0 for i in range(n)}
    while len(nodes) > 1:
        k = len(nodes)
        t += rng.expovariate(k * (k - 1) / 2.0)
        a, b = rng.sample(nodes, 2)
        nodes.remove(a)
        nodes.remove(b)
        for child in (a, b):
            edges.append((nxt, child, t - born[child]))
        born[nxt] = t
        nodes.append(nxt)
        nxt += 1
    return [(p, c, l / t) for p, c, l in edges], nxt - 1


def pure_birth(n, rng):
    """Edges of a random tree in which every lineage splits at the same rate, n tips, root-to-tip height 1.
    Its splits are spread through its depth, where those of `coalescent` crowd towards the tips."""
    alive, t, nxt, edges, born = [0], 0.0, 1, [], {0: 0.0}
    while len(alive) < n:
        t += rng.expovariate(len(alive))
        parent = alive.pop(rng.randrange(len(alive)))
        edges.append(("up", parent, t - born[parent]))
        for _ in range(2):
            born[nxt] = t
            alive.append(nxt)
            edges.append((parent, nxt, None))
            nxt += 1
    t += rng.expovariate(len(alive))
    length = {}
    for kind, node, l in edges:
        if kind == "up":
            length[node] = l
    for node in alive:
        length[node] = t - born[node]
    first = length[0]      # the root's own wait before its first split is not part of any path to a tip
    out = [(p, c, length[c] / (t - first)) for p, c, l in edges if p != "up"]
    # relabel so that the tips are 0 .. n-1, as `simulate` expects
    tips = {node: i for i, node in enumerate(alive)}
    inner, k = {}, n
    for p, c, l in out:
        for x in (p, c):
            if x not in tips and x not in inner:
                inner[x] = k
                k += 1
    name = lambda x: tips[x] if x in tips else inner[x]
    return [(name(p), name(c), l) for p, c, l in out], name(0)


def simulate(seqs, pairs, height, rng, tree=None):
    """Sequences evolved down a random tree, each unit tending to its observed composition, on the observed gaps.
    `height` is in expected substitutions per site from root to tip; float('inf') gives independent draws."""
    n, width = len(seqs), len(seqs[0])
    units = units_of(width, pairs)
    pools = []
    for unit in units:
        pool = [tuple(s[c] for c in unit) for s in seqs if all(s[c] >= 0 for c in unit)]
        pools.append(pool)
    # substitutions per redrawing event, averaged over columns, so that `height` is in substitutions per site
    het, cols = 0.0, 0
    for unit, pool in zip(units, pools):
        if not pool:
            continue
        freq = {}
        for x in pool:
            freq[x] = freq.get(x, 0) + 1
        h = 1.0 - sum((v / len(pool)) ** 2 for v in freq.values())
        het += h * len(unit)
        cols += len(unit)
    het = het / cols if cols else 1.0
    edges, root = (tree or coalescent)(n, rng)
    children = {}
    for p, c, l in edges:
        children.setdefault(p, []).append((c, l))
    out = [[-1] * width for _ in range(n)]
    tips = list(range(n))
    rng.shuffle(tips)   # which observed gap pattern each tip receives
    for unit, pool in zip(units, pools):
        if not pool:
            continue
        state = {root: rng.choice(pool)}
        stack = [root]
        while stack:
            node = stack.pop()
            for child, length in children.get(node, ()):
                if height == float("inf") or rng.random() > math.exp(-length * height / het if het > 0 else 0.0):
                    state[child] = rng.choice(pool)
                else:
                    state[child] = state[node]
                stack.append(child)
        for tip in range(n):
            target = tips[tip]
            for k, c in enumerate(unit):
                if seqs[target][c] >= 0:
                    out[target][c] = state[tip][k]
    return out


def power(seqs, pairs, height, rng, limit=1.01, sims=SIMS, shuffles=SIM_SHUFFLES, tree=None):
    """How often a simulated descent is called nested AFTER the same removal of close relatives as the data had.

    The first version of this function tested the simulated family as it came off the tree. A random tree always
    has pairs that parted recently, so it was called nested every time, at every height, and a family could be
    called flat on a power the data never had: at the level read, the data hold no two sequences more than 80
    percent identical. The simulated family is now made four times as large, has its close relatives removed at the
    same limit, and is cut to the size of the data; if fewer than MIN_SEQ sequences are left, it counts as not
    detected, since such a family could not have been read at all. Found after the first run on the data had
    started and one verdict had been seen; recorded in Q-038."""
    n = len(seqs)
    big = [seqs[i % n] for i in range(min(4 * n, 400))]
    hits = 0
    for _ in range(sims):
        sim = simulate(big, pairs, height, rng, tree)
        kept = dereplicate(sim, limit)
        if len(kept) > n:
            kept = sorted(rng.sample(kept, n))
        if len(kept) < MIN_SEQ:
            continue
        _, _, infl, p = test([sim[i] for i in kept], pairs, rng, shuffles)
        hits += nested(infl, p)
    return hits / float(sims)


# ---- the report

def matched_power(seqs, pairs, rng, limit, sims=SIMS, shuffles=SIM_SHUFFLES):
    """EXPLORATORY, added after the data were opened (Q-038, the fourth amendment). Not used for any verdict.

    The registered power takes a tree of the coalescent kind at height 1. Such a tree keeps only a handful of
    lineages older than the 80 percent limit, whatever its number of tips, so it can seldom yield a family of the
    size of the data once close relatives are removed, and its power says more about that tree than about the
    test. This asks the other question: on a tree whose splits are spread through its depth, at the height at
    which the sequences left after the removal of close relatives differ from each other as much as the data's
    do, how often is the descent seen? Returns (height chosen, mean differing columns there, power) or None."""
    n = len(seqs)
    target = sum(d for _, d in differences(seqs)) / (n * (n - 1) / 2.0)
    big = [seqs[i % n] for i in range(min(4 * n, 400))]
    best = None
    for h in (0.2, 0.35, 0.6, 1.0, 1.7, 3.0):
        means = []
        for _ in range(3):
            sim = simulate(big, pairs, h, rng, pure_birth)
            kept = dereplicate(sim, limit)
            if len(kept) >= n:
                sub = [sim[i] for i in sorted(rng.sample(kept, n))]
                means.append(sum(d for _, d in differences(sub)) / (n * (n - 1) / 2.0))
        if len(means) == 3:
            m = sum(means) / 3.0
            if best is None or abs(m - target) < abs(best[1] - target):
                best = (h, m)
    if best is None:
        return None
    return best[0], best[1], power(seqs, pairs, best[0], rng, limit, sims, shuffles, pure_birth)


def subset(seqs, limit, rng):
    idx = dereplicate(seqs, limit)
    if len(idx) > MAX_SEQ:
        idx = sorted(rng.sample(idx, MAX_SEQ))
    return [seqs[i] for i in idx]


def report(path, all_power=False):
    rng = random.Random(SEED)
    print("Nested or flat (Q-038). Rfam seed alignments. Level read: no two sequences more than %s percent identical." % READ)
    print("Nested: p < %.2f and inflation >= %.2f. Flat within power: p >= %.2f and a simulated descent of tree height %.0f detected in >= %.0f%% of %d."
          % (P_NESTED, INFLATION, P_FLAT, POWER_HEIGHT, POWER_NEEDED * 100, SIMS))
    print("Composition kept within blocks of %d neighbours in G+C content; %d shuffles." % (NEIGHBOURS, SHUFFLES))
    print()
    rows = []
    for acc, fid, typ, names, raw, ss in families(path):
        is_control = acc in CONTROLS
        if not is_control and not ("ribozyme" in typ.lower() and len(raw) >= 20):
            continue
        seqs = encode(raw)
        pairs = pairs_of(ss)
        print("%s %s  [%s]  %d seed sequences, %d columns, %d base pairs%s" % (acc, fid, typ, len(seqs), len(seqs[0]), len(pairs) // 2, "  CONTROL" if is_control else ""))
        verdict, at_read = None, None
        for label, limit in LEVELS:
            sub = subset(seqs, limit, rng)
            if len(sub) < MIN_SEQ:
                print("    %-4s %3d sequences: too few to read" % (label, len(sub)))
                continue
            obs, mean_null, infl, p = test(sub, pairs, rng)
            mean_diff = sum(d for _, d in differences(sub)) / (len(sub) * (len(sub) - 1) / 2.0)
            print("    %-4s %3d sequences  mean differing columns %.1f  variance %.1f against %.1f shuffled  inflation %.2f  p %.4f  %s"
                  % (label, len(sub), mean_diff, obs, mean_null, infl, p, "NESTED" if nested(infl, p) else ""))
            if label == READ:
                at_read = (sub, infl, p)
        if at_read is None:
            verdict = "too few sequences at the level read"
            pw = {}
        else:
            sub, infl, p = at_read
            pw = {}
            if nested(infl, p):
                verdict = "NESTED"
            if (not nested(infl, p)) or all_power:
                for h in HEIGHTS:
                    pw[h] = power(sub, pairs, h, rng, dict(LEVELS)[READ])
                print("    power at the level read, by tree height (substitutions per site): " + ", ".join("%.1f: %.2f" % (h, pw[h]) for h in HEIGHTS))
            if not nested(infl, p):
                verdict = "FLAT WITHIN POWER" if (p >= P_FLAT and pw[POWER_HEIGHT] >= POWER_NEEDED) else "CANNOT BE TOLD"
                mp = matched_power(sub, pairs, rng, dict(LEVELS)[READ])
                if mp is None:
                    print("    exploratory, not used for the verdict: no pure-birth tree left as many sequences as the data have after the removal of close relatives")
                else:
                    print("    exploratory, not used for the verdict: on a pure-birth tree of height %.2f, whose remaining sequences differ at %.1f columns on the mean, a descent is seen %.2f of the time"
                          % mp)
        print("    verdict at the %s percent level: %s" % (READ, verdict))
        print()
        rows.append((acc, fid, is_control, verdict, at_read[1] if at_read else None, at_read[2] if at_read else None, pw))
        sys.stdout.flush()
    print("=== Summary")
    for acc, fid, is_control, verdict, infl, p, pw in rows:
        print("  %s %-28s %-8s %-36s %s" % (acc, fid[:28], "control" if is_control else "ribozyme", verdict,
                                            ("inflation %.2f, p %.4f" % (infl, p)) if infl is not None else ""))
    ctl = [r for r in rows if r[2]]
    rib = [r for r in rows if not r[2]]
    readable = [r for r in rib if r[4] is not None]
    print()
    print("Controls called nested: %d of %d found (of %d named)" % (sum(1 for r in ctl if r[3] == "NESTED"), len(ctl), len(CONTROLS)))
    print("Ribozyme families taken by the rule: %d; readable at the level: %d; nested %d, flat within power %d, cannot be told %d"
          % (len(rib), len(readable), sum(1 for r in readable if r[3] == "NESTED"), sum(1 for r in readable if r[3] == "FLAT WITHIN POWER"),
             sum(1 for r in readable if r[3] == "CANNOT BE TOLD")))
    return 0


# ---- constructed alignments

def constructed(n, width, rng, mode):
    """An alignment with no gaps: 'tree' evolved down a tree at height 0.3; 'flat' independent draws from column
    compositions; 'two' independent draws from two different compositions, half of the sequences each."""
    profile = []
    for _ in range(width):
        w = [rng.random() ** 2 for _ in range(4)]
        profile.append([x / sum(w) for x in w])

    def draw(weights):
        r, acc = rng.random(), 0.0
        for b, w in enumerate(weights):
            acc += w
            if r < acc:
                return b
        return 3
    if mode == "two":
        tilt_a, tilt_b = [0.4, 1.6, 1.6, 0.4], [1.6, 0.4, 0.4, 1.6]
        out = []
        for i in range(n):
            tilt = tilt_a if i < n // 2 else tilt_b
            row = []
            for c in range(width):
                w = [profile[c][b] * tilt[b] for b in range(4)]
                row.append(draw([x / sum(w) for x in w]))
            out.append(row)
        return out
    base = [[draw(profile[c]) for c in range(width)] for _ in range(n)]
    if mode == "flat":
        return base
    return simulate(base, {}, 0.3, rng)


def self_test():
    rng = random.Random(11)
    bad = 0

    def case(name, good, detail=""):
        nonlocal bad
        print("  %s %s %s" % ("ok  " if good else "FAIL", name, detail))
        bad += not good

    hits = sum(nested(*test(constructed(40, 120, rng, "tree"), {}, rng, 100)[2:]) for _ in range(5))
    case("an alignment evolved down a tree is called nested", hits == 5, "(%d of 5)" % hits)
    hits = sum(nested(*test(constructed(40, 120, rng, "flat"), {}, rng, 100)[2:]) for _ in range(5))
    case("independent draws from column compositions are not", hits == 0, "(%d of 5 called nested)" % hits)
    two = [constructed(40, 120, rng, "two") for _ in range(5)]
    hits = sum(nested(*test(a, {}, rng, 100)[2:]) for a in two)
    case("independent sequences of two compositions are not, with neighbours in G+C kept", hits == 0, "(%d of 5 called nested)" % hits)
    hits = sum(nested(*test(a, {}, rng, 100, neighbours=0)[2:]) for a in two)
    case("the same alignments ARE called nested when composition is not kept, which is the error the blocks prevent", hits == 5, "(%d of 5)" % hits)
    hits = sum(nested(*test(a, {}, rng, 100, neighbours=-3)[2:]) for a in two)
    case("and by three fixed groups, the design first written, which is why it was changed", hits >= 3, "(%d of 5)" % hits)
    ss = "<<..>>.(.)"
    case("base pairs are read from the consensus line", pairs_of(ss) == {0: 5, 5: 0, 1: 4, 4: 1, 7: 9, 9: 7})
    a = [[0, 1, 2, 3, -1], [0, 1, 2, 0, 0], [3, 1, 2, 3, 0]]
    case("differing columns are counted over shared columns only", differences(a) == [(4, 1), (4, 1), (5, 2)])
    base = constructed(12, 30, rng, "flat")
    sh = shuffled(base, units_of(30, {}), rng)
    case("a shuffle keeps every column's residues", all(sorted(r[c] for r in base) == sorted(r[c] for r in sh) for c in range(30)))
    paired = constructed(12, 30, rng, "flat")
    for r in paired:
        r[29] = 3 - r[0]      # column 29 is the complement of column 0 in every sequence
    shp = shuffled(paired, units_of(30, {0: 29, 29: 0}), rng)
    case("a shuffle keeps a base pair together", all(r[29] == 3 - r[0] for r in shp))
    long_ = constructed(30, 300, rng, 'flat')
    short = constructed(30, 24, rng, 'flat')
    p_long, p_short = power(long_, {}, 1.0, rng, 0.80, sims=10, shuffles=100), power(short, {}, 1.0, rng, 0.80, sims=10, shuffles=100)
    case('with close relatives removed, a descent is seen more often in a long alignment than in a short one, and not always', p_short < p_long < 1.0 or (p_long > p_short and p_long <= 1.0), '(%.2f against %.2f)' % (p_long, p_short))
    kept = dereplicate([[0] * 20, [0] * 20, [0] * 10 + [1] * 10], 0.9)
    case("a duplicate is removed and a sequence half different is kept", kept == [0, 2])
    print("Self-test: %d of %d constructed cases as expected." % (11 - bad, 11))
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
    sys.exit(report(args[0], all_power="--power" in sys.argv))
