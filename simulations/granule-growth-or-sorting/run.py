"""granule-growth-or-sorting (Q-050), implemented to SPEC.md in this directory.

Standard library only. All numbers produced here are synthetic.
"""
import copy
import json
import math
import statistics
import sys
import time
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
import core  # noqa: E402

HERE = Path(__file__).resolve().parent
WORLDS = ["A", "B", "C", "D"]
SORTS = {"A": False, "B": True, "C": False, "D": True}
GROWS = {"A": False, "B": False, "C": True, "D": True}


# ---------------------------------------------------------------- simulation

def diameter(m, sc):
    d = sc["diameter"]
    return d["d_ref_um"] * (m / d["m_ref"]) ** (1.0 / 3.0)


def totals(M, C):
    return {"mass": sum(M), "carbon": sum(C)}


def run_round(M, C, N, beta, g, c_mean, k, pairs, rng, corrupt=None, gmin=2):
    """One round: aggregation, production, balance check. Mutates M and C."""
    before = totals(M, C)
    if beta > 0.0 and M:
        ws = [(C[i] / M[i] / c_mean) ** beta for i in range(len(M))]
        w_mean = sum(ws) / len(ws)  # mean weight of the current objects
    else:
        w_mean = 1.0
    for _ in range(pairs):
        n = len(M)
        if n < 2:
            break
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
    produced = 0.0
    if g > 0.0:
        for i in range(len(M)):
            if N[i] < gmin:
                continue  # only aggregates of gmin or more particles grow; the rest gain nothing
            gain = g * M[i]
            C[i] += gain
            M[i] += gain
            produced += gain
    if corrupt is not None:
        corrupt(M, C)
    # Added matter is carbon share 1: produced mass equals produced carbon.
    expected = {"mass": before["mass"] + produced,
                "carbon": before["carbon"] + produced}
    core.check_balance(expected, totals(M, C))


def simulate(world, st, sc, beta=None, g=None, corrupt_round=None):
    """Returns the state before the observer. Draws only from params and dynamics."""
    pr = st["params"]
    prior = sc["prior"]
    beta_draw = pr.uniform(*prior["beta_range"])
    g_draw = pr.uniform(*prior["g_range"])
    if beta is None:
        beta = beta_draw if SORTS[world] else 0.0
    if g is None:
        g = g_draw if GROWS[world] else 0.0
    pop = sc["population"]
    mu = math.log(pop["mass_median"])
    M, C = [], []
    N = []
    # Unknown starting level: drawn only when scale_sigma > 0, so no other run changes.
    scale = math.exp(pr.gauss(0.0, pop["scale_sigma"])) if pop.get("scale_sigma", 0.0) > 0 else 1.0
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
    for r in range(ag["steps"]):
        hook = corrupt_round if (corrupt_round is not None and r == 0) else None
        run_round(M, C, N, beta, g, c_mean, ag["k"], ag["pairs_per_step"], rng, hook,
                  ag.get("growth_min_n", 2))
    return {"world": world, "beta": beta, "g": g, "M": M, "C": C,
            "pop_share": pop_share}


# ------------------------------------------------------------------ observer

def observe(state, rng, sc):
    ob = sc["observer"]
    objs = []
    for m, cm in zip(state["M"], state["C"]):
        d = diameter(m, sc)
        if d > ob["fragile_min_um"] and rng.random() < ob["p_break"]:
            for _ in range(2):
                objs.append({"m": m / 2, "cm": cm / 2, "d": diameter(m / 2, sc)})
        else:
            objs.append({"m": m, "cm": cm, "d": d})
    fractions = core.sieve(objs, "d", ob["sieve_edges_um"])
    sigma = math.sqrt(math.log(1.0 + ob["noise_cv"] ** 2))
    mu = -0.5 * sigma * sigma
    values = []
    for fr in fractions:
        pooled = core.pool(fr, ["m", "cm"])
        z = rng.gauss(0.0, 1.0)
        if pooled is None:
            values.append(None)
        else:
            values.append(100.0 * pooled["cm"] / pooled["m"] * math.exp(mu + sigma * z))
    small = fractions[0]
    z = rng.gauss(0.0, 1.0)
    if len(small) >= 2:
        sd = statistics.pstdev([100.0 * o["cm"] / o["m"] for o in small])
        values.append(sd * math.exp(mu + sigma * z))
    else:
        values.append(None)
    values = core.drop(values, ob["p_missing"], rng)
    return {"shares": values[:-1], "sd": values[-1]}


