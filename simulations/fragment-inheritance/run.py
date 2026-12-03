"""fragment-inheritance model, implemented to simulations/fragment-inheritance/SPEC.md.

All inputs are synthetic (scenario.json). Standard library only.
Usage: python simulations/fragment-inheritance/run.py [scenario.json] [--self-test] [--out results.csv]
"""
import argparse
import copy
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
import core  # noqa: E402

WORLDS = ["F", "S", "R"]
HERE = Path(__file__).resolve().parent


def load_scenario(path):
    with open(path, encoding="utf-8") as f:
        scn = json.load(f)
    if scn.get("synthetic") is not True:
        raise ValueError(f"scenario {path}: field 'synthetic' must be true")
    return scn


# ---------------------------------------------------------------- statistics
def icc_oneway(groups):
    """One-way ANOVA ICC(1) over parents, unbalanced groups allowed.

    k groups, n_i observations in group i, N = sum n_i, m_i group means, M grand mean.
    MSB = sum n_i (m_i - M)^2 / (k - 1)
    MSW = sum_i sum_j (x_ij - m_i)^2 / (N - k)
    n0  = (N - sum n_i^2 / N) / (k - 1)
    ICC = (MSB - MSW) / (MSB + (n0 - 1) MSW)
    Groups with no observation are ignored. Returns None when undefined
    (fewer than 2 groups, N == k, or zero denominator).
    """
    groups = [[x for x in g if x is not None] for g in groups]
    groups = [g for g in groups if g]
    k = len(groups)
    n_tot = sum(len(g) for g in groups)
    if k < 2 or n_tot <= k:
        return None
    grand = sum(sum(g) for g in groups) / n_tot
    means = [sum(g) / len(g) for g in groups]
    msb = sum(len(g) * (m - grand) ** 2 for g, m in zip(groups, means)) / (k - 1)
    msw = sum(sum((x - m) ** 2 for x in g) for g, m in zip(groups, means)) / (n_tot - k)
    n0 = (n_tot - sum(len(g) ** 2 for g in groups) / n_tot) / (k - 1)
    den = msb + (n0 - 1) * msw
    if den <= 0:
        return None
    return (msb - msw) / den


def mean(xs):
    return sum(xs) / len(xs)


def sd(xs):
    m = mean(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))


def pct(xs, q):
    s = sorted(xs)
    pos = q * (len(s) - 1)
    lo = int(math.floor(pos))
    hi = min(lo + 1, len(s) - 1)
    return s[lo] + (s[hi] - s[lo]) * (pos - lo)


# --------------------------------------------------------------------- model
def simulate(world, st, p, times):
    """True fragment traits at each time. Draw order is identical in every world,
    so the same streams give the same E, u and e whatever the world."""
    if world not in WORLDS:
        raise ValueError(f"simulate: unknown world {world!r}")
    n, nf = p["n_granules"], p["n_fragments"]
    E = st["params"].gauss(p["env_mean"], p["sd_env"])
    u = [st["params"].gauss(0.0, p["sd_parent"]) for _ in range(n)]
    e = [[st["dynamics"].gauss(0.0, p["sd_regrow"]) for _ in range(nf)] for _ in range(n)]
    traits = []  # traits[ti][i][j]
    for t in times:
        decay = math.exp(-t / p["tau"])
        row = []
        for i in range(n):
            if world == "F":
                row.append([E + u[i] + e[i][j] for j in range(nf)])
            elif world == "S":
                row.append([E + u[i] * decay + e[i][j] for j in range(nf)])
            else:
                row.append([E + e[i][j] for j in range(nf)])
        traits.append(row)
    return {"times": list(times), "traits": traits, "parent": [E + x for x in u]}


