#!/usr/bin/env python3
"""Three robustness analyses of the cohort follow-up: T-0310, T-0311, T-0312.

    python analysis/obelisk_cohort_robustness.py              print the report
    python analysis/obelisk_cohort_robustness.py --write      and save it as robustness.txt
    python analysis/obelisk_cohort_robustness.py --self-test  the helpers on a constructed cohort

Inputs: obelisk-appearance/reads-cohort/by_run.tsv, and obelisk-appearance/ena_read_run.tsv
(for the site letter of the sample alias only). Predictions were committed in
obelisk-appearance/reads-cohort/predictions-3dec2026.txt before this was run.
Same rule as obelisk_cohort_followup.py, whose helpers are imported.
"""
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import obelisk_cohort_followup as F  # noqa: E402

HERE = F.HERE
DIR = F.DIR
ELEMENTS = F.ELEMENTS


def cut(donors, e, t):
    return {d: [dict(x, **{e: x[e] if x[e] >= t else 0}) for x in runs] for d, runs in donors.items()}


def classes(donors, e):
    return {d: F.history(runs, e)[0] for d, runs in donors.items()}


def t0310(donors):
    L = ["T-0310  Per-donor shares behind 'delta is missing from two thirds of carriers' later runs'.",
         "  Carriers: donors positive in their first run. Later runs: every run after the first."]
    for e in ELEMENTS:
        car = sorted(d for d, runs in donors.items() if runs[0][e] > 0)
        rows = [(d, len(donors[d]) - 1, sum(1 for r in donors[d][1:] if r[e] == 0)) for d in car]
        n = sum(r[1] for r in rows)
        m = sum(r[2] for r in rows)
        L.append("")
        L.append("  %s: %d carriers, %d later runs, %d empty (%.1f%%)." % (e, len(car), n, m, 100.0 * m / n))
        L.append("    donor   later runs  empty  empty share  share of the pooled runs")
        for d, nn, mm in rows:
            L.append("    %-6s  %10d  %5d  %10s  %8.1f%%" % (d, nn, mm, "%.0f%%" % (100.0 * mm / nn) if nn else "n/a",
                                                            100.0 * nn / n))
        shares = [mm / nn for d, nn, mm in rows if nn]
        L.append("    median of the per-donor shares %.0f%%; donors empty in more than half of their later runs: %d of %d."
                 % (100 * F.median(shares), sum(1 for s in shares if s > 0.5), len(shares)))
        lo = [(d, 100.0 * (m - mm) / (n - nn)) for d, nn, mm in rows if n - nn]
        L.append("    pooled empty share with each donor left out: " + ", ".join("%s %.0f%%" % x for x in lo)
                 + " (range %.0f%% to %.0f%%)." % (min(x[1] for x in lo), max(x[1] for x in lo)))
        L.append("    largest single donor's share of the pooled runs: %.0f%%." % max(100.0 * r[1] / n for r in rows))
    return L


def t0311(donors, ts=range(1, 9)):
    L = ["T-0311  Other thresholds than two and four: a run is positive at t or more own fragments.",
         "  car = positive in the first run; app = first detection later; years = donor-years at risk."]
    base = {}
    for e in ELEMENTS:
        L.append("")
        L.append("  %s" % e)
        L.append("    t   car  app  never  years   rate/yr   95% interval   inside F1 band")
        bands = {"alpha": (0.1, 0.4), "delta": (0.15, 0.5)}
        prev = None
        for t in ts:
            c = cut(donors, e, t)
            r = F.analyse(c)[e]
            cl = classes(c, e)
            k = len(r["app"])
            lo, hi = F.poisson_interval(k)
            rate = k / r["years"]
            L.append("    %d  %4d %4d %6d  %5.1f  %8.3f  %.3f to %.3f   %s"
                     % (t, len(r["car"]), k, len(donors) - len(r["car"]) - k, r["years"], rate,
                        lo / r["years"], hi / r["years"], "yes" if bands[e][0] <= rate <= bands[e][1] else "no"))
            if t == 1:
                base[e] = cl
            prev = cl
        # donors that move
        L.append("    donors that change class (t=1 -> t, class names: carrier, appearance, never):")
        moved_all = set()
        for t in ts:
            if t == 1:
                continue
            cl = classes(cut(donors, e, t), e)
            mv = sorted((d, base[e][d], cl[d]) for d in cl if cl[d] != base[e][d])
            moved_all |= {x[0] for x in mv}
            kinds = {}
            for d, a, b in mv:
                kinds.setdefault((a, b), []).append(d)
            L.append("      t=%d: %d move; " % (t, len(mv)) + "; ".join(
                "%s -> %s: %s" % (a, b, ",".join(ds)) for (a, b), ds in sorted(kinds.items())))
        L.append("    distinct donors that move class between t=1 and some t up to %d: %d." % (max(ts), len(moved_all)))
        # moves between consecutive thresholds, which are the donors that change class by raising t by one
        ts_l = list(ts)
        fwd = set()
        for a, b in zip(ts_l, ts_l[1:]):
            ca = classes(cut(donors, e, a), e)
            cb = classes(cut(donors, e, b), e)
            fwd |= {d for d in ca if ca[d] == "carrier" and cb[d] == "appearance"}
        L.append("    donors that go from carrier to first-detected-later when t is raised by one: %s."
                 % (",".join(sorted(fwd)) or "none"))
    return L


