"""persistence-through-exchange: persistence (P) or replacement (R)?

Implements simulations/persistence-through-exchange/SPEC.md on the shared core
simulations/lib/core.py. Standard library only. Every input is synthetic and
lives in scenario.json.

    python simulations/persistence-through-exchange/run.py [scenario.json] [--self-test] [--noisy-continuity] [--out results.csv]
"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
import core  # noqa: E402

HERE = Path(__file__).resolve().parent
WORLDS = ["P", "R"]


# ----------------------------------------------------------------- model

def simulate(world, st, sc, turnover, no_end=False):
    """True history of one object. Draws are identical in P and R, so that the
    same streams give the same history until R's object ends (self-test S1)."""
    H = int(sc["horizon"])
    t_end = st["params"].uniform(0.0, H)          # always drawn
    if world == "P" or no_end:
        t_end = math.inf
    dyn = st["dynamics"]
    rep = []                                       # time of first replacement of each unit
    lg = math.log(1.0 - turnover) if turnover > 0 else None
    for _ in range(sc["n_units"]):
        u = dyn.random()
        rep.append(math.inf if lg is None else max(1, math.ceil(math.log(1.0 - u) / lg)))
    f_old = [sc["F0"]]
    for _ in range(H):
        f_old.append(f_old[-1] + dyn.gauss(0.0, sc["sd_drift"]))
    f_new = [dyn.gauss(sc["F0"], sc["sd_new"])]    # always drawn
    for _ in range(H):
        f_new.append(f_new[-1] + dyn.gauss(0.0, sc["sd_drift"]))
    return {"world": world, "t_end": t_end, "gap": sc["gap"], "rep": rep,
            "f_old": f_old, "f_new": f_new, "turnover": turnover,
            "n_units": sc["n_units"]}


def true_function(s, t):
    if t < s["t_end"]:
        return s["f_old"][int(t)]
    if t < s["t_end"] + s["gap"]:
        return 0.0
    return s["f_new"][int(t)]


def true_share(s, t):
    """Share of the original units present at t (0 once the object ended)."""
    if t >= s["t_end"]:
        return 0.0
    return sum(1 for r in s["rep"] if r > t) / s["n_units"]


def sample_times(horizon, n):
    return [k * horizon / (n - 1) for k in range(n)]


def make_observe(sc, design):
    n = design["n_samples"]
    times = sample_times(sc["horizon"], n)

    def observe(s, rng):
        # same draws in every design, so a design only chooses what to keep
        fn = [rng.gauss(0.0, sc["sd_measure"]) for _ in times]
        ln = [rng.gauss(0.0, sc["sd_label"]) for _ in times]
        obs = {"t": times,
               "F": [true_function(s, t) + e for t, e in zip(times, fn)],
               "L": None, "C": None}
        if design["observe_label"]:
            obs["L"] = [min(1.0, max(0.0, true_share(s, t) + e)) for t, e in zip(times, ln)]
        if design["observe_continuity"]:
            lo, hi = s["t_end"], s["t_end"] + s["gap"]
            obs["C"] = [times[k - 1] < hi and lo < times[k] for k in range(1, n)]
            # Extension of version 5.192: per-interval report errors. Draws come
            # from the observer stream after every other draw, and only when the
            # rate that applies is above 0, so rate 0 consumes nothing.
            pm = design.get("p_miss_break", sc.get("p_miss_break", 0.0))
            pf = design.get("p_false_break", sc.get("p_false_break", 0.0))
            if pm > 0 or pf > 0:
                noisy = []
                for broke in obs["C"]:
                    p = pm if broke else pf
                    flip = p > 0 and rng.random() < p
                    noisy.append((not broke) if flip else broke)
                obs["C"] = noisy
        return obs
    return observe


# ------------------------------------------------------------ classifier