def observe(state, rng, p):
    """Add measurement noise to every fragment (and the parent if observe_parent),
    then lose measurements with probability p_missing. Order of draws is fixed."""
    flat, keys = [], []
    for ti, row in enumerate(state["traits"]):
        for i, frags in enumerate(row):
            for x in frags:
                flat.append(x + rng.gauss(0.0, p["sd_measure"]))
                keys.append((ti, i))
            if p["observe_parent"]:
                flat.append(state["parent"][i] + rng.gauss(0.0, p["sd_measure"]))
                keys.append((ti, i))
    flat = core.drop(flat, p["p_missing"], rng)
    nt, n = len(state["times"]), len(state["parent"])
    groups = [[[] for _ in range(n)] for _ in range(nt)]
    for (ti, i), x in zip(keys, flat):
        groups[ti][i].append(x)
    return {"times": state["times"], "groups": groups}


def iccs_of(obs):
    return [icc_oneway(g) for g in obs["groups"]]


def classify(obs, p):
    """F if ICC stays above icc_threshold at every time; S if it falls by more than
    fall_threshold between first and last time; R if the first ICC is below
    icc_threshold; else "unresolved" (tested in that order). With one time point F and
    S cannot be separated: answer R if the ICC is below the threshold, else unresolved."""
    iccs = iccs_of(obs)
    if any(v is None for v in iccs):
        return "unresolved"
    thr, fall = p["icc_threshold"], p["fall_threshold"]
    if len(iccs) == 1:
        return "R" if iccs[0] < thr else "unresolved"
    if all(v > thr for v in iccs):
        return "F"
    if iccs[0] - iccs[-1] > fall:
        return "S"
    if iccs[0] < thr:
        return "R"
    return "unresolved"


# --------------------------------------------------------------------- tables
def icc_table(p, seed):
    rows, lines = [], []
    lines.append(f"n_granules={p['n_granules']} sd_measure={p['sd_measure']} "
                 f"sd_parent={p['sd_parent']} sd_regrow={p['sd_regrow']} tau={p['tau']} "
                 f"replicates={p['replicates']}  [synthetic]")
    lines.append(f"{'world':<6}{'time':>6}{'mean ICC':>10}{'p05':>8}{'p95':>8}")
    for w in WORLDS:
        per_t = [[] for _ in p["times"]]
        for r in range(p["replicates"]):
            s = core.streams(seed, f"rep-{r}")
            state = simulate(w, s, p, p["times"])
            obs = observe(state, s["observer"], p)
            for ti, v in enumerate(iccs_of(obs)):
                if v is not None:
                    per_t[ti].append(v)
        for ti, t in enumerate(p["times"]):
            v = per_t[ti]
            m, lo, hi = mean(v), pct(v, 0.05), pct(v, 0.95)
            lines.append(f"{w:<6}{t:>6.1f}{m:>10.3f}{lo:>8.3f}{hi:>8.3f}")
            rows.append({"table": "icc", "world": w, "time": t, "mean_icc": round(m, 6),
                         "p05": round(lo, 6), "p95": round(hi, 6)})
    return lines, rows


def blind_grid(p, seed):
    g = p["grid"]
    rows, lines = [], []
    lines.append(f"{'sd_meas':>7}{'n_gran':>7}{'n_times':>8}{'correct%':>10}{'wrong%':>8}{'unres%':>8}")
    for sdm in g["sd_measure"]:
        for n in g["n_granules"]:
            for k in sorted(g["design_times"], key=int):
                q = dict(p, sd_measure=sdm, n_granules=n)
                times = g["design_times"][k]
                res = core.blind_test(
                    WORLDS,
                    lambda w, st, q=q, times=times: simulate(w, st, q, times),
                    lambda state, rng, q=q: observe(state, rng, q),
                    lambda obs, q=q: classify(obs, q),
                    p["n_blind"], seed)
                nb = res["n"]
                c, wr, un = res["correct"] / nb, res["wrong"] / nb, res["unresolved"] / nb
                lines.append(f"{sdm:>7.2f}{n:>7d}{int(k):>8d}{100*c:>10.1f}{100*wr:>8.1f}{100*un:>8.1f}")
                rows.append({"table": "blind", "sd_measure": sdm, "n_granules": n,
                             "n_times": int(k), "n_blind": nb, "correct": res["correct"],
                             "wrong": res["wrong"], "unresolved": res["unresolved"]})
    return lines, rows


