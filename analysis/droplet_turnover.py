#!/usr/bin/env python3
"""Does a fuel-driven droplet outlast its own material? (Question Q-036, the second step of its table.)

The second step of the table of candidates is *keeps a property while its material is replaced*, and
version 5.87 gave it a number: the time the object lasts, over the time its material stays in it.
About one is retention; well above one is maintenance. That version left the number uncomputed for
the one model in which material is truly consumed and made again, the droplets of Tena-Solsona and
others 2018 (doi 10.1038/s41467-018-04488-y). This computes it, from the paper's own constants.

The paper's account, in its own model: an anhydride made from a fuel separates into droplets; inside
a droplet it is out of reach of water; hydrolysis acts only on the part in solution, which sits at
the solubility s. So while droplets exist the anhydride is lost at a constant rate k5 * s, whatever
the size of the pool, and fresh anhydride made at each refuelling joins the droplets.

Inputs, none measured here:
  k5 = 1.8e-3 per second   hydrolysis of the anhydride C5C5, competition experiment of C3 with C5
  s  = 0.8 mM              solubility of C5C5, same experiment
      both from Supplementary Table 3 of the paper (file 41467_2018_4488_MOESM1_ESM.pdf, fetched from
      the Europe PMC supplementary-files service on 1 December 2026; the lines of the table as the
      PDF gives them are kept in sources/fulltext/tenasolsona2018-supplementary-table-3.txt)
      s is NOT a measurement: the paper's Methods say the solubilities could not be determined
      empirically, because the anhydrides are short-lived, and were found by fitting its kinetic
      model, which is the model that assumes hydrolysis acts only on what is in solution
  pool = 7 mM at the first peak and about 10 mM at the next, from the paper's main text
  the experiment: fuel added every hour, followed for 3 hours, droplets present before each refuelling

Assumptions, each a way this could be wrong:
  * a molecule in a droplet is as likely to leave as any other, so that the residence time is the
    pool over the loss rate (a droplet with an inert core would hold part of its material longer);
  * the droplets seen before a refuelling are the ones that grow after it, which the paper supports
    by saying that refuelling does not increase their number. That is a statement about droplets in
    successive portions of the reaction, each imaged fresh and replaced every five minutes: no
    single droplet was followed, so what is shown to outlast its material is the droplet phase of
    a vial (found on reading the main text through, version 5.99);
  * the pool between refuellings is taken as it falls from its peak at the constant rate.

What comes out is a LOWER bound on the number, because the experiment ends at 3 hours with the
droplets still there: it says how many times the material was replaced while they were watched.

    python analysis/droplet_turnover.py
    python analysis/droplet_turnover.py --self-test
"""
import sys

K5 = 1.8e-3          # per second
SOLUBILITY = 0.8     # mM
PEAKS = (7.0, 10.0)  # mM, first peak and a later one
HOURS = 3.0          # length of the experiment
REFUEL = 1.0         # hours between additions of fuel


def loss_rate(k5, s):
    """mM per hour lost by hydrolysis while droplets exist."""
    return k5 * s * 3600.0


def report():
    rate = loss_rate(K5, SOLUBILITY)
    print("Fuel-driven droplets (Tena-Solsona et al. 2018), anhydride C5C5 in competition with C3.")
    print("  loss while droplets exist: k5 x s = %.1e per s x %.1f mM = %.2f mM per hour, whatever the pool" % (K5, SOLUBILITY, rate))
    print("  a molecule in solution, with no droplet: mean life 1/k5 = %.1f minutes" % (1.0 / K5 / 60.0))
    print("  check against the text: from a peak of 7 mM, after one hour %.1f mM is left (the text: 'more than 2 mM')" % (PEAKS[0] - rate * REFUEL))
    print()
    print("  pool at peak   mean pool over the hour   time a molecule stays   replacements in the %d hours watched" % HOURS)
    for peak in PEAKS:
        mean_pool = peak - rate * REFUEL / 2.0
        stay = mean_pool / rate
        print("  %4.0f mM        %.1f mM                   %.2f hours              %.1f" % (peak, mean_pool, stay, HOURS / stay))
    print()
    print("  The droplets are there at the end, so the number of the second step is AT LEAST these: about two to three and a half.")
    print("  Material lost in the three hours: %.1f mM, against a pool of %.0f to %.0f mM at its peaks." % (rate * HOURS, PEAKS[0], PEAKS[1]))
    print("  The same molecule outside a droplet lasts %.0f minutes; in the droplet phase it stays %.0f to %.0f minutes."
          % (1.0 / K5 / 60.0, (PEAKS[0] - rate / 2) / rate * 60, (PEAKS[1] - rate / 2) / rate * 60))
    print()
    print("  What this rests on that is not measured: the solubility is a value the paper fitted with its")
    print("  kinetic model; and the droplets were imaged in fresh portions of the reaction every five minutes,")
    print("  so the number is for the droplet phase of a vial and not for a droplet that was followed.")
    return 0


def self_test():
    """Arithmetic on round numbers, not data."""
    checks = [("1e-3 per s at 1 mM is 3.6 mM per hour", abs(loss_rate(1e-3, 1.0) - 3.6) < 1e-12),
              ("doubling the solubility doubles the loss", abs(loss_rate(1e-3, 2.0) - 2 * loss_rate(1e-3, 1.0)) < 1e-12),
              ("a rate per minute taken for a rate per second would be 60 times too small, and is told apart", abs(loss_rate(1e-3, 1.0) - 0.06) > 1.0)]
    bad = 0
    for name, good in checks:
        print("  %s %s" % ("ok  " if good else "FAIL", name))
        bad += not good
    print("Self-test: %d of %d constructed cases as expected." % (len(checks) - bad, len(checks)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(self_test() if "--self-test" in sys.argv else report())