def site_map(path, donors):
    run_donor = {r["run"]: d for d, runs in donors.items() for r in runs}
    out = {}
    with open(path, encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            d = run_donor.get(row["run_accession"])
            if d is not None:
                out.setdefault(d, set()).add(row["sample_alias"][:1])
    return out


def censored_years(runs, e):
    """Exposure to the midpoint of the gap between the last empty run and the first positive run."""
    kind, i, yrs = F.history(runs, e)
    if kind != "appearance":
        return kind, yrs, None
    a, b = runs[i - 1]["date"], runs[i]["date"]
    gap = (b - a).days / 365.25
    return kind, yrs - gap / 2.0, gap


def t0312(donors, sites):
    L = ["T-0312  The event lies between the last empty run and the first positive run."]
    bands = {"alpha": (0.1, 0.4), "delta": (0.15, 0.5)}
    one = sorted(d for d, r in donors.items() if len(r) == 1)
    L.append("  Donors with one run: %d%s." % (len(one), " (%s)" % ",".join(one) if one else ""))
    for e in ELEMENTS:
        reg = F.analyse(donors)[e]
        k = len(reg["app"])
        cens = {d: censored_years(r, e) for d, r in donors.items()}
        app = [d for d in donors if cens[d][0] == "appearance"]
        risk = [d for d in donors if cens[d][0] != "carrier"]
        yc = sum(cens[d][1] for d in risk)
        gaps = [cens[d][2] for d in app]
        rate_r = k / reg["years"]
        rate_c = k / yc
        lo, hi = F.poisson_interval(k)
        ncar = len(reg["car"])
        L.append("")
        L.append("  %s: %d first detections; registered exposure %.1f donor-years (rate %.3f)." % (e, k, reg["years"], rate_r))
        L.append("    Last gap of a donor with a first detection (years): mean %.2f, median %.2f, largest %.2f."
                 % (sum(gaps) / len(gaps), F.median(gaps), max(gaps)))
        L.append("    Exposure to the midpoint of that gap: %.1f donor-years; rate %.3f (95%% %.3f to %.3f); "
                 "%+.1f%% against the registered; inside the F1 band %.2f to %.2f: %s."
                 % (yc, rate_c, lo / yc, hi / yc, 100.0 * (rate_c / rate_r - 1), bands[e][0], bands[e][1],
                    "yes" if bands[e][0] <= rate_c <= bands[e][1] else "no"))
        # exposure to the last empty run only
        yl = sum((cens[d][1] - cens[d][2] / 2.0) if d in app else cens[d][1] for d in risk)
        L.append("    Exposure to the last empty run only: %.1f donor-years; rate %.3f; the registered end, "
                 "the first positive run, gives the other end, %.3f." % (yl, k / yl, rate_r))
        up = (k + ncar) / reg["years"]
        L.append("    Donors positive in the first run (%d, beginning unknown): as events with no exposure the rate is "
                 "%.3f (%d in %.1f), as non-events the registered %.3f; both inside the F1 band: %s. "
                 "Prevalence at the first run %d of %d (%.1f%%)."
                 % (ncar, up, k + ncar, reg["years"], rate_r,
                    "yes" if bands[e][0] <= rate_r <= bands[e][1] and bands[e][0] <= up <= bands[e][1] else "no",
                    ncar, len(donors), 100.0 * ncar / len(donors)))
        # constancy
        spans = sorted(F.history(donors[d], e)[2] for d in risk)
        L.append("    Follow-up at risk per donor, years: median %.2f, 90th percentile %.2f, longest %.2f."
                 % (F.median(spans), spans[int(0.9 * len(spans))], spans[-1]))
        for SPLIT, note in ((1.25, "registered in the prediction"),
                            (0.5, "chosen after the first split was seen to leave almost no exposure beyond it")):
            early_y = late_y = 0.0
            early_k = late_k = 0
            for d in risk:
                kind, i, yrs = F.history(donors[d], e)
                early_y += min(yrs, SPLIT)
                late_y += max(0.0, yrs - SPLIT)
                if kind == "appearance":
                    if yrs <= SPLIT:
                        early_k += 1
                    else:
                        late_k += 1
            re_, rl = early_k / early_y, (late_k / late_y if late_y else float("nan"))
            L.append("    Constancy, split at %.2f years (%s): first part %d in %.1f = %.3f; "
                     "later part %d in %.1f = %.3f; ratio later to first %.2f."
                     % (SPLIT, note, early_k, early_y, re_, late_k, late_y, rl, rl / re_ if re_ else float("nan")))
        # by site
        L.append("    By site letter of the sample alias (a stand-in; not a clinical group):")
        by = {}
        for d in risk:
            s = "/".join(sorted(sites.get(d, {"?"})))
            by.setdefault(s, []).append(d)
        for s in sorted(by):
            ds = by[s]
            kk = sum(1 for d in ds if d in app)
            yy = sum(F.history(donors[d], e)[2] for d in ds)
            l2, h2 = F.poisson_interval(kk)
            inside = (l2 / yy <= rate_r <= h2 / yy) if yy else True
            L.append("      site %-3s %3d donors at risk, %2d first detections, %5.1f donor-years, rate %.3f "
                     "(95%% %.3f to %.3f); pooled rate inside: %s"
                     % (s, len(ds), kk, yy, kk / yy if yy else float("nan"), l2 / yy if yy else 0, h2 / yy if yy else 0,
                        "yes" if inside else "NO"))
    L.append("")
    L.append("  Clinical group: not in any committed input for the cohort, except the 28 survey-positive runs of")
    L.append("  7 donors in alpha_by_run.tsv; a rate per clinical group cannot be made for the other 97 donors.")
    return L


def report(donors, sites):
    head = ["Robustness of the first-detection follow-up: T-0310, T-0311, T-0312.",
            "Predictions in predictions-3dec2026.txt, committed before this was run. Own fragments, registered order.",
            "Runs: %d, donors: %d." % (sum(len(r) for r in donors.values()), len(donors)), ""]
    body = t0310(donors) + [""] + t0311(donors) + [""] + t0312(donors, sites)
    return "\n".join(head + body + ["", "None of this bears on origination: the assay matches two named elements."]) + "\n"


def self_test():
    from datetime import date
    ok = True

    def case(name, good):
        nonlocal ok
        ok = ok and good
        print("%s  %s" % ("PASS" if good else "FAIL", name))

    def mk(counts, days):
        return [{"run": "R%02d" % i, "date": date.fromordinal(date(2020, 1, 1).toordinal() + t), "reads": 100,
                 "alpha": c, "delta": 0} for i, (c, t) in enumerate(zip(counts, days))]
    runs = mk([0, 0, 3, 0], [0, 100, 300, 400])
    kind, yrs, gap = censored_years(runs, "alpha")
    case("censored exposure is the registered minus half the last gap",
         kind == "appearance" and abs(gap - 200 / 365.25) < 1e-9 and abs(yrs - 200 / 365.25) < 1e-9)
    d = {"a": mk([1, 0, 4], [0, 10, 20]), "b": mk([2, 3, 0, 0], [0, 10, 20, 30])}
    c = cut(d, "alpha", 3)
    case("raising the threshold moves donor a from carrier to never", classes(d, "alpha")["a"] == "carrier"
         and classes(c, "alpha")["a"] == "appearance" and classes(c, "alpha")["b"] == "appearance")
    case("a wrong threshold would be seen", classes(cut(d, "alpha", 5), "alpha")["a"] == "never")
    print("ALL PASS" if ok else "SOME FAILED")
    return 0 if ok else 1


def main():
    if "--self-test" in sys.argv:
        return self_test()
    donors = F.load(os.path.join(DIR, "by_run.tsv"))
    sites = site_map(os.path.join(HERE, "obelisk-appearance", "ena_read_run.tsv"), donors)
    text = report(donors, sites)
    sys.stdout.write(text)
    if "--write" in sys.argv:
        with open(os.path.join(DIR, "robustness.txt"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