def smallest_design(rows, p):
    """Per sd_measure, the design with smallest n_granules (then fewest time points)
    reaching correct >= target_correct and wrong <= target_wrong."""
    lines = [f"Target: correct >= {100*p['target_correct']:.0f}% and wrong <= "
             f"{100*p['target_wrong']:.0f}%  [synthetic]"]
    for sdm in p["grid"]["sd_measure"]:
        ok = [r for r in rows if r["table"] == "blind" and r["sd_measure"] == sdm
              and r["correct"] / r["n_blind"] >= p["target_correct"]
              and r["wrong"] / r["n_blind"] <= p["target_wrong"]]
        if ok:
            b = min(ok, key=lambda r: (r["n_granules"], r["n_times"]))
            lines.append(f"sd_measure={sdm}: smallest design n_granules={b['n_granules']}, "
                         f"time points={b['n_times']}")
        else:
            lines.append(f"sd_measure={sdm}: no design in the grid reaches the target")
    return lines


def compute(p):
    seed = p["seed"]
    out = ["fragment-inheritance (all numbers synthetic)", ""]
    out.append("1. ICC by time, mean and 5-95% range over replicates")
    l1, r1 = icc_table(p, seed)
    out += l1 + [""]
    out.append(f"2. Blind test over worlds F, S, R, n_blind={p['n_blind']} per design")
    l2, r2 = blind_grid(p, seed)
    out += l2 + [""]
    out.append("3. Smallest design reaching the target")
    out += smallest_design(r2, p)
    return out, r1 + r2



# ------------------------------------------------------- extension of 5.192
def bootstrap_icc(obs, rng, n_boot):
    """ICC at each time, with bootstrap standard errors. The parents are resampled
    with replacement (the same resample for every time, so that the difference between
    the first and last time has its own SE). Returns (iccs, se per time, se of
    ICC(first) - ICC(last)), or None if any point ICC is undefined or a bootstrap
    series has fewer than 2 usable resamples."""
    iccs = iccs_of(obs)
    if any(v is None for v in iccs):
        return None
    nt, n = len(iccs), len(obs["groups"][0])
    per_t = [[] for _ in range(nt)]
    diffs = []
    for _ in range(n_boot):
        idx = [rng.randrange(n) for _ in range(n)]
        vals = [icc_oneway([obs["groups"][ti][i] for i in idx]) for ti in range(nt)]
        for ti, v in enumerate(vals):
            if v is not None:
                per_t[ti].append(v)
        if nt > 1 and vals[0] is not None and vals[-1] is not None:
            diffs.append(vals[0] - vals[-1])
    if any(len(v) < 2 for v in per_t) or (nt > 1 and len(diffs) < 2):
        return None
    return iccs, [sd(v) for v in per_t], (sd(diffs) if nt > 1 else None)


def classify_aware(obs, p, n_boot):
    """Noise-aware classifier (SPEC, extension X2). R if icc_threshold - ICC(t0) > 1 SE;
    else F if ICC(t) - icc_threshold > 1 SE at every time; else S if
    (ICC(t0) - ICC(t_last)) - fall_threshold > 1 SE of that difference; else
    "unresolved". With one time point only the R rule is applied. The bootstrap uses
    the case's own observer stream, carried in obs["rng"]."""
    b = bootstrap_icc(obs, obs["rng"], n_boot)
    if b is None:
        return "unresolved"
    iccs, se, se_diff = b
    thr, fall = p["icc_threshold"], p["fall_threshold"]
    if thr - iccs[0] > se[0]:
        return "R"
    if len(iccs) == 1:
        return "unresolved"
    if all(v - thr > s for v, s in zip(iccs, se)):
        return "F"
    if (iccs[0] - iccs[-1]) - fall > se_diff:
        return "S"
    return "unresolved"


def corrected_iccs(obs, sd_measure):
    """ICC of each time corrected for measurement noise, which is told to the classifier:
    ICC_true = ICC_obs * V / (V - sd_measure**2), V the variance of all measurements at
    that time. None where undefined."""
    out = []
    for g in obs["groups"]:
        icc = icc_oneway(g)
        xs = [x for grp in g for x in grp if x is not None]
        if icc is None or len(xs) < 2:
            out.append(None)
            continue
        m = sum(xs) / len(xs)
        v = sum((x - m) ** 2 for x in xs) / len(xs)
        if v <= sd_measure ** 2:
            out.append(None)
            continue
        out.append(icc * v / (v - sd_measure ** 2))
    return out