def make_classify(sc, turnover):
    c = sc["classifier"]
    keep = 1.0 - turnover

    def tol(p):
        return c["label_tol_sd"] * math.sqrt(
            max(p * (1 - p), c["label_tol_var_floor"]) / sc["n_units"] + sc["sd_label"] ** 2)

    def classify(obs):
        # rule 1: a sampled function near 0 means R
        if any(f < c["function_zero_frac"] * sc["F0"] for f in obs["F"]):
            return "R"
        # rule 2: a break in continuity means R
        if obs["C"] is not None and any(obs["C"]):
            return "R"
        # rule 3: abrupt fall of the label means R
        if obs["L"] is not None:
            t, L = obs["t"], obs["L"]
            for k in range(1, len(t)):
                if L[k - 1] > c["label_floor"]:
                    exp_k = L[k - 1] * keep ** (t[k] - t[k - 1])
                    if L[k] <= c["label_zero"] and exp_k - L[k] > tol(exp_k):
                        return "R"
        # rule 4: no break anywhere over the horizon means P (R always ends inside it)
        if obs["C"] is not None:
            return "P"
        # rule 5: smooth decline of the label means P
        if obs["L"] is not None:
            t, L = obs["t"], obs["L"]
            info = [k for k in range(1, len(t)) if keep ** t[k] > c["label_floor"]]
            drops = [k for k in info if keep ** t[k] <= 1.0 - c["label_min_drop"]]
            if drops and all(abs(L[k] - keep ** t[k]) <= tol(keep ** t[k]) for k in info):
                return "P"
        return "unresolved"
    return classify


# --------------------------------------------------------------- the grid

def design_grid(sc):
    g = sc["grid"]
    return [{"turnover": tv, "n_samples": n, "observe_label": lb, "observe_continuity": ct}
            for tv in g["turnover"] for n in g["n_samples"]
            for lb in g["observe_label"] for ct in g["observe_continuity"]]


def run_design(sc, d, n_blind, seed):
    res = core.blind_test(
        WORLDS,
        lambda w, st: simulate(w, st, sc, d["turnover"]),
        make_observe(sc, d),
        make_classify(sc, d["turnover"]),
        n_blind, seed)
    return res


def run_grid(sc, n_blind, seed):
    rows = []
    for d in design_grid(sc):
        r = run_design(sc, d, n_blind, seed)
        n = r["n"]
        m = r["matrix"]
        rows.append({
            "turnover": d["turnover"], "n_samples": d["n_samples"],
            "interval": sc["horizon"] / (d["n_samples"] - 1),
            "label": int(d["observe_label"]), "continuity": int(d["observe_continuity"]),
            "n": n, "correct": r["correct"], "wrong": r["wrong"],
            "unresolved": r["unresolved"],
            "correct_pct": round(100.0 * r["correct"] / n, 1),
            "wrong_pct": round(100.0 * r["wrong"] / n, 1),
            "unresolved_pct": round(100.0 * r["unresolved"] / n, 1),
            "P_as_P": m.get("P", {}).get("P", 0), "P_as_R": m.get("P", {}).get("R", 0),
            "P_unres": m.get("P", {}).get("unresolved", 0),
            "R_as_P": m.get("R", {}).get("P", 0), "R_as_R": m.get("R", {}).get("R", 0),
            "R_unres": m.get("R", {}).get("unresolved", 0),
        })
    return rows


def meets(sc, r):
    a = sc["accept"]
    return r["correct"] / r["n"] >= a["correct_min"] and r["wrong"] / r["n"] <= a["wrong_max"]


def smallest(sc, rows):
    ok = [r for r in rows if meets(sc, r)]
    ok.sort(key=lambda r: (r["n_samples"], r["label"] + r["continuity"], r["label"]))
    return ok[0] if ok else None


