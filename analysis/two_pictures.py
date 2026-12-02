#!/usr/bin/env python3
"""Which measurements can tell two pictures apart? (Question Q-049.)

Picture A: beginnings are frequent and get stuck. New lineages keep starting, and nearly all stay small.
Picture B: they were few and long ago. Everything seen now descends from old lineages, and what appears in
a sample has arrived from somewhere else.

This is a simulation of two designs under both pictures, made before any more data are fetched, to say what
each design could see and how much of it is needed. Nothing here is measured. Every input is a parameter,
and the output is the amount of observation at which a design tells the pictures apart four times in five.

Design 1, a cohort watched, with every circular RNA catalogued at each visit.
  An appearance is a lineage seen in a host where it was not seen before. Under both pictures lineages
  arrive from elsewhere. Of the arrivals a share rho has a relative that can still be recognised in what has
  been sequenced; the rest arrive as orphans, because their relatives are unsampled or have diverged past
  recognition. Under picture A there are also beginnings, at lam for every arrival, and a beginning never
  has a relative. So orphans are (1 - rho) of the arrivals under B, and that plus the beginnings under A.
  rho is not known. It is estimated by a calibration: M known lineages are each hidden from the database in
  turn, and it is asked whether a relative of it is still found; X of M are.
  The test: is the share of orphans among the appearances larger than the share among the calibration
  lineages? Fisher's exact test, one-sided, on the four counts.
  What is reported: the number of appearances at which the test rejects four times in five, for each rho,
  lam and M; and the power when appearances are without limit, which is the ceiling the calibration sets.

Design 2, a closed vessel, with controls.
  Events in the test vessels come at lam_v per litre-year under picture A and not at all under B, on top of
  a background b of things carried in, which the controls also have. The test: is the count in the test
  vessels larger than the controls' exposure allows? An exact binomial test, one-sided, on the two counts.
  What is reported: the number of beginnings that must be expected in the test vessels for the test to
  reject four times in five, for each ratio of background to beginnings and of control to test exposure.

Assumptions, each a way this could be wrong: appearances are independent and Poisson; the calibration
lineages are like the arriving ones, so that rho is one number; detection is the same for an arrival and a
beginning; a beginning never has a recognisable relative, and an arrival's being an orphan does not depend
on anything else; in the vessel, controls and tests have one background.

    python analysis/two_pictures.py              the tables
    python analysis/two_pictures.py --self-test  constructed cases, labelled as such
"""
import math
import random
import sys

SEED = 20261202
ALPHA_LEVEL = 0.05
POWER = 0.8
SIMS = 2000
RHOS = (0.5, 0.8, 0.95)
RATIOS = (0.03, 0.1, 0.3, 1.0)           # beginnings for every arrival
CALIBRATIONS = (20, 100, 1000)
APPEARANCES = (10, 30, 100, 300, 1000, 3000, 10000)
EXPECTED = (1, 2, 3, 5, 8, 12, 20, 30, 50, 100)   # beginnings expected in the test vessels
BACKGROUNDS = (0.0, 0.3, 1.0, 3.0)       # background events for every beginning, at equal exposure
CONTROL_SIZES = (1, 3, 10)               # control exposure over test exposure


def log_choose(n, k):
    return math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)


def fisher_greater(a, b, c, d):
    """P(the first cell is at least a) with every margin fixed: [[a, b], [c, d]], one-sided."""
    n1, n2, k = a + b, c + d, a + c
    total = log_choose(n1 + n2, k)
    p = 0.0
    for x in range(a, min(n1, k) + 1):
        if k - x > n2:
            continue
        p += math.exp(log_choose(n1, x) + log_choose(n2, k - x) - total)
    return min(1.0, p)


def binomial_at_least(k, n, p):
    """P(a binomial of n trials and chance p is at least k)."""
    if k <= 0:
        return 1.0
    if p <= 0.0:
        return 0.0
    if p >= 1.0:
        return 1.0
    return min(1.0, sum(math.exp(log_choose(n, x) + x * math.log(p) + (n - x) * math.log(1.0 - p)) for x in range(k, n + 1)))


def poisson(mean, rng):
    if mean <= 0:
        return 0
    if mean > 50:
        return max(0, int(round(rng.gauss(mean, math.sqrt(mean)))))
    limit, k, p = math.exp(-mean), 0, 1.0
    while True:
        p *= rng.random()
        if p <= limit:
            return k
        k += 1


def binomial(n, p, rng):
    return sum(1 for _ in range(n) if rng.random() < p)


def cohort_power(rho, ratio, calibration, appearances, rng, sims=SIMS, exact=True):
    """How often design 1 rejects. `appearances` is the number expected in all, arrivals and beginnings.

    With exact=False the calibration is taken as if it were the truth, which is the mistake the test is
    there to avoid: the share of orphans is compared with the estimate as a fixed number."""
    arrivals = appearances / (1.0 + ratio)
    orphans_mean = arrivals * (1.0 - rho) + arrivals * ratio
    relatives_mean = arrivals * rho
    hits = 0
    for _ in range(sims):
        o, r = poisson(orphans_mean, rng), poisson(relatives_mean, rng)
        x = binomial(calibration, rho, rng)
        if o + r == 0:
            continue
        if exact:
            p = fisher_greater(o, r, calibration - x, x)
        else:
            p = binomial_at_least(o, o + r, (calibration - x) / float(calibration))
        hits += p < ALPHA_LEVEL
    return hits / float(sims)


