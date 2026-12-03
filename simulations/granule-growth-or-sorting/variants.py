"""Variants of granule-growth-or-sorting (T-0289, T-0290), written 3 December 2026.

Predictions are in predictions-3dec2026.txt, committed before this file was run.
Imports run.py unchanged; every change of the model is an option here and the
existing runs, results and tables are not touched. Standard library only.
All numbers are synthetic: a model of this repository's own assumptions.

  python simulations/granule-growth-or-sorting/variants.py --matched [--out F]
  python simulations/granule-growth-or-sorting/variants.py --errors [--seed N] [--out F]
  python simulations/granule-growth-or-sorting/variants.py --self-test
"""
import copy
import json
import math
import statistics
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run  # noqa: E402
core = run.core


def level_factor(pr, sigma):
    return math.exp(pr.gauss(0.0, sigma)) if sigma > 0 else 1.0


def round2(M, C, N, beta, g, c_mean, k, pairs, rng, matched, merges, f_org, gmin):
    before = run.totals(M, C)
    if beta > 0.0:
        ws = [(C[i] / M[i] / c_mean) ** beta for i in range(len(M))]
        w_mean = sum(ws) / len(ws)
    else:
        w_mean = 1.0
    done, tries = 0, 0
    limit = 400000
    while True:
        if matched:
            if done >= merges or tries >= limit:
                break
        elif tries >= pairs:
            break
        n = len(M)
        if n < 2:
            break
        tries += 1
        i = rng.randrange(n)
        j = rng.randrange(n - 1)
        if j >= i:
            j += 1
        if beta > 0.0:
            wi = (C[i] / M[i] / c_mean) ** beta
            wj = (C[j] / M[j] / c_mean) ** beta
            p = k * wi * wj / (w_mean * w_mean)
        else:
            p = k
        if rng.random() < min(1.0, p):
            M[i] += M[j]
            C[i] += C[j]
            N[i] += N[j]
            M[j] = M[-1]
            C[j] = C[-1]
            N[j] = N[-1]
            M.pop()
            C.pop()
            N.pop()
            done += 1
    produced = 0.0
    if g > 0.0:
        for i in range(len(M)):
            if N[i] < gmin:
                continue
            gain = g * M[i]
            M[i] += gain
            C[i] += f_org * gain
            produced += gain
    expected = {"mass": before["mass"] + produced, "carbon": before["carbon"] + f_org * produced}
    core.check_balance(expected, run.totals(M, C))
    return done


def simulate2(world, st, sc, beta=None, g=None, matched=False, f_org=1.0, level_sigma=0.0):
    """As run.simulate, with options. Draw order is that of run.simulate."""
    pr = st["params"]
    prior = sc["prior"]
    beta_draw = pr.uniform(*prior["beta_range"])
    g_draw = pr.uniform(*prior["g_range"])
    if beta is None:
        beta = beta_draw if run.SORTS[world] else 0.0
    if g is None:
        g = g_draw if run.GROWS[world] else 0.0
    pop = sc["population"]
    mu = math.log(pop["mass_median"])
    scale = level_factor(pr, level_sigma)
    M, C, N = [], [], []
    for _ in range(pop["n_particles"]):
        m = pr.lognormvariate(mu, pop["mass_sigma"])
        c = scale * (pop["c_rich"] if pr.random() < pop["rich_share"] else pop["c_poor"])
        M.append(m)
        C.append(c * m)
        N.append(1)
    pop_share = 100.0 * sum(C) / sum(M)
    c_mean = sum(C) / sum(M)
    ag = sc["aggregation"]
    rng = st["dynamics"]
    for _ in range(ag["steps"]):
        round2(M, C, N, beta, g, c_mean, ag["k"], ag["pairs_per_step"], rng, matched,
               ag.get("merges_per_step", 90), f_org, ag.get("growth_min_n", 2))
    return {"world": world, "beta": beta, "g": g, "M": M, "C": C, "pop_share": pop_share}