def classify_corrected(obs, p):
    """The first classifier's rules and thresholds, applied to ICCs corrected for the
    measurement noise the classifier is told (extension of version 5.193)."""
    iccs = corrected_iccs(obs, p["sd_measure"])
    if any(v is None for v in iccs):
        return "unresolved"
    thr, fall = p["icc_threshold"], p["fall_threshold"]
    if len(iccs) == 1:
        return "R" if iccs[0] < thr else "unresolved"
    if all(v > thr for v in iccs):
        return "F"
    if iccs[0] - iccs[-1] > fall:
        return "S"
    if iccs[0] < thr:
        return "R"
    return "unresolved"


def corrected_run(p):
    x = p["extension"]
    seed, nb = p["seed"], x["n_blind"]
    out = ["fragment-inheritance, corrected classifier of version 5.193 (all numbers synthetic)", ""]
    out.append(f"n_blind={nb} cases per design, time points={x['design_times']}; the classifier is told sd_measure "
               f"and corrects the ICC for it; thresholds as in the default scenario "
               f"(icc_threshold={p['icc_threshold']}, fall_threshold={p['fall_threshold']})")
    out.append("")
    out.append("C1. Confusion matrices of the corrected classifier (counts; rows true world, columns answer)")
    rows = []
    for sdm in x["sd_measure"]:
        for n in x["n_granules"]:
            q = dict(p, sd_measure=sdm, n_granules=n)
            times = x["design_times"]
            sim = lambda w, st, q=q, times=times: simulate(w, st, q, times)
            obsf = lambda st, rng, q=q: observe(st, rng, q)
            r1 = core.blind_test(WORLDS, sim, obsf, lambda o, q=q: classify(o, q), nb, seed)
            r3 = core.blind_test(WORLDS, sim, obsf, lambda o, q=q: classify_corrected(o, q), nb, seed)
            rows.append((sdm, n, r1, r3))
            out.append(f"sd_measure={sdm} n_granules={n} time points={len(times)}  [synthetic]")
            cols = WORLDS + ["unresolved"]
            out.append(f"{'true':<6}" + "".join(f"{'ans ' + c[:5]:>11}" for c in cols))
            for w in WORLDS:
                row = r3["matrix"].get(w, {})
                out.append(f"{w:<6}" + "".join(f"{row.get(c, 0):>11d}" for c in cols))
            out.append("")
    out.append("C2. First and corrected classifier on the same cases (percent)")
    out.append(f"{'sd_meas':>7}{'n_gran':>7}{'1st corr':>10}{'1st wrong':>10}{'1st unres':>10}"
               f"{'cor corr':>10}{'cor wrong':>10}{'cor unres':>10}")
    for sdm, n, r1, r3 in rows:
        out.append(f"{sdm:>7.2f}{n:>7d}" + "".join(f"{100 * r[k] / r['n']:>10.1f}" for r in (r1, r3)
                                                    for k in ("correct", "wrong", "unresolved")))
    out.append("")
    tc, tw = p["target_correct"], p["target_wrong"]
    out.append(f"Target: correct >= {100 * tc:.0f}% and wrong <= {100 * tw:.0f}%  [synthetic]")
    for sdm, n, r1, r3 in rows:
        ok = r3["correct"] / r3["n"] >= tc and r3["wrong"] / r3["n"] <= tw
        out.append(f"sd_measure={sdm} n_granules={n}: corrected: {'reaches' if ok else 'does not reach'}")
    return out


def observe_keep_rng(state, rng, q):
    obs = observe(state, rng, q)
    obs["rng"] = rng
    return obs


