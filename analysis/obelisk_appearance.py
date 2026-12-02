#!/usr/bin/env python3
"""First detections of Obelisk-alpha in one longitudinal cohort, against calibrated negatives.

Question Q-001, in the narrowed form fixed in version 5.15 before any table was
opened: how often does a named element appear in a donor, where the sample
before it was deep enough to have shown it?

Inputs, both under analysis/obelisk-appearance/ with their checksums in
that directory's README:

  alpha_by_run.tsv   sheet 1 of Supplementary Table 1 of the Obelisk survey's
                     public deposit (purl.stanford.edu/wb363nt3637): for seven
                     donors of the cohort, the relative content of
                     Obelisk-alpha in each metatranscriptome, with its date.
  ena_read_run.tsv   the run table of BioProject PRJNA398089 from the ENA
                     portal: run, sample alias, library source, read count
                     and collection date for every run.
  reads_by_donor.tsv sheet 2 of the same supplementary table: per donor, the
                     mean and deviation of reads of the element and of all
                     reads. Used only for the cross-check at the end.
  lp_SNPs.vcf        the survey's variant calls for the element in this
                     cohort, with depth by run. A run the table gives as 0
                     that has depth here held reads of the element, and is
                     counted as present with its content unknown.

What is computed, and its units:

  an appearance   a sample with content > 0 whose preceding sample of the same
                  donor has content 0 and enough reads that content x reads
                  >= 2.996, i.e. a Poisson probability of at least 0.95 of one
                  read or more at the abundance the element shows next
  a loss          the same in reverse
  unknown         a run of a listed donor that the table does not list is
                  left out: its content is not known, and it is not a zero
  at risk         donor-intervals whose earlier sample has content 0 (and, in
                  the sensitivity rows, a stated minimum of reads), in
                  intervals and in donor-years
  the rate        appearances per donor-year at risk, with an exact Poisson
                  interval

Assumption that carries the denominator: donors not in alpha_by_run.tsv had
no Obelisk-alpha reads in any sample. That is the survey's statement (seven
of 104 donors); it is not recomputed here.

What this is not: a rate of origin, or of acquisition of competence. A first
detection is an arrival, a transmission, a bloom from below the floor, or a
stray read from another sample in the same sequencing run, and this script
cannot tell them apart.

    python analysis/obelisk_appearance.py              the result
    python analysis/obelisk_appearance.py --self-test  synthetic cases, labelled as such
"""

import io
import math
import os
import re
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "obelisk-appearance")
THRESHOLD = 2.996  # -ln(0.05): expected reads giving P(at least one read) = 0.95


def read_tsv(path):
    with io.open(path, encoding="utf-8") as fh:
        lines = [l.rstrip("\n").split("\t") for l in fh if l.strip()]
    return [dict(zip(lines[0], row)) for row in lines[1:]]


def donor_of(alias):
    """M2077C2_MTX -> 2077. The alias carries a site letter, the donor and the visit."""
    m = re.match(r"^[A-Z](\d{4})C\d+", alias)
    return m.group(1) if m else None