def observe2(state, rng, sc):
    """As run.observe, but the spread is returned without noise and without drop
    ('sd_true'), so that its own error can be applied afterwards, per cell."""
    ob = sc["observer"]
    objs = []
    for m, cm in zip(state["M"], state["C"]):
        d = run.diameter(m, sc)
        if d > ob["fragile_min_um"] and rng.random() < ob["p_break"]:
            for _ in range(2):
                objs.append({"m": m / 2, "cm": cm / 2, "d": run.diameter(m / 2, sc)})
        else:
            objs.append({"m": m, "cm": cm, "d": d})
    fractions = core.sieve(objs, "d", ob["sieve_edges_um"])
    sigma = math.sqrt(math.log(1.0 + ob["noise_cv"] ** 2))
    mu = -0.5 * sigma * sigma
    shares = []
    for fr in fractions:
        pooled = core.pool(fr, ["m", "cm"])
        z = rng.gauss(0.0, 1.0)
        shares.append(None if pooled is None
                      else 100.0 * pooled["cm"] / pooled["m"] * math.exp(mu + sigma * z))
    shares = core.drop(shares, ob["p_missing"], rng)
    small = fractions[0]
    sd_true = (statistics.pstdev([100.0 * o["cm"] / o["m"] for o in small])
               if len(small) >= 2 else None)
    return {"shares": shares, "sd_true": sd_true, "n_small": len(small), "n_objects": len(objs)}


def with_sd(obs, sd_cv, rng, p_missing):
    """Apply the error of the observed spread: lognormal, mean 1, cv sd_cv; may be lost."""
    sd = obs["sd_true"]
    if sd is not None:
        s = math.sqrt(math.log(1.0 + sd_cv ** 2))
        sd = sd * math.exp(-0.5 * s * s + s * rng.gauss(0.0, 1.0))
        if rng.random() < p_missing:
            sd = None
    return {"shares": obs["shares"], "sd": sd}


def relative(obs):
    vals = [x for x in obs["shares"] if x is not None]
    if not vals:
        return obs
    mean = sum(vals) / len(vals)
    return {"shares": [None if x is None else x / mean for x in obs["shares"]],
            "sd": None if obs["sd"] is None else obs["sd"] / mean}


def ratio(obs):
    sh = obs["shares"]
    if sh[0] is None or sh[-1] is None or sh[0] <= 0:
        return None
    return sh[-1] / sh[0]


def collect2(sc, world, tag, n_accept, max_tries, accept, seed, **kw):
    kept, tries = [], 0
    while len(kept) < n_accept and tries < max_tries:
        st = core.streams(seed, f"{tag}-{world}-{tries}")
        state = simulate2(world, st, sc, **kw)
        obs = observe2(state, st["observer"], sc)
        tries += 1
        if accept(obs):
            kept.append(obs)
    return kept, tries


def classify_table(lib, test, worlds, b, forms, sd_cv, seed, p_missing, label_fn=None):
    """lib/test: {world: [obs2]}. Returns {(form, rich): (bad, n, matrix)}."""
    out = {}
    for form, tf in forms:
        for rich in (False, True):
            rng = core.streams(seed, f"sd-{form}-{rich}-{sd_cv}")["observer"]
            library = [(w, tf(with_sd(o, sd_cv, rng, p_missing))) for w in worlds for o in lib[w]]
            clf = run.make_classifier(library, rich, b["k_neighbours"], b["min_majority"])
            matrix = {w: Counter() for w in worlds}
            for w in worlds:
                for o in test[w]:
                    matrix[w][clf(tf(with_sd(o, sd_cv, rng, p_missing)))] += 1
            n = sum(sum(matrix[w].values()) for w in ("B", "C") if w in matrix)
            bad = sum(v for w in ("B", "C") if w in matrix for a, v in matrix[w].items() if a != w)
            out[(form, rich)] = (bad, n, matrix)
    return out


# ---------------------------------------------------------------- T-0289