def extension(p):
    x = p["extension"]
    seed, n_boot, nb_design = p["seed"], x["n_boot"], x["n_blind"]
    out = ["fragment-inheritance, extension of version 5.192 (all numbers synthetic)", ""]
    out.append(f"n_blind={nb_design} cases per design, n_boot={n_boot} bootstrap resamples of the parents, "
               f"thresholds as in the default scenario (icc_threshold={p['icc_threshold']}, "
               f"fall_threshold={p['fall_threshold']}), time points={x['design_times']}")
    out.append("")
    results = []
    for sdm in x["sd_measure"]:
        for n in x["n_granules"]:
            q = dict(p, sd_measure=sdm, n_granules=n)
            times = x["design_times"]
            sim = lambda w, st, q=q, times=times: simulate(w, st, q, times)
            r1 = core.blind_test(WORLDS, sim, lambda st, rng, q=q: observe(st, rng, q),
                                 lambda obs, q=q: classify(obs, q), nb_design, seed)
            r2 = core.blind_test(WORLDS, sim, lambda st, rng, q=q: observe_keep_rng(st, rng, q),
                                 lambda obs, q=q: classify_aware(obs, q, n_boot), nb_design, seed)
            results.append((sdm, n, r1, r2))

    def matrix_lines(res):
        cols = WORLDS + ["unresolved"]
        ls = [f"{'true':<6}" + "".join(f"{'ans ' + c[:5]:>11}" for c in cols)]
        for w in WORLDS:
            row = res["matrix"].get(w, {})
            ls.append(f"{w:<6}" + "".join(f"{row.get(c, 0):>11d}" for c in cols))
        return ls

    out.append("X1. Confusion matrices (counts of cases; rows true world, columns answer)")
    for sdm, n, r1, r2 in results:
        out.append(f"sd_measure={sdm} n_granules={n} time points={len(x['design_times'])}  [synthetic]")
        out.append("first classifier:")
        out += matrix_lines(r1)
        out.append("noise-aware classifier:")
        out += matrix_lines(r2)
        out.append("")
    out.append("X2. First and noise-aware classifier on the same cases (percent)")
    out.append(f"{'sd_meas':>7}{'n_gran':>7}{'1st corr':>10}{'1st wrong':>10}{'1st unres':>10}"
               f"{'aw corr':>10}{'aw wrong':>10}{'aw unres':>10}")
    for sdm, n, r1, r2 in results:
        a, b = r1, r2
        nn = a["n"]
        out.append(f"{sdm:>7.2f}{n:>7d}" + "".join(f"{100*r[k]/nn:>10.1f}" for r in (a, b)
                                                    for k in ("correct", "wrong", "unresolved")))
    out.append("")
    tc, tw = p["target_correct"], p["target_wrong"]
    out.append(f"Target: correct >= {100*tc:.0f}% and wrong <= {100*tw:.0f}%  [synthetic]")
    for sdm, n, r1, r2 in results:
        flags = []
        for name, r in (("first", r1), ("aware", r2)):
            ok = r["correct"] / r["n"] >= tc and r["wrong"] / r["n"] <= tw
            flags.append(f"{name}: {'reaches' if ok else 'does not reach'}")
        out.append(f"sd_measure={sdm} n_granules={n}: " + ", ".join(flags))
    return out


# ------------------------------------------- variant of 3 December 2026 (T-0292)
def corrected_from_groups(groups, sd_measure):
    icc = icc_oneway(groups)
    xs = [x for g in groups for x in g if x is not None]
    if icc is None or len(xs) < 2:
        return None
    m = sum(xs) / len(xs)
    v = sum((x - m) ** 2 for x in xs) / len(xs)
    if v <= sd_measure ** 2:
        return None
    return icc * v / (v - sd_measure ** 2)