# -------------------------------------------------------------- classifier

def vec(obs, rich):
    return list(obs["shares"]) + ([obs["sd"]] if rich else [])


def make_classifier(library, rich, k, min_majority):
    """library: list of (world, observation). Distance scaled per dimension."""
    vecs = [(w, vec(o, rich)) for w, o in library]
    dim = len(vecs[0][1])
    scale = []
    for d in range(dim):
        xs = [v[d] for _, v in vecs if v[d] is not None]
        s = statistics.pstdev(xs) if len(xs) > 1 else 1.0
        scale.append(s if s > 1e-12 else 1.0)

    def classify(obs):
        x = vec(obs, rich)
        scored = []
        for w, v in vecs:
            tot, cnt = 0.0, 0
            for d in range(dim):
                if x[d] is None or v[d] is None:
                    continue
                tot += ((x[d] - v[d]) / scale[d]) ** 2
                cnt += 1
            scored.append((tot / cnt if cnt else math.inf, w))
        scored.sort(key=lambda t: t[0])
        votes = Counter(w for _, w in scored[:k])
        top, n = votes.most_common(1)[0]
        return top if n / k >= min_majority else "unresolved"

    return classify


def build_library(sc, seed, n_ref):
    lib = []
    for w in WORLDS:
        for i in range(n_ref):
            st = core.streams(seed, f"ref-{w}-{i}")
            state = simulate(w, st, sc)
            lib.append((w, observe(state, st["observer"], sc)))
    return lib


def run_blind(sc, seed, rich):
    b = sc["blind"]
    lib = build_library(sc, seed + 1, b["n_reference"])
    classify = make_classifier(lib, rich, b["k_neighbours"], b["min_majority"])
    return core.blind_test(
        WORLDS,
        lambda w, st: simulate(w, st, sc),
        lambda state, rng: observe(state, rng, sc),
        classify, b["n_blind"], seed)


# ------------------------------------------------------------------- tables

def quant(xs, q):
    xs = sorted(xs)
    return xs[int(round(q * (len(xs) - 1)))]


def reproduction(sc, seed, rows):
    rp = sc["reproduction"]
    print("Table 1. Reproduction: carbon share of largest / smallest fraction (SYNTHETIC)")
    print(f"  replicates per row: {rp['replicates']}; range is 5-95 percent of replicates")
    print(f"  {'world':<6}{'param':<7}{'value':>8}{'pop %C':>9}{'ratio mean':>12}{'5-95%':>17}{'valid':>7}")
    for world, pname, grid in (("B", "beta", rp["beta_grid"]), ("C", "g", rp["g_grid"])):
        for val in grid:
            ratios, pops = [], []
            for r in range(rp["replicates"]):
                st = core.streams(seed, f"repro-{world}-{val}-{r}")
                kw = {"beta": val, "g": 0.0} if world == "B" else {"beta": 0.0, "g": val}
                state = simulate(world, st, sc, **kw)
                pops.append(state["pop_share"])
                sh = observe(state, st["observer"], sc)["shares"]
                if sh[0] is not None and sh[-1] is not None and sh[0] > 0:
                    ratios.append(sh[-1] / sh[0])
            pop = sum(pops) / len(pops)
            if ratios:
                mean = sum(ratios) / len(ratios)
                lo, hi = quant(ratios, 0.05), quant(ratios, 0.95)
                print(f"  {world:<6}{pname:<7}{val:>8.4f}{pop:>9.3f}{mean:>12.3f}"
                      f"{lo:>9.3f} -{hi:>7.3f}{len(ratios):>7d}")
                rows += [dict(table="reproduction", label=f"{world} {pname}={val}",
                              metric="ratio_mean", value=round(mean, 6)),
                         dict(table="reproduction", label=f"{world} {pname}={val}",
                              metric="ratio_p05", value=round(lo, 6)),
                         dict(table="reproduction", label=f"{world} {pname}={val}",
                              metric="ratio_p95", value=round(hi, 6))]
            else:
                print(f"  {world:<6}{pname:<7}{val:>8.4f}{pop:>9.3f}{'no valid':>12}")
    t = sc["target"]
    print(f"  target ratio [status: {t['status']}]: {t['ratio_largest_to_smallest']:.2f} "
          f"(range {t['ratio_low']:.2f} - {t['ratio_high']:.2f})")
    print()


