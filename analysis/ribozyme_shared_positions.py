#!/usr/bin/env python3
"""How many positions do the HDV ribozyme and the ribozyme of the CPEB3 gene share? (question Q-045)

Supplement D.5 closes one historical candidate, the ribozyme of hepatitis delta virus, by a relative: a
ribozyme in an intron of the mammalian gene CPEB3, which the one source found for that closure calls
"structurally and biochemically related". Whether that likeness is of letters or of fold decides what the
count of Q-042 can say about it: a pool of random sequences is expected to hold a given run of about 21 to 30
positions that must be right together, and no more (analysis/pool_arithmetic.py).

THE DESIGN, THE GATE AND THE READING RULE BELOW WERE WRITTEN IN VERSION 5.138, ON 2 DECEMBER 2026, BEFORE
EITHER SEQUENCE OR EITHER STRUCTURE WAS FETCHED. Question Q-045 holds the prediction made with them.

Inputs
    The seed alignments of two families of the Rfam database, release 15.1, in Stockholm format:
    RF00622, CPEB3_ribozyme, and RF00094, HDV_ribozyme. Each holds its rows and one line of consensus
    structure. Kept in analysis/ribozyme-positions/ with their addresses and checksums.

The measure, by structure
  * A column of a family is kept when at least half of the family's rows hold a letter in it.
  * The consensus structure of each family is read into stems. A stem is a run of pairs each inside the
    one before, with no paired column between them on either side; unpaired columns may lie between.
  * Each stem has two strands, and the order in which the strands of all stems come along the sequence
    is the family's pattern: for a hairpin 1 1, for a pseudoknot 1 2 1 2.
  * THE GATE. The two families must have the same pattern, with three stems or more. If they do not, the
    stems of one pair are set aside in both and the patterns compared again, then those of two pairs,
    then of three; what is set aside is printed and its columns are treated as unpaired. If no pattern
    is common by then, the two structures cannot be set helix upon helix, nothing by structure is
    reported as a result, and the step is not done.
  * Stem is set against stem in the order of the pattern, pair against pair. Where one stem is the
    longer, the shorter is set against its outer end or against its inner end, whichever shares more
    letters. The unpaired stretch before the first strand, between each two strands and after the last
    is set against the stretch in the same place, and the two stretches are aligned on their letters by
    the function Section 23.1 uses (satellite_comparison.align).
  * The positions compared are those set against each other in which both sequences hold a letter, and
    the positions shared are those holding the same letter (U and T being one letter).
  * Unrelated sequences share positions too, and two of the steps above choose by letters, which finds
    more. So the whole procedure is run again with the letters of the second sequence put in random
    order among its own columns, SHUFFLES times; p is the median share of compared positions that those
    runs find shared.
  * The figure read is k = (shared - p * compared) / (1 - p): the number of positions that had to be the
    same, beyond chance, to give the count. A second finding that had to match the first at k positions,
    and matched elsewhere only by chance, gives this figure.
  * Every different row of the one family is set against every different row of the other.

Two measures tried on constructed cases and dropped, before any sequence or structure was fetched
  * Aligning the two strings of classes (opens a pair, closes a pair, unpaired) column by column. On
    two made-up structures of one fold it set partners against partners for 0.69 of the paired columns,
    and on a made-up structure of another fold for 0.75: it could not tell the two cases apart.
  * Letters alone, which stays below, printed and not read.

The measure by letters alone, beside it
    Two sequences with their gaps removed, aligned by the same function on their letters, the columns
    holding the same letter counted, and the same for shuffles of the second. Constructed cases run before
    any sequence was fetched show what this cannot do: two identical sequences of 70 letters stand only
    about 31 above their shuffles, because such an alignment finds some 39 shared letters in 70 between
    sequences that have nothing in common. It is printed and is not read.

The reading rule, on the largest k of any pair
  * 30 or more: the two families share more positions than any laboratory pool is expected to hold, and
    the count says descent, as it does for the satellite RNA of Section 23.1.
  * 21 to 29: inside the range the count leaves open.
  * Below 21: the letters shared do not by themselves decide between descent and a second finding of the
    same fold. The closure then rests on what the fold and the chemistry show, which this script does
    not measure.

What the measure cannot see, said before it is run
  * Positions that are the same are not positions that must be the same: k is an upper bound on what
    either descent or a second finding has to account for.
  * Paired positions that changed together are not the same letter at all. A likeness of structure can be
    complete with few shared letters, and this count would call it nothing.
  * Stems are set against stems by their order and not by their names in the literature. A stem that one
    family's curators drew and the other's did not is set aside by the gate, and its letters are then
    compared as unpaired.
  * Taking the largest of several hundred pairs raises the figure by chance.
  * For scale, the pairs inside each family are counted on the family's own columns: those are relatives.

Added in version 5.139, after the result had been seen
    Where the shared letters lie: for each stem and each unpaired stretch, the share of compared positions
    that hold the same letter, summed over all pairs, beside the same share for shuffled letters. It is
    printed under a line that says it is not part of the test, and uses a random sequence of its own, so
    that the lines of the test are the same with and without it.

Usage
    python analysis/ribozyme_shared_positions.py              the count, from the two files kept
    python analysis/ribozyme_shared_positions.py --self-test  constructed cases, labelled as such
"""
import hashlib
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from satellite_comparison import align  # noqa: E402  (one aligner in this repository, not two)

