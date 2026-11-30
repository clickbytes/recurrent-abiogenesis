"""Effective exposure, and the rate bound that follows from it.

Section 9.1 states the bound r95 = 2.996/E for zero detections. Version 3.6
corrects the construction of E: it is not volume times time times one
sensitivity, because an event late in the observation has less chance of
reaching a confirmed endpoint than one early in it. The honest form carries a
per-reaction probability q(t) that an event at time t yields a confirmed
detection before the observation ends:

    E_eff = sum_j integral_0^{T_j} V_j(t) q_j(t) dt
    mu_det = r * E_eff
    r95 = 2.995732 / E_eff            (zero events, Poisson, one sided 95 %)

This module computes that, and says plainly which input it lacks. For every
search in this literature the missing input is q: nobody reports it, which is
why Q-026 exists. With q unknown the module returns the bound at q = 1, which
is the most favourable possible value, so the printed bound is a *lower bound
on the true bound* -- the real one is weaker by 1/q.

Run it with no arguments for the worked cases. Standard library only.
"""
import math
import sys

Z95 = -math.log(0.05)          # 2.995732, the Poisson zero count bound


def e_eff(volume_l, hours, q=1.0, reactions=1):
    """Effective exposure in litre-hours for constant volume and constant q."""
    if min(volume_l, hours, q, reactions) <= 0:
        raise ValueError("every factor must be positive")
    if q > 1:
        raise ValueError("q is a probability")
    return reactions * volume_l * hours * q


def r95(exposure_lh):
    """One sided 95 % upper bound on the rate, in events per litre-hour."""
    if exposure_lh <= 0:
        raise ValueError("exposure must be positive")
    return Z95 / exposure_lh


def per_year(rate_lh):
    return rate_lh * 24.0 * 365.0


def report(label, volume_l, hours, reactions=1, q=None, events=None, note=""):
    """One case. q=None means the search never reported it."""
    qq = 1.0 if q is None else q
    E = e_eff(volume_l, hours, qq, reactions)
    lines = ["%s" % label,
             "  reactions      %d" % reactions,
             "  volume each    %.3e L" % volume_l,
             "  duration       %.4g h" % hours,
             "  q              %s" % ("NOT REPORTED, taken as 1.0" if q is None
                                      else "%.4g" % q),
             "  E_eff          %.4e L*h" % E]
    if events is None:
        lines += ["  events         0",
                  "  r95            %.4e per L*h" % r95(E),
                  "                 %.4e per L*yr" % per_year(r95(E))]
    else:
        lines += ["  events         %d (observed)" % events,
                  "  rate           %.4e per L*h" % (events / E),
                  "                 %.4e per L*yr" % per_year(events / E)]
    if q is None:
        lines.append("  CAVEAT         q is unreported, so the true bound is "
                     "weaker than this by 1/q")
    if note:
        lines.append("  note           " + note)
    return "\n".join(lines)


CASES = [
    # The one measurement in this literature that has both a numerator and a
    # denominator. Chetverin and colleagues, Cell 1997, read in full text:
    # "up to 150 RNA colonies could be seen when 2.7 x 10^9 molecules
    # (4.5 fmol) each of the 5' and 3' fragments were incubated together in a
    # 10 microlitre aliquot", preincubated 45 min.
    dict(label="Chetverin 1997, recombination of RQ135 fragments (Qbeta replicase)",
         volume_l=10e-6, hours=45 / 60.0, reactions=1, events=150,
         note="pool supplied at 2.7e9 molecules of each fragment; this is a rate "
              "in a setting with a deliberately supplied pool, not a natural rate"),
    # An illustrative design for Q-022, to show what scale buys.
    dict(label="Q-022 as sketched: 100 reactions of 10 uL for 24 h",
         volume_l=10e-6, hours=24.0, reactions=100, events=None),
]


def main(argv):
    out = ["Effective exposure and the rate bound", "=" * 56, ""]
    for c in CASES:
        out.append(report(**c))
        out.append("")
    # The per-molecule figure, which is the form the 1997 paper itself used.
    n, m = 150, 2.7e9
    out += ["Per supplied molecule, the form the 1997 paper used:",
            "  %d colonies / %.3g molecules = %.4e per fragment molecule "
            "per 45 min" % (n, m, n / m),
            "  the paper states this as approximately 1e-7",
            "",
            "What this module cannot do",
            "-" * 26,
            "  It cannot supply q for any published search, because no search in",
            "  this literature reports one. Until Q-026 produces q for a given",
            "  search, every bound printed here is the most favourable one",
            "  arithmetically available and not the one the search supports.",
            "",
            "  It also cannot convert any of these into a rate at which life",
            "  arises. That step is a separate argument and D-0019 records that",
            "  this paper has not made it."]
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