def print_tables(sc, rows):
    print("synthetic inputs: " + sc["status"])
    print(f"seed {sc['seed']}, horizon {sc['horizon']}, n_units {sc['n_units']}, gap {sc['gap']}, "
          f"n_blind {sc['n_blind']} per design (P and R drawn at random)")
    print()
    print("Table 1. Blind test per design (counts out of n; percent in brackets)")
    print(f"{'turnover':>8} {'n_samp':>6} {'interval':>8} {'label':>5} {'contin':>6} "
          f"{'correct':>14} {'wrong':>14} {'unresolved':>14}")
    for r in rows:
        print(f"{r['turnover']:>8} {r['n_samples']:>6} {r['interval']:>8.1f} {r['label']:>5} "
              f"{r['continuity']:>6} "
              f"{r['correct']:>6} ({r['correct_pct']:>5.1f}) "
              f"{r['wrong']:>6} ({r['wrong_pct']:>5.1f}) "
              f"{r['unresolved']:>6} ({r['unresolved_pct']:>5.1f})")
    a = sc["accept"]
    print()
    print(f"Table 2. Smallest design with correct >= {100 * a['correct_min']:.0f} percent and "
          f"wrong <= {100 * a['wrong_max']:.0f} percent "
          "(smaller = fewer samples, then fewer kinds of observation)")
    tvs = sc["grid"]["turnover"]
    for tv in tvs:
        best = smallest(sc, [r for r in rows if r["turnover"] == tv])
        print(f"  turnover {tv}: " + ("none does" if best is None else
              f"n_samples {best['n_samples']}, label {best['label']}, continuity {best['continuity']} "
              f"(correct {best['correct_pct']}, wrong {best['wrong_pct']}, "
              f"unresolved {best['unresolved_pct']})"))
    # a design that must work at every turnover in the grid
    by_design = {}
    for r in rows:
        by_design.setdefault((r["n_samples"], r["label"], r["continuity"]), []).append(r)
    allok = [k for k, v in by_design.items() if all(meets(sc, r) for r in v)]
    allok.sort(key=lambda k: (k[0], k[1] + k[2], k[1]))
    print("  at every turnover in the grid: " + ("none does" if not allok else
          f"n_samples {allok[0][0]}, label {allok[0][1]}, continuity {allok[0][2]}"))
    print()
    print("Table 3. Designs lacking both labels and continuity (function only)")
    fo = [r for r in rows if not r["label"] and not r["continuity"]]
    print(f"  reaching the threshold: {sum(meets(sc, r) for r in fo)} of {len(fo)}")
    print(f"  best correct percent: {max(r['correct_pct'] for r in fo)}; "
          f"lowest wrong percent: {min(r['wrong_pct'] for r in fo)}")


# ------------------------------------------------------------- self-test