DATA = os.path.join(HERE, "ribozyme-positions")
FAMILIES = (("RF00622", "CPEB3_ribozyme"), ("RF00094", "HDV_ribozyme"))
SHUFFLES = 200
LETTER_SHUFFLES = 100
SEED = 20261202
MIN_STEMS = 3
LONGEST_SET_ASIDE = 3             # stems of up to this many pairs may be set aside by the gate
POOL_LOW, POOL_HIGH = 21, 30      # what a laboratory pool is expected to hold, from pool_arithmetic.py
OPENING, CLOSING = "<([{", ">)]}"


def parse_stockholm(text):
    """(rows, structure): rows as [(name, aligned string)], blocks of one name joined; the SS_cons line."""
    order, rows, structure = [], {}, []
    for line in text.splitlines():
        if line.startswith("#=GC SS_cons"):
            structure.append(line.split()[-1])
            continue
        if not line.strip() or line.startswith("#") or line.startswith("//"):
            continue
        parts = line.split()
        if len(parts) != 2:
            continue
        name, chunk = parts
        if name not in rows:
            rows[name] = []
            order.append(name)
        rows[name].append(chunk)
    return [(name, "".join(rows[name])) for name in order], "".join(structure)


def identifier(text):
    """The family's own name for itself, from the line `#=GF ID`."""
    for line in text.splitlines():
        if line.startswith("#=GF ID"):
            return line.split()[-1]
    return ""


def letter(c):
    """A, C, G or T for a residue, an empty string for a gap."""
    c = c.upper()
    return "T" if c == "U" else (c if c.isalpha() else "")


def ungapped(row):
    return "".join(letter(c) for c in row)


def distinct(rows):
    """One row for each different sequence, the first name kept."""
    seen, out = set(), []
    for name, row in rows:
        key = ungapped(row)
        if key and key not in seen:
            seen.add(key)
            out.append((name, row))
    return out


def partners(structure):
    """{column: its partner} for every paired column. Brackets of each kind nest; a capital letter opens a
    pair that the same letter in lower case closes."""
    stacks, pairs = {}, {}
    for i, c in enumerate(structure):
        if c in OPENING or (c.isalpha() and c.isupper()):
            stacks.setdefault(c, []).append(i)
        elif c in CLOSING or (c.isalpha() and c.islower()):
            key = OPENING[CLOSING.index(c)] if c in CLOSING else c.upper()
            if not stacks.get(key):
                raise ValueError("a pair is closed at column %d that was never opened" % (i + 1))
            j = stacks[key].pop()
            pairs[i], pairs[j] = j, i
    left = sum(len(s) for s in stacks.values())
    if left:
        raise ValueError("%d pairs are opened and never closed" % left)
    return pairs


def kept_columns(rows, share=0.5):
    """Columns in which at least that share of the rows hold a letter."""
    width = len(rows[0][1])
    return [i for i in range(width) if sum(1 for _, row in rows if letter(row[i])) >= share * len(rows)]