def matched_run(sc, path, out):
    V = sc["variants"]["matched"]
    seed = sc["seed"]
    s = copy.deepcopy(sc)
    s["aggregation"]["merges_per_step"] = V["merges_per_step"]
    f_org = V["f_org"]
    rows = []
    print("variants --matched (T-0289): ALL NUMBERS BELOW ARE SYNTHETIC")
    print(f"merges per round {V['merges_per_step']} (objects at the end: "
          f"{s['population']['n_particles'] - s['aggregation']['steps'] * V['merges_per_step']}), "
          f"added matter carbon share f_org={f_org}, seed={seed}")
    print()
    # Table M1: structure, default priors, no noise, matched against not matched
    print("Table M1. Structure with and without matching (default priors, observer noise and missing off)")
    print(f"  replicates per row {V['m1_replicates']}; means over replicates with smallest and largest fractions present")
    print(f"  {'mode':<9}{'world':<7}{'small/start':>12}{'small/whole':>12}{'large/whole':>12}"
          f"{'objects':>9}{'n small':>9}{'valid':>7}")
    so = copy.deepcopy(s)
    so["observer"].update(noise_cv=0.0, p_missing=0.0)
    for mode in ("unmatched", "matched"):
        for w in run.WORLDS:
            acc = []
            for r in range(V["m1_replicates"]):
                st = core.streams(seed, f"m1-{w}-{r}")
                state = simulate2(w, st, so, matched=(mode == "matched"), f_org=f_org)
                o = observe2(state, st["observer"], so)
                sh = o["shares"]
                if sh[0] is None or sh[-1] is None:
                    continue
                whole = 100.0 * sum(state["C"]) / sum(state["M"])
                acc.append((sh[0] / state["pop_share"], sh[0] / whole, sh[-1] / whole,
                            len(state["M"]), o["n_small"]))
            if not acc:
                print(f"  {mode:<9}{w:<7}{'no valid':>12}")
                continue
            m = [sum(a[i] for a in acc) / len(acc) for i in range(5)]
            print(f"  {mode:<9}{w:<7}{m[0]:>12.3f}{m[1]:>12.3f}{m[2]:>12.3f}{m[3]:>9.0f}{m[4]:>9.0f}{len(acc):>7d}")
            for name, v in zip(("small_start", "small_whole", "large_whole", "objects", "n_small"), m):
                rows.append(dict(table="M1", label=f"{mode} {w}", metric=name, value=round(v, 6)))
    print()
    # Table M2: acceptance on absolute levels, and the blind test
    lo_s, hi_s = V["small_range_pct"]
    lo_l, hi_l = V["large_range_pct"]
    sx = copy.deepcopy(s)
    sx["prior"] = V["prior"]
    sx["population"]["scale_sigma"] = V["level_sigma"]

    def accept_abs(o):
        sh = o["shares"]
        return (sh[0] is not None and sh[-1] is not None
                and lo_s <= sh[0] <= hi_s and lo_l <= sh[-1] <= hi_l)

    lib, test, tl, tt = {}, {}, {}, {}
    for w in run.WORLDS:
        lib[w], tl[w] = collect2(sx, w, "m2lib", V["n_library"], V["n_tries"], accept_abs, seed + 1,
                                 matched=True, f_org=f_org, level_sigma=V["level_sigma"])
        test[w], tt[w] = collect2(sx, w, "m2test", V["n_test"], V["n_tries"], accept_abs, seed + 2,
                                  matched=True, f_org=f_org, level_sigma=V["level_sigma"])
    print("Table M2. Prior draws whose observed absolute carbon shares fall in both published ranges")
    print(f"  small fraction {lo_s}-{hi_s} percent and large fraction {lo_l}-{hi_l} percent at once; "
          f"starting level factor sd {V['level_sigma']}; prior {V['prior']}")
    print(f"  {'world':<6}{'kept (library)':>16}{'tries':>7}{'share %':>9}   {'kept (test)':>12}{'tries':>7}{'share %':>9}")
    for w in run.WORLDS:
        a1, a2 = len(lib[w]), len(test[w])
        print(f"  {w:<6}{a1:>16d}{tl[w]:>7d}{100.0 * a1 / tl[w]:>9.2f}   {a2:>12d}{tt[w]:>7d}{100.0 * a2 / tt[w]:>9.2f}")
        rows.append(dict(table="M2", label=w, metric="kept_library", value=a1))
        rows.append(dict(table="M2", label=w, metric="tries_library", value=tl[w]))
        rows.append(dict(table="M2", label=w, metric="kept_test", value=a2))
        rows.append(dict(table="M2", label=w, metric="tries_test", value=tt[w]))
    kept = [w for w in run.WORLDS if len(lib[w]) >= V["min_world"] and len(test[w]) > 0]
    left = [w for w in run.WORLDS if w not in kept]
    print(f"  (caps: {V['n_tries']} tries per world and set; a world with fewer than {V['min_world']} kept "
          f"in the library is left out: {', '.join(left) or 'none'})")
    print()
    # absolute fraction means among accepted draws (what the accepted worlds look like)
    print("Table M3. Blind test among draws inside the absolute ranges (SYNTHETIC)")
    print(f"  worlds in the classifier: {', '.join(kept)}")
    res = classify_table(lib, test, kept, sc["blind"],
                         (("absolute", lambda o: o), ("relative", relative)),
                         V["sd_cv"], seed, sc["observer"]["p_missing"])
    for (form, rich), (bad, n, matrix) in res.items():
        pct = 100.0 * bad / n if n else float("nan")
        name = f"{form} {'means + spread' if rich else 'means alone'}"
        print(f"  {name:<26} B and C wrong or unresolved: {bad} of {n} ({pct:.1f} percent)")
        cols = kept + ["unresolved"]
        print("    " + "true \\ answer".ljust(12) + "".join(f"{c:>12}" for c in cols))
        for w in kept:
            print(f"    {w:<12}" + "".join(f"{matrix[w][c]:>12d}" for c in cols))
        rows.append(dict(table="M3", label=name, metric="BC_bad", value=bad))
        rows.append(dict(table="M3", label=name, metric="BC_n", value=n))
    print()
    write_rows(sc, path, out, rows, "matched")