def self_test(sc):
    results = []

    def check(name, ok, detail=""):
        results.append(ok)
        print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" -- {detail}" if detail else ""))

    # S1
    d = {"turnover": 0.0, "n_samples": 7, "observe_label": True, "observe_continuity": True}
    obs_c = make_observe(sc, d)
    cl = make_classify(sc, 0.0)
    obs_nc = make_observe(sc, dict(d, observe_continuity=False))  # rule 4 would answer P on an unbroken record
    same, answers = True, set()
    N = 50
    for i in range(N):
        rid = f"s1-{i}"
        sP = simulate("P", core.streams(sc["seed"], rid), sc, 0.0, no_end=True)
        sR = simulate("R", core.streams(sc["seed"], rid), sc, 0.0, no_end=True)
        oP = obs_c(sP, core.streams(sc["seed"], rid)["observer"])
        oR = obs_c(sR, core.streams(sc["seed"], rid)["observer"])
        same = same and oP == oR
        answers.add(cl(obs_nc(sP, core.streams(sc["seed"], rid)["observer"])))
        answers.add(cl(obs_nc(sR, core.streams(sc["seed"], rid)["observer"])))
    check("S1 turnover 0, no end: P and R observations identical, classifier unresolved (continuity not observed)",
          same and answers == {"unresolved"}, f"{N} runs, answers {sorted(answers)}")

    # S2
    tv = sc["self_test"]["s2_turnover"]
    sc0 = dict(sc, sd_label=0.0)
    reps = sc["self_test"]["replicates"]
    obs0 = make_observe(sc0, {"turnover": tv, "n_samples": 7, "observe_label": True,
                              "observe_continuity": False})
    ok2, parts = True, []
    sums = {t: 0.0 for t in sc["self_test"]["s2_times"]}
    for i in range(reps):
        s = simulate("P", core.streams(sc["seed"], f"s2-{i}"), sc0, tv)
        for t in sums:
            sums[t] += true_share(s, t)
    # observer path for one time point as well: the observed share equals the true share when sd_label = 0
    s = simulate("P", core.streams(sc["seed"], "s2-0"), sc0, tv)
    o = obs0(s, core.streams(sc["seed"], "s2-0")["observer"])
    obs_ok = all(abs(l - true_share(s, t)) < 1e-12 for t, l in zip(o["t"], o["L"]))
    for t, tot in sums.items():
        p = (1 - tv) ** t
        se = math.sqrt(p * (1 - p) / sc["n_units"] / reps)
        z = (tot / reps - p) / se
        parts.append(f"t={t}: mean {tot / reps:.4f} vs {p:.4f}, z={z:+.2f}")
        ok2 = ok2 and abs(z) <= 3.0
    check("S2 sd_label 0: label share follows (1 - turnover)**t within 3 SE and observer adds nothing",
          ok2 and obs_ok, "; ".join(parts))

    # S3
    nb = sc["self_test"]["s3_n_blind"]
    small = dict(sc, grid={"n_samples": [7], "observe_label": [True], "observe_continuity": [True],
                           "turnover": [0.03]})
    a = run_grid(small, nb, sc["seed"])
    b = run_grid(small, nb, sc["seed"])
    c = run_grid(small, nb, sc["seed"] + 1)
    check("S3 same seed gives identical output (and another seed differs)", a == b and a != c,
          f"{nb} blind cases")

    # S4: with both error rates 0 the noisy-continuity path equals the corrected run
    nc = sc["noisy_continuity"]
    ok4 = True
    for n_s in nc["n_samples"]:
        base = dict(sc, grid={"n_samples": [n_s], "observe_label": [nc["observe_label"]],
                              "observe_continuity": [nc["observe_continuity"]],
                              "turnover": [nc["turnover"]]})
        plain = run_grid(base, nb, sc["seed"])[0]
        zero = run_noisy_cell(sc, n_s, 0.0, 0.0, nb, sc["seed"])
        ok4 = ok4 and all(plain[k] == zero[k] for k in
                          ("n", "correct", "wrong", "unresolved", "P_as_P", "P_as_R",
                           "P_unres", "R_as_P", "R_as_R", "R_unres"))
    check("S4 both error rates 0: noisy-continuity output equals the corrected run for the same design",
          ok4, f"{nb} blind cases per design, n_samples {nc['n_samples']}")
    return all(results)


# --------------------------------------------- noisy continuity (v5.192)

def run_noisy_cell(sc, n_samples, pm, pf, n_blind, seed):
    nc = sc["noisy_continuity"]
    d = {"turnover": nc["turnover"], "n_samples": n_samples,
         "observe_label": nc["observe_label"], "observe_continuity": nc["observe_continuity"],
         "p_miss_break": pm, "p_false_break": pf}
    r = run_design(sc, d, n_blind, seed)
    n = r["n"]
    m = r["matrix"]
    return {"n_samples": n_samples, "p_miss": pm, "p_false": pf, "n": n,
            "correct": r["correct"], "wrong": r["wrong"], "unresolved": r["unresolved"],
            "correct_pct": round(100.0 * r["correct"] / n, 1),
            "wrong_pct": round(100.0 * r["wrong"] / n, 1),
            "unresolved_pct": round(100.0 * r["unresolved"] / n, 1),
            "P_as_P": m.get("P", {}).get("P", 0), "P_as_R": m.get("P", {}).get("R", 0),
            "P_unres": m.get("P", {}).get("unresolved", 0),
            "R_as_P": m.get("R", {}).get("P", 0), "R_as_R": m.get("R", {}).get("R", 0),
            "R_unres": m.get("R", {}).get("unresolved", 0)}