def load():
    runs = {}
    for r in read_tsv(os.path.join(DATA, "ena_read_run.tsv")):
        if r["library_source"] != "METATRANSCRIPTOMIC":
            continue
        donor = donor_of(r["sample_alias"])
        runs[r["run_accession"]] = {"run": r["run_accession"], "donor": donor,
                                    "date": date.fromisoformat(r["collection_date"]),
                                    "reads": int(r["read_count"]), "content": 0.0}
    listed = set()
    for r in read_tsv(os.path.join(DATA, "alpha_by_run.tsv")):
        run = r["SRA (Lloyd-Price et al. 2019)"]
        listed.add(run)
        # the deposit's header for this column is cut short in the sheet itself
        column = [k for k in r if k.startswith("Obelisk-alpha relative")][0]
        runs[run]["content"] = float(r[column])
        assert runs[run]["donor"] == r["donor"].replace("d_", ""), run
        assert runs[run]["date"] == date.fromisoformat(r["sample date"]), run
    # A run of a listed donor that the table does not list has an UNKNOWN
    # content, not a content of zero. The first run of this script treated
    # four such runs as zeros and counted three appearances that were only
    # gaps in the table. They are removed from the series and counted.
    listed_donors = {runs[r]["donor"] for r in listed}
    unknown = [r for r, v in runs.items() if v["donor"] in listed_donors and r not in listed]
    for r in unknown:
        del runs[r]
    # A run the table gives as 0 that has depth in the survey's own variant
    # file held reads of the element. Version 5.16 took every 0 for an absence
    # and counted one appearance and one loss that were neither.
    depth, sites = variant_file()
    for run, values in depth.items():
        runs[run]["variant_sites"] = len([d for d in values if d > 0])
        runs[run]["variant_max"] = max(values) if values else 0
        runs[run]["variant_of"] = sites
    # Four runs have had their reads counted (obelisk_read_count.py). A 0 of the
    # table with fragments counted in the run is a presence; with none, it is the
    # only kind of zero here that has been checked. Version 5.17 had neither.
    if HERE not in sys.path:
        sys.path.insert(0, HERE)
    import obelisk_read_count
    seeds = obelisk_read_count.seeds_of(obelisk_read_count.reference())
    # Forty more were counted for the third test and the second stage of the sample of donors
    # (versions 5.79 and 5.94): the rest of the table's zeros, and one run each of thirty donors
    # the table does not list.
    for run in [r[0] for r in obelisk_read_count.RUNS + obelisk_read_count.THIRD + obelisk_read_count.FOURTH]:
        runs[run]["pairs_counted"] = obelisk_read_count.count(run, seeds)[1]
    return runs, listed, unknown