def print_blind(title, res, rows, tag):
    print(title)
    cols = WORLDS + ["unresolved"]
    print(f"  {'true \\ answer':<14}" + "".join(f"{c:>12}" for c in cols))
    for w in WORLDS:
        row = res["matrix"].get(w, {})
        print(f"  {w:<14}" + "".join(f"{row.get(c, 0):>12d}" for c in cols))
        for c in cols:
            rows.append(dict(table=tag, label=f"true={w}", metric=f"answer={c}",
                             value=row.get(c, 0)))
    n_bc = sum(sum(res["matrix"].get(w, {}).values()) for w in ("B", "C"))
    bad = sum(v for w in ("B", "C") for a, v in res["matrix"].get(w, {}).items() if a != w)
    print(f"  n={res['n']}  correct={res['correct']}  wrong={res['wrong']}  "
          f"unresolved={res['unresolved']}")
    pct = 100.0 * bad / n_bc if n_bc else float("nan")
    print(f"  B and C cases unresolved or wrong: {bad} of {n_bc} ({pct:.1f} percent)")
    print()
    for k, v in (("correct", res["correct"]), ("wrong", res["wrong"]),
                 ("unresolved", res["unresolved"]), ("BC_bad", bad), ("BC_n", n_bc)):
        rows.append(dict(table=tag, label="summary", metric=k, value=v))


def main_run(sc, path, out):
    seed = sc["seed"]
    rows = []
    print("granule-growth-or-sorting: ALL NUMBERS BELOW ARE SYNTHETIC")
    print(f"seed={seed}  n_particles={sc['population']['n_particles']}  "
          f"steps={sc['aggregation']['steps']}")
    print()
    reproduction(sc, seed, rows)
    print_blind("Table 2. Blind test on fraction means alone (SYNTHETIC)",
                run_blind(sc, seed, False), rows, "blind_means")
    print_blind("Table 3. Blind test, means plus spread of single small particles (SYNTHETIC)",
                run_blind(sc, seed, True), rows, "blind_spread")
    if out:
        meta = {"seed": seed, "scenario_sha256": core.scenario_sha256(path),
                "commit": core.git_commit(), "scenario": Path(path).name,
                "synthetic": "true"}
        core.write_csv(out, rows, meta)
        print(f"wrote {out}")


# ------------------------------------------------ comparison with published ranges

def obs_ratio(obs):
    sh = obs["shares"]
    if sh[0] is None or sh[-1] is None or sh[0] <= 0:
        return None
    return sh[-1] / sh[0]


def collect(sc2, world, tag, n_accept, max_tries, lo, hi, seed):
    """Simulate from the prior until n_accept observations fall in the window."""
    kept, tries = [], 0
    while len(kept) < n_accept and tries < max_tries:
        st = core.streams(seed, f"pub-{tag}-{world}-{tries}")
        state = simulate(world, st, sc2)
        obs = observe(state, st["observer"], sc2)
        tries += 1
        r = obs_ratio(obs)
        if r is not None and lo <= r <= hi:
            kept.append(obs)
    return kept, tries