def run_noisy(sc):
    nc = sc["noisy_continuity"]
    return [run_noisy_cell(sc, n, pm, pf, sc["n_blind"], sc["seed"])
            for pm in nc["p_miss_break"] for pf in nc["p_false_break"] for n in nc["n_samples"]]


def print_noisy(sc, rows):
    nc = sc["noisy_continuity"]
    print("synthetic inputs: " + sc["status"])
    print(f"seed {sc['seed']}, horizon {sc['horizon']}, n_units {sc['n_units']}, gap {sc['gap']}, "
          f"n_blind {sc['n_blind']} per design (P and R drawn at random)")
    print(f"noisy continuity: turnover {nc['turnover']}, label {int(nc['observe_label'])}, "
          f"continuity {int(nc['observe_continuity'])}; error rates are per interval between two samples")
    print()
    print("Table N1. Blind test per cell (counts out of n; percent in brackets)")
    print(f"{'p_miss':>6} {'p_false':>7} {'n_samp':>6} {'interval':>8} "
          f"{'correct':>14} {'wrong':>14} {'unresolved':>14}")
    for r in rows:
        print(f"{r['p_miss']:>6} {r['p_false']:>7} {r['n_samples']:>6} "
              f"{sc['horizon'] / (r['n_samples'] - 1):>8.1f} "
              f"{r['correct']:>6} ({r['correct_pct']:>5.1f}) "
              f"{r['wrong']:>6} ({r['wrong_pct']:>5.1f}) "
              f"{r['unresolved']:>6} ({r['unresolved_pct']:>5.1f})")
    a = sc["accept"]
    print()
    print(f"Table N2. Smallest design (fewest samples) with correct >= {100 * a['correct_min']:.0f} "
          f"percent and wrong <= {100 * a['wrong_max']:.0f} percent, per (p_miss, p_false)")
    for pm in nc["p_miss_break"]:
        for pf in nc["p_false_break"]:
            best = smallest(sc, [dict(r, label=0, continuity=1) for r in rows
                                 if r["p_miss"] == pm and r["p_false"] == pf])
            print(f"  p_miss {pm}, p_false {pf}: " + ("none does" if best is None else
                  f"n_samples {best['n_samples']} (correct {best['correct_pct']}, "
                  f"wrong {best['wrong_pct']}, unresolved {best['unresolved_pct']})"))


# ------------------------------- told error rate (3 December 2026, T-0291)

def binom_tail(m, p, k):
    """P(Binomial(m, p) >= k)."""
    if k <= 0:
        return 1.0
    return sum(math.comb(m, j) * p ** j * (1 - p) ** (m - j) for j in range(k, m + 1))


def told_k(m, p_false, tail):
    """Smallest count k with P(Binomial(m, p_false) >= k) <= tail; m + 1 if none."""
    for k in range(1, m + 1):
        if binom_tail(m, p_false, k) <= tail:
            return k
    return m + 1


def classify_told(n_samples, p_false, tail):
    k = told_k(n_samples - 1, p_false, tail)

    def classify(obs):
        count = sum(1 for b in obs["C"] if b)
        if count >= k:
            return "R"
        if count == 0:
            return "P"
        return "unresolved"
    return classify, k


def told_cell(sc, n_samples, pm, pf, naive, seed):
    te = sc["told_error"]
    d = {"turnover": te["turnover"], "n_samples": n_samples, "observe_label": False,
         "observe_continuity": True, "p_miss_break": pm, "p_false_break": pf}
    if naive:
        cl, k = make_classify(sc, te["turnover"]), 1
    else:
        cl, k = classify_told(n_samples, pf, te["tail"])
    r = core.blind_test(WORLDS, lambda w, st: simulate(w, st, sc, te["turnover"]),
                        make_observe(sc, d), cl, te["n_blind"], seed)
    return {"seed": seed, "classifier": "naive" if naive else "told", "k": k,
            "p_miss": pm, "p_false": pf, "n_samples": n_samples, "n": r["n"],
            "correct": r["correct"], "wrong": r["wrong"], "unresolved": r["unresolved"]}