def classify_corrected_aware(obs, p, n_boot):
    """Told the noise AND abstaining by a margin: ICC corrected for the noise, with a
    bootstrap SE over parents of the corrected ICC; the rules of classify_aware."""
    sdm = p["sd_measure"]
    nt, n = len(obs["groups"]), len(obs["groups"][0])
    iccs = [corrected_from_groups(g, sdm) for g in obs["groups"]]
    if any(v is None for v in iccs):
        return "unresolved"
    rng = obs["rng"]
    per_t, diffs = [[] for _ in range(nt)], []
    for _ in range(n_boot):
        idx = [rng.randrange(n) for _ in range(n)]
        vals = [corrected_from_groups([obs["groups"][ti][i] for i in idx], sdm) for ti in range(nt)]
        for ti, v in enumerate(vals):
            if v is not None:
                per_t[ti].append(v)
        if nt > 1 and vals[0] is not None and vals[-1] is not None:
            diffs.append(vals[0] - vals[-1])
    if any(len(v) < 2 for v in per_t) or (nt > 1 and len(diffs) < 2):
        return "unresolved"
    se = [sd(v) for v in per_t]
    se_diff = sd(diffs) if nt > 1 else None
    thr, fall = p["icc_threshold"], p["fall_threshold"]
    if thr - iccs[0] > se[0]:
        return "R"
    if nt == 1:
        return "unresolved"
    if all(v - thr > s for v, s in zip(iccs, se)):
        return "F"
    if (iccs[0] - iccs[-1]) - fall > se_diff:
        return "S"
    return "unresolved"


def row_text(res, true_w):
    row = res["matrix"].get(true_w, {})
    tot = sum(row.values())
    return tot, {c: row.get(c, 0) for c in WORLDS + ["unresolved"]}


def variant_per_world(p):
    v = p["variant_3dec"]
    pw = v["per_world"]
    seed, nb, times = p["seed"], v["n_blind"], v["times"]
    out = ["fragment-inheritance, per-world answers (variant of 3 December 2026; all numbers synthetic)", "",
           f"seed {seed}, {nb} blind cases per cell (about a third per true world), time points {times}",
           "rows: true world; cells: count answering F / S / R / unresolved; corr = the classifier told the noise (version 5.193)", ""]
    csvrows = []
    out.append(f"{'cls':>6}{'sd_m':>5}{'n_g':>4} {'true':>4}{'N':>5}{'F':>5}{'S':>5}{'R':>5}{'unres':>6}  {'R%':>5}")
    for sdm in pw["sd_measure"]:
        for n in pw["n_granules"]:
            q = dict(p, sd_measure=sdm, n_granules=n)
            sim = lambda w, st, q=q: simulate(w, st, q, times)
            obsf = lambda st, rng, q=q: observe(st, rng, q)
            for name, fn in (("first", classify), ("corr", classify_corrected)):
                res = core.blind_test(WORLDS, sim, obsf, lambda o, q=q, fn=fn: fn(o, q), nb, seed)
                for w in WORLDS:
                    tot, r = row_text(res, w)
                    out.append(f"{name:>6}{sdm:>5.1f}{n:>4d} {w:>4}{tot:>5}{r['F']:>5}{r['S']:>5}{r['R']:>5}{r['unresolved']:>6}  {100 * r['R'] / tot:>5.1f}")
                    csvrows.append({"classifier": name, "sd_measure": sdm, "n_granules": n, "true": w, "N": tot,
                                    "ans_F": r["F"], "ans_S": r["S"], "ans_R": r["R"], "ans_unresolved": r["unresolved"]})
    return out, csvrows


