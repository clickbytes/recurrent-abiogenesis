#!/usr/bin/env python3
"""Does any organism come and go with Obelisk-alpha? (Question Q-017: is an RNA appearing, or is its host?)

The one appearance that question Q-001 has left is a first detection of the element in one donor. If the
element lives in a particular organism, that detection may be the organism arriving or blooming and not the
element. No host of this element is known. This asks the public tables of the cohort whether any organism's
presence goes with the element's, which is the first step of Q-017: track the candidate RNA and its host
together where paired data exist.

Inputs, under analysis/obelisk-appearance/host/ (sources and checksums in that folder's README):

  taxonomic_profiles.tsv.gz   the cohort's own table of organisms per metagenome (MetaPhlAn2), as fetched
  metadata_reduced.tsv        six columns of the cohort's sample metadata: which metagenome and which
                              metatranscriptome are of the same stool sample
  and, through obelisk_appearance.load(): for each metatranscriptome run, whether the element is in it
  (the survey's table, its variant file, and the reads counted in 47 runs)

What is computed, in the order fixed in Q-017 before any abundance was read:

  1. within the donors that carry the element: for every species, in how many of the donor's samples its
     presence agrees with the element's, beyond what the species' own frequency in that donor gives (a
     species present in every sample agrees wherever the element is, and that is no association). The
     largest such excess over all species is compared with what
     comes of shuffling the element's presence among the samples of each donor (the maximum over species
     in each shuffle, so that looking at several hundred species is paid for).
  2. between donors: for every species, the share of carrier donors that hold it against the share of the
     donors counted and found without the element. The largest difference is compared with what comes of
     shuffling which donors are the carriers.
  3. the one appearance: in that donor, the species whose presence over its dated samples is the element's
     own pattern, and those absent in every sample before the first detection and present in it; each
     count beside what shuffling the dates gives.
  4. the power: a made-up organism is given the element's own presence, seen in a stated fraction of the
     samples where it is and in a small fraction where it is not, and put among the real species. How
     often statistic 1 then finds it is the chance that a host like that would have been found.

A species is present in a sample where its relative abundance in the table is above zero.

Assumptions, each a way this could be wrong: the metagenome and the metatranscriptome with one sample
name are of one stool sample; an organism that hosts the element is in the table at all (MetaPhlAn2 lists
what its marker database knows, and a rare host is below it); presence above zero is presence; samples of
one donor are exchangeable under the shuffle, which a slow drift of a donor's community would break.

    python analysis/obelisk_cooccurrence.py              the result
    python analysis/obelisk_cooccurrence.py --self-test  constructed cases, labelled as such
    python analysis/obelisk_cooccurrence.py --reduce hmp2_metadata_2018-08-20.csv
                                                         write metadata_reduced.tsv from the full file
"""
import csv
import gzip
import io
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HOST = os.path.join(HERE, "obelisk-appearance", "host")
SEED = 20261202
SHUFFLES = 2000
P_CANDIDATE = 0.05
POWER_DETECTION = (1.0, 0.8, 0.5)
POWER_FALSE = 0.05
POWER_RUNS = 200


def read_profiles(path=None):
    """{species: {sample column: relative abundance}} for the species-level rows, and the sample columns."""
    with gzip.open(path or os.path.join(HOST, "taxonomic_profiles.tsv.gz"), "rt", encoding="utf-8", errors="replace") as fh:
        lines = [l.rstrip("\n") for l in fh if l.strip()]
    header = next(l for l in lines if l.startswith("#SampleID")).split("\t")
    table = {}
    for line in lines:
        if line.startswith("#"):
            continue
        cells = line.split("\t")
        name = cells[0]
        if "|s__" not in name or "|t__" in name:
            continue
        table[name.split("|s__")[1]] = {c: float(v) for c, v in zip(header[1:], cells[1:]) if float(v) > 0}
    return table, header[1:]