def published_run(sc, path, out, variant=False):
    pub = sc["published"]
    if variant:
        sc = copy.deepcopy(sc)
        sc["aggregation"]["growth_min_n"] = pub["variant_growth_min_n"]
    seed = sc["seed"]
    lo, hi = pub["ratio_low"], pub["ratio_high"]
    sc2 = copy.deepcopy(sc)
    sc2["prior"] = pub["prior_extended"]
    rows = []
    print("granule-growth-or-sorting --" + ("variant-growth" if variant else "published")
          + ": ALL NUMBERS BELOW ARE SYNTHETIC")
    if variant:
        print(f"VARIANT: only aggregates of {pub['variant_growth_min_n']} or more starting particles grow in worlds C and D")
    print(f"seed={seed}  window for the ratio of the largest to the smallest fraction: {lo} - {hi}")
    print(f"published ranges [{pub['status']}]:")
    print(f"  30-100 um: {pub['small_range_pct'][0]} - {pub['small_range_pct'][1]} percent carbon; "
          f"250-1000 um: {pub['large_range_pct'][0]} - {pub['large_range_pct'][1]} percent; "
          f"ratio of centres {pub['ratio_centre']}")
    print()
    # P1
    print("Table P1. Ratio of largest to smallest fraction, extended grids (SYNTHETIC)")
    print(f"  replicates per row: {pub['replicates']}")
    print(f"  {'world':<6}{'param':<7}{'value':>8}{'ratio mean':>12}{'valid':>7}{'in window':>11}{'>= centre':>11}")
    for world, pname, grid in (("B", "beta", pub["beta_grid"]), ("C", "g", pub["g_grid"])):
        for val in grid:
            ratios = []
            for r in range(pub["replicates"]):
                st = core.streams(seed, f"pubp1-{world}-{val}-{r}")
                kw = {"beta": val, "g": 0.0} if world == "B" else {"beta": 0.0, "g": val}
                state = simulate(world, st, sc2, **kw)
                x = obs_ratio(observe(state, st["observer"], sc2))
                if x is not None:
                    ratios.append(x)
            if ratios:
                mean = sum(ratios) / len(ratios)
                inw = sum(lo <= x <= hi for x in ratios)
                ge = sum(x >= pub["ratio_centre"] for x in ratios)
                print(f"  {world:<6}{pname:<7}{val:>8.4f}{mean:>12.3f}{len(ratios):>7d}{inw:>11d}{ge:>11d}")
                rows.append(dict(table="P1", label=f"{world} {pname}={val}", metric="ratio_mean",
                                 value=round(mean, 6)))
            else:
                print(f"  {world:<6}{pname:<7}{val:>8.4f}{'no valid':>12}")
    print()
    # P2 and P3: acceptance and conditional blind test
    lib, test, tried = {}, {}, {}
    for w in WORLDS:
        lib[w], t1 = collect(sc2, w, "lib", pub["n_library"], pub["n_tries"], lo, hi, seed + 1)
        test[w], t2 = collect(sc2, w, "test", pub["n_test"], pub["n_tries"], lo, hi, seed + 2)
        tried[w] = (t1, t2)
    print("Table P2. Prior draws whose observed ratio falls in the window (SYNTHETIC)")
    print(f"  extended prior: beta {pub['prior_extended']['beta_range']}, g {pub['prior_extended']['g_range']}")
    print(f"  {'world':<6}{'kept (library)':>16}{'tries':>7}{'share %':>9}   {'kept (test)':>12}{'tries':>7}{'share %':>9}")
    for w in WORLDS:
        (t1, t2) = tried[w]
        a1, a2 = len(lib[w]), len(test[w])
        print(f"  {w:<6}{a1:>16d}{t1:>7d}{100.0 * a1 / t1:>9.1f}   {a2:>12d}{t2:>7d}{100.0 * a2 / t2:>9.1f}")
        rows.append(dict(table="P2", label=w, metric="share_library_pct", value=round(100.0 * a1 / t1, 3)))
    print(f"  (tries stop at {pub['n_tries']} per world; a world with fewer than {pub['min_world']} kept "
          f"in the library is left out of the classifier)")
    print()
    kept_worlds = [w for w in WORLDS if len(lib[w]) >= pub["min_world"]]
    left_out = [w for w in WORLDS if w not in kept_worlds]
    b = sc["blind"]
    for rich, title, tag in (
            (False, "Table P3a. Conditional blind test, fraction means alone (SYNTHETIC)", "P3a"),
            (True, "Table P3b. Conditional blind test, means plus spread of single small particles (SYNTHETIC)", "P3b")):
        if len(kept_worlds) < 2:
            print(title)
            print(f"  not run: {len(kept_worlds)} world(s) kept in the library (need 2); kept: "
                  f"{', '.join(kept_worlds) or 'none'}")
            print()
            continue
        library = [(w, o) for w in kept_worlds for o in lib[w]]
        classify = make_classifier(library, rich, b["k_neighbours"], b["min_majority"])
        matrix = {w: Counter() for w in kept_worlds}
        for w in kept_worlds:
            for o in test[w]:
                matrix[w][classify(o)] += 1
        print(title)
        print(f"  worlds in the classifier: {', '.join(kept_worlds)}; left out: {', '.join(left_out) or 'none'}")
        cols = kept_worlds + ["unresolved"]
        print("  " + "true \\ answer".ljust(14) + "".join(f"{c:>12}" for c in cols))
        for w in kept_worlds:
            print(f"  {w:<14}" + "".join(f"{matrix[w][c]:>12d}" for c in cols))
        n_bc = sum(sum(matrix[w].values()) for w in ("B", "C") if w in matrix)
        bad = sum(v for w in ("B", "C") if w in matrix for a, v in matrix[w].items() if a != w)
        pct = 100.0 * bad / n_bc if n_bc else float("nan")
        print(f"  B and C cases unresolved or wrong: {bad} of {n_bc} ({pct:.1f} percent)")
        print()
        rows.append(dict(table=tag, label="summary", metric="BC_bad", value=bad))
        rows.append(dict(table=tag, label="summary", metric="BC_n", value=n_bc))
    # P4
    print("Table P4. Mean carbon share of each fraction relative to the population's, default priors (SYNTHETIC)")
    print(f"  replicates per world: {pub['fraction_means_replicates']}; sieve edges {sc['observer']['sieve_edges_um']} um")
    nfr = len(sc["observer"]["sieve_edges_um"]) - 1
    print("  " + "world".ljust(6) + "".join(f"{'fraction ' + str(i):>16}" for i in range(nfr)))
    for w in WORLDS:
        acc = [[] for _ in range(nfr)]
        for r in range(pub["fraction_means_replicates"]):
            st = core.streams(seed, f"pubp4-{w}-{r}")
            state = simulate(w, st, sc)
            sh = observe(state, st["observer"], sc)["shares"]
            for i, x in enumerate(sh):
                if x is not None:
                    acc[i].append(x / state["pop_share"])
        cells = [f"{sum(a) / len(a):.3f} (n={len(a)})" if a else "none" for a in acc]
        print(f"  {w:<6}" + "".join(f"{c:>16}" for c in cells))
        for i, a in enumerate(acc):
            if a:
                rows.append(dict(table="P4", label=f"{w} fraction {i}", metric="relative_share",
                                 value=round(sum(a) / len(a), 6)))
    print()
    # P5: the starting carbon level unknown to the classifier
    sc3 = copy.deepcopy(sc2)
    sc3["population"]["scale_sigma"] = pub["scale_sigma"]
    lib3, test3, tried3 = {}, {}, {}
    for w in WORLDS:
        lib3[w], t1 = collect(sc3, w, "lib5", pub["n_library"], pub["n_tries"], lo, hi, seed + 3)
        test3[w], t2 = collect(sc3, w, "test5", pub["n_test"], pub["n_tries"], lo, hi, seed + 4)
        tried3[w] = (t1, t2)
    kept3 = [w for w in WORLDS if len(lib3[w]) >= pub["min_world"]]
    left3 = [w for w in WORLDS if w not in kept3]
    print("Table P5. Conditional blind test with the starting carbon level unknown (SYNTHETIC)")
    print(f"  starting shares multiplied per case by a lognormal factor, sd {pub['scale_sigma']} in the logarithm")
    print("  kept in the library / tries: " + ", ".join(f"{w} {len(lib3[w])}/{tried3[w][0]}" for w in WORLDS))
    print(f"  worlds in the classifier: {', '.join(kept3)}; left out: {', '.join(left3) or 'none'}")

    def relative(obs):
        vals = [x for x in obs["shares"] if x is not None]
        if not vals:
            return obs
        mean = sum(vals) / len(vals)
        return {"shares": [None if x is None else x / mean for x in obs["shares"]],
                "sd": None if obs["sd"] is None else obs["sd"] / mean}

    if len(kept3) < 2:
        print(f"  not run: {len(kept3)} world(s) kept in the library (need 2)")
        print()
        kept3 = []
    for form, tf in ((("absolute", lambda o: o), ("relative", relative)) if kept3 else ()):
        for rich in (False, True):
            library = [(w, tf(o)) for w in kept3 for o in lib3[w]]
            classify = make_classifier(library, rich, b["k_neighbours"], b["min_majority"])
            matrix = {w: Counter() for w in kept3}
            for w in kept3:
                for o in test3[w]:
                    matrix[w][classify(tf(o))] += 1
            label = f"{form:<8} {'means + spread' if rich else 'means alone  '}"
            cols = kept3 + ["unresolved"]
            print(f"  {label}")
            print("    " + "true \\ answer".ljust(14) + "".join(f"{c:>12}" for c in cols))
            for w in kept3:
                print(f"    {w:<14}" + "".join(f"{matrix[w][c]:>12d}" for c in cols))
            n_bc = sum(sum(matrix[w].values()) for w in ("B", "C") if w in matrix)
            bad = sum(v for w in ("B", "C") if w in matrix for a, v in matrix[w].items() if a != w)
            pct = 100.0 * bad / n_bc if n_bc else float("nan")
            print(f"    B and C cases unresolved or wrong: {bad} of {n_bc} ({pct:.1f} percent)")
            rows.append(dict(table="P5", label=f"{form} {'spread' if rich else 'means'}",
                             metric="BC_bad", value=bad))
            rows.append(dict(table="P5", label=f"{form} {'spread' if rich else 'means'}",
                             metric="BC_n", value=n_bc))
    print()
    if out:
        meta = {"seed": seed, "scenario_sha256": core.scenario_sha256(path),
                "commit": core.git_commit(), "scenario": Path(path).name, "synthetic": "true",
                "mode": "variant-growth" if variant else "published"}
        core.write_csv(out, rows, meta)
        print(f"wrote {out}")


