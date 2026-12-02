#!/usr/bin/env python3
"""What the per-run counts of the cohort say about a first detection: F1 to F6 of Q-001.

    python analysis/obelisk_cohort_followup.py              print the report
    python analysis/obelisk_cohort_followup.py --write      and save it as followup.txt
    python analysis/obelisk_cohort_followup.py --self-test  the helpers, each also on a wrong input

Input: analysis/obelisk-appearance/reads-cohort/by_run.tsv and nothing else. The
rule is the registered one: a run is positive for an element when it holds at least
one own fragment; a donor's runs are ordered by date and then by accession. The
predictions were written in questions/Q-001.md on 2 December 2026 before this was run.

Nothing here bears on origination. The assay matches two named elements, so every
positive run holds a relative of something already known.
"""
import csv
import math
import os
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, "obelisk-appearance", "reads-cohort")
ELEMENTS = ("alpha", "delta")


def load(path):
    donors = {}
    with open(path, encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            y, m, d = (int(x) for x in row["date"].split("-"))
            donors.setdefault(row["donor"], []).append({
                "run": row["run"], "date": date(y, m, d), "reads": int(row["reads"]),
                "alpha": int(row["alpha_own"]), "delta": int(row["delta_own"])})
    for runs in donors.values():
        runs.sort(key=lambda r: (r["date"], r["run"]))
    return donors


def median(xs):
    xs = sorted(xs)
    if not xs:
        return float("nan")
    n = len(xs)
    return xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2.0


def poisson_cdf(k, mu):
    term = total = math.exp(-mu)
    for i in range(1, k + 1):
        term *= mu / i
        total += term
    return total


def poisson_interval(k, level=0.95):
    """Exact two-sided interval for a Poisson mean given a count."""
    a = (1 - level) / 2

    def solve(f, lo, hi):
        for _ in range(200):
            mid = (lo + hi) / 2
            if f(mid):
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2

    low = 0.0 if k == 0 else solve(lambda mu: 1 - poisson_cdf(k - 1, mu) < a, 0.0, k + 1.0)
    high = solve(lambda mu: poisson_cdf(k, mu) > a, float(k), k + 10 * math.sqrt(k + 1) + 10)
    return low, high


def hypergeom_upper(N, K, n, k):
    """Chance of k or more marked among n drawn from N of which K are marked."""
    total = math.comb(N, n)
    return sum(math.comb(K, i) * math.comb(N - K, n - i) for i in range(k, min(K, n) + 1)) / total


def binom_upper(n, p, k):
    """Chance of k or more successes in n trials of chance p."""
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))


def history(runs, e):
    """One donor and one element: class, the index of the first positive run, years at risk."""
    pos = [i for i, r in enumerate(runs) if r[e] > 0]
    if runs[0][e] > 0:
        return "carrier", 0, 0.0
    end = runs[pos[0]]["date"] if pos else runs[-1]["date"]
    years = (end - runs[0]["date"]).days / 365.25
    return ("appearance" if pos else "never"), (pos[0] if pos else None), years


def analyse(donors):
    out = {}
    for e in ELEMENTS:
        cls = {d: history(runs, e) for d, runs in donors.items()}
        app = [d for d, c in cls.items() if c[0] == "appearance"]
        car = [d for d, c in cls.items() if c[0] == "carrier"]
        risk = [d for d, c in cls.items() if c[0] != "carrier"]
        years = sum(cls[d][2] for d in risk)
        risk_runs = sum((cls[d][1] if cls[d][1] is not None else len(donors[d]) - 1) for d in risk)
        first = [donors[d][cls[d][1]][e] for d in app]
        later = [r[e] for d in app for r in donors[d][cls[d][1] + 1:]]
        car_later = [r[e] for d in car for r in donors[d][1:]]
        car_counts = [r[e] for d in car for r in donors[d] if r[e] > 0]
        pos_reads = [r["reads"] for d in app for r in donors[d] if r[e] > 0]
        neg_reads = [r["reads"] for d in app for r in donors[d] if r[e] == 0]
        deeper = sum(1 for d in app
                     if [r for r in donors[d] if r[e] == 0] and
                     median([r["reads"] for r in donors[d] if r[e] > 0]) >
                     median([r["reads"] for r in donors[d] if r[e] == 0]))
        gain = lose = from0 = from1 = 0
        for runs in donors.values():
            for a, b in zip(runs, runs[1:]):
                if a[e] == 0:
                    from0 += 1
                    gain += b[e] > 0
                else:
                    from1 += 1
                    lose += b[e] == 0
        out[e] = dict(app=app, car=car, risk=risk, years=years, risk_runs=risk_runs, first=first,
                      later=later, car_later=car_later, car_counts=car_counts, pos_reads=pos_reads,
                      neg_reads=neg_reads, deeper=deeper, gain=gain, lose=lose, from0=from0, from1=from1,
                      once=sum(1 for d in app if not any(r[e] > 0 for r in donors[d][cls[d][1] + 1:])
                               and len(donors[d]) > cls[d][1] + 1),
                      followed=sum(1 for d in app if len(donors[d]) > cls[d][1] + 1))
    return out