def stems(structure, kept):
    """Stems as lists of pairs (i, j), outermost first, in the order of their first columns. Only pairs with
    both columns kept count. A pair joins the stem of the pair before it when it lies inside that pair and no
    paired column stands between them on either side."""
    keep = set(kept)
    pairs = partners(structure)
    paired = sorted(i for i in pairs if i in keep and pairs[i] in keep)
    opening = [(i, pairs[i]) for i in paired if pairs[i] > i]
    out = []
    for i, j in opening:
        if out:
            pi, pj = out[-1][-1]
            between = [c for c in paired if pi < c < i or j < c < pj]
            if pi < i and j < pj and not between:
                out[-1].append((i, j))
                continue
        out.append([(i, j)])
    return out


def pattern(found):
    """The order of the strands of all stems along the sequence, stems numbered by first appearance."""
    tokens = sorted([(stem[0][0], n) for n, stem in enumerate(found)] + [(stem[-1][1], n) for n, stem in enumerate(found)])
    names = {}
    return tuple(names.setdefault(n, len(names) + 1) for _, n in tokens)


def common_pattern(structure_a, kept_a, structure_b, kept_b):
    """(pairs set aside, stems of a, stems of b), or None when no pattern is common: THE GATE."""
    all_a, all_b = stems(structure_a, kept_a), stems(structure_b, kept_b)
    for aside in range(0, LONGEST_SET_ASIDE + 1):
        sa = [s for s in all_a if len(s) > aside]
        sb = [s for s in all_b if len(s) > aside]
        if len(sa) >= MIN_STEMS and pattern(sa) == pattern(sb):
            return aside, sa, sb
    return None


def stretches(found, kept):
    """The kept columns before the first strand, between each two strands, and after the last."""
    spans = sorted([(stem[0][0], stem[-1][0]) for stem in found] + [(stem[-1][1], stem[0][1]) for stem in found])
    out, start = [], -1
    for lo, hi in spans:
        out.append([c for c in kept if start < c < lo])
        start = hi
    out.append([c for c in kept if c > start])
    return out


def layout(structure_a, kept_a, structure_b, kept_b):
    """What is set against what: (pairs set aside, [(stem of a, stem of b)], [(stretch of a, stretch of b)])."""
    got = common_pattern(structure_a, kept_a, structure_b, kept_b)
    if got is None:
        return None
    aside, sa, sb = got
    return aside, list(zip(sa, sb)), list(zip(stretches(sa, kept_a), stretches(sb, kept_b)))


def parts(letters_a, letters_b, plan):
    """[(shared, compared)] for each stem and then each unpaired stretch of the layout, for two sequences
    given as {column: letter}."""
    _, stem_pairs, stretch_pairs = plan
    out = []
    for stem_a, stem_b in stem_pairs:
        n = min(len(stem_a), len(stem_b))
        best = None
        for offset_a, offset_b in ((0, 0), (len(stem_a) - n, len(stem_b) - n)):
            s = c = 0
            for r in range(n):
                for side in (0, 1):
                    x = letters_a.get(stem_a[offset_a + r][side])
                    y = letters_b.get(stem_b[offset_b + r][side])
                    if x and y:
                        c += 1
                        s += x == y
            if best is None or s > best[0]:
                best = (s, c)
        out.append(best)
    for stretch_a, stretch_b in stretch_pairs:
        xa = "".join(letters_a.get(c, "") for c in stretch_a)
        xb = "".join(letters_b.get(c, "") for c in stretch_b)
        if xa and xb:
            columns, _ = align(xa, xb)
            out.append((sum(1 for q, r, _ in columns if q == r and q != "-"),
                        sum(1 for q, r, _ in columns if q != "-" and r != "-")))
        else:
            out.append((0, 0))
    return out


def count_shared(letters_a, letters_b, plan):
    """(shared, compared) over the whole layout."""
    got = parts(letters_a, letters_b, plan)
    return sum(s for s, _ in got), sum(c for _, c in got)