def variant_corrected_aware(p):
    v = p["variant_3dec"]
    ca = v["corrected_aware"]
    seed, nb, times = p["seed"], v["n_blind"], v["times"]
    out = ["fragment-inheritance, corrected + bootstrap-aware classifier (variant of 3 December 2026; all numbers synthetic)", "",
           f"seed {seed}, {nb} blind cases per cell, n_boot {ca['n_boot']}, time points {times}", "",
           f"{'sd_m':>5}{'n_g':>4} {'cls':>8}{'corr%':>7}{'wrong%':>7}{'unres%':>7}   wrong/true-world: F S R"]
    csvrows = []
    tc, tw = p["target_correct"], p["target_wrong"]
    for sdm in ca["sd_measure"]:
        for n in ca["n_granules"]:
            q = dict(p, sd_measure=sdm, n_granules=n)
            sim = lambda w, st, q=q: simulate(w, st, q, times)
            cands = (("first", lambda st, rng, q=q: observe(st, rng, q), lambda o, q=q: classify(o, q)),
                     ("corr", lambda st, rng, q=q: observe(st, rng, q), lambda o, q=q: classify_corrected(o, q)),
                     ("aware", lambda st, rng, q=q: observe_keep_rng(st, rng, q), lambda o, q=q: classify_aware(o, q, ca["n_boot"])),
                     ("corr+aware", lambda st, rng, q=q: observe_keep_rng(st, rng, q),
                      lambda o, q=q: classify_corrected_aware(o, q, ca["n_boot"])))
            for name, of, cf in cands:
                res = core.blind_test(WORLDS, sim, of, cf, nb, seed)
                N = res["n"]
                wr = {w: sum(c for a, c in res["matrix"].get(w, {}).items() if a not in (w, "unresolved")) for w in WORLDS}
                reach = res["correct"] / N >= tc and res["wrong"] / N <= tw
                out.append(f"{sdm:>5.1f}{n:>4d} {name:>10}{100 * res['correct'] / N:>7.1f}{100 * res['wrong'] / N:>7.1f}"
                           f"{100 * res['unresolved'] / N:>7.1f}   {wr['F']} {wr['S']} {wr['R']}   {'REACHES TARGET' if reach else ''}")
                csvrows.append({"sd_measure": sdm, "n_granules": n, "classifier": name, "n": N, "correct": res["correct"],
                                "wrong": res["wrong"], "unresolved": res["unresolved"], "reaches_target": int(reach)})
    return out, csvrows


