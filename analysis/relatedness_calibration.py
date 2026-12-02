#!/usr/bin/env python3
"""If a known lineage were hidden, would a relative of it still be found? (Question Q-049, its third step.)

The cohort design of Q-049 can tell the paper's two pictures apart only if it is known what share of
arriving lineages has a relative that can still be recognised in what has been sequenced. That share has
to be estimated by a calibration: hide each known lineage from the database in turn and ask whether a
relative of it is still found, at thresholds fixed beforehand. This makes that calibration for one class
in which many lineages are known, the viroids.

Input, under analysis/calibration/ (source, date and checksum in that folder's README):

  viroids.tsv.gz   one line for each nucleotide record of the families Pospiviroidae and Avsunviroidae
                   of 200 to 500 nucleotides in the NCBI nucleotide database: accession, family, the
                   organism as the record names it, length, sequence

What is a lineage here: a species, as the record's organism names it. That is a catalogue's decision and
not a measurement, and it is said in the result. A species enters with at least MIN_RECORDS records.

What is hidden: every record of that species. What is asked: does any record of any other species hold a
stretch that is a relative of one of the hidden species' records? Up to QUERIES records of the hidden
species are tried (drawn with a fixed seed), on both strands, each read as a circle.

What a relative is, fixed in Q-049 before any sequence was compared: the two records share an exact word
of WORD nucleotides, and along the diagonal of that word there is a window of COLUMNS columns with at least
IDENTITY of them identical, without gaps; or, for the five other-species records that share most words
with the query, a local alignment with gaps of at least COLUMNS columns at IDENTITY (the thresholds and the
scoring of Q-046, through analysis/helper_comparison.py). Other species are searched in up to PER_SPECIES
of their records, drawn with the same seed. Both limits make the share found a lower bound.

What comes out: the number of species with a relative, of the number asked, with an exact 95 percent
interval; the same at a looser and a stricter threshold; and the same within each family.

Assumptions, each a way this could be wrong: a species name is a lineage; a relative that shares no exact
word of WORD nucleotides does not exist; the records in the database on the day fetched are what has been
sequenced; and a viroid, which is a plant pathogen kept in collections, stands for a class of circular RNA
met in a cohort, which it may not.

    python analysis/relatedness_calibration.py              the result
    python analysis/relatedness_calibration.py --self-test  constructed cases, labelled as such
    python analysis/relatedness_calibration.py --fetch      fetch the records again from NCBI

The same question is asked of a second class, the obelisks (version 5.114 of Q-049), where a lineage is a
cluster made by sequence by the survey that named them, before anything is hidden:

  obelisks.tsv.gz  four columns of the survey's table of clustered obelisks: identifier, name, the member's
                   identity to its clusters' centroids, sequence

    python analysis/relatedness_calibration.py --obelisks                  the result for the obelisks
    python analysis/relatedness_calibration.py --reduce-obelisks ARCHIVE   write obelisks.tsv.gz from the archive
"""
import gzip
import io
import json
import math
import os
import random
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "calibration", "viroids.tsv.gz")
FAMILIES = ("Pospiviroidae", "Avsunviroidae")
UA = {"User-Agent": "recurrent-abiogenesis-data-check/1.0"}
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
SEED = 20261202
WORD = 16
MIN_RECORDS = 5
QUERIES = 10
PER_SPECIES = 100
THRESHOLDS = ((40, 0.85), (30, 0.80), (60, 0.90))    # the first is the one read
GAPPED = 5
COMP = str.maketrans("ACGT", "TGCA")


def revcomp(s):
    return s.translate(COMP)[::-1]


def get(url, params):
    data = urllib.parse.urlencode(params).encode("ascii")
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=UA), timeout=120) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as error:
            last = error
            time.sleep(3 * (attempt + 1))
    raise SystemExit("NCBI did not answer: %s" % last)


