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
HOURS_PER_YEAR = 24.0 * 365.0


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
    # The Chetverin 1997 case was carried here from version 3.6 as "the one
    # measurement with a numerator and a denominator". Version 4.0 withdrew it:
    # the 45 minutes are a PREINCUBATION in magnesium-free buffer, before the
    # replicase is present, and the authors allow that only a non-covalent
    # association of the two fragments forms in them. Dividing a colony yield by
    # a preincubation is not a rate. What the paper supports is a per-molecule
    # frequency with no time in it: at most 150 colonies from 2.7e9 molecules of
    # each fragment, about 1e-7 per molecule. It is not a case here because this
    # module computes exposures, and that experiment has none.
    #
    # An illustrative design for Q-022, to show what scale buys.
    dict(label="Q-022 as sketched: 100 reactions of 10 uL for 24 h",
         volume_l=10e-6, hours=24.0, reactions=100, events=None),
]


def required_q(volume_l, hours, reactions=1, target_per_litre_year=1.0):
    """The detection probability a search would NEED to bound a given rate.

    Q-026 asks for the effective exposure of every search ever run. Nobody
    reports q, so E cannot be computed. Q-026b asks the inverse, which the
    published volumes and durations do support: given V and T, what would q
    have to be for zero events to bound `target_per_litre_year`?

        r95 = 2.996 / (V * T * q)  =>  q = 2.996 / (V * T * r95)

    A value above 1 is the useful answer: no detection probability can rescue
    that search, because q is a probability. Returns (exposure_litre_years, q).
    """
    e_raw = reactions * volume_l * hours / HOURS_PER_YEAR
    if e_raw <= 0:
        raise ValueError("volume, duration and count must be positive")
    return e_raw, Z95 / (e_raw * target_per_litre_year)


# The surveys checked in the cis/trans and exposure audit of v3.9. Volumes and
# durations are what the papers and their sample registries state. Two further
# surveys -- Zheludev 2024 and Lee 2022 -- are omitted deliberately: they
# aggregate millions of public datasets with no common volume-time at all, so
# no exposure can be formed for them, which is itself the finding.
#
# Version 4.0 adds the warning that applies to every row: the duration is the
# time each litre was actually observed, not the length of the campaign. The
# same confusion, applied to a preincubation, produced the rate this project
# withdrew from Section 27.3.
SURVEYS = [
    ("Lopez-Simon 2025, 159 samples of 10 L, 15 min filtration each",
     10.0, 0.25, 159),
    ("Tara station 152, 10 L over 48 h", 10.0, 48.0, 1),
    ("Tara station 152, the whole 100 L mesocosm", 100.0, 48.0, 1),
    ("Wolf 2020, 10 L concentrate over 12 h", 10.0, 12.0, 1),
    ("Wolf 2020, 100 L over 12 h", 100.0, 12.0, 1),
]


# Measured half-lives of a free RNA fraction, hours. Ribosomal RNA against
# microbial density in natural, diluted and artificial water, from the audit
# of version 2.6, where they were recorded for the loss side of the curve in
# Section 25.2 and used for nothing else. No half-life has ever been found for
# a free RNA fraction in natural sediment; that absence is recorded in the
# revision history for version 2.6 and still stands.
HALF_LIVES = (("natural water", 5.72),
              ("diluted", 18.71),
              ("artificial", 30.70))


def survives(half_life_h, hours):
    """The fraction of an unmaintained product still present after `hours`."""
    if half_life_h <= 0 or hours < 0:
        raise ValueError("a half-life must be positive and a duration non-negative")
    return 0.5 ** (hours / float(half_life_h))


def q_ceiling(half_life_h, interval_h):
    """The largest detection probability a sampling interval can achieve.

    For a product that is NOT maintained -- which is what a newly competent
    molecule is before it propagates -- the chance of still being there when
    the sample is taken is an upper bound on q, whatever the instrument. A
    replicating lineage is maintained against decay and is not bounded this
    way, which is the whole of the scope of this function.
    """
    return survives(half_life_h, interval_h)


def longest_wait(half_life_h, brood):
    """The longest time a unit can wait before leaving `brood` copies, for its line not to shrink.

    A unit that is not maintained is lost with the half-life of its setting. If it waits T and then leaves b
    copies, the line persists only when b * 2**(-T/h) is at least 1, so T cannot exceed h * log2(b). For a
    doubling that is the half-life itself. It says nothing of a unit that is maintained.
    """
    if half_life_h <= 0 or brood <= 1:
        raise ValueError("a half-life must be positive and a brood larger than one")
    return half_life_h * math.log(brood, 2)


BROODS = (2, 10, 100, 1000)

# Half-lives found by the literature pass of Q-033 (version 5.158), each read as an abstract and no further.
# In hours. Two are given by their source as a rate constant per day and turned into a half-life here, ln 2 / k.
# Turnover times, which several abstracts give in place of a half-life, are not in this list.
FOUND = (("RNA of an eel in a tank, shortest", 4.5),
         ("RNA of an eel in a tank, longest", 16.0),
         ("DNA of a small mammal in water", 7.3 * 24),
         ("DNA fragments in soil, fastest site", math.log(2) / 0.16 * 24),
         ("DNA fragments in soil, slowest site", math.log(2) / 0.05 * 24),
         ("DNA of a small mammal on a sheltered surface", 276.0 * 24))