# ------------------------------------------- audit of version 5.194: which "whole"

def whole_run(sc):
    """The smallest fraction against the starting population (what Table P4 prints) and
    against the whole of the final material (what a field sample gives). No noise, no
    missing values. Read-only on the model: nothing else calls it."""
    pub = sc["published"]
    seed = sc["seed"]
    print("granule-growth-or-sorting --whole: ALL NUMBERS BELOW ARE SYNTHETIC")
    print("means over replicates in which the smallest and the largest fraction both exist; "
          "observer noise and missing values off")
    for gmin in (2, pub["variant_growth_min_n"]):
        s = copy.deepcopy(sc)
        s["observer"].update(noise_cv=0.0, p_missing=0.0)
        s["aggregation"]["growth_min_n"] = gmin
        print()
        print(f"Table W, growth in aggregates of {gmin} or more starting particles (SYNTHETIC)")
        print(f"  {'world':<11}{'small/start':>12}{'small/whole':>12}{'large/whole':>12}"
              f"{'small %C':>10}{'large %C':>10}{'whole %C':>10}{'n small':>9}{'objects':>9}{'valid':>7}")
        for label, w, kw in (("A", "A", {}), ("B", "B", {}), ("C", "C", {}), ("D", "D", {}),
                             ("C g=0.004", "C", {"beta": 0.0, "g": 0.004})):
            acc = []
            for r in range(pub["fraction_means_replicates"]):
                st = core.streams(seed, f"pubp4-{w}-{r}")
                state = simulate(w, st, s, **kw)
                sh = observe(state, st["observer"], s)["shares"]
                if sh[0] is None or sh[-1] is None:
                    continue
                whole = 100.0 * sum(state["C"]) / sum(state["M"])
                lo_, hi_ = s["observer"]["sieve_edges_um"][0], s["observer"]["sieve_edges_um"][1]
                nsmall = sum(1 for m in state["M"] if lo_ <= diameter(m, s) < hi_)
                acc.append((sh[0] / state["pop_share"], sh[0] / whole, sh[-1] / whole,
                            sh[0], sh[-1], whole, nsmall, len(state["M"])))
            if not acc:
                print(f"  {label:<11}{'no valid':>12}")
                continue
            m = [sum(a[i] for a in acc) / len(acc) for i in range(8)]
            print(f"  {label:<11}{m[0]:>12.3f}{m[1]:>12.3f}{m[2]:>12.3f}{m[3]:>10.2f}{m[4]:>10.2f}"
                  f"{m[5]:>10.2f}{m[6]:>9.0f}{m[7]:>9.0f}{len(acc):>7d}")