def where(rows_a, rows_b, plan, rng):
    """For each part of the layout: positions shared and compared, summed over every pair, and the same with
    the second sequence's letters in random order, once for each pair."""
    names = ["stem %d" % (n + 1) for n in range(len(plan[1]))] + ["stretch %d" % (n + 1) for n in range(len(plan[2]))]
    real = [[0, 0] for _ in names]
    shuffled = [[0, 0] for _ in names]
    for _, row_a in rows_a:
        letters_a = as_letters(row_a)
        for _, row_b in rows_b:
            letters_b = as_letters(row_b)
            occupied = sorted(letters_b)
            pool = [letters_b[c] for c in occupied]
            rng.shuffle(pool)
            for store, other in ((real, letters_b), (shuffled, dict(zip(occupied, pool)))):
                for n, (s, c) in enumerate(parts(letters_a, other, plan)):
                    store[n][0] += s
                    store[n][1] += c
    return names, real, shuffled


def as_letters(row):
    return dict((i, letter(c)) for i, c in enumerate(row) if letter(c))


def median(values):
    s = sorted(values)
    n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2.0


def by_structure(row_a, row_b, plan, rng, shuffles=SHUFFLES):
    """(k, shared, compared, p) for two aligned rows of the two families."""
    letters_a, letters_b = as_letters(row_a), as_letters(row_b)
    shared, compared = count_shared(letters_a, letters_b, plan)
    if not compared:
        return 0.0, 0, 0, 0.0
    occupied = sorted(letters_b)
    pool = [letters_b[c] for c in occupied]
    shares = []
    for _ in range(shuffles):
        rng.shuffle(pool)
        s, c = count_shared(letters_a, dict(zip(occupied, pool)), plan)
        shares.append(s / float(c) if c else 0.0)
    p = median(shares)
    return ((shared - p * compared) / (1.0 - p) if p < 1.0 else 0.0), shared, compared, p


def by_columns(row_a, row_b, columns, rng, shuffles=SHUFFLES):
    """k for two rows of ONE family on its own columns, where no setting of structures is needed."""
    letters_a, letters_b = as_letters(row_a), as_letters(row_b)
    both = [c for c in columns if c in letters_a and c in letters_b]
    if not both:
        return 0.0
    shared = sum(1 for c in both if letters_a[c] == letters_b[c])
    occupied = sorted(letters_b)
    pool = [letters_b[c] for c in occupied]
    shares = []
    for _ in range(shuffles):
        rng.shuffle(pool)
        placed = dict(zip(occupied, pool))
        shares.append(sum(1 for c in both if letters_a[c] == placed[c]) / float(len(both)))
    p = median(shares)
    return (shared - p * len(both)) / (1.0 - p) if p < 1.0 else 0.0


def shared_letters(a, b):
    """Columns holding the same letter in the alignment of least cost of two ungapped sequences."""
    columns, _ = align(a, b)
    return sum(1 for q, r, _ in columns if q == r and q != "-")


def by_letters(a, b, rng, shuffles=LETTER_SHUFFLES):
    """(shared, median over shuffles of b, excess)."""
    count = shared_letters(a, b)
    letters = list(b)
    got = []
    for _ in range(shuffles):
        rng.shuffle(letters)
        got.append(shared_letters(a, "".join(letters)))
    return count, median(got), count - median(got)


def reading(largest):
    if largest >= POOL_HIGH:
        return "30 or more: more shared positions than any laboratory pool is expected to hold; the count says descent"
    if largest >= POOL_LOW:
        return "21 to 29: inside the range the count leaves open"
    return ("below 21: the letters shared do not by themselves decide between descent and a second finding "
            "of the same fold")


def load(accession, name):
    path = os.path.join(DATA, accession + ".seed.sto")
    if not os.path.exists(path):
        raise SystemExit("ribozyme_shared_positions.py: %s is not held; analysis/ribozyme-positions/README.md "
                         "says where it comes from" % path)
    raw = open(path, "rb").read()
    text = raw.decode("utf-8")
    if identifier(text) != name:
        raise SystemExit("ribozyme_shared_positions.py: %s calls itself %r and not %s" % (path, identifier(text), name))
    rows, structure = parse_stockholm(text)
    if not rows or len(structure) != len(rows[0][1]) or any(len(r) != len(structure) for _, r in rows):
        raise SystemExit("ribozyme_shared_positions.py: %s: the rows and the structure are not of one width" % path)
    return rows, structure, hashlib.sha256(raw).hexdigest(), len(raw)