def verdict(ok):
    return "held" if ok else "failed"


def report(donors):
    res = analyse(donors)
    L = ["What the per-run counts say about a first detection. Predictions F1 to F6 of Q-001,",
         "written 2 December 2026 before this was computed. Own fragments, registered order.",
         "Runs: %d, donors: %d." % (sum(len(r) for r in donors.values()), len(donors)), ""]
    bounds = {"alpha": (0.1, 0.4), "delta": (0.15, 0.5)}
    for e in ELEMENTS:
        r = res[e]
        k = len(r["app"])
        lo, hi = poisson_interval(k)
        rate = k / r["years"]
        L.append("%s: %d donors positive in the first run, %d with a first detection later, %d at risk."
                 % (e, len(r["car"]), k, len(r["risk"])))
        L.append("  F1 %s: %d first detections in %.1f donor-years at risk = %.3f per donor-year "
                 "(95%% %.3f to %.3f); predicted %.2f to %.2f. Per run at risk: %d in %d = %.3f."
                 % (verdict(bounds[e][0] <= rate <= bounds[e][1]), k, r["years"], rate,
                    lo / r["years"], hi / r["years"], bounds[e][0], bounds[e][1],
                    k, r["risk_runs"], k / r["risk_runs"]))
        small = sum(1 for x in r["first"] if x <= 3)
        L.append("  F2 %s: %d of %d first detections rest on three own fragments or fewer "
                 "(%d on one); median %s, largest %d."
                 % (verdict(small > k / 2), small, k, sum(1 for x in r["first"] if x == 1),
                    median(r["first"]), max(r["first"])))
        lp = sum(1 for x in r["later"] if x > 0)
        L.append("  F3 %s: of %d runs given after a first detection, %d are positive (%.0f%%); "
                 "%d of the %d donors followed further are never positive again."
                 % (verdict(lp < len(r["later"]) / 2), len(r["later"]), lp,
                    100.0 * lp / len(r["later"]), r["once"], r["followed"]))
        cp = sum(1 for x in r["car_later"] if x > 0)
        share = cp / len(r["car_later"]) if r["car_later"] else float("nan")
        ratio = median(r["car_counts"]) / median(r["first"])
        L.append("  F4 %s: donors positive in the first run are positive in %d of %d later runs (%.0f%%); "
                 "median own fragments in their positive runs %s, against %s at a first detection (%.1f times)."
                 % (verdict(share > 0.7 and ratio >= 10), cp, len(r["car_later"]), 100.0 * share,
                    median(r["car_counts"]), median(r["first"]), ratio))
        dr = median(r["pos_reads"]) / median(r["neg_reads"])
        L.append("  F5 %s: in donors with a first detection, median reads of positive runs %.0f, of negative "
                 "runs %.0f (ratio %.2f); the positive runs are the deeper in %d of %d donors."
                 % (verdict(dr >= 1.2), median(r["pos_reads"]), median(r["neg_reads"]), dr, r["deeper"], k))
        L.append("  Between consecutive runs: empty to positive %d of %d (%.1f%%); positive to empty %d of %d (%.1f%%)."
                 % (r["gain"], r["from0"], 100.0 * r["gain"] / r["from0"],
                    r["lose"], r["from1"], 100.0 * r["lose"] / r["from1"]))
        L.append("")
    both_risk = set(res["alpha"]["risk"]) & set(res["delta"]["risk"])
    a = set(res["alpha"]["app"]) & both_risk
    d = set(res["delta"]["app"]) & both_risk
    p = hypergeom_upper(len(both_risk), len(a), len(d), len(a & d))
    L.append("F6 %s: of %d donors at risk for both, %d have a first detection of alpha, %d of delta, %d of both; "
             "expected by chance %.1f; chance of that many or more %.4f."
             % (verdict(p < 0.05), len(both_risk), len(a), len(d), len(a & d),
                len(a) * len(d) / len(both_risk), p))
    same = sum(1 for x in a & d
               if next(r["run"] for r in donors[x] if r["alpha"] > 0) ==
               next(r["run"] for r in donors[x] if r["delta"] > 0))
    L.append("  In %d of those %d the two first detections are in the same run." % (same, len(a & d)))
    n_runs = {x: len(donors[x]) for x in both_risk}
    L.append("  Median number of runs: %s in donors with either first detection, %s in donors with neither."
             % (median([n_runs[x] for x in a | d]), median([n_runs[x] for x in both_risk - (a | d)])))
    L.append("")
    L.append("Looked at after the results above were seen, and predicted by nobody:")
    for e in ELEMENTS:
        r = res[e]
        lp = sum(1 for x in r["later"] if x > 0)
        k = len(r["app"])
        L.append("  %s: a run after a first detection is positive in %d of %d (%.1f%%); a run of a donor not yet "
                 "detected in %d of %d (%.1f%%); chance of %d or more at the second rate %.3f."
                 % (e, lp, len(r["later"]), 100.0 * lp / len(r["later"]), k, r["risk_runs"],
                    100.0 * k / r["risk_runs"], lp,
                    binom_upper(len(r["later"]), k / r["risk_runs"], lp)))
        for t in (2, 4):
            cut = {d: [dict(x, **{e: x[e] if x[e] >= t else 0}) for x in runs] for d, runs in donors.items()}
            c = analyse(cut)[e]
            L.append("  %s, had a positive run needed %d own fragments: %d donors positive in the first run, "
                     "%d with a first detection later, in %.1f donor-years."
                     % (e, t, len(c["car"]), len(c["app"]), c["years"]))
    L.append("")
    L.append("None of this bears on origination: the assay matches two named elements.")
    return "\n".join(L) + "\n"