# ---------------------------------------------------------------- T-0290

def errors_run(sc, path, out, seed):
    V = sc["variants"]["errors"]
    lo, hi = sc["published"]["ratio_low"], sc["published"]["ratio_high"]
    rows = []
    print("variants --errors (T-0290): ALL NUMBERS BELOW ARE SYNTHETIC")
    print(f"seed={seed}; window for the ratio {lo}-{hi}; worlds {V['worlds']} (A left out: it keeps "
          f"almost nothing in the window, as in --published); caps {V['n_tries']} tries per world and set")
    print(f"library {V['n_library']} and test {V['n_test']} cases per world; classes: edges "
          f"{sc['observer']['sieve_edges_um']}")
    print()
    forms = (("absolute", lambda o: o),)
    for gmin in V["growth_min_n"]:
        s = copy.deepcopy(sc)
        s["aggregation"]["growth_min_n"] = gmin
        s["prior"] = sc["published"]["prior_extended"]
        print(f"Table E, growth in aggregates of {gmin} or more starting particles (SYNTHETIC)")
        print("  entries: B and C wrong or unresolved / B and C cases, percent;"
              " means alone has no spread, so one column")
        head = f"  {'tau':>5}  {'kept':<24}{'means':>13}" + "".join(f"{'sd_cv ' + str(c):>16}" for c in V["sd_cv_grid"])
        print(head)
        for tau in V["tau_grid"]:
            lib, test, nk = {}, {}, []
            ok = True
            for w in V["worlds"]:
                lib[w], t1 = collect2(s, w, f"e{gmin}-{tau}-lib", V["n_library"], V["n_tries"],
                                      lambda o: (ratio(o) is not None and lo <= ratio(o) <= hi),
                                      seed + 11, level_sigma=tau)
                test[w], t2 = collect2(s, w, f"e{gmin}-{tau}-test", V["n_test"], V["n_tries"],
                                       lambda o: (ratio(o) is not None and lo <= ratio(o) <= hi),
                                       seed + 12, level_sigma=tau)
                nk.append(f"{len(lib[w])}/{len(test[w])}")
                ok = ok and len(lib[w]) >= V["min_world"] and len(test[w]) > 0
            cells = []
            means_cell = None
            for cv in V["sd_cv_grid"]:
                res = classify_table(lib, test, V["worlds"], sc["blind"], forms, cv, seed,
                                     sc["observer"]["p_missing"])
                bad_m, n_m, _ = res[("absolute", False)]
                bad_s, n_s, _ = res[("absolute", True)]
                means_cell = (bad_m, n_m)
                cells.append((bad_s, n_s))
                rows.append(dict(table="E", label=f"gmin={gmin} tau={tau} sd_cv={cv}",
                                 metric="BC_bad_spread", value=bad_s))
                rows.append(dict(table="E", label=f"gmin={gmin} tau={tau} sd_cv={cv}",
                                 metric="BC_n", value=n_s))
            rows.append(dict(table="E", label=f"gmin={gmin} tau={tau}", metric="BC_bad_means",
                             value=means_cell[0]))
            rows.append(dict(table="E", label=f"gmin={gmin} tau={tau}", metric="BC_n_means",
                             value=means_cell[1]))
            rows.append(dict(table="E", label=f"gmin={gmin} tau={tau}", metric="kept",
                             value="/".join(nk)))
            fmt = lambda b, n: f"{b}/{n} {100.0 * b / n:4.1f}%" if n else "no cases"
            print(f"  {tau:>5}  {' '.join(nk):<24}{fmt(*means_cell):>13}" + "".join(f"{fmt(*c):>16}" for c in cells))
        print("  kept = library/test cases per world, in the order " + ", ".join(V["worlds"]))
        print()
    write_rows(sc, path, out, rows, f"errors seed={seed}")