def found_table():
    out = ["The same for the half-lives a literature pass found, each read as an abstract",
           "-" * 74,
           "  %-46s %10s %9s %10s" % ("setting", "half-life", "b = 2", "b = 1000"),
           "  %-46s %10s %9s %10s" % ("", "days", "days", "days")]
    for label, h in FOUND:
        out.append("  %-46s %10.2f %9.2f %10.1f" % (label, h / 24.0, longest_wait(h, 2) / 24.0, longest_wait(h, 1000) / 24.0))
    out += ["",
            "  None is of free nucleic acid in sediment: no abstract found gives one, and",
            "  the one study that sampled sediment reports that decay there did not follow",
            "  a single rate. The longest wait any of these allows is %.1f years, for a" % (longest_wait(FOUND[-1][1], 1000) / 24.0 / 365.25),
            "  thousand copies on a sheltered surface inside a nest box.",
            ]
    return "\n".join(out)


def wait_table():
    out = ["How rarely a thing can copy itself and still persist",
           "-" * 74,
           "  For a unit that is not maintained: the longest wait before it leaves b",
           "  copies, in hours, at the half-life of its setting (question Q-033).",
           "",
           "  %-18s %9s %9s %9s %9s" % (("half-life",) + tuple("b = %d" % b for b in BROODS))]
    for label, h in HALF_LIVES:
        out.append("  %-18s %9.1f %9.1f %9.1f %9.1f"
                   % tuple(["%s %.2f h" % (label, h)] + [longest_wait(h, b) for b in BROODS]))
    low, high = longest_wait(HALF_LIVES[0][1], BROODS[0]), longest_wait(HALF_LIVES[-1][1], BROODS[-1])
    out += ["",
            "  So at the three half-lives held, all of ribosomal RNA in water, a line of",
            "  unmaintained units cannot wait longer than %.1f hours between copyings if" % low,
            "  each leaves two, nor longer than %.0f hours, about %.0f days, if each leaves" % (high, high / 24.0),
            "  a thousand. No half-life is held for sediment or for a mineral surface.",
            ]
    return "\n".join(out)


def q_table():
    out = ["What sampling interval does to the ceiling on q",
           "-" * 74,
           "  For a product that is not maintained. A replicating lineage is",
           "  maintained against decay and is not bounded this way.",
           "",
           "  %-18s %9s %9s %9s %9s" % ("half-life", "1 h", "24 h", "7 d", "30 d")]
    for label, h in HALF_LIVES:
        row = [survives(h, t) for t in (1, 24, 168, 720)]
        out.append("  %-18s %9.3g %9.3g %9.3g %9.3g"
                   % tuple(["%s %.2f h" % (label, h)] + row))
    worst = HALF_LIVES[0][1]
    out += ["",
            "  Required q for the published searches ran from 5.5 to 219, where 1 is",
            "  the largest a probability can be. In natural water the ceiling at daily",
            "  sampling is %.3g and at weekly sampling %.3g." % (
                q_ceiling(worst, 24), q_ceiling(worst, 168)),
            "",
            "  So for an unmaintained product the shortfall is not a factor of a",
            "  few hundred. At weekly sampling it is about %.0e, and this project"
            % (5.5 / q_ceiling(worst, 168)),
            "  has already recorded that where q is zero for a class of systems",
            "  the search yields no finite bound for that class at all.",
            ]
    return "\n".join(out)


def survey_table():
    out = ["What q would have to be, for zero events to bound 1 event per litre-year",
           "-" * 74,
           "  %-56s %9s %7s" % ("survey", "E (L.yr)", "q req.")]
    for label, vol, hours, n in SURVEYS:
        e, q = required_q(vol, hours, n)
        mark = "  IMPOSSIBLE" if q > 1 else ""
        out.append("  %-56s %9.5f %7.1f%s" % (label, e, q, mark))
    out += ["",
            "  q is a probability, so any value above 1 means no detection efficiency",
            "  could make that search bound the target rate. Bounding 1 event per",
            "  litre-year at q = 1 needs at least %.3f litre-years of exposure." % Z95,
            "",
            "  Two caveats, and both limit all of it. None of these searches had zero",
            "  events by this project's definition, because their endpoint was sequence",
            "  detection and not an acquisition of replication competence. And the",
            "  duration must be the time each litre was observed, not the length of the",
            "  campaign. So the figures bound the FORM of the argument, not the rate."]
    return "\n".join(out)


def main(argv):
    out = ["Effective exposure and the rate bound", "=" * 56, ""]
    out.append(survey_table())
    out.append("")
    out.append(q_table())
    out.append("")
    out.append(wait_table())
    out.append("")
    out.append(found_table())
    out.append("")
    for c in CASES:
        out.append(report(**c))
        out.append("")
    # The per-molecule figure, which is the only form the 1997 paper supports.
    n, m = 150, 2.7e9
    out += ["Per supplied molecule, the only form the 1997 paper supports:",
            "  %d colonies / %.3g molecules = %.4e per fragment molecule"
            % (n, m, n / m),
            "  the paper states this as approximately 1e-7",
            "  NO time denominator: the 45 min often attached to it is a",
            "  preincubation in magnesium-free buffer, before the replicase.",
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