def describe(found):
    return "%d stems of %s pairs, pattern %s" % (
        len(found), ", ".join(str(len(s)) for s in found), " ".join(str(n) for n in pattern(found)))


def report():
    rng = random.Random(SEED)
    held = {}
    print("Shared positions of two families of ribozymes (question Q-045)")
    print("Design, gate and reading rule written in version 5.138, before either sequence or structure was fetched.")
    print()
    for accession, name in FAMILIES:
        rows, structure, digest, size = load(accession, name)
        different = distinct(rows)
        kept = kept_columns(rows)
        held[accession] = (different, structure, kept)
        lengths = [len(ungapped(r)) for _, r in different]
        print("%s %s: %d rows, %d different sequences of %d to %d letters; %d columns, %d kept" % (
            accession, name, len(rows), len(different), min(lengths), max(lengths), len(structure), len(kept)))
        print("    its structure on the kept columns: %s" % describe(stems(structure, kept)))
        print("    %d bytes, sha256 %s" % (size, digest))
    print()
    (rows_a, structure_a, kept_a), (rows_b, structure_b, kept_b) = held[FAMILIES[0][0]], held[FAMILIES[1][0]]
    plan = layout(structure_a, kept_a, structure_b, kept_b)
    if plan is None:
        print("THE GATE IS NOT PASSED: the two families have no pattern of stems in common, with stems of up to %d pairs set aside." % LONGEST_SET_ASIDE)
        print("The two structures cannot be set helix upon helix by this rule. NO READING, and the step is not done.")
    else:
        aside, stem_pairs, stretch_pairs = plan
        print("THE GATE IS PASSED: a common pattern of %d stems, %s; stems set aside: %s." % (
            len(stem_pairs), " ".join(str(n) for n in pattern([a for a, _ in stem_pairs])),
            "none" if not aside else "those of %d pairs or fewer" % aside))
        print("    stems set against each other, in pairs of each family: %s" % ", ".join("%d and %d" % (len(a), len(b)) for a, b in stem_pairs))
        print("    unpaired stretches set against each other, in columns: %s" % ", ".join("%d and %d" % (len(a), len(b)) for a, b in stretch_pairs))
        print()
        rows = []
        for name_a, row_a in rows_a:
            for name_b, row_b in rows_b:
                k, shared, compared, p = by_structure(row_a, row_b, plan, rng)
                rows.append((k, shared, compared, p, name_a, name_b))
        rows.sort(key=lambda r: (-r[0], r[4], r[5]))
        print("By structure: every different sequence of %s against every one of %s, %d pairs, %d shuffles each, seed %d" % (
            FAMILIES[0][1], FAMILIES[1][1], len(rows), SHUFFLES, SEED))
        print("  The ten pairs of largest k")
        print("       k  shared  compared  by chance  pair")
        for k, shared, compared, p, name_a, name_b in rows[:10]:
            print("  %6.1f  %6d  %8d  %9.1f  %s | %s" % (k, shared, compared, p * compared, name_a, name_b))
        ks = [r[0] for r in rows]
        print("  Largest k: %.1f. Median over all pairs: %.1f. Smallest: %.1f." % (max(ks), median(ks), min(ks)))
        print("  Positions shared, as counted: %d to %d, of %d to %d compared." % (
            min(r[1] for r in rows), max(r[1] for r in rows), min(r[2] for r in rows), max(r[2] for r in rows)))
        print()
        print("READING, by the rule written beforehand. The largest k is %s." % reading(max(ks)))
    print()
    print("For scale, on a family's own columns: pairs inside each family, which are relatives.")
    for accession, name in FAMILIES:
        different, structure, kept = held[accession]
        inside = []
        for x in range(len(different)):
            for y in range(x + 1, len(different)):
                inside.append(by_columns(different[x][1], different[y][1], kept, rng, 100))
        if inside:
            print("  %s: %d pairs, k from %.1f to %.1f, median %.1f, on %d columns" % (
                name, len(inside), min(inside), max(inside), median(inside), len(kept)))
    print()
    print("By letters alone, printed and not read (the header says why): each sequence of %s against each of %s" % (
        FAMILIES[0][1], FAMILIES[1][1]))
    excesses = []
    for name_a, row_a in rows_a[:3]:
        for name_b, row_b in rows_b:
            excesses.append(by_letters(ungapped(row_a), ungapped(row_b), rng, 40)[2])
    print("  the first three sequences of the one against all of the other: excess over shuffles from %.1f to %.1f, median %.1f" % (
        min(excesses), max(excesses), median(excesses)))
    if plan is not None:
        print()
        print("Everything below was added after the lines above had been seen (version 5.139). It is not part of the test.")
        print("Where the shared letters lie: each part of the layout, summed over the %d pairs; the share of compared" % (len(rows_a) * len(rows_b)))
        print("positions that hold the same letter, and the same share with the second sequence's letters in random order.")
        names, real, shuffled = where(rows_a, rows_b, plan, random.Random(SEED + 1))
        sizes = ["%d and %d pairs" % (len(a), len(b)) for a, b in plan[1]] + ["%d and %d columns" % (len(a), len(b)) for a, b in plan[2]]
        print("  part        size                 shared  shuffled  compared in one pair")
        for name, size, (s, c), (ss, sc) in zip(names, sizes, real, shuffled):
            if c:
                print("  %-10s  %-19s  %6.2f  %8.2f  %6.1f" % (name, size, s / float(c), ss / float(sc) if sc else 0.0,
                                                           c / float(len(rows_a) * len(rows_b))))