# ------------------------------------------------------------------ self-test
def self_test(p):
    results = []

    def check(name, ok, detail):
        results.append(ok)
        print(f"{'PASS' if ok else 'FAIL'} {name}: {detail}")

    seed = p["seed"]
    reps = p["replicates"]

    # S1
    q = dict(p, sd_measure=0.0, p_missing=0.0)
    vals = []
    for r in range(reps):
        s = core.streams(seed, f"s1-{r}")
        obs = observe(simulate("R", s, q, [0.0]), s["observer"], q)
        vals.append(iccs_of(obs)[0])
    m, se = mean(vals), sd(vals) / math.sqrt(len(vals))
    check("S1 world R, sd_measure=0: ICC mean ~ 0", abs(m) < 3 * se,
          f"mean={m:.5f} se={se:.5f} (|mean| < 3 se)")

    # S2
    q = dict(p, sd_regrow=0.0, sd_measure=0.0, p_missing=0.0)
    worst = 0.0
    for r in range(20):
        s = core.streams(seed, f"s2-{r}")
        obs = observe(simulate("F", s, q, q["times"]), s["observer"], q)
        for v in iccs_of(obs):
            worst = max(worst, abs(v - 1.0))
    check("S2 world F, sd_regrow=0, sd_measure=0: ICC == 1", worst < 1e-9,
          f"max |ICC-1|={worst:.2e}")

    # S3
    q = dict(p, p_missing=0.0)
    same = True
    for r in range(20):
        sf, ss = core.streams(seed, f"s3-{r}"), core.streams(seed, f"s3-{r}")
        a = simulate("F", sf, q, [0.0])["traits"]
        b = simulate("S", ss, q, [0.0])["traits"]
        same = same and a == b
    check("S3a world S at t=0 equals world F, same streams", same, "identical traits in 20 runs")
    vs, vr = [], []
    for r in range(reps):
        s1, s2 = core.streams(seed, f"s3b-{r}"), core.streams(seed, f"s3b-{r}")
        vs.append(iccs_of(observe(simulate("S", s1, q, [40.0 * q["tau"]]), s1["observer"], q))[0])
        vr.append(iccs_of(observe(simulate("R", s2, q, [40.0 * q["tau"]]), s2["observer"], q))[0])
    diff = abs(mean(vs) - mean(vr))
    se = sd(vr) / math.sqrt(len(vr))
    check("S3b world S at t >> tau is within sampling error of world R", diff < 3 * se,
          f"|mean_S - mean_R|={diff:.6f} se_R={se:.5f}")

    # S4
    small = dict(p, replicates=20, n_blind=40,
                 grid=dict(p["grid"], n_granules=[10, 20], sd_measure=[0.5]))
    a, _ = compute(small)
    b, _ = compute(copy.deepcopy(small))
    check("S4 same seed, identical output", a == b, f"{len(a)} lines compared")

    # Extra: classifier says unresolved with one time point when ICC is high
    obs = {"times": [0.0], "groups": [[[1.0, 1.0], [2.0, 2.0], [3.0, 3.0]]]}
    check("S5 one time point, high ICC: classifier answers unresolved",
          classify(obs, p) == "unresolved", f"answer={classify(obs, p)!r}")

    # S6 (extension): with no noise and no regrowth the bootstrap SE of an F-world ICC
    # is 0 and the noise-aware classifier answers F
    q = dict(p, sd_regrow=0.0, sd_measure=0.0, p_missing=0.0)
    n_boot = p["extension"]["n_boot"]
    worst_se, answers = 0.0, set()
    for r in range(20):
        s = core.streams(seed, f"s6-{r}")
        obs = observe_keep_rng(simulate("F", s, q, [0.0, 4.0]), s["observer"], q)
        b = bootstrap_icc(obs, obs["rng"], n_boot)
        worst_se = max(worst_se, max(b[1]), b[2])
        s = core.streams(seed, f"s6-{r}")
        obs = observe_keep_rng(simulate("F", s, q, [0.0, 4.0]), s["observer"], q)
        answers.add(classify_aware(obs, q, n_boot))
    check("S6 world F, no noise, no regrowth: bootstrap SE == 0, aware classifier answers F",
          worst_se < 1e-9 and answers == {"F"}, f"max SE={worst_se:.2e} answers={sorted(answers)}")

    # S7 (extension of 5.193): with no measurement noise the corrected classifier equals the first
    q = dict(p, sd_measure=0.0, p_missing=0.0)
    same, total = 0, 0
    for i in range(60):
        for w in WORLDS:
            st = core.streams(7, f"s7-{w}-{i}")
            obs = observe(simulate(w, st, q, [0.0, 4.0]), st["observer"], q)
            total += 1
            same += classify(obs, q) == classify_corrected(obs, q)
    check("S7 sd_measure 0: corrected classifier equals the first", same == total,
          f"{same} of {total} answers equal")

    ok = all(results)
    print("ALL PASS" if ok else "SOME FAILED")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scenario", nargs="?", default=str(HERE / "scenario.json"))
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--out")
    ap.add_argument("--corrected", action="store_true",
                    help="classifier told the measurement noise (version 5.193)")
    ap.add_argument("--extension", action="store_true",
                    help="error-aware classifier and per-world confusion (version 5.192)")
    ap.add_argument("--per-world", action="store_true", help="answers per true world (3 December 2026)")
    ap.add_argument("--corrected-aware", action="store_true",
                    help="told the noise and abstaining by a bootstrap margin (3 December 2026)")
    a = ap.parse_args()
    p = load_scenario(a.scenario)
    if a.per_world or a.corrected_aware:
        lines, rows = (variant_per_world if a.per_world else variant_corrected_aware)(p)
        print("\n".join(lines))
        if a.out:
            core.write_csv(a.out, rows, {"model": "fragment-inheritance", "seed": p["seed"],
                                         "scenario_sha256": core.scenario_sha256(a.scenario),
                                         "commit": core.git_commit(), "synthetic": True})
        return
    if a.self_test:
        sys.exit(self_test(p))
    if a.extension:
        print("\n".join(extension(p)))
        return
    if a.corrected:
        print("\n".join(corrected_run(p)))
        return
    lines, rows = compute(p)
    print("\n".join(lines))
    if a.out:
        meta = {"model": "fragment-inheritance", "seed": p["seed"],
                "scenario_sha256": core.scenario_sha256(a.scenario),
                "commit": core.git_commit(), "synthetic": True}
        # rows of the two tables have different columns: write each with a shared superset
        cols = ["table", "world", "time", "mean_icc", "p05", "p95", "sd_measure",
                "n_granules", "n_times", "n_blind", "correct", "wrong", "unresolved"]
        full = [{c: r.get(c, "") for c in cols} for r in rows]
        core.write_csv(a.out, full, meta)


if __name__ == "__main__":
    main()