def write_rows(sc, path, out, rows, mode):
    if out:
        meta = {"seed": sc["seed"], "scenario_sha256": core.scenario_sha256(path),
                "commit": core.git_commit(), "scenario": Path(path).name, "synthetic": "true",
                "mode": mode}
        core.write_csv(out, rows, meta)
        print(f"wrote {out}")


def selftest(sc):
    ok = True
    # S1: unmatched simulate2 with default options equals run.simulate
    st1, st2 = core.streams(7, "v1"), core.streams(7, "v1")
    a = run.simulate("D", st1, sc)
    b = simulate2("D", st2, sc)
    same = a["M"] == b["M"] and a["C"] == b["C"]
    print(f"{'PASS' if same else 'FAIL'}  V-S1 simulate2 with defaults reproduces run.simulate")
    ok = ok and same
    # S2: matched mode ends with exactly the same object count in every world
    s = copy.deepcopy(sc)
    s["aggregation"]["merges_per_step"] = 90
    counts = {w: len(simulate2(w, core.streams(7, "v2"), s, matched=True, f_org=0.5)["M"]) for w in run.WORLDS}
    exp = s["population"]["n_particles"] - s["aggregation"]["steps"] * 90
    good = all(c == exp for c in counts.values())
    print(f"{'PASS' if good else 'FAIL'}  V-S2 matched mode: {counts}, expected {exp}")
    ok = ok and good
    # S3: f_org: carbon produced is f_org times added mass (balance holds, raises if broken)
    sg = simulate2("C", core.streams(7, "v3"), s, beta=0.0, g=0.002, matched=True, f_org=0.5)
    sg1 = simulate2("C", core.streams(7, "v3"), s, beta=0.0, g=0.002, matched=True, f_org=1.0)
    good = sum(sg["C"]) < sum(sg1["C"]) and sum(sg["M"]) > 0
    print(f"{'PASS' if good else 'FAIL'}  V-S3 organic carbon share lowers carbon: "
          f"{sum(sg['C']):.2f} (0.5) < {sum(sg1['C']):.2f} (1.0)")
    ok = ok and good
    # S4: with_sd leaves shares alone and a larger sd_cv changes the spread more
    o = {"shares": [1.0, 2.0], "sd_true": 0.5}
    r = core.streams(7, "v4")["observer"]
    dev = lambda cv: statistics.pstdev([with_sd(o, cv, core.streams(7, f"v4-{i}")["observer"], 0.0)["sd"] for i in range(300)])
    good = with_sd(o, 0.3, r, 0.0)["shares"] == [1.0, 2.0] and dev(1.0) > dev(0.1)
    print(f"{'PASS' if good else 'FAIL'}  V-S4 spread error enters the spread only: sd of sd {dev(0.1):.3f} (cv 0.1) < {dev(1.0):.3f} (cv 1.0)")
    ok = ok and good
    return ok


def main(argv):
    args = argv[1:]
    out = None
    seed = None
    if "--out" in args:
        i = args.index("--out")
        out = args[i + 1]
        del args[i:i + 2]
    if "--seed" in args:
        i = args.index("--seed")
        seed = int(args[i + 1])
        del args[i:i + 2]
    flags = [a for a in args if a.startswith("--")]
    rest = [a for a in args if not a.startswith("--")]
    path = Path(rest[0]) if rest else HERE / "scenario-variants.json"
    sc = json.loads(path.read_text(encoding="utf-8"))
    if "--self-test" in flags:
        return 0 if selftest(sc) else 1
    if "--matched" in flags:
        matched_run(sc, path, out)
    elif "--errors" in flags:
        errors_run(sc, path, out, seed if seed is not None else sc["seed"])
    else:
        print(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