def fetch():
    """Every record of the two families, 200 to 500 nucleotides, with the organism its summary names."""
    rows = []
    for family in FAMILIES:
        found = json.loads(get(EUTILS + "esearch.fcgi", {"db": "nuccore", "term": '"%s"[Organism] AND 200:500[SLEN]' % family,
                                                          "usehistory": "y", "retmax": 0, "retmode": "json"}))["esearchresult"]
        count, env, key = int(found["count"]), found["webenv"], found["querykey"]
        print("%s: %d records" % (family, count))
        for start in range(0, count, 400):
            summary = json.loads(get(EUTILS + "esummary.fcgi", {"db": "nuccore", "WebEnv": env, "query_key": key, "retstart": start,
                                                                "retmax": 400, "retmode": "json"}))["result"]
            organism = {summary[u]["accessionversion"]: summary[u].get("organism", "") for u in summary.get("uids", [])}
            fasta = get(EUTILS + "efetch.fcgi", {"db": "nuccore", "WebEnv": env, "query_key": key, "retstart": start, "retmax": 400,
                                                 "rettype": "fasta", "retmode": "text"})
            for block in fasta.split(">")[1:]:
                lines = block.split("\n")
                accession = lines[0].split()[0]
                sequence = "".join(lines[1:]).upper().replace("U", "T")
                rows.append((accession, family, organism.get(accession, ""), str(len(sequence)), sequence))
            time.sleep(0.4)
    os.makedirs(os.path.dirname(DATA), exist_ok=True)
    with gzip.GzipFile(DATA, "wb", mtime=0) as fh:
        fh.write(("\n".join("\t".join(r) for r in sorted(rows)) + "\n").encode("utf-8"))
    print("wrote %d records to %s" % (len(rows), os.path.relpath(DATA, os.path.dirname(HERE))))
    return 0


def load(path=DATA):
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        rows = [l.rstrip("\n").split("\t") for l in fh if l.strip()]
    return [{"accession": a, "family": f, "species": o, "sequence": s} for a, f, o, _n, s in rows
            if o and set(s) <= set("ACGT")]


def words_of(sequence):
    """Every word of a record read as a circle, with its position."""
    ring = sequence + sequence[:WORD - 1]
    return [(ring[i:i + WORD], i) for i in range(len(sequence))]