def ceiling(rho, ratio, calibration, rng, sims=SIMS):
    """The power of design 1 when appearances are without limit, so that the share of orphans among them is
    known exactly and only the calibration is uncertain."""
    share = ((1.0 - rho) + ratio) / (1.0 + ratio)
    hits = 0
    for _ in range(sims):
        x = binomial(calibration, rho, rng)
        # is the calibration's count of orphans as small as this, if its true share were the appearances'?
        p = 1.0 - binomial_at_least(calibration - x + 1, calibration, share)
        hits += p < ALPHA_LEVEL
    return hits / float(sims)


def vessel_power(expected, background, control_size, rng, sims=SIMS):
    """How often design 2 rejects, with `expected` beginnings and `background` background events expected in
    the test vessels, and controls of `control_size` times the test exposure."""
    hits = 0
    share = 1.0 / (1.0 + control_size)
    for _ in range(sims):
        t = poisson(expected + background, rng)
        c = poisson(background * control_size, rng)
        if t + c == 0:
            continue
        hits += binomial_at_least(t, t + c, share) < ALPHA_LEVEL
    return hits / float(sims)


def first_reaching(values, power_of):
    for v in values:
        if power_of(v) >= POWER:
            return v
    return None


def report():
    rng = random.Random(SEED)
    print("Design 1, a cohort watched and every circular RNA catalogued. The number of appearances at which the")
    print("test tells picture A from picture B four times in five, and the power with appearances without limit.")
    print("  share of arrivals   beginnings for     calibration   appearances   power with appearances")
    print("  with a relative     every arrival      lineages      needed        without limit")
    for rho in RHOS:
        for ratio in RATIOS:
            for m in CALIBRATIONS:
                top = ceiling(rho, ratio, m, rng)
                need = first_reaching(APPEARANCES, lambda n: cohort_power(rho, ratio, m, n, rng, 600)) if top >= POWER else None
                print("  %-19.2f %-18.2f %-13d %-13s %.2f" % (rho, ratio, m, need if need else "never", top))
    print()
    print("The same test with the calibration taken as exact, under picture B, where nothing begins: how often it")
    print("says that something does. A test that is right says so 5 times in 100 or fewer.")
    for m in CALIBRATIONS:
        print("  calibration on %4d lineages, share with a relative 0.8, 1000 appearances: %.2f; with the calibration's own uncertainty: %.2f"
              % (m, cohort_power(0.8, 0.0, m, 1000, rng, 1000, exact=False), cohort_power(0.8, 0.0, m, 1000, rng, 1000)))
    print()
    print("Design 2, a closed vessel with controls. The number of beginnings that must be expected in the test")
    print("vessels for the test to tell picture A from picture B four times in five.")
    print("  background events for    controls' exposure     beginnings expected,")
    print("  every beginning          over the tests'        needed")
    for background in BACKGROUNDS:
        for size in CONTROL_SIZES:
            need = first_reaching(EXPECTED, lambda e: vessel_power(e, background * e, size, rng))
            print("  %-24.1f %-22d %s" % (background, size, need if need else "more than %d" % EXPECTED[-1]))
    print()
    print("With no background at all and controls of the same size, the count that first rejects is 5 in the tests")
    print("and none in the controls: %.4f. One event against none is %.2f." % (binomial_at_least(5, 5, 0.5), binomial_at_least(1, 1, 0.5)))
    return 0


def self_test():
    """Constructed cases, not data."""
    rng = random.Random(5)
    null = cohort_power(0.8, 0.0, 100, 300, rng, 1500)
    strong = cohort_power(0.8, 1.0, 100, 300, rng, 400)
    naive = cohort_power(0.8, 0.0, 20, 1000, rng, 1500, exact=False)
    low_ceiling = ceiling(0.5, 0.03, 20, rng, 1500)
    high_ceiling = ceiling(0.95, 1.0, 1000, rng, 400)
    checks = [("Fisher's test on [[3, 1], [1, 3]] gives 0.2429 on the one side", abs(fisher_greater(3, 1, 1, 3) - 0.242857) < 1e-5),
              ("five events against none, with equal exposure, is 1 in 32", abs(binomial_at_least(5, 5, 0.5) - 0.03125) < 1e-9),
              ("under picture B the test of design 1 says something begins no more than 5 times in 100", null <= 0.06),
              ("with as many beginnings as arrivals it nearly always says so", strong >= 0.95),
              ("taking the calibration as exact says so far too often under picture B", naive > 0.15),
              ("a small calibration puts a ceiling on the power that no number of appearances lifts", low_ceiling < POWER),
              ("a large calibration and many beginnings do not", high_ceiling >= 0.95),
              ("a vessel with a background and no beginnings is said to hold beginnings no more than 5 times in 100",
               vessel_power(0.0, 10.0, 1, rng, 1500) <= 0.06 and vessel_power(0.0, 10.0, 10, rng, 1500) <= 0.06),
              ("ten beginnings over a background of three, with controls ten times as large, are nearly always seen",
               vessel_power(10.0, 3.0, 10, rng, 400) >= 0.9)]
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
    sys.exit(self_test() if "--self-test" in sys.argv else report())