# ---------------------------------------------------------------- self-test

def selftest(sc):
    ok = True

    def report(name, passed, detail):
        nonlocal ok
        ok = ok and passed
        print(f"{'PASS' if passed else 'FAIL'}  {name}: {detail}")

    # S1
    s = copy.deepcopy(sc)
    s["population"]["c_rich"] = s["population"]["c_poor"]
    s["observer"].update(noise_cv=0.0, p_break=0.0, p_missing=0.0)
    st = core.streams(1, "s1")
    state = simulate("A", st, s)
    obs = observe(state, st["observer"], s)
    pop = 100.0 * s["population"]["c_poor"]
    worst = max(abs(x - pop) / pop for x in obs["shares"] if x is not None)
    nvalid = sum(x is not None for x in obs["shares"])
    report("S1 homogeneous world A: fraction share equals population",
           worst <= 1e-9 and nvalid == len(obs["shares"]),
           f"max relative deviation {worst:.2e}, fractions present {nvalid}/{len(obs['shares'])}")

    # S2
    s = copy.deepcopy(sc)
    s["observer"].update(noise_cv=0.0, p_missing=0.0)
    R = sc["selftest"]["replicates"]
    devs = [[] for _ in range(len(s["observer"]["sieve_edges_um"]) - 1)]
    for r in range(R):
        st = core.streams(2, f"s2-{r}")
        state = simulate("A", st, s)
        sh = observe(state, st["observer"], s)["shares"]
        for i, x in enumerate(sh):
            if x is not None:
                devs[i].append(x - state["pop_share"])
    parts, passed = [], True
    for i, d in enumerate(devs):
        if len(d) < 5:
            passed = False
            parts.append(f"fraction {i}: only {len(d)} replicates")
            continue
        mean = sum(d) / len(d)
        se = statistics.stdev(d) / math.sqrt(len(d))
        good = abs(mean) <= 3 * se
        passed = passed and good
        parts.append(f"f{i}: mean dev {mean:+.4f} (3SE {3 * se:.4f}, n={len(d)})")
    report("S2 heterogeneous world A: fractions within 3 SE of population",
           passed, "; ".join(parts))

    # S3
    s = copy.deepcopy(sc)

    def corrupt(M, C):
        C[0] += 0.1 * (M[0] if M else 1.0)

    msg = None
    try:
        simulate("A", core.streams(3, "s3"), s, corrupt_round=corrupt)
    except core.BalanceError as e:
        msg = str(e)
    report("S3 corrupted round raises BalanceError naming carbon",
           msg is not None and "carbon" in msg, f"message: {msg}")

    # S4
    def full(sc_, seed, rid):
        st = core.streams(seed, rid)
        state = simulate("D", st, sc_)
        return state, observe(state, st["observer"], sc_)

    s4a = full(sc, 4, "s4")
    s4b = full(sc, 4, "s4")
    same = s4a[0] == s4b[0] and s4a[1] == s4b[1]
    s_noise = copy.deepcopy(sc)
    s_noise["observer"]["noise_cv"] = sc["observer"]["noise_cv"] + 0.3
    s4c = full(s_noise, 4, "s4")
    state_same = s4a[0] == s4c[0]
    report("S4 same seed identical; noise_cv leaves state identical",
           same and state_same,
           f"repeat identical {same}; state identical under noise_cv change {state_same}")

    # S5
    s = copy.deepcopy(sc)
    s["published"]["prior_extended"] = sc["prior"]
    kept, tries = collect(s, "A", "s5", 5, 12, 50.0, 60.0, 5)
    kept2, tries2 = collect(s, "A", "s5b", 5, 12, 0.0, 1000.0, 5)
    report("S5 conditioning on an impossible window keeps nothing and stops at the cap",
           len(kept) == 0 and tries == 12 and len(kept2) == 5,
           f"window 50-60: kept {len(kept)} in {tries} tries; window 0-1000: kept {len(kept2)} in {tries2} tries")

    # S6
    def grown(gmin):
        s_ = copy.deepcopy(sc)
        if gmin is not None:
            s_["aggregation"]["growth_min_n"] = gmin
        st_ = core.streams(6, "s6")
        return simulate("C", st_, s_, beta=0.0, g=0.002)

    base, two, ten = grown(None), grown(2), grown(10)
    report("S6 growth_min_n: default equals 2; 10 gives less produced carbon",
           base == two and sum(ten["C"]) < sum(base["C"]),
           f"carbon default {sum(base['C']):.3f}, gmin 2 {sum(two['C']):.3f}, gmin 10 {sum(ten['C']):.3f}")
    return ok


def main(argv):
    args = argv[1:]
    out = None
    if "--out" in args:
        i = args.index("--out")
        out = args[i + 1]
        del args[i:i + 2]
    do_test = "--self-test" in args
    do_pub = "--published" in args
    do_var = "--variant-growth" in args
    do_whole = "--whole" in args
    args = [a for a in args if a not in ("--self-test", "--published", "--variant-growth", "--whole")]
    path = Path(args[0]) if args else HERE / "scenario.json"
    sc = json.loads(path.read_text(encoding="utf-8"))
    if do_test:
        return 0 if selftest(sc) else 1
    if do_whole:
        whole_run(sc)
        return 0
    if do_pub or do_var:
        published_run(sc, path, out, variant=do_var)
    else:
        main_run(sc, path, out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