def best_window(a, b, i, j, columns):
    """Along the diagonal through a[i] and b[j], both read as circles: the most identical columns in any
    window of `columns`, without gaps. The window is taken within one turn of the shorter circle."""
    n = min(len(a), len(b))
    same = [a[(i + k) % len(a)] == b[(j + k) % len(b)] for k in range(-n // 2, n - n // 2)]
    best = run = sum(same[:columns])
    for k in range(columns, len(same)):
        run += same[k] - same[k - columns]
        best = max(best, run)
    return best


def build_index(records, step=1):
    """Every word of every record, or every `step`-th: with a step of 4 a shared stretch must be 19 nucleotides
    long to be sure of holding an indexed word, which is the price of a smaller index."""
    index = {}
    for r, rec in enumerate(records):
        for word, pos in words_of(rec["sequence"])[::step]:
            index.setdefault(word, []).append((r, pos))
    return index


def has_relative(query, hidden, records, index, columns, identity, gapped=GAPPED, key="species"):
    """Whether any record of another lineage than `hidden` is a relative of the query: (found, lineage, how).
    `key` names the field that holds a record's lineage."""
    need = int(math.ceil(columns * identity))
    hidden = {hidden} if isinstance(hidden, str) else set(hidden)
    shared = {}
    for strand, seq in (("+", query), ("-", revcomp(query))):
        for word, i in words_of(seq):
            for r, j in index.get(word, ()):
                if records[r][key] not in hidden:
                    shared.setdefault((r, strand), []).append((i, j))
    order = sorted(shared, key=lambda k: -len(shared[k]))
    for r, strand in order:
        seq = query if strand == "+" else revcomp(query)
        target = records[r]["sequence"]
        seen = set()
        for i, j in shared[(r, strand)]:
            diagonal = (i - j) % len(target)
            if diagonal in seen:
                continue
            seen.add(diagonal)
            if best_window(seq, target, i, j, columns) >= need:
                return True, records[r][key], "a window without gaps"
    if gapped:
        if HERE not in sys.path:
            sys.path.insert(0, HERE)
        import helper_comparison as hc
        for r, strand in order[:gapped]:
            seq = query if strand == "+" else revcomp(query)
            _score, cols, same = hc.local_align(seq + seq, records[r]["sequence"])[:3]
            if cols >= columns and same >= identity * cols:
                return True, records[r]["species"], "an alignment with gaps"
    return False, "", ""


def interval(x, n, level=0.95):
    """The exact (Clopper and Pearson) interval for x of n."""
    def tail_at_least(k, p):
        # in logarithms: with more than about a thousand trials the binomial coefficient is too large for a float
        if p <= 0.0:
            return 1.0 if k <= 0 else 0.0
        if p >= 1.0:
            return 1.0
        lp, lq, top = math.log(p), math.log(1 - p), math.lgamma(n + 1)
        return min(1.0, sum(math.exp(top - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * lp + (n - i) * lq)
                            for i in range(k, n + 1)))

    def solve(f, target):
        lo, hi = 0.0, 1.0
        for _ in range(60):
            mid = (lo + hi) / 2
            if f(mid) < target:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2
    a = (1 - level) / 2
    low = 0.0 if x == 0 else solve(lambda p: tail_at_least(x, p), a)
    high = 1.0 if x == n else solve(lambda p: tail_at_least(x + 1, p), 1 - a)
    return low, high


def calibrate(records, rng, columns, identity, gapped=GAPPED, decoy=None):
    """[(species, family, records, found, relative's species, how)] for every species with enough records.
    With `decoy`, each sequence asked is replaced by a decoy of itself (see decoy_of)."""
    by = {}
    for rec in records:
        by.setdefault(rec["species"], []).append(rec)
    database = []
    for species in sorted(by):
        rows = by[species]
        database += rows if len(rows) <= PER_SPECIES else rng.sample(rows, PER_SPECIES)
    index = build_index(database)
    shuffler = random.Random(SEED + 1)
    out = []
    for species in sorted(by):
        rows = by[species]
        if len(rows) < MIN_RECORDS:
            continue
        queries = rows if len(rows) <= QUERIES else rng.sample(rows, QUERIES)
        found = (False, "", "")
        for q in queries:
            asked = q["sequence"] if decoy is None else decoy_of(q["sequence"], decoy, shuffler)
            found = has_relative(asked, species, database, index, columns, identity, gapped)
            if found[0]:
                break
        out.append((species, rows[0]["family"], len(rows)) + found)
    return out


SAME_COVER = 0.8      # two names are one lineage if an alignment covers this share of the shorter record
SAME_IDENTITY = 0.90  # at this identity or more


def same_lineage(a, b):
    """Whether two records are one lineage by sequence: an alignment with gaps over most of the shorter one,
    at 90 percent or more. The first is read as a circle, on both strands."""
    if HERE not in sys.path:
        sys.path.insert(0, HERE)
    import helper_comparison as hc
    for seq in (a, revcomp(a)):
        _score, cols, same = hc.local_align(seq + seq, b)[:3]
        if cols >= SAME_COVER * min(len(a), len(b)) and same >= SAME_IDENTITY * cols:
            return True
    return False


def merged_names(records, rng):
    """Names of organism joined where their records are one lineage by sequence: {name: the lineage's names}.

    Added after the result by names was seen: the database holds one species under two names, an old one and
    a new one, or a species and a named variant of it, and a species hidden under one name was found under
    the other. For every name, one of its records is compared with the record of every other name that shares
    most exact words with it."""
    by = {}
    for rec in records:
        by.setdefault(rec["species"], []).append(rec)
    sample = {name: rows if len(rows) <= 20 else rng.sample(rows, 20) for name, rows in sorted(by.items())}
    flat = [r for name in sorted(sample) for r in sample[name]]
    index = build_index(flat)
    parent = {name: name for name in by}

    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for name in sorted(by):
        query = sample[name][0]["sequence"]
        shared = {}
        for seq in (query, revcomp(query)):
            for word, _i in words_of(seq):
                for r, _j in index.get(word, ()):
                    if flat[r]["species"] != name:
                        shared[r] = shared.get(r, 0) + 1
        best = {}
        for r, n in sorted(shared.items()):
            other = flat[r]["species"]
            if n > best.get(other, (0, None))[0]:
                best[other] = (n, r)
        for other, (n, r) in sorted(best.items()):
            if root(other) != root(name) and same_lineage(query, flat[r]["sequence"]):
                parent[root(other)] = root(name)
    groups = {}
    for name in by:
        groups.setdefault(root(name), set()).add(name)
    return {name: groups[root(name)] for name in by}


def calibrate_merged(records, rng, columns, identity):
    """The calibration with a lineage taken as a set of names that are one by sequence."""
    lineage = merged_names(records, rng)
    by, names = {}, {}
    for rec in records:
        by.setdefault(frozenset(lineage[rec["species"]]), []).append(rec)
        names.setdefault(rec["species"], []).append(rec)
    database = []
    for species in sorted(names):
        rows = names[species]
        database += rows if len(rows) <= PER_SPECIES else rng.sample(rows, PER_SPECIES)
    index = build_index(database)
    out = []
    for group in sorted(by, key=lambda g: sorted(g)[0]):
        rows = by[group]
        if len(rows) < MIN_RECORDS:
            continue
        queries = rows if len(rows) <= QUERIES else rng.sample(rows, QUERIES)
        found = (False, "", "")
        for q in queries:
            found = has_relative(q["sequence"], group, database, index, columns, identity, GAPPED)
            if found[0]:
                break
        out.append((sorted(group), rows[0]["family"], len(rows)) + found)
    return out


def report():
    if not os.path.isfile(DATA):
        raise SystemExit("%s is missing; fetch it with --fetch" % os.path.relpath(DATA, os.path.dirname(HERE)))
    records = load()
    by = {}
    for rec in records:
        by.setdefault(rec["species"], 0)
        by[rec["species"]] += 1
    asked = sorted(s for s, n in by.items() if n >= MIN_RECORDS)
    print("Records read: %d, of %d names of organism; %d names have at least %d records and are asked."
          % (len(records), len(by), len(asked), MIN_RECORDS))
    print("Names with fewer, and so not asked: %d, holding %d records." % (len(by) - len(asked), sum(n for n in by.values() if n < MIN_RECORDS)))
    first = None
    for columns, identity in THRESHOLDS:
        rows = calibrate(records, random.Random(SEED), columns, identity, GAPPED if (columns, identity) == THRESHOLDS[0] else 0)
        x, n = sum(1 for r in rows if r[3]), len(rows)
        lo, hi = interval(x, n)
        label = "the threshold read" if (columns, identity) == THRESHOLDS[0] else "for comparison, without the alignment with gaps"
        print("\nA relative is %d columns at %.0f percent (%s):" % (columns, 100 * identity, label))
        print("  %d of %d species still have a relative when hidden: %.2f, 95 percent interval %.2f to %.2f" % (x, n, x / float(n), lo, hi))
        for family in FAMILIES:
            fam = [r for r in rows if r[1] == family]
            fx = sum(1 for r in fam if r[3])
            flo, fhi = interval(fx, len(fam)) if fam else (0, 1)
            print("    %-14s %d of %d: %.2f (%.2f to %.2f)" % (family, fx, len(fam), fx / float(len(fam)) if fam else 0, flo, fhi))
        if first is None:
            first = rows
    print("\nSpecies by species, at the threshold read:")
    for species, family, n, found, other, how in first:
        print("  %-44s %-14s %5d records  %s" % (species[:44], family, n, ("relative in %s, by %s" % (other, how)) if found else "none found"))

    print()
    print("Exploratory, added after the result above was seen. The database holds one species under two names,")
    print("an old and a new, or a species and a named variant of it, and a species hidden under one name was found")
    print("under the other. Names are joined here where their records are one lineage by sequence (an alignment")
    print("over %.0f percent of the shorter record at %.0f percent or more), and a whole lineage is hidden."
          % (100 * SAME_COVER, 100 * SAME_IDENTITY))
    rows = calibrate_merged(records, random.Random(SEED), THRESHOLDS[0][0], THRESHOLDS[0][1])
    x, n = sum(1 for r in rows if r[3]), len(rows)
    lo, hi = interval(x, n)
    print("  lineages with at least %d records: %d, made of %d names" % (MIN_RECORDS, n, sum(len(r[0]) for r in rows)))
    print("  %d of %d lineages still have a relative when hidden: %.2f, 95 percent interval %.2f to %.2f" % (x, n, x / float(n), lo, hi))
    for family in FAMILIES:
        fam = [r for r in rows if r[1] == family]
        fx = sum(1 for r in fam if r[3])
        flo, fhi = interval(fx, len(fam)) if fam else (0, 1)
        print("    %-14s %d of %d: %.2f (%.2f to %.2f)" % (family, fx, len(fam), fx / float(len(fam)) if fam else 0, flo, fhi))
    for group, family, count, found, other, how in rows:
        label = group[0] if len(group) == 1 else "%s (+ %d other names)" % (group[0], len(group) - 1)
        print("  %-52s %-14s %5d records  %s" % (label[:52], family, count, ("relative in %s" % other) if found else "none found"))

    print()
    print("Added in version 5.121, after the calibration on the obelisks showed that a threshold can be met by")
    print("chance: every sequence asked by names above is replaced by a decoy of itself, read backwards or with its")
    print("letters in random order, and asked again in the same way.")
    for columns, identity in THRESHOLDS:
        for kind, words in (("reversed", "read backwards"), ("shuffled", "letters in random order")):
            rows = calibrate(records, random.Random(SEED), columns, identity, GAPPED if (columns, identity) == THRESHOLDS[0] else 0, kind)
            x, n = sum(1 for r in rows if r[3]), len(rows)
            lo, hi = interval(x, n)
            print("  %d columns at %.0f percent, %s: %d of %d species find a relative: %.2f (%.2f to %.2f)"
                  % (columns, 100 * identity, words, x, n, x / float(n), lo, hi))
    return 0


OBELISKS = os.path.join(HERE, "calibration", "obelisks.tsv.gz")
OBELISK_TABLE = "Supplementary_table_1_stringent_Obelisk_clustering_011724.tsv"
OBELISK_QUERIES = 3
OBELISK_STEP = 4


def reduce_obelisks(tarball):
    """Write obelisks.tsv.gz from the survey's archive of clustered obelisks: identifier, name, the identity
    of the member to the centroids of its two clusters as the survey gives it, and the sequence."""
    import tarfile
    archive = tarfile.open(tarball)
    member = [m for m in archive.getmembers() if m.isfile() and m.name.split("/")[-1] == OBELISK_TABLE]
    if len(member) != 1:
        raise SystemExit("the archive does not hold %s once" % OBELISK_TABLE)
    lines = archive.extractfile(member[0]).read().decode("utf-8", "replace").replace("\r", "").split("\n")
    head = lines[0].split("\t")
    at = [head.index(c) for c in ("Obelisk_ID", "Obelisk_name", "id80_id95", "Obelisk_seq")]
    rows = []
    for line in lines[1:]:
        if line.strip():
            cells = line.split("\t")
            rows.append((cells[at[0]], cells[at[1]], cells[at[2]], cells[at[3]].upper().replace("U", "T")))
    os.makedirs(os.path.dirname(OBELISKS), exist_ok=True)
    with gzip.GzipFile(OBELISKS, "wb", mtime=0) as fh:
        fh.write(("\n".join("\t".join(r) for r in rows) + "\n").encode("utf-8"))
    print("wrote %d obelisks to %s" % (len(rows), os.path.relpath(OBELISKS, os.path.dirname(HERE))))
    return 0


def load_obelisks(path=OBELISKS):
    """The survey's obelisks, each with the two clusters its identifier names: the first number is its
    cluster at 80 percent identity, the first two its cluster at 95 percent."""
    out = []
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        for line in fh:
            if not line.strip():
                continue
            ident, name, to_centroids, sequence = line.rstrip("\n").split("\t")
            parts = ident.split("_")
            if set(sequence) <= set("ACGT"):
                out.append({"accession": ident, "family": "Obelisks", "species": parts[1], "sub": parts[1] + "_" + parts[2],
                            "centroid": to_centroids.startswith("cen"), "sequence": sequence})
    return out


def decoy_of(sequence, kind, rng):
    """A sequence of the same composition that is nobody's relative: the sequence read backwards, which keeps
    its runs and repeats, or its letters in random order."""
    if kind == "reversed":
        return sequence[::-1]
    letters = list(sequence)
    rng.shuffle(letters)
    return "".join(letters)


def calibrate_clusters(records, index, rng, columns, identity, key, decoy=None):
    """For every cluster at the level `key` names: hide it, and ask whether a relative is found in another.
    The centroid is asked first, then up to two other members. Returns [(cluster, members, found)].
    With `decoy`, each sequence asked is replaced by a decoy of itself, which measures how often the test
    for a relative is met by a sequence that has none."""
    by = {}
    for rec in records:
        by.setdefault(rec[key], []).append(rec)
    shuffler = random.Random(SEED + 1)
    out = []
    for n, cluster in enumerate(sorted(by)):
        rows = sorted(by[cluster], key=lambda r: (not r["centroid"], r["accession"]))
        rest = rows[1:]
        queries = rows[:1] + (rest if len(rest) <= OBELISK_QUERIES - 1 else rng.sample(rest, OBELISK_QUERIES - 1))
        found = False
        for q in queries:
            asked = q["sequence"] if decoy is None else decoy_of(q["sequence"], decoy, shuffler)
            if has_relative(asked, cluster, records, index, columns, identity, 0, key)[0]:
                found = True
                break
        out.append((cluster, len(rows), found))
        if n % 200 == 0:
            sys.stderr.write("  %s%s: %d of %d clusters asked\n" % (key, " (%s)" % decoy if decoy else "", n, len(by)))
    return out


def report_obelisks():
    if not os.path.isfile(OBELISKS):
        raise SystemExit("%s is missing; make it with --reduce-obelisks ARCHIVE" % os.path.relpath(OBELISKS, os.path.dirname(HERE)))
    records = load_obelisks()
    index = build_index(records, OBELISK_STEP)
    clusters = len({r["species"] for r in records})
    print("Obelisks read: %d, in %d clusters at 80 percent identity and %d at 95 percent, as the survey made them."
          % (len(records), clusters, len({r["sub"] for r in records})))
    print("Every cluster is hidden in turn. The index holds every %dth word, and no alignment with gaps is tried," % OBELISK_STEP)
    print("so each share is a lower bound.")
    first = None
    shares = []
    for columns, identity in THRESHOLDS:
        rows = calibrate_clusters(records, index, random.Random(SEED), columns, identity, "species")
        x, n = sum(1 for r in rows if r[2]), len(rows)
        shares.append((columns, identity, x, n, dict((r[0], r[2]) for r in rows)))
        lo, hi = interval(x, n)
        print("\nA relative is %d columns at %.0f percent%s:" % (columns, 100 * identity, " (the threshold read)" if first is None else ""))
        print("  %d of %d clusters at 80 percent still have a relative in another cluster when hidden: %.3f, 95 percent interval %.3f to %.3f"
              % (x, n, x / float(n), lo, hi))
        for label, keep in (("one member", lambda m: m == 1), ("two to four", lambda m: 2 <= m <= 4), ("five or more", lambda m: m >= 5)):
            part = [r for r in rows if keep(r[1])]
            px = sum(1 for r in part if r[2])
            plo, phi = interval(px, len(part))
            print("    clusters of %-13s %d of %d: %.3f (%.3f to %.3f)" % (label, px, len(part), px / float(len(part)), plo, phi))
        if first is None:
            first = rows
    columns, identity = THRESHOLDS[0]
    rows = calibrate_clusters(records, index, random.Random(SEED), columns, identity, "sub")
    x, n = sum(1 for r in rows if r[2]), len(rows)
    lo, hi = interval(x, n)
    print("\nThe same at the finer level, at the threshold read:")
    print("  %d of %d clusters at 95 percent still have a relative in another such cluster when hidden: %.3f (%.3f to %.3f)"
          % (x, n, x / float(n), lo, hi))

    print("\nEverything below was added after the lines above had been seen, and none of it was predicted.")
    print("\nHow often the test for a relative is met by a sequence that has none: every sequence asked above is")
    print("replaced by a decoy of itself and asked again of the same database.")
    false = {}
    for columns, identity, x, n, _found in shares:
        for kind in ("reversed", "shuffled"):
            rows = calibrate_clusters(records, index, random.Random(SEED), columns, identity, "species", kind)
            fx = sum(1 for r in rows if r[2])
            flo, fhi = interval(fx, len(rows))
            false[(columns, kind)] = fx / float(len(rows))
            print("  %d columns at %.0f percent, read backwards: " % (columns, 100 * identity) if kind == "reversed"
                  else "  %d columns at %.0f percent, letters in random order: " % (columns, 100 * identity), end="")
            print("%d of %d clusters find a relative: %.3f (%.3f to %.3f)" % (fx, len(rows), fx / float(len(rows)), flo, fhi))

    alpha = sorted({r["species"] for r in records if r["accession"].endswith("_000001_000001_000001")})
    if alpha:
        print("\nThe cluster of the element whose appearance this project measured (cluster %s, Obelisk-alpha):" % alpha[0])
        for columns, identity, x, n, found in shares:
            print("  %d columns at %.0f percent: %s" % (columns, 100 * identity,
                  "a relative in another cluster" if found[alpha[0]] else "no relative in another cluster"))

    if HERE not in sys.path:
        sys.path.insert(0, HERE)
    import two_pictures as tp
    print("\nRead against the simulation of the two pictures (analysis/two_pictures.py), with the share found and")
    print("the %d clusters as the calibration: the appearances a cohort needs for the test to tell the pictures" % shares[0][3])
    print("apart four times in five, and the power with appearances without limit.")
    print("  a relative is              share   beginnings for    appearances       power with appearances")
    print("                                     every arrival     needed            without limit")
    rng = random.Random(tp.SEED)
    for columns, identity, x, n, _found in shares:
        rho = x / float(n)
        for ratio in tp.RATIOS:
            top = tp.ceiling(rho, ratio, n, rng)
            need = tp.first_reaching(tp.APPEARANCES, lambda a: tp.cohort_power(rho, ratio, n, a, rng, 600)) if top >= tp.POWER else None
            print("  %d columns at %.0f percent   %.3f   %-17.2f %-17s %.2f"
                  % (columns, 100 * identity, rho, ratio, need if need else "more than %d" % tp.APPEARANCES[-1], top))
    return 0


def self_test():
    """Constructed sequences, not data."""
    rng = random.Random(11)

    def rand(n):
        return "".join(rng.choice("ACGT") for _ in range(n))

    def mutate(s, k):
        s = list(s)
        for i in rng.sample(range(len(s)), k):
            s[i] = rng.choice([c for c in "ACGT" if c != s[i]])
        return "".join(s)

    core = rand(60)
    a = rand(120) + core + rand(120)
    b = rand(100) + mutate(core, 5) + rand(140)          # a relative of a: 55 of 60 in the core
    c = rand(300)                                        # unrelated
    wrap = core[30:] + rand(240) + core[:30]             # the core lies across the ends of the record
    records = [{"species": "A", "family": "F", "sequence": a}, {"species": "B", "family": "F", "sequence": b},
               {"species": "C", "family": "F", "sequence": c}, {"species": "D", "family": "F", "sequence": revcomp(b)},
               {"species": "E", "family": "F", "sequence": wrap}]

    def ask(query, hidden, keep):
        db = [r for r in records if r["species"] in keep]
        return has_relative(query, hidden, db, build_index(db), 40, 0.85)[0]
    low0, high0 = interval(0, 10)
    low5, high5 = interval(5, 10)
    checks = [("a record with a related stretch in another species has a relative", ask(a, "A", "AB")),
              ("a record with none has none", not ask(c, "C", "ABC")),
              ("a relative on the other strand is found", ask(a, "A", "AD")),
              ("a relative lying across the ends of a circular record is found", ask(a, "A", "AE")),
              ("a relative in the hidden species itself does not count", not has_relative(a, "B", [records[1]], build_index([records[1]]), 40, 0.85)[0]),
              ("a stretch of 55 in 60 is not a relative at 60 columns and 95 percent",
               not has_relative(a, "A", records[:2], build_index(records[:2]), 60, 0.95, 0)[0]),
              ("with every fourth word indexed a relative is still found, and the lineage field can be another",
               has_relative(a, "x", [dict(records[1], sub="y")], build_index([records[1]], 4), 40, 0.85, 0, "sub")[0]
               and not has_relative(a, "y", [dict(records[1], sub="y")], build_index([records[1]], 4), 40, 0.85, 0, "sub")[0]),
              ("a decoy keeps the letters and is nobody's relative: read backwards, the sequence that had one has none",
               sorted(decoy_of(a, "shuffled", random.Random(3))) == sorted(a) and decoy_of(a, "reversed", None) == a[::-1]
               and not has_relative(decoy_of(a, "reversed", None), "x", [dict(records[1], sub="y")], build_index([records[1]], 4), 40, 0.85, 0, "sub")[0]),
              ("the exact interval for 0 of 10 ends at 0.31", abs(high0 - 0.3085) < 0.001 and low0 == 0.0),
              ("the exact interval for 5 of 10 is 0.19 to 0.81", abs(low5 - 0.1871) < 0.001 and abs(high5 - 0.8129) < 0.001),
              ("with 1,744 trials the interval is still computed: none of 1,744 ends at 1 - 0.025 ** (1 / 1744), and half is symmetric",
               abs(interval(0, 1744)[1] - (1 - 0.025 ** (1.0 / 1744))) < 1e-6
               and abs(sum(interval(872, 1744)) - 1.0) < 1e-6 and 0.045 < interval(872, 1744)[1] - interval(872, 1744)[0] < 0.05)]
    bad = 0
    for name, good in checks:
        print("  %s %s" % ("ok  " if good else "FAIL", name))
        bad += not good
    print("Self-test: %d of %d constructed cases as expected." % (len(checks) - bad, len(checks)))
    return 1 if bad else 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    if "--fetch" in sys.argv:
        sys.exit(fetch())
    if "--reduce-obelisks" in sys.argv:
        sys.exit(reduce_obelisks(sys.argv[sys.argv.index("--reduce-obelisks") + 1]))
    if "--obelisks" in sys.argv:
        sys.exit(report_obelisks())
    sys.exit(self_test() if "--self-test" in sys.argv else report())
