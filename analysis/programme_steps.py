"""Steps 1 and 2 of the search programme (Section 18.1), read against numbers (version 5.64).

The author asked on 1 December 2026 whether the hits that Section 18.1 names for steps 1 and 2 are the hits the paper wants, and said to
read both against a number. This script does the arithmetic and nothing else. It uses no data file, only the rates the paper already
holds, so there is nothing to download and nothing to fail on a network.

Inputs, all from the repository and none measured here:
  * viroid within-host substitution rate, 6.7e-4 to 9.6e-4 per site per year;
  * hepatitis delta, three regions, 1.11e-3 to 4.55e-3 per site per year;
    (both: Supplement I.1, from the audit of version 2.6, read at the level of that audit, which is secondary;
    neither is a rate across a lineage, and whether one may be used for the other is part of Q-047);
  * the hit of step 1: a clade younger than 100,000 years;
  * the thresholds of step 2, fixed before any comparison in Q-046: a local alignment of at least 40 columns at at least 85 percent
    identity.

Assumptions, each one a way the numbers could be wrong:
  * the rate is constant and is the same along a lineage as within a host;
  * the distance between the two most distant members of a clade saturates at 0.75 for four equiprobable states;
  * for step 2 the precursor is held fixed in the host and only the replicon changes, so that the divergence is the rate times the time,
    with no correction for multiple hits, which is small below 0.15 and makes the time found here an overestimate;
  * a clade's age bound is the largest distance over twice the rate, which is the definition Q-047 gives.

Units: rates per site per year, distances per site, ages in years.

Run:  python analysis/programme_steps.py          prints the two tables
      python analysis/programme_steps.py --self-test
"""
import sys

SATURATION = 0.75          # p-distance at which four equiprobable states are no longer informative
HIT_AGE = 100000.0         # step 1: "any clade younger than 100,000 years"
STEP2_DIVERGENCE = 0.15    # step 2: at least 85 percent identity, so at most 15 percent difference
RATES = (
    ("viroid, within host, low", 6.7e-4),
    ("viroid, within host, high", 9.6e-4),
    ("hepatitis delta, region, low", 1.11e-3),
    ("hepatitis delta, region, high", 4.55e-3),
)


def age_bound(distance, rate):
    """Age bound of a clade: the largest distance over twice the rate (Q-047)."""
    return distance / (2.0 * rate)


def horizon(rate):
    """The age beyond which the sequence cannot say: the bound at saturation."""
    return age_bound(SATURATION, rate)


def slowest_rate_that_still_hits(distance):
    """The rate below which a clade of this largest distance would NOT be younger than HIT_AGE."""
    return distance / (2.0 * HIT_AGE)


def step2_window(rate):
    """The time in which a replicon still shares 85 percent with a fixed precursor."""
    return STEP2_DIVERGENCE / rate


def self_test():
    assert abs(age_bound(0.001, 1e-3) - 0.5) < 1e-12
    assert abs(horizon(1e-3) - 375.0) < 1e-9
    assert abs(slowest_rate_that_still_hits(0.75) - 3.75e-6) < 1e-15
    assert abs(step2_window(1e-3) - 150.0) < 1e-9
    # the self-test is run against a broken copy of one function, and must fail there
    broken = (lambda d, r: d / r)(0.001, 1e-3)
    assert abs(broken - 0.5) > 0.1, "the self-test would not catch a missing factor of two"
    print("self-test passed")


def main():
    if "--self-test" in sys.argv:
        self_test()
        return
    print("Step 1: a clade younger than %d years" % HIT_AGE)
    print("  the rate below which a clade would NOT be younger than that, per largest distance d:")
    for d in (0.05, 0.10, 0.25, 0.75):
        print("    d = %.2f  ->  rate below %.2e per site per year" % (d, slowest_rate_that_still_hits(d)))
    print("  the horizon at each rate held (largest distance %.2f, age bound d / 2r), and how many times the rate exceeds"
          % SATURATION)
    print("  the slowest rate at which a saturated clade would still be younger than the hit:")
    floor = slowest_rate_that_still_hits(SATURATION)
    for name, r in RATES:
        print("    %-32s rate %.2e  horizon %7.0f years  %6.0f times the floor %.2e" % (name, r, horizon(r), r / floor, floor))
    print()
    print("Step 2: the time in which a replicon still shares at least 85 percent identity with a precursor held fixed")
    for name, r in RATES:
        print("    %-32s rate %.2e  window %6.0f years" % (name, r, step2_window(r)))


if __name__ == "__main__":
    main()