def self_test():
    ok = True

    def case(name, good):
        nonlocal ok
        ok = ok and good
        print("%s  %s" % ("PASS" if good else "FAIL", name))

    lo, hi = poisson_interval(15)
    case("Poisson interval of 15 is 8.40 to 24.74", abs(lo - 8.395) < 0.01 and abs(hi - 24.740) < 0.01)
    lo, hi = poisson_interval(0)
    case("Poisson interval of 0 is 0 to 3.69", lo == 0 and abs(hi - 3.689) < 0.01)
    case("a wrong interval would be seen", not abs(poisson_interval(15)[1] - 20.0) < 0.01)
    case("hypergeometric: 2 or more of 3 from 10 with 4 marked is 1/3",
         abs(hypergeom_upper(10, 4, 3, 2) - (36 + 4) / 120.0) < 1e-12)
    case("binomial: 2 or more heads in 3 fair throws is 1/2", abs(binom_upper(3, 0.5, 2) - 0.5) < 1e-12)
    case("median of even and odd lists", median([3, 1, 2]) == 2 and median([4, 1, 2, 3]) == 2.5)

    def mk(counts, days):
        return [{"run": "R%02d" % i, "date": date.fromordinal(date(2020, 1, 1).toordinal() + t),
                 "reads": 100 * (1 + (c > 0)), "alpha": c, "delta": 0}
                for i, (c, t) in enumerate(zip(counts, days))]

    h = history(mk([0, 0, 2, 0], [0, 100, 365, 500]), "alpha")
    case("appearance at the third run after 365 days at risk", h[0] == "appearance" and h[1] == 2
         and abs(h[2] - 365 / 365.25) < 1e-9)
    case("positive at the first run is a carrier with no time at risk",
         history(mk([1, 0], [0, 50]), "alpha") == ("carrier", 0, 0.0))
    h = history(mk([0, 0], [0, 730]), "alpha")
    case("never detected is at risk to the last run", h[0] == "never" and abs(h[2] - 730 / 365.25) < 1e-9)
    donors = {"a": mk([0, 0, 2, 0], [0, 100, 365, 500]), "b": mk([5, 40, 0], [0, 10, 20]),
              "c": mk([0, 0], [0, 730])}
    r = analyse(donors)["alpha"]
    case("the toy cohort: one appearance, one carrier, 3.0 donor-years, counts as built",
         r["app"] == ["a"] and r["car"] == ["b"] and abs(r["years"] - 1095 / 365.25) < 1e-9
         and r["first"] == [2] and r["later"] == [0] and r["car_later"] == [40, 0]
         and r["gain"] == 1 and r["from0"] == 3 and r["lose"] == 2 and r["from1"] == 3
         and r["risk_runs"] == 3 and r["once"] == 1 and r["deeper"] == 1)
    donors["a"][2]["alpha"] = 0
    case("with the positive run emptied the appearance is gone", analyse(donors)["alpha"]["app"] == [])
    print("ALL PASS" if ok else "SOME FAILED")
    return 0 if ok else 1


def main():
    if "--self-test" in sys.argv:
        return self_test()
    text = report(load(os.path.join(DIR, "by_run.tsv")))
    sys.stdout.write(text)
    if "--write" in sys.argv:
        with open(os.path.join(DIR, "followup.txt"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
