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


def run_round(M, C, N, beta, g, c_mean, k, pairs, rng, corrupt=None):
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
            if N[i] < 2:
                continue  # only aggregates grow; single particles gain nothing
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
    for _ in range(pop["n_particles"]):
        m = pr.lognormvariate(mu, pop["mass_sigma"])
        c = pop["c_rich"] if pr.random() < pop["rich_share"] else pop["c_poor"]
        M.append(m)
        C.append(c * m)
        N.append(1)
    pop_share = 100.0 * sum(C) / sum(M)
    c_mean = sum(C) / sum(M)
    ag = sc["aggregation"]
    rng = st["dynamics"]
    for r in range(ag["steps"]):
        hook = corrupt_round if (corrupt_round is not None and r == 0) else None
        run_round(M, C, N, beta, g, c_mean, ag["k"], ag["pairs_per_step"], rng, hook)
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
                "commit": core.git_commit(), "scenario": str(path),
                "synthetic": "true"}
        core.write_csv(out, rows, meta)
        print(f"wrote {out}")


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
    return ok


def main(argv):
    args = argv[1:]
    out = None
    if "--out" in args:
        i = args.index("--out")
        out = args[i + 1]
        del args[i:i + 2]
    do_test = "--self-test" in args
    args = [a for a in args if a != "--self-test"]
    path = Path(args[0]) if args else HERE / "scenario.json"
    sc = json.loads(path.read_text(encoding="utf-8"))
    if do_test:
        return 0 if selftest(sc) else 1
    main_run(sc, path, out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