def read_pairs(path=None):
    """{sample name: [metagenome ids]} from the reduced metadata."""
    out = {}
    with io.open(path or os.path.join(HOST, "metadata_reduced.tsv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            if r["data_type"] == "metagenomics":
                out.setdefault(r["site_sub_coll"], []).append(r["External ID"])
    return out


def element_state(r):
    """present, absent (the reads were counted and none found), or unknown."""
    if r["content"] > 0 or r.get("variant_sites", 0) > 0 or r.get("pairs_counted", 0) > 0:
        return "present"
    if r.get("pairs_counted") == 0:
        return "absent"
    return "unknown"


def samples():
    """Every metatranscriptome run whose element state is known and whose sample has a metagenome in the table:
    [{run, donor, date, state, species (a set)}]."""
    if HERE not in sys.path:
        sys.path.insert(0, HERE)
    import obelisk_appearance as oa
    runs, _listed, _unknown = oa.load()
    alias = {}
    for r in oa.read_tsv(os.path.join(oa.DATA, "ena_read_run.tsv")):
        alias[r["run_accession"]] = r["sample_alias"].replace("_MTX", "")
    table, columns = read_profiles()
    columns = set(columns)
    pairs = read_pairs()
    out, unpaired = [], []
    for run, r in sorted(runs.items()):
        state = element_state(r)
        if state == "unknown":
            continue
        cols = [c for e in pairs.get(alias[run], []) for c in (e, e + "_P") if c in columns]
        if not cols:
            unpaired.append(run)
            continue
        present = {s for s, row in table.items() if any(c in row for c in cols)}
        out.append({"run": run, "donor": r["donor"], "date": r["date"], "state": state, "species": present})
    return out, unpaired, sorted(table)


def agreement(rows, species, labels=None):
    """In how many of the samples the species' presence equals the element's."""
    labels = labels or [r["state"] == "present" for r in rows]
    return sum((species in r["species"]) == lab for r, lab in zip(rows, labels))


def donor_index(rows):
    by = {}
    for i, r in enumerate(rows):
        by.setdefault(r["donor"], []).append(i)
    return list(by.values())


def excess(rows, species, labels, groups):
    """Agreement beyond what the species' own frequency in each donor gives.

    A species present in every sample agrees with the element wherever the element is, and that is no
    association. For each donor the agreement expected if the element's presence fell on its samples at
    random is taken away: with n samples, the element in a of them and the species in k, that is
    (a k + (n - a)(n - k)) / n."""
    total = 0.0
    for idx in groups:
        n = len(idx)
        a = sum(labels[i] for i in idx)
        k = sum(species in rows[i]["species"] for i in idx)
        seen = sum((species in rows[i]["species"]) == labels[i] for i in idx)
        total += seen - (a * k + (n - a) * (n - k)) / float(n)
    return total


def shuffled_within(rows, rng):
    """The element's presence shuffled among the samples of each donor."""
    by = {}
    for i, r in enumerate(rows):
        by.setdefault(r["donor"], []).append(i)
    labels = [None] * len(rows)
    for idx in by.values():
        vals = [rows[i]["state"] == "present" for i in idx]
        rng.shuffle(vals)
        for i, v in zip(idx, vals):
            labels[i] = v
    return labels


def within_carriers(rows, names, rng, shuffles=SHUFFLES):
    """Statistic 1. Returns (excess agreements sorted, the share of shuffles whose best species does at least as well)."""
    groups = donor_index(rows)
    real = [r["state"] == "present" for r in rows]
    scores = sorted(((excess(rows, s, real, groups), s) for s in names), reverse=True)
    best = scores[0][0]
    hits = 0
    for _ in range(shuffles):
        labels = shuffled_within(rows, rng)
        if max(excess(rows, s, labels, groups) for s in names) >= best - 1e-9:
            hits += 1
    return scores, (hits + 1.0) / (shuffles + 1.0)


def between_donors(carriers, others, names, rng, shuffles=SHUFFLES):
    """Statistic 2. carriers and others are {donor: set of species}. Returns (differences sorted, p of the largest)."""
    def diffs(a, b):
        return [(sum(s in v for v in a.values()) / float(len(a)) - sum(s in v for v in b.values()) / float(len(b)), s)
                for s in names]
    observed = sorted(diffs(carriers, others), reverse=True)
    pool = list(carriers.items()) + list(others.items())
    n, hits = len(carriers), 0
    for _ in range(shuffles):
        rng.shuffle(pool)
        if max(diffs(dict(pool[:n]), dict(pool[n:])))[0] >= observed[0][0]:
            hits += 1
    return observed, (hits + 1.0) / (shuffles + 1.0)


def pattern_matches(rows, names, labels=None):
    """Species whose presence over these samples is exactly the element's."""
    labels = labels or [r["state"] == "present" for r in rows]
    return [s for s in names if all((s in r["species"]) == lab for r, lab in zip(rows, labels))]


def arrivals(rows, names, first):
    """Species absent in every sample before index `first` and present in that one."""
    return [s for s in names if s in rows[first]["species"] and not any(s in r["species"] for r in rows[:first])]


def date_shuffle(rows, names, count, rng, shuffles=SHUFFLES):
    """The share of orderings of the dates in which at least as many species match the element's pattern."""
    labels = [r["state"] == "present" for r in rows]
    hits = 0
    for _ in range(shuffles):
        perm = labels[:]
        rng.shuffle(perm)
        if len(pattern_matches(rows, names, perm)) >= count:
            hits += 1
    return (hits + 1.0) / (shuffles + 1.0)


def planted(rows, detection, false, rng):
    """The same samples with a made-up organism that goes with the element: seen in a share `detection` of the
    samples where the element is, and in a share `false` of those where it is not."""
    out = []
    for r in rows:
        there = rng.random() < (detection if r["state"] == "present" else false)
        out.append(dict(r, species=r["species"] | {"(planted)"} if there else r["species"]))
    return out


def power(rows, names, detection, rng, runs=POWER_RUNS, shuffles=200):
    found = 0
    for _ in range(runs):
        data = planted(rows, detection, POWER_FALSE, rng)
        scores, p = within_carriers(data, names + ["(planted)"], rng, shuffles)
        if p < P_CANDIDATE and scores[0][1] == "(planted)":
            found += 1
    return found / float(runs)


def report():
    rng = random.Random(SEED)
    rows, unpaired, names = samples()
    donors = sorted({r["donor"] for r in rows})
    carrier_donors = sorted({r["donor"] for r in rows if r["state"] == "present"})
    inside = [r for r in rows if r["donor"] in carrier_donors]
    print("Samples with the element's state known and a metagenome of the same sample: %d, of %d donors." % (len(rows), len(donors)))
    print("  without a metagenome in the table, and left out: %d (%s)" % (len(unpaired), ", ".join(unpaired) or "none"))
    print("  donors that carry the element in at least one such sample: %d (%s)" % (len(carrier_donors), ", ".join(carrier_donors)))
    print("  their samples: %d, the element present in %d and counted absent in %d"
          % (len(inside), sum(r["state"] == "present" for r in inside), sum(r["state"] == "absent" for r in inside)))
    print("  species in the table: %d; present in at least one of these samples: %d"
          % (len(names), sum(1 for s in names if any(s in r["species"] for r in rows))))
    names = [s for s in names if any(s in r["species"] for r in rows)]

    print("\n1. Within the carriers: agreement of each species' presence with the element's, over %d samples." % len(inside))
    scores, p1 = within_carriers(inside, names, rng)
    for score, s in scores[:8]:
        print("   %-48s agrees in %d of %d, %+.1f beyond what its own frequency gives" % (s, agreement(inside, s), len(inside), score))
    print("   the best species does at least this well in a share %.4f of %d shuffles within donors." % (p1, SHUFFLES))

    carriers = {d: set().union(*[r["species"] for r in rows if r["donor"] == d and r["state"] == "present"]) for d in carrier_donors}
    others = {d: set().union(*[r["species"] for r in rows if r["donor"] == d]) for d in donors if d not in carrier_donors}
    print("\n2. Between donors: %d carriers (their samples with the element) against %d donors counted without it." % (len(carriers), len(others)))
    if carriers and others:
        observed, p2 = between_donors(carriers, others, names, rng)
        for diff, s in observed[:8]:
            print("   %-48s in %d of %d carriers and %d of %d others" % (
                s, sum(s in v for v in carriers.values()), len(carriers), sum(s in v for v in others.values()), len(others)))
        print("   the largest difference is reached in a share %.4f of %d shuffles of which donors are carriers." % (p2, SHUFFLES))
    else:
        p2 = 1.0
        print("   not computed: one of the two groups is empty.")

    # Added after the result of statistic 2 was seen, and so exploratory. As designed, a carrier is given
    # the species of all its samples with the element and every other donor the species of one sample, so
    # a carrier holds more species whatever it carries. The same test with one sample for every donor.
    if carriers and others:
        print("\n2b. Exploratory, added after 2 was seen: the design of 2 gives a carrier several samples and every other donor one.")
        print("   species held, on the mean: %.1f by a carrier as 2 counts it, %.1f by another donor"
              % (sum(len(v) for v in carriers.values()) / float(len(carriers)), sum(len(v) for v in others.values()) / float(len(others))))
        if HERE not in sys.path:
            sys.path.insert(0, HERE)
        import obelisk_appearance as oa
        depth = {run: r["reads"] for run, r in oa.load()[0].items()}
        positives = {d: [r for r in rows if r["donor"] == d and r["state"] == "present"] for d in carrier_donors}
        deepest = {d: max(v, key=lambda r: depth[r["run"]])["species"] for d, v in positives.items()}
        observed_b, p2b = between_donors(deepest, others, names, rng)
        print("   one sample for each carrier, its deepest with the element (the rule by which the others' sample was chosen):")
        for diff, s in observed_b[:5]:
            print("     %-46s in %d of %d carriers and %d of %d others" % (
                s, sum(s in v for v in deepest.values()), len(deepest), sum(s in v for v in others.values()), len(others)))
        print("     the largest difference is reached in a share %.4f of %d shuffles; species held on the mean by a carrier: %.1f"
              % (p2b, SHUFFLES, sum(len(v) for v in deepest.values()) / float(len(deepest))))
        draws = []
        top_first = observed[0][1]
        held = []
        for _ in range(100):
            one_each = {d: rng.choice(v)["species"] for d, v in positives.items()}
            draws.append(between_donors(one_each, others, names, rng, 300)[1])
            held.append(sum(top_first in v for v in one_each.values()))
        draws.sort()
        print("   one sample for each carrier, drawn at random among its samples with the element, 100 draws:")
        print("     the share of shuffles is below 0.05 in %d draws of 100; its median is %.3f" % (sum(p < 0.05 for p in draws), draws[50]))
        print("     %s, the first species of 2, is then held by %.1f of %d carriers on the mean, against %d of %d others"
              % (top_first, sum(held) / float(len(held)), len(positives), sum(top_first in v for v in others.values()), len(others)))
        with_it = [r for r in inside if r["state"] == "present"]
        without = [r for r in inside if r["state"] == "absent"]
        print("   that species within the carriers: in %d of their %d samples with the element and %d of their %d counted without it"
              % (sum(top_first in r["species"] for r in with_it), len(with_it), sum(top_first in r["species"] for r in without), len(without)))
        for d in carrier_donors:
            mine = sorted((r for r in inside if r["donor"] == d), key=lambda r: r["date"])
            print("     donor %s, by date (element / species): %s" % (d, "  ".join(
                "%s/%s" % ("E" if r["state"] == "present" else "-", "S" if top_first in r["species"] else "-") for r in mine)))

    print("\n3. The one appearance (donor 3034).")
    one = sorted((r for r in rows if r["donor"] == "3034"), key=lambda r: r["date"])
    for r in one:
        print("   %s  %s  element %-7s  %d species" % (r["date"], r["run"], r["state"], len(r["species"])))
    if one and any(r["state"] == "present" for r in one):
        first = next(i for i, r in enumerate(one) if r["state"] == "present")
        match = pattern_matches(one, names)
        came = arrivals(one, names, first)
        print("   species whose presence over these dates is the element's own pattern: %d%s"
              % (len(match), " (" + ", ".join(match[:12]) + ")" if match else ""))
        print("   at least as many match in a share %.4f of %d orderings of the dates." % (date_shuffle(one, names, len(match), rng), SHUFFLES))
        print("   species absent in every sample before the first detection and present in it: %d of %d present then%s"
              % (len(came), len(one[first]["species"]), " (" + ", ".join(came[:20]) + ")" if came else ""))
    else:
        print("   that donor's samples are not all in the table.")

    print("\n4. Power of statistic 1: a made-up organism that goes with the element, among the real species.")
    for d in POWER_DETECTION:
        print("   seen in %.0f%% of the samples with the element and %.0f%% of those without: found %.2f of the time"
              % (100 * d, 100 * POWER_FALSE, power(inside, names, d, rng)))

    print("\nBy the rule fixed in Q-017 before any abundance was read:")
    for label, p in (("statistic 1, within carriers", p1), ("statistic 2, between donors", p2)):
        print("   %-32s %s" % (label, "a host candidate" if p < P_CANDIDATE else "no host candidate"))
    return 0


def self_test():
    """Constructed samples, not data."""
    rng = random.Random(7)

    def make(host_detection):
        rows = []
        for d in range(6):
            for k in range(8):
                present = rng.random() < 0.5
                species = {"s%d" % j for j in range(60) if rng.random() < 0.3}
                if host_detection is not None and present and rng.random() < host_detection:
                    species.add("host")
                rows.append({"run": "r%d_%d" % (d, k), "donor": "d%d" % d, "date": k,
                             "state": "present" if present else "absent", "species": species})
        return rows
    names = ["s%d" % j for j in range(60)] + ["host"]
    with_host = make(0.9)
    scores, p = within_carriers(with_host, names, rng, 300)
    no_host = make(None)
    scores0, p0 = within_carriers(no_host, names[:-1], rng, 300)
    labels = shuffled_within(with_host, rng)
    counts_kept = all(sum(l for r, l in zip(with_host, labels) if r["donor"] == d)
                      == sum(r["state"] == "present" for r in with_host if r["donor"] == d) for d in {r["donor"] for r in with_host})
    one = [{"state": s, "species": sp} for s, sp in (("absent", {"a"}), ("absent", {"a"}), ("present", {"a", "b", "c"}),
                                                    ("absent", {"a"}), ("present", {"b"}), ("absent", set()))]
    carriers = {"x%d" % i: {"h", "c%d" % i} for i in range(7)}
    others = {"y%d" % i: {"c%d" % (i % 7)} for i in range(30)}
    observed, p2 = between_donors(carriers, others, ["h"] + ["c%d" % i for i in range(7)], rng, 300)
    checks = [("an organism that goes with the element is the best species and is told from chance", scores[0][1] == "host" and p < 0.05),
              ("with no such organism the best species is not told from chance", p0 >= 0.05),
              ("a shuffle keeps each donor's number of samples with the element", counts_kept),
              ("the species with the element's own pattern is found, and one present throughout is not",
               pattern_matches(one, ["a", "b", "c"]) == ["b"]),
              ("a species absent before the first detection and present in it is an arrival, and one present before is not",
               arrivals(one, ["a", "b", "c"], 2) == ["b", "c"]),
              ("an organism held by every carrier and no other donor is the largest difference and is told from chance",
               observed[0][1] == "h" and p2 < 0.05)]
    bad = 0
    for name, good in checks:
        print("  %s %s" % ("ok  " if good else "FAIL", name))
        bad += not good
    print("Self-test: %d of %d constructed cases as expected." % (len(checks) - bad, len(checks)))
    return 1 if bad else 0


REDUCED = ("External ID", "Participant ID", "site_sub_coll", "data_type", "week_num", "date_of_receipt")


def reduce(path):
    """Write metadata_reduced.tsv from the cohort's full metadata file: six of its 490 columns, every row."""
    with io.open(path, encoding="utf-8", errors="replace", newline="") as fh:
        rows = list(csv.reader(fh))
    at = [rows[0].index(c) for c in REDUCED]
    out = os.path.join(HOST, "metadata_reduced.tsv")
    with io.open(out, "w", encoding="utf-8", newline="\n") as fh:
        for r in rows:
            fh.write("\t".join(r[i].replace("\t", " ") for i in at) + "\n")
    print("wrote %s: %d rows of %d columns" % (os.path.relpath(out, os.path.dirname(HERE)), len(rows) - 1, len(REDUCED)))
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    if "--reduce" in sys.argv:
        sys.exit(reduce(sys.argv[sys.argv.index("--reduce") + 1]))
    sys.exit(self_test() if "--self-test" in sys.argv else report())
