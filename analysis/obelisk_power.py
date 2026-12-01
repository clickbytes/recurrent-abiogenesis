#!/usr/bin/env python3
"""What the read counts of Q-001 can and cannot see: the floor of each run, and the power of the sample of donors.

Question Q-001. The step predicted in version 5.79 counts reads of Obelisk-alpha in ten runs the survey's
table gives as zero and in one run each of six donors the table does not list. Whether "none found" in a
run means anything depends on how deep the run is, and whether "none of six donors" means anything depends
on how many donors were asked. This computes both, and draws the second stage of the sample that the
author's instruction of 1 December 2026 (do it with the best power known) calls for.

What is computed:
  * the floor of a run: the relative content of the element at which the run would hold at least one
    counted fragment with probability 0.95, which is 2.996 / (fragments x fraction counted). The fraction
    counted is 0.9: in the two positive runs the exact-31-mer count found 46 and 11 fragments where the
    survey's table implies about 49 and 13 (analysis/obelisk-appearance/reads/README.md);
  * the probability that a run shows the element if it holds it at a stated relative content;
  * the power of a sample of donors: the probability that at least one sampled run shows the element,
    if a fraction f of the unlisted donors carry it at a stated content, each donor asked once, in its
    deepest run;
  * the second stage of the sample: 24 further donors, drawn by random.Random(20261202).sample from the
    91 unlisted donors that stage one did not take, the deepest metatranscriptome of each.

Inputs: analysis/obelisk-appearance/ena_read_run.tsv and alpha_by_run.tsv, through obelisk_appearance.load().
Assumptions: fragments of the element fall in a run as a Poisson count; a donor that carries the element
carries it in the run asked, at the stated content, which is the optimistic case for the sample (a carrier
that holds it only at other dates is missed, so the true power is lower); reads counted are fragments.
Units: relative content is fragments of the element per fragment sequenced.

    python analysis/obelisk_power.py                the report
    python analysis/obelisk_power.py --stage2       the 24 run accessions of the second stage, on one line
    python analysis/obelisk_power.py --self-test    constructed cases, labelled as such
"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

COUNTED = 0.9
THRESHOLD = 2.996   # -ln(0.05)
ZEROS = ["SRR5950426", "SRR5950375", "SRR5950383", "SRR5963925", "SRR5950464", "SRR5950281", "SRR5950429", "SRR5949267", "SRR5950332", "SRR5950460"]
STAGE1 = ["SRR5950270", "SRR5949424", "SRR5950295", "SRR5949484", "SRR5949159", "SRR5950289"]
CONTENTS = (3e-7, 3e-6, 3e-5)      # the lowest level counted so far (donor 2071, June 2015), ten and a hundred times it
FRACTIONS = (0.05, 0.10, 0.20, 0.50)


def floor(fragments):
    return THRESHOLD / (fragments * COUNTED)


def shows(content, fragments):
    return 1.0 - math.exp(-content * fragments * COUNTED)


def power(fraction, content, depths):
    miss = 1.0
    for n in depths:
        miss *= 1.0 - fraction * shows(content, n)
    return 1.0 - miss


def unlisted(runs, listed):
    donors = {}
    listed_donors = {runs[r]["donor"] for r in listed}
    for r, v in runs.items():
        if v["donor"] not in listed_donors:
            donors.setdefault(v["donor"], []).append(v)
    return donors


def stage2(runs, listed):
    donors = unlisted(runs, listed)
    taken = {runs[r]["donor"] for r in STAGE1}
    rest = sorted(d for d in donors if d not in taken)
    chosen = random.Random(20261202).sample(rest, 24)
    return [max(donors[d], key=lambda x: (x["reads"], x["run"])) for d in chosen]


def report():
    import obelisk_appearance as oa
    runs, listed, _unknown = oa.load()
    donors = unlisted(runs, listed)
    second = stage2(runs, listed)
    print("Q-001: what the read counts can see. Fraction of fragments counted by the exact 31-mer: %.1f." % COUNTED)
    print()
    print("The floor of each run: the relative content at which it would show at least one fragment with probability 0.95")
    print("  run          donor  fragments    floor       shows 3e-7   3e-6    3e-5")
    for label, group in (("the ten zeros of the table", ZEROS), ("stage one, six unlisted donors", STAGE1), ("stage two, 24 further unlisted donors", [v["run"] for v in second])):
        print("  -- %s" % label)
        for r in group:
            v = runs[r]
            print("  %-11s  %s   %9d    %.1e     %.2f         %.2f    %.2f" % (r, v["donor"], v["reads"], floor(v["reads"]), shows(3e-7, v["reads"]), shows(3e-6, v["reads"]), shows(3e-5, v["reads"])))
    print()
    print("Unlisted donors: %d. The power of the sample: the probability that at least one sampled run shows the element," % len(donors))
    print("if a fraction f of the unlisted donors carry it at the stated relative content in the run asked.")
    d1 = [runs[r]["reads"] for r in STAGE1]
    d2 = d1 + [v["reads"] for v in second]
    print("  content   f      stage one (6 donors)   stages one and two (30 donors)")
    for a in CONTENTS:
        for f in FRACTIONS:
            print("  %.0e     %.2f   %.2f                   %.2f" % (a, f, power(f, a, d1), power(f, a, d2)))
    print()
    print("If none of n donors shows it, the fraction of carriers at a content the runs would show is below, at 95 percent:")
    for n, label in ((6, "stage one"), (30, "stages one and two")):
        print("  %-20s %.2f" % (label, 1.0 - 0.05 ** (1.0 / n)))
    print()
    print("Stage two, drawn by random.Random(20261202).sample from the %d unlisted donors not taken in stage one:" % (len(donors) - 6))
    print("  " + " ".join(v["run"] for v in second))
    print("  donors: " + " ".join(v["donor"] for v in second))
    return 0


def self_test():
    checks = [("a run of 3 million fragments at content 1e-6 expects 2.7 and shows it with probability 0.93", abs(shows(1e-6, 3000000) - (1 - math.exp(-2.7))) < 1e-12),
              ("at its own floor a run shows the element with probability 0.95", abs(shows(floor(5000000), 5000000) - 0.95) < 1e-3),
              ("six donors, half of them carriers that always show: power 1 - 0.5^6", abs(power(0.5, 1.0, [10 ** 9] * 6) - (1 - 0.5 ** 6)) < 1e-9),
              ("no carriers, no power", power(0.0, 1e-3, [10 ** 7] * 6) == 0.0),
              ("more donors never lower the power", power(0.1, 3e-6, [10 ** 7] * 30) > power(0.1, 3e-6, [10 ** 7] * 6))]
    bad = 0
    for name, good in checks:
        print("  %s %s" % ("ok  " if good else "FAIL", name))
        bad += not good
    print("Self-test: %d of %d constructed cases as expected." % (len(checks) - bad, len(checks)))
    return 1 if bad else 0


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    if "--stage2" in sys.argv:
        import obelisk_appearance as oa
        runs, listed, _ = oa.load()
        print(" ".join(v["run"] for v in stage2(runs, listed)))
        sys.exit(0)
    sys.exit(report())