def run_told(sc, seed):
    te = sc["told_error"]
    return [told_cell(sc, n, pm, pf, naive, seed)
            for pm in te["p_miss_break"] for pf in te["p_false_break"]
            for n in te["n_samples"] for naive in (True, False)]


def print_told(sc, rows, path, out):
    te = sc["told_error"]
    a = sc["accept"]
    print("synthetic inputs: " + sc["status"])
    print(f"told-error variant, seed {rows[0]['seed']}, turnover {te['turnover']}, continuity only, "
          f"{te['n_blind']} blind cases per cell, tail {te['tail']}")
    print(f"{'cls':>5} {'p_miss':>6} {'p_false':>7} {'n_s':>4} {'k':>3} {'corr%':>6} {'wrong%':>7} {'unres%':>7}")
    for r in rows:
        n = r["n"]
        print(f"{r['classifier']:>5} {r['p_miss']:>6} {r['p_false']:>7} {r['n_samples']:>4} {r['k']:>3} "
              f"{100 * r['correct'] / n:>6.1f} {100 * r['wrong'] / n:>7.1f} {100 * r['unresolved'] / n:>7.1f}")
    print()
    print(f"Which n_samples reach correct >= {100 * a['correct_min']:.0f} and wrong <= "
          f"{100 * a['wrong_max']:.0f} percent (LOST = none)")
    for cls in ("naive", "told"):
        print(f" classifier {cls}:")
        for pm in te["p_miss_break"]:
            parts = []
            for pf in te["p_false_break"]:
                ok = [r["n_samples"] for r in rows if r["classifier"] == cls and r["p_miss"] == pm
                      and r["p_false"] == pf and meets(sc, r)]
                parts.append(f"{pf}:" + (",".join(map(str, ok)) if ok else "LOST"))
            print(f"   p_miss {pm}: " + "  ".join(parts))
    if out:
        core.write_csv(out, rows, {"seed": rows[0]["seed"], "scenario_sha256": core.scenario_sha256(path),
                                   "commit": core.git_commit(), "synthetic": "true",
                                   "model": "persistence-through-exchange told-error"})


# ------------------------------------------------------------------ main

def main(argv):
    args = argv[1:]
    out = None
    if "--out" in args:
        i = args.index("--out")
        out = args[i + 1]
        del args[i:i + 2]
    test = "--self-test" in args
    noisy = "--noisy-continuity" in args
    told = "--told-error" in args
    seed_arg = None
    if "--seed" in args:
        i = args.index("--seed")
        seed_arg = int(args[i + 1])
        del args[i:i + 2]
    args = [a for a in args if a not in ("--self-test", "--noisy-continuity", "--told-error")]
    path = Path(args[0]) if args else HERE / "scenario.json"
    sc = json.loads(path.read_text(encoding="utf-8"))
    if sc.get("synthetic") is not True:
        raise ValueError(f"{path}: scenario must carry \"synthetic\": true")
    if test:
        return 0 if self_test(sc) else 1
    if told:
        print_told(sc, run_told(sc, seed_arg if seed_arg is not None else sc["seed"]), path, out)
        return 0
    if noisy:
        print_noisy(sc, run_noisy(sc))
        return 0
    rows = run_grid(sc, sc["n_blind"], sc["seed"])
    print_tables(sc, rows)
    if out:
        core.write_csv(out, rows, {"seed": sc["seed"],
                                   "scenario_sha256": core.scenario_sha256(path),
                                   "commit": core.git_commit(), "synthetic": "true",
                                   "model": "persistence-through-exchange"})
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