def self_test():
    """Constructed cases. None of them is a ribozyme."""
    rng = random.Random(1)
    failures = []

    def check(label, condition):
        print("  %s  %s" % ("ok  " if condition else "FAIL", label))
        if not condition:
            failures.append(label)

    def random_letters(n):
        return "".join(rng.choice("ACGT") for _ in range(n))

    text = ("# STOCKHOLM 1.0\n#=GF ID Made_up\n\none/1-8       ac.gU-ac\ntwo/3-9       ACGGUUAC\n#=GC SS_cons  <<....>>\n\n"
            "one/1-8       gg\ntwo/3-9       c.\n#=GC SS_cons  ..\n//\n")
    rows, structure = parse_stockholm(text)
    check("a constructed alignment gives its two rows, its structure, and blocks joined",
          rows == [("one/1-8", "ac.gU-acgg"), ("two/3-9", "ACGGUUACc.")] and structure == "<<....>>.." and identifier(text) == "Made_up")
    check("gaps go and U is T", ungapped("ac.gU-ac") == "ACGTAC")
    check("a sequence held twice is counted once",
          [n for n, _ in distinct([("a", "AC-GU"), ("b", "ACG.T"), ("c", "ACGA.")])] == ["a", "c"])
    check("partners of nested pairs, of two kinds of bracket, and of a pair written in letters",
          partners("<<..>>") == {0: 5, 5: 0, 1: 4, 4: 1} and partners("(<.>).") == {0: 4, 4: 0, 1: 3, 3: 1}
          and partners("<.A.>.a") == {0: 4, 4: 0, 2: 6, 6: 2})
    try:
        partners("<<.>")
        unbalanced = False
    except ValueError:
        unbalanced = True
    check("a structure with a pair never closed is refused", unbalanced)
    check("a column is kept when half the rows hold a letter in it",
          kept_columns([("a", "A-C."), ("b", "AG-."), ("c", "AG-.")]) == [0, 1])

    def whole(s):
        return list(range(len(s)))

    check("a hairpin is one stem and reads 1 1; a bulge does not break it",
          pattern(stems("<<<.<<....>>>>>", whole("<<<.<<....>>>>>"))) == (1, 1)
          and len(stems("<<<.<<....>>>>>", whole("<<<.<<....>>>>>"))) == 1)
    check("a pseudoknot reads 1 2 1 2, and two hairpins read 1 1 2 2",
          pattern(stems("<<<..AAA..>>>..aaa", whole("<<<..AAA..>>>..aaa"))) == (1, 2, 1, 2)
          and pattern(stems("<<..>>.((..))", whole("<<..>>.((..))"))) == (1, 1, 2, 2))
    check("a pair whose column is not kept is not part of a stem",
          [len(s) for s in stems("<<<...>>>", [0, 1, 3, 4, 5, 6, 7, 8])] == [2])

    # two made-up families of one fold: a double pseudoknot of four stems; the second has longer loops,
    # one longer stem, and one stem of two pairs that the first does not draw
    fold_a = "<<<<<.AAAA.(((....))).>>>>>..[[[[...]]]]..aaaa"
    fold_b = "<<<<<..AAAA..((((......))))..>>>>>.{{.}}.[[[[[[....]]]]]]...aaaa."
    plan = layout(fold_a, whole(fold_a), fold_b, whole(fold_b))
    check("two made-up structures of one fold pass the gate, a stem of two pairs set aside",
          plan is not None and plan[0] == 2 and [(len(a), len(b)) for a, b in plan[1]] == [(5, 5), (4, 4), (3, 4), (4, 6)])
    other = "<<<<<<<<<<<<.....>>>>>>>>>>>>.<<<<..>>>>.((((...))))"
    check("a made-up structure of another fold does not pass it", layout(fold_a, whole(fold_a), other, whole(other)) is None)

    reference = []
    for stem_a, stem_b in plan[1]:
        for r in range(min(len(stem_a), len(stem_b))):
            reference += [(stem_a[r][0], stem_b[r][0]), (stem_a[r][1], stem_b[r][1])]
    for stretch_a, stretch_b in plan[2]:
        reference += list(zip(stretch_a, stretch_b))

    def built(k):
        """A row on each fold that had to match at k positions set against each other, random elsewhere."""
        a = random_letters(len(fold_a))
        b = list(random_letters(len(fold_b)))
        for i, j in rng.sample(reference, k):
            b[j] = a[i]
        return a, "".join(b)

    for k_true in (0, 21, 30):
        got = sorted(by_structure(*(built(k_true) + (plan, rng, 120)))[0] for _ in range(15))
        check("fifteen built pairs that had to match at %d positions read a median k of %.1f (from %.1f to %.1f)" % (
            k_true, got[7], got[0], got[-1]), abs(got[7] - k_true) <= 5.0)
    a, b = built(8)
    got = parts(as_letters(a), as_letters(b), plan)
    check("the parts of a layout add up to the whole, one for each stem and each stretch",
          len(got) == len(plan[1]) + len(plan[2]) and (sum(s for s, _ in got), sum(c for _, c in got)) == count_shared(as_letters(a), as_letters(b), plan))
    a, b = built(len(reference))
    k, shared, compared, p = by_structure(a, b, plan, rng, 120)
    check("a pair that matches wherever it is set together reads nearly all of it (k %.1f of %d set together)" % (k, len(reference)),
          shared >= len(reference) and k >= len(reference) - 3)
    x = random_letters(40)
    check("on one family's own columns, a row against itself reads every column",
          abs(by_columns(x, x, list(range(40)), rng, 100) - 40) < 0.01)

    base = random_letters(70)
    count, mid, excess = by_letters(base, base, rng, 100)
    check("by letters alone, a sequence of 70 against itself stands only %.1f above its shuffles" % excess,
          count == 70 and 25 <= excess <= 37)
    worst = max(by_letters(random_letters(70), random_letters(85), rng, 40)[2] for _ in range(12))
    check("by letters alone, twelve unrelated pairs all stand below 21 above their shuffles (largest %.1f)" % worst,
          worst < POOL_LOW)
    check("the median of an even and of an odd list", median([3, 1, 2]) == 2 and median([4, 1, 3, 2]) == 2.5)
    check("the reading rule has its three outcomes",
          reading(30).startswith("30 or more") and reading(21).startswith("21 to 29") and reading(20.9).startswith("below 21"))
    print()
    print("self-test: %d failed" % len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    if "--self-test" in sys.argv[1:]:
        sys.exit(self_test())
    report()