def variant_file():
    """Depth by run at each called site of the survey's variant file for this cohort."""
    samples, depth, sites = [], {}, 0
    with io.open(os.path.join(DATA, "lp_SNPs.vcf"), encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("##") or not line.strip():
                continue
            cells = line.rstrip("\n").split("\t")
            if line.startswith("#CHROM"):
                samples = cells[9:]
                depth = {s: [] for s in samples}
                continue
            sites += 1
            at = cells[8].split(":").index("DP")
            for s, cell in zip(samples, cells[9:]):
                parts = cell.split(":")
                if len(parts) > at and parts[at] not in (".", ""):
                    depth[s].append(int(parts[at]))
    return depth, sites


def series(runs):
    by = {}
    for r in runs.values():
        by.setdefault(r["donor"], []).append(r)
    for rows in by.values():
        rows.sort(key=lambda r: (r["date"], r["run"]))
    return by


def poisson_interval(k, level=0.95):
    """Exact (Garwood) interval for a Poisson count, by bisection on the tail sums."""
    def cdf(n, mu):
        return sum(math.exp(-mu) * mu ** i / math.factorial(i) for i in range(n + 1))
    a = (1 - level) / 2
    lo = 0.0
    if k > 0:
        x, y = 0.0, float(k)
        for _ in range(200):
            mid = (x + y) / 2
            if 1 - cdf(k - 1, mid) < a:
                x = mid
            else:
                y = mid
        lo = (x + y) / 2
    x, y = float(k), float(k) + 50.0
    for _ in range(200):
        mid = (x + y) / 2
        if cdf(k, mid) > a:
            x = mid
        else:
            y = mid
    return lo, (x + y) / 2


FIRST_TEST = ("SRR5949120", "SRR5949435", "SRR5949222", "SRR5949148")
# the seven runs counted by version 5.20: those four and the three the return and the losses rested on
SEVEN = FIRST_TEST + ("SRR5949284", "SRR5949586", "SRR5950377")


def by_rule(by):
    """Appearances and losses by the rule fixed in version 5.79, before the third test was fetched.

    An appearance is a first detection in a donor preceded by a sample in which the reads were
    counted and none found; a loss is a last detection followed by such a sample. A detection is a
    positive of the table, depth in the variant file, or a fragment counted in the run. Returns
    ([(donor, the empty sample before, the first detection)], [(donor, the last detection, the empty
    sample after)]).
    """
    def present(r):
        return r["content"] > 0 or r.get("variant_sites", 0) > 0 or r.get("pairs_counted", 0) > 0

    appearances, losses = [], []
    for donor, rows in sorted(by.items()):
        seen = [r for r in rows if present(r)]
        if not seen:
            continue
        before = [r for r in rows if r["date"] < seen[0]["date"]]
        after = [r for r in rows if r["date"] > seen[-1]["date"]]
        if before and before[-1].get("pairs_counted") == 0:
            appearances.append((donor, before[-1], seen[0]))
        if after and after[0].get("pairs_counted") == 0:
            losses.append((donor, seen[-1], after[0]))
    return appearances, losses


def analyse(by, min_reads=0, evidence=("variant", "reads")):
    """evidence names what may contradict a 0 of the table.

    () reads every 0 as an absence, as version 5.16 did; ("variant",) honours
    the survey's variant file, as version 5.17 did; the default also honours
    the reads counted in the runs themselves. "reads-first" honours only the
    four runs counted in version 5.18.
    """
    def present(r):
        return (r["content"] > 0
                or ("variant" in evidence and r.get("variant_sites", 0) > 0)
                or ("reads" in evidence and r.get("pairs_counted", 0) > 0)
                or ("reads-first" in evidence and r["run"] in FIRST_TEST
                    and r.get("pairs_counted", 0) > 0)
                or ("reads-seven" in evidence and r["run"] in SEVEN
                    and r.get("pairs_counted", 0) > 0))

    appear, lose, risk_n, risk_days, pairs = [], [], 0, 0, 0
    for donor, rows in by.items():
        for a, b in zip(rows, rows[1:]):
            if a["date"] == b["date"]:
                continue  # two libraries of one day are not an interval
            pairs += 1
            days = (b["date"] - a["date"]).days
            if not present(a):
                if a["reads"] >= min_reads:
                    risk_n += 1
                    risk_days += days
                if b["content"] > 0:
                    expected = b["content"] * a["reads"]
                    if expected >= THRESHOLD and a["reads"] >= min_reads:
                        earlier_positive = any(present(r) for r in rows
                                               if r["date"] < a["date"])
                        appear.append((donor, a, b, expected, earlier_positive))
            elif not present(b) and a["content"] > 0:
                expected = a["content"] * b["reads"]
                if expected >= THRESHOLD:
                    lose.append((donor, a, b, expected))
    return appear, lose, risk_n, risk_days, pairs


def cross_check(by):
    """The deposit's per-donor summary (sheet 2) against its own per-sample sheet.

    The point is one assumption: that a content of 0 in the per-sample sheet is
    zero reads. If it is, reads implied by that sheet reproduce the summary.
    """
    def sd(v):
        m = sum(v) / len(v)
        return math.sqrt(sum((x - m) ** 2 for x in v) / len(v))
    alias = {}
    for r in read_tsv(os.path.join(DATA, "alpha_by_run.tsv")):
        alias[r["alias"].replace("donor ", "")] = r["donor"].replace("d_", "")
    print("\nCross-check against the deposit's per-donor summary (sheet 2 of the same table).")
    print("Reads of the element per sample: implied here as content x archive reads; the")
    print("summary gives a mean and a deviation on its own read totals, so both are shown")
    print("after scaling by the ratio of the two read totals. Population deviation.")
    print("  donor  runs  implied mean  implied sd  summary mean  summary sd  read-total ratio")
    for r in read_tsv(os.path.join(DATA, "reads_by_donor.tsv")):
        if r["donor"] not in alias or not r["study"].startswith("Lloyd-Price"):
            continue
        rows = by[alias[r["donor"]]]
        implied = [x["content"] * x["reads"] for x in rows]
        ratio = float(r["mean RNA reads"]) / (sum(x["reads"] for x in rows) / len(rows))
        mean_key = [k for k in r if k.startswith("mean") and k.endswith("RNA") and "β" not in k][0]
        sd_key = [k for k in r if k.startswith("sdv") and k.endswith("RNA") and "β" not in k][0]
        print("  %-5s  %4d  %12.1f  %10.1f  %12s  %10s  %16.3f"
              % (alias[r["donor"]], len(rows), ratio * sum(implied) / len(implied),
                 ratio * sd(implied), r[mean_key], r[sd_key], ratio))
    print("The summary is not reproduced exactly for any donor, and its read totals differ")
    print("from the archive's by up to a fifth, so it was computed on other counts. For donor")
    print("2071 it agrees with a single positive sample. For donor 3034 it gives a mean of 3")
    print("where one positive sample among six implies about 2: a 0 in the per-sample sheet")
    print("may be a small count and not an absence, and this script cannot tell.")
    print("Version 5.16 read that as doubt about donor 3034 and none about donor 2071. The")
    print("reads counted in version 5.18 say the opposite of the two earlier samples: none in")
    print("donor 3034's, two fragments in donor 2071's. The summary does not tell which zeros")
    print("are absences. Version 5.20 counted three more: nine fragments in donor 2025's zero,")
    print("none in the two others.")


def report():
    runs, listed, unknown = load()
    by = series(runs)
    donors = len(by)
    positive = sorted({r["donor"] for r in runs.values() if r["content"] > 0})
    print("Cohort: %d metatranscriptomes from %d donors (PRJNA398089)."
          % (len(runs) + len(unknown), donors))
    print("Listed in the deposit's table: %d runs of %d donors. %d further runs of those donors "
          "are in the archive and not in the table (%s); their content is unknown and they are "
          "left out." % (len(listed), len({runs[r]["donor"] for r in listed}), len(unknown),
                         ", ".join(sorted(unknown))))
    print("Donors with at least one positive sample: %d (%s)." % (len(positive), ", ".join(positive)))
    print("Positive samples: %d." % sum(1 for r in runs.values() if r["content"] > 0))
    in_file = [r for r in runs.values() if "variant_sites" in r]
    contradicted = sorted((r for r in in_file if r["content"] == 0 and r["variant_sites"] > 0),
                          key=lambda r: r["run"])
    print("Runs in the survey's variant file: %d. Runs the table gives as 0 that have depth "
          "there: %d." % (len(in_file), len(contradicted)))
    for r in contradicted:
        print("  %s  donor %s  %s  depth at %d of %d called sites, at most %d  "
              "-> counted as present, content unknown"
              % (r["run"], r["donor"], r["date"], r["variant_sites"], r["variant_of"],
                 r["variant_max"]))
    zeros = [r for r in runs.values() if r["run"] in listed and r["content"] == 0]
    print("The other %d runs the table gives as 0 are not in the variant file. What put a run "
          "into that file is not stated, so this does not show they held no reads."
          % (len(zeros) - len(contradicted)))
    counted = sorted((r for r in zeros if "pairs_counted" in r), key=lambda r: r["run"])
    print("Runs the table gives as 0 whose reads were counted in the run itself: %d." % len(counted))
    for r in counted:
        print("  %s  donor %s  %s  %d fragments of the element  -> %s"
              % (r["run"], r["donor"], r["date"], r["pairs_counted"],
                 "counted as present" if r["pairs_counted"] else "an absence, checked"))
    examined = {r["run"] for r in contradicted} | {r["run"] for r in counted}
    held = {r["run"] for r in contradicted} | {r["run"] for r in counted if r["pairs_counted"]}
    print("Of the table's %d zeros, %d have been examined against other evidence and %d of those "
          "held reads. The other %d are untested." % (len(zeros), len(examined), len(held),
                                                      len(zeros) - len(examined)))

    def basis(r):
        if r.get("pairs_counted") == 0:
            return "the zero was checked by counting reads"
        return "the zero is the table's, untested"

    appear, lose, risk_n, risk_days, pairs = analyse(by)
    print("\nConsecutive sample pairs on different dates: %d." % pairs)
    print("At risk (earlier sample has no reads of the element): %d intervals, %.1f donor-years."
          % (risk_n, risk_days / 365.25))
    print("\nAppearances against a calibrated prior negative: %d" % len(appear))
    for donor, a, b, expected, earlier in appear:
        print("  donor %s  %s (0 of %d reads) -> %s (content %.2e, about %d reads)  "
              "expected in the earlier sample %.0f  %s; %s"
              % (donor, a["date"], a["reads"], b["date"], b["content"],
                 round(b["content"] * b["reads"]), expected,
                 "RE-DETECTION: positive before the gap" if earlier else "first detection in this donor",
                 basis(a)))
    first = [x for x in appear if not x[4]]
    print("Losses against a calibrated later negative: %d" % len(lose))
    for donor, a, b, expected in lose:
        print("  donor %s  %s (content %.2e) -> %s (0 of %d reads)  expected %.0f; %s"
              % (donor, a["date"], a["content"], b["date"], b["reads"], expected, basis(b)))
    years = risk_days / 365.25
    print("\nRate, per donor-year at risk (exact Poisson 95% interval):")
    for label, k in (("all appearances as defined", len(appear)),
                     ("first detections only", len(first))):
        lo, hi = poisson_interval(k)
        print("  %-28s %d events / %.1f donor-years = %.3f  (%.3f to %.3f)"
              % (label, k, years, k / years, lo / years, hi / years))
    print("\nThe same count under what earlier versions knew:")
    for label, evidence in (("every 0 of the table an absence (version 5.16)", ()),
                            ("the variant file honoured (version 5.17)", ("variant",)),
                            ("and the reads of four runs (version 5.18)", ("variant", "reads-first")),
                            ("and the reads of seven runs (version 5.20)", ("variant", "reads-seven"))):
        ap, lo_, n, d, _ = analyse(by, evidence=evidence)
        print("  %-48s %d appearances, %d losses, %d intervals at risk, %.1f donor-years."
              % (label, len(ap), len(lo_), n, d / 365.25))

    def what(r):
        if r["content"] > 0:
            return "content %.2e in the table" % r["content"]
        if r.get("pairs_counted", 0) > 0:
            return "%d fragments counted, 0 in the table" % r["pairs_counted"]
        return "depth in the variant file, 0 in the table"

    rule_appear, rule_lose = by_rule(by)
    print("\nBy the rule fixed in version 5.79, before the third test was fetched (an appearance is a")
    print("first detection in a donor preceded by a sample counted and found empty; a loss is a last")
    print("detection followed by such a sample):")
    print("  appearances: %d" % len(rule_appear))
    for donor, a, b in rule_appear:
        print("    donor %s  %s (%s, 0 fragments of %d reads) -> %s (%s)"
              % (donor, a["date"], a["run"], a["reads"], b["date"], what(b)))
    print("  losses: %d" % len(rule_lose))
    for donor, a, b in rule_lose:
        print("    donor %s  %s (%s) -> %s (%s, 0 fragments of %d reads)"
              % (donor, a["date"], what(a), b["date"], b["run"], b["reads"]))
    lo, hi = poisson_interval(len(rule_appear))
    print("  the bound: at most %.3f appearances per donor-year at 95 percent (%d in %.1f donor-years"
          % (hi / years, len(rule_appear), years))
    print("  at risk; exact Poisson, written as a bound and with no central value).")
    unlisted = [r for r in runs.values() if "pairs_counted" in r and r["donor"] not in
                {runs[x]["donor"] for x in listed}]
    print("  donors the table does not list, asked once each in their deepest run: %d, of which %d"
          % (len(unlisted), sum(1 for r in unlisted if r["pairs_counted"])))
    print("  hold a fragment of the element.")
    print("\nSensitivity of the denominator to a minimum depth for the earlier sample")
    print("(the definition written beforehand gave no depth condition for a donor that")
    print("is never positive; these rows are added after seeing that, and say so):")
    contents = sorted(r["content"] for r in runs.values() if r["content"] > 0)
    for label, c in (("lowest positive content observed", contents[0]),
                     ("median positive content observed", contents[len(contents) // 2])):
        need = THRESHOLD / c
        ap, _, n, d, _ = analyse(by, min_reads=need)
        lo, hi = poisson_interval(len(ap))
        y = d / 365.25
        print("  %-34s %.2e -> at least %10d reads: %d intervals, %.1f donor-years, "
              "%d events, rate %.3f (%.3f to %.3f)"
              % (label, c, math.ceil(need), n, y, len(ap), len(ap) / y, lo / y, hi / y))
    cross_check(by)
    return 0


def self_test():
    """Synthetic series, not data."""
    def r(donor, day, reads, content):
        return {"run": "%s-%d" % (donor, day), "donor": donor, "date": date(2020, 1, day),
                "reads": reads, "content": content}
    by = {"a": [r("a", 1, 10 ** 7, 0.0), r("a", 10, 10 ** 7, 1e-5)],      # appearance
          "b": [r("b", 1, 10 ** 4, 0.0), r("b", 10, 10 ** 7, 1e-5)],      # earlier sample too shallow
          "c": [r("c", 1, 10 ** 7, 1e-5), r("c", 10, 10 ** 7, 1e-5)],     # positive first sample
          "d": [r("d", 1, 10 ** 7, 1e-5), r("d", 10, 10 ** 7, 0.0)],      # loss
          "e": [r("e", 1, 10 ** 7, 0.0), r("e", 1, 10 ** 7, 1e-5)]}       # same day: not an interval
    appear, lose, risk_n, risk_days, pairs = analyse(by)
    # a 0 in the table that the variant file contradicts: neither a loss nor an appearance
    gap = {"f": [r("f", 1, 10 ** 7, 1e-5), dict(r("f", 10, 10 ** 7, 0.0), variant_sites=5),
                 r("f", 20, 10 ** 7, 1e-5)]}
    held = analyse(gap)
    trusted = analyse(gap, evidence=())
    # a 0 in the table with fragments counted in the run: the donor's first sample is positive
    early = {"g": [dict(r("g", 1, 10 ** 7, 0.0), pairs_counted=2), r("g", 10, 10 ** 7, 1e-5)]}
    # the rule of version 5.79: h is lost, seen again in the reads of a zero, and lost later;
    # i is first seen after a zero nobody counted; j after a zero counted and found empty
    ruled = {"h": [r("h", 1, 10 ** 7, 1e-5), dict(r("h", 10, 10 ** 7, 0.0), pairs_counted=0),
                   dict(r("h", 20, 10 ** 7, 0.0), pairs_counted=2),
                   dict(r("h", 30, 10 ** 7, 0.0), pairs_counted=0)],
             "i": [r("i", 1, 10 ** 7, 0.0), r("i", 10, 10 ** 7, 1e-5)],
             "j": [dict(r("j", 1, 10 ** 7, 0.0), pairs_counted=0), r("j", 10, 10 ** 7, 1e-5)]}
    rule_appear, rule_lose = by_rule(ruled)
    checks = [("by the rule, a loss is counted from the last detection and not from the first zero",
               [(d, a["run"], b["run"]) for d, a, b in rule_lose] == [("h", "h-20", "h-30")]),
              ("by the rule, a first detection counts only after a zero that was counted",
               [(d, a["run"], b["run"]) for d, a, b in rule_appear] == [("j", "j-1", "j-10")]),("a contradicted zero is neither a loss nor an appearance",
               held[0] == [] and held[1] == [] and held[2] == 0),
              ("the same zero, trusted, is one loss and one appearance",
               len(trusted[0]) == 1 and len(trusted[1]) == 1 and trusted[2] == 1),
              ("a zero with fragments counted in the run is no appearance",
               analyse(early)[0] == [] and analyse(early)[2] == 0),
              ("without the count it would have been one",
               len(analyse(early, evidence=("variant",))[0]) == 1),
              ("one appearance, in donor a", [x[0] for x in appear] == ["a"]),
              ("one loss, in donor d", [x[0] for x in lose] == ["d"]),
              ("two intervals at risk, a and b", risk_n == 2 and risk_days == 18),
              ("four pairs on different dates", pairs == 4),
              ("Poisson interval for 0 ends near 3.689", abs(poisson_interval(0)[1] - 3.689) < 0.01),
              ("Poisson interval for 4 is about 1.090 to 10.242",
               abs(poisson_interval(4)[0] - 1.090) < 0.01 and abs(poisson_interval(4)[1] - 10.242) < 0.01)]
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
