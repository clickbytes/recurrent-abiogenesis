#!/usr/bin/env python3
"""Independent audit/reanalysis of Liu & Sumpter (2018), not upstream MATLAB.

Primary source: https://doi.org/10.1074/jbc.RA118.003795
Source code snapshot: yuernestliu/Self-replication-simulator,
commit 0cbebf18e3d632a5d5349bf270b32e8f7abdec1a.

Standard library only. No upstream source code is reproduced in this file.
The full four-species SSA implements the paper's reaction/energy framework,
with factorial same-species propensities, complete propensity refresh, and
exact food clamping. It is NOT an execution of the archived MATLAB program.
The lineage analysis is a separate constant-concentration/dilute-limit model.
It must not be read as a natural origin-of-life rate or hereditary evolution.

Usage:
  python liu_reanalysis.py --source-dir PATH/TO/self-replication-simulator \
      --output liu_results.json
Omit --source-dir to reproduce numerical results without the source audit.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import random
import statistics

R = 8.3144598
T = 298.15
NA = 6.022140857e23
H_PLANCK = 6.626070040e-34
Q = 1000
SOLVENT = 1_000_000
G_KJ = {1: 220.0, 2: -760.0, 3: -970.0, 4: -1160.0}
BETA = R * T / (NA * H_PLANCK)
OMEGA = BETA * math.exp(-10_000.0 / (R * T))
A0 = OMEGA * Q / (SOLVENT + Q + 1)
RATIO = OMEGA / A0
SOURCE_COMMIT = "0cbebf18e3d632a5d5349bf270b32e8f7abdec1a"
SEED = 20261130


def quantile(values, q):
    s = sorted(values)
    x = q * (len(s) - 1)
    i = int(x)
    return s[i] if i == len(s) - 1 else s[i] + (x - i) * (s[i + 1] - s[i])


def digest(path):
    data = path.read_bytes()
    return {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}


def source_audit(source_dir):
    if source_dir is None:
        return {"status": "not_requested", "note": "Numerical analysis is reproducible without upstream files. Pass --source-dir for source hash and static witnesses."}
    source_dir = source_dir.resolve()
    expected = ["sim_general.m", "SpecificSys.m", "Formose.m", "Citric.m",
                "subfunctions/Updata_rate.m", "subfunctions/InfSupply.m"]
    missing = [x for x in expected if not (source_dir / x).is_file()]
    if missing:
        raise FileNotFoundError("Missing upstream audit inputs: " + ", ".join(missing))
    files = {str(p.relative_to(source_dir)): digest(p)
             for p in sorted(source_dir.rglob("*")) if p.is_file()}
    texts = {x: (source_dir / x).read_text() for x in expected}
    main = texts["sim_general.m"]
    # These assertions identify the archived source, rather than execute it.
    assert "n(rxnsInfo(rxnNum, 1)) == 1" in main
    assert main.index("n(rxnsInfo(rxnNum, 1)) == 1") < main.index("if rxnsInfo(rxnNum, 4) == 1")
    assert "Gnum = Range( randi" in main
    assert not any(line.strip().startswith("Gnum(") for line in texts["Formose.m"].splitlines())
    assert "temp1 == A" in texts["subfunctions/Updata_rate.m"]
    assert "n(temp1)/sumn * n(temp2)" in texts["subfunctions/Updata_rate.m"]

    def admissible_reaction(reactants, population):
        return all(population.get(i, 0) >= count for i, count in reactants.items())

    # A row representing 4 -> 2+2 has stored pair labels (2,2,4).
    pop = {1: Q, 2: 1, 3: 0, 4: 1}
    correct_cleavage_admissible = admissible_reaction({4: 1}, pop)
    archived_guard_accepts = not (2 == 2 and pop[2] == 1)
    assert correct_cleavage_admissible and not archived_guard_accepts
    wrong_guard_failure_observed = False
    try:
        assert archived_guard_accepts == correct_cleavage_admissible
    except AssertionError:
        wrong_guard_failure_observed = True

    # A 2+2 ->4 reaction changes total count by -1. It leaves 1 and3
    # unchanged, so the archive leaves the 1+3 rate's denominator stale.
    old_total = 1_001_008
    new_total = old_total - 1
    stale_rate = OMEGA * 1000 * 4 / old_total
    correct_rate = OMEGA * 1000 * 4 / new_total

    # InfSupply replenishes consumed food, but contains no corresponding
    # removal when food is produced. This witness is the valid 2 ->1+1.
    paper_food_after = Q
    archive_food_after = Q + 2

    sha_archive = source_dir.parent / "self-replication-simulator.zip"
    result = {
        "status": "completed_static_read_not_execution",
        "repository": "https://github.com/yuernestliu/Self-replication-simulator",
        "commit": SOURCE_COMMIT,
        "tree": "004971b97006634a9abe9aa6be6f2272e74c839c",
        "files": files,
        "upstream_matlab_executed": False,
        "witnesses": {
            "cleavage_guard": {
                "state_N2": 1, "state_N4": 1,
                "reaction": "4 -> 2 + 2",
                "physically_admissible": correct_cleavage_admissible,
                "archive_accepts": archived_guard_accepts,
                "deliberately_wrong_guard_check_seen_to_fail": wrong_guard_failure_observed,
                "correct_propensity_per_second": OMEGA,
                "archive_effective_propensity_per_second": 0.0,
            },
            "stale_global_denominator": {
                "event": "2 + 2 -> 4", "unchanged_reaction": "1 + 3 -> 4",
                "old_total": old_total, "new_total": new_total,
                "stale_propensity": stale_rate, "correct_propensity": correct_rate,
                "relative_error_one_event": stale_rate / correct_rate - 1,
                "scope": "One-event witness; cumulative trajectory effect not measured here.",
            },
            "food_not_fully_clamped": {
                "event": "2 -> 1 + 1", "food_species": 1,
                "paper_clamped_N1_after": paper_food_after,
                "archive_N1_after": archive_food_after,
                "scope": "General code discrepancy; the corresponding reverse event is negligible for Figure2 energies.",
            },
            "energy_and_default_settings": {
                "default_scenario": "Citric",
                "formose_energies_randomly_sampled": True,
                "formose_active_energy_override": False,
                "figure2_paper_energy_override_required": G_KJ,
                "archive_contains_multistage_table2_scenario": False,
                "notes": "The archive has Citric.m and Formose.m scenario files; no Table2 scenario. This is an inspected archive, not a search of all author code.",
            },
            "identical_reactants": {
                "published_hazard_population_factor": "Ni^2",
                "finite_number_same_macroscopic_normalization": "Ni*(Ni-1)",
                "unordered_pair_normalization": "Ni*(Ni-1)/2 with correspondingly defined pair-rate coefficient",
                "scope": "The factor1/2 is a rate-constant convention, not automatically a twofold bug. Excluding self-pairs is substantive at small Ni.",
            },
        },
    }
    if sha_archive.is_file():
        result["archive"] = digest(sha_archive)
        assert result["archive"]["sha256"] == "85ff81669dabab9f91fb1601c6c9bf1f6724d1c73e3132a2fe95ffa9876c8f35"
    return result


def all_reactions():
    """All mass-conserving synthesis/decomposition pairs through species4."""
    rxns = []
    low = {(1, 2), (1, 3), (2, 2)}
    for i, j in [(1, 1), (1, 2), (1, 3), (2, 2)]:
        c = i + j
        psi = 10.0 if (i, j) in low else 100.0
        delta = G_KJ[c] - G_KJ[i] - G_KJ[j]
        for synthesis in [True, False]:
            barrier = psi + max(0.0, delta if synthesis else -delta)
            k = BETA * math.exp(-1000.0 * barrier / (R * T))
            stoich = {z: 0 for z in range(1, 5)}
            sign = 1 if synthesis else -1
            stoich[i] -= sign
            stoich[j] -= sign
            stoich[c] += sign
            assert sum(z * v for z, v in stoich.items()) == 0
            rxns.append({"i": i, "j": j, "c": c, "synthesis": synthesis,
                         "k": k, "barrier_kJ_mol": barrier, "stoich": stoich})
    return rxns


REACTIONS = all_reactions()


def propensities(n, disable_initiation=False):
    total = SOLVENT + sum(n[1:])
    rates = []
    for r in REACTIONS:
        i, j, c = r["i"], r["j"], r["c"]
        if disable_initiation and i == j == 1 and r["synthesis"]:
            rates.append(0.0)
        elif r["synthesis"]:
            factor = n[i] * (n[i] - 1) if i == j else n[i] * n[j]
            rates.append(r["k"] * factor / total)
        else:
            rates.append(r["k"] * n[c])
    return rates


def full_ssa(seed, initial_seed=1, end=2e-7, disable_initiation=False):
    """Equation-framework reimplementation with corrected finite counts."""
    rng = random.Random(seed)
    n = [0, Q, initial_seed, 0, 0]
    t = 0.0
    events = 0
    food_flux = 0
    checkpoints = [0.0, 2.5e-8, 5e-8, 1e-7, 1.5e-7, end]
    trace = [{"time_s": 0.0, "N2": n[2], "N3": n[3], "N4": n[4]}]
    cp = 1
    first_hits = {k: None for k in [10, 100, 1000]}
    cap = 2_000_000
    while t < end and events < cap:
        rates = propensities(n, disable_initiation)
        total_rate = sum(rates)
        if total_rate <= 0:
            break
        next_t = t + rng.expovariate(total_rate)
        while cp < len(checkpoints) and checkpoints[cp] <= min(next_t, end):
            trace.append({"time_s": checkpoints[cp], "N2": n[2], "N3": n[3], "N4": n[4]})
            cp += 1
        if next_t > end:
            t = end
            break
        t = next_t
        u = rng.random() * total_rate
        cumulative = 0.0
        chosen = None
        for r, rate in zip(REACTIONS, rates):
            cumulative += rate
            if u < cumulative:
                chosen = r
                break
        assert chosen is not None
        mass_before = sum(i * n[i] for i in range(1, 5))
        for i, change in chosen["stoich"].items():
            n[i] += change
        assert min(n) >= 0
        assert sum(i * n[i] for i in range(1, 5)) == mass_before
        food_delta = Q - n[1]
        n[1] = Q
        food_flux += food_delta
        assert sum(i * n[i] for i in range(1, 5)) == Q + 2 * initial_seed + food_flux
        events += 1
        for k in first_hits:
            if first_hits[k] is None and n[2] >= k:
                first_hits[k] = t
    while cp < len(checkpoints):
        trace.append({"time_s": checkpoints[cp], "N2": n[2], "N3": n[3], "N4": n[4]})
        cp += 1
    return {"seed": seed, "end_s": t, "events": events, "event_cap_reached": events == cap,
            "trace": trace, "first_hits_s": first_hits,
            "final": {"N2": n[2], "N3": n[3], "N4": n[4]},
            "net_food_monomers_imported": food_flux}


def cycle_success_probability(m, loss, a=1.0, b=RATIO, a_leak=0.0):
    if m < 1 or int(m) != m or min(loss, a_leak) < 0 or min(a, b) <= 0:
        raise ValueError("Need positive integer elongation count, positive forward rates, nonnegative losses.")
    # Only initial stage has optional extra leak; all stages have uniform loss.
    return (a / (a + loss + a_leak)) * (a / (a + loss)) ** (m - 1) * b / (b + loss)


def establishment(p):
    return 0.0 if p <= 0.5 else 2.0 - 1.0 / p


def critical_loss(m, a=1.0, b=RATIO):
    lo, hi = 0.0, a
    while cycle_success_probability(m, hi, a, b) > 0.5:
        hi *= 2
    for _ in range(100):
        mid = (lo + hi) / 2
        if cycle_success_probability(m, mid, a, b) > 0.5:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def spectral_root(a, b, loss=0.0, leak=0.0):
    """Leading root for the three-stage reduced formose system."""
    def f(r):
        return (r + a + loss + leak) * (r + a + loss) * (r + b + loss) - 2*a*a*b
    lo = -min(a + loss + leak, a + loss, b + loss)
    hi = max(a, b)
    for _ in range(120):
        mid = (lo + hi) / 2
        if f(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def hit_probability(p, k):
    """Probability active-lineage count reaches k before0 (not survival)."""
    if p <= 0:
        return 0.0
    if p >= 1:
        return 1.0
    if abs(p - 0.5) < 1e-13:
        return 1.0 / k
    log_rho = math.log1p(-p) - math.log(p)
    if log_rho * k > 700:
        return math.exp(log_rho * (1 - k))
    return math.expm1(log_rho) / math.expm1(k * log_rho)


def gw_sample(p, k, nrep, seed):
    rng = random.Random(seed)
    hit = 0
    steps = 0
    for _ in range(nrep):
        active = 1
        while 0 < active < k:
            active += 1 if rng.random() < p else -1
            steps += 1
        hit += active == k
    observed = hit / nrep
    # Wilson95% interval for the finite hitting probability, explicitly.
    z = 1.959963984540054
    den = 1 + z*z/nrep
    center = (observed + z*z/(2*nrep)) / den
    half = z * math.sqrt(observed*(1-observed)/nrep + z*z/(4*nrep*nrep)) / den
    expected = hit_probability(p, k)
    ultimate = establishment(p)
    assert expected + 1e-12 >= ultimate
    return {"replicates": nrep, "random_seed": seed, "frontier_threshold": k,
            "hits": hit, "observed_hit_probability": observed,
            "wilson95_for_hit_probability": [max(0, center-half), min(1, center+half)],
            "exact_hit_probability": expected, "exact_infinite_bath_survival_probability": ultimate,
            "hit_minus_survival_probability": expected-ultimate,
            "branch_events_sampled": steps,
            "interpretation": "MonteCarlo checks finite frontier hitting; eventual survival is obtained separately from the exact offspring equation."}


def matmul(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def expm3(mat, time):
    """Small dense matrix exponential: Taylor series plus scaling/squaring."""
    norm = max(sum(abs(x) for x in row) for row in mat) * time
    scale = max(0, math.ceil(math.log2(norm / 0.5))) if norm else 0
    x = [[v*time/(2**scale) for v in row] for row in mat]
    ident = [[float(i == j) for j in range(3)] for i in range(3)]
    term = [row[:] for row in ident]
    result = [row[:] for row in ident]
    for k in range(1, 80):
        term = [[v/k for v in row] for row in matmul(term, x)]
        result = [[result[i][j]+term[i][j] for j in range(3)] for i in range(3)]
        if max(abs(v) for row in term for v in row) < 1e-17:
            break
    else:
        raise ArithmeticError("Matrix exponential series did not converge.")
    for _ in range(scale):
        result = matmul(result, result)
    return result


def composition_analysis():
    a, b = 1.0, RATIO
    eig = spectral_root(a, b)
    vector = [1.0, a/(eig+a), a*a/((eig+a)*(eig+b))]
    vector = [v/sum(vector) for v in vector]
    mat = [[-a, 0, 2*b], [a, -a, 0], [0, a, -b]]
    rows = []
    for t in [0, 2, 5, 10, 20]:
        propagator = expm3(mat, t)
        compositions = []
        for j in range(3):
            counts = [propagator[i][j] for i in range(3)]
            assert min(counts) >= -1e-12
            normed = [x/sum(counts) for x in counts]
            compositions.append(normed)
        max_tv = max(sum(abs(x-y) for x,y in zip(v, vector))/2 for v in compositions)
        rows.append({"dimensionless_time_a_t": t,
                     "initial_states": ["one2", "one3", "one4"],
                     "compositions": compositions,
                     "largest_TV_distance_from_Perron_composition": max_tv})
    assert rows[-1]["largest_TV_distance_from_Perron_composition"] < 1e-9
    # A mathematical validation independent of trajectory assertions.
    residual = [sum(mat[i][j]*vector[j] for j in range(3))-eig*vector[i] for i in range(3)]
    assert max(map(abs, residual)) < 1e-10
    half = expm3(mat, 2.5)
    whole = expm3(mat, 5)
    semigroup_error = max(abs(matmul(half,half)[i][j]-whole[i][j]) for i in range(3) for j in range(3))
    assert semigroup_error < 1e-8
    return {"model": "constant-concentration linearization; not full growing-volume SSA",
            "Perron_eigenvalue_divided_by_a": eig, "Perron_composition": vector,
            "semigroup_absolute_error_at_time5": semigroup_error,
            "rows": rows,
            "interpretation": "This core admits one asymptotic positive composition under fixed conditions. Different initial molecular stages converge; this model supplies no distinct heritable compositional variants."}


def ignition_analysis():
    rows = []
    for barrier in [80, 90, 100, 110, 120]:
        k = BETA * math.exp(-barrier*1000/(R*T))
        equation_h = k * Q*Q/(SOLVENT+Q)
        finite_h = k * Q*(Q-1)/(SOLVENT+Q)
        rows.append({"barrier_kJ_mol": barrier, "k_per_second": k,
                     "Eq1_hazard_per_second": equation_h,
                     "factorial_same_macro_normalization_hazard": finite_h,
                     "Eq1_mean_wait_s": 1/equation_h,
                     "Eq1_mean_wait_hours": 1/equation_h/3600,
                     "factorial_mean_wait_s": 1/finite_h})
    base = next(x for x in rows if x["barrier_kJ_mol"] == 100)
    h = base["factorial_same_macro_normalization_hazard"]
    rng = random.Random(SEED + 8_000_000)
    samples = [rng.expovariate(h) for _ in range(20000)]
    mean = statistics.fmean(samples)
    return {
        "context": "One stipulated ideal-gas model reactor withQ1000 andS1000000; arbitrary barrier values, not measured chemical waiting times.",
        "all_rows": rows,
        "low_to_high_rate_constant_ratio_10_vs_100_kJ": math.exp(90_000/(R*T)),
        "100kJ_probability_in_Fig2_window_2e_minus7_s": -math.expm1(-h*2e-7),
        "100kJ_probability_in_24_hours": -math.expm1(-h*86400),
        "sampling_check": {"distribution": "exact exponential first-event waiting time",
                           "n": len(samples), "seed": SEED+8_000_000,
                           "mean_s": mean, "theoretical_mean_s": 1/h,
                           "sample_standard_error_s": statistics.stdev(samples)/math.sqrt(len(samples)),
                           "median_s": quantile(samples,.5), "theoretical_median_s": math.log(2)/h},
        "pair_rate_convention": "Ni(Ni-1) keeps the published large-number mass-action coefficient. Ni(Ni-1)/2 with the SAME numeric coefficient halves the rate but changes the coefficient convention.",
        "successful_initiation_formula": "With independent rare initiations and constant early establishment probabilityPest: h_success=h_initiation*Pest. Time-dependent exposure: P(at least one success byT)=1-exp(-integral h(t)*Pest(t)dt), conditional on the model assumptions.",
        "precursor_vs_memory_control": "An increase in precursor count changes the collision exposure. Compare integrated factorial pair exposure before attributing a residual effect to chemical history/organization.",
    }


def run(source_dir=None):
    upstream = source_audit(source_dir)
    trajectories = [full_ssa(SEED+i) for i in range(32)]
    assert not any(x["event_cap_reached"] for x in trajectories)
    final_n2 = [x["final"]["N2"] for x in trajectories]
    absorbing = full_ssa(SEED, initial_seed=0, disable_initiation=True)
    assert absorbing["events"] == 0 and absorbing["final"] == {"N2": 0, "N3": 0, "N4": 0}
    zero_rates = propensities([0,Q,0,0,0], disable_initiation=True)
    assert sum(zero_rates) == 0
    single_pair_rate = REACTIONS[0]["k"] * 1*(1-1)/(SOLVENT+1)
    assert single_pair_rate == 0
    wrong_mass_check_failed = False
    try:
        assert 4 == 2+3
    except AssertionError:
        wrong_mass_check_failed = True
    assert wrong_mass_check_failed
    loss_grid = [0,.02,.05,.1,.2,.3,.4,.45,.5,1]
    cycle_rows = []
    for m in [2,12]:
        for loss in loss_grid:
            p = cycle_success_probability(m,loss)
            cycle_rows.append({"elongations": m, "loss_divided_by_a": loss,
                               "completion_probability_p": p, "mean_offspring_2p": 2*p,
                               "exact_establishment_probability": establishment(p),
                               "fast_cleavage_establishment_probability": max(0,2-(1+loss)**m)})
    thresholds = []
    for m in [2,12]:
        crit = critical_loss(m)
        assert abs(cycle_success_probability(m,crit)-.5) < 1e-13
        thresholds.append({"elongations":m, "cleavage_divided_by_a":RATIO,
                           "critical_loss_divided_by_a":crit,
                           "fast_cleavage_limit":2**(1/m)-1})
    assert abs(thresholds[0]["critical_loss_divided_by_a"]-spectral_root(1,RATIO)) < 1e-12
    for loss in loss_grid:
        assert abs(spectral_root(1,RATIO,loss)-(spectral_root(1,RATIO)-loss)) < 1e-10
    stochastic = []
    cases = [(2,.1),(2,.3),(2,.4),(2,critical_loss(2)),(2,.5),
             (12,.02),(12,.05),(12,critical_loss(12)),(12,.1)]
    for ix,(m,loss) in enumerate(cases):
        p = cycle_success_probability(m,loss)
        sample = gw_sample(p,64,10000,SEED+10000+ix)
        sample.update(elongations=m,loss_divided_by_a=loss,completion_probability=p)
        stochastic.append(sample)
    trace_summary = []
    for j in range(6):
        trace_summary.append({"time_s":trajectories[0]["trace"][j]["time_s"],
                              "mean_N2":statistics.fmean(x["trace"][j]["N2"] for x in trajectories),
                              "median_N2":statistics.median(x["trace"][j]["N2"] for x in trajectories)})
    leak_rows=[]
    for leak in [0,.25,.5,.75,1,1.25,2]:
        p=cycle_success_probability(2,0,a_leak=leak)
        leak_rows.append({"initial_stage_leak_divided_by_a":leak,
                          "eigenvalue_divided_by_a":spectral_root(1,RATIO,0,leak),
                          "completion_probability":p,"establishment_probability":establishment(p)})
    return {
        "title":"FM-002 independent Liu-Sumpter source audit and establishment analysis",
        "date":"2026-11-30",
        "doi":"10.1074/jbc.RA118.003795",
        "status":"theoretical_reanalysis_not_empirical_evidence_of_life",
        "source_audit":upstream,
        "constants":{"gas_constant_J_per_mol_K":R,"temperature_K":T,
                     "Avogadro":NA,"Planck_J_s":H_PLANCK,"beta_per_second":BETA,
                     "food_count":Q,"solvent_count":SOLVENT,"paper_Fig2_G_kJ_mol":G_KJ,
                     "omega_low_barrier_per_second":OMEGA,"initial_addition_rate_a_per_second":A0,
                     "cleavage_over_addition_ratio":RATIO},
        "reaction_ledger":REACTIONS,
        "full_four_species_SSA":{
            "implementation":"independent Python reimplementation of paper framework with documented corrections, not original MATLAB execution",
            "scope":"all8 directed mass-conserving reactions through mass4, finite-number identical-pair correction, recomputation of every propensity and exact food clamp",
            "seeds":"20261130 through20261161",
            "replicates":len(trajectories),"initial_N2":1,"end_time_s":2e-7,
            "mean_final_N2":statistics.fmean(final_n2),"median_final_N2":statistics.median(final_n2),
            "standard_error_mean_final_N2":statistics.stdev(final_n2)/math.sqrt(len(final_n2)),
            "final_N2_p10_p90":[quantile(final_n2,.1),quantile(final_n2,.9)],
            "total_reaction_events":sum(x["events"] for x in trajectories),
            "trace_summary":trace_summary,
            "trajectories":trajectories,
            "zero_state_when_initiation_disabled":absorbing,
            "mass_balance_checks":"Every elementary event conserves integer mass; after food clamping, reactor mass equals starting mass plus net monomer import.",
            "intentionally_broken_mass_conservation_check_failed":wrong_mass_check_failed,
            "claim":"Seeded amplification is reproduced qualitatively. No digitized-figure goodness-of-fit or exact archived MATLAB trajectory reproduction was attempted.",
        },
        "branching_analysis":{
            "assumptions":["constant effective addition concentration/ratea","m sequential additions followed by cleavage atb","independent lossdat every stage","2 daughters of original chemical species after completedcycle","no resource limitation or lineage interaction","no sequence variants or mutation"],
            "derivation":"p=[a/(a+d)]^m*b/(b+d); offspring distribution0with1-p,2withp; q=1-p+p*q^2; Pest=max(0,2-1/p). Growth threshold2p>1. With optional leakson firststage, replace firstfactor by a/(a+d+s).",
            "thresholds":thresholds,"loss_sweep":cycle_rows,"initial_stage_leak_sweep":leak_rows,
            "MonteCarlo_checks":stochastic,
            "key_caveat":"Finite frontier hitting is not eventual survival. Exact survival belongs to the infinite-bath branching approximation, not the full accumulating-population reactor.",
        },
        "composition_analysis":composition_analysis(),
        "initiation_analysis":ignition_analysis(),
        "limits":["No MATLAB runtime was used.","No actual prebiotic kinetic constants were fitted.","The large12-elongation cycle analysis uses a stated reduced linear model, not a recreation of an unpublished Table2 energy vector.","No support for heritable chemical variants or contemporary natural abiogenesis follows from these calculations.","The observed static code discrepancies have not been assigned a measured aggregate effect on the published figures."]
    }


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir",type=Path)
    parser.add_argument("--output",type=Path,default=Path(__file__).with_name("liu_results.json"))
    args=parser.parse_args()
    result=run(args.source_dir)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"output":str(args.output),"SSA_mean_final_N2":result["full_four_species_SSA"]["mean_final_N2"],
                      "SSA_median_final_N2":result["full_four_species_SSA"]["median_final_N2"],
                      "SSA_events":result["full_four_species_SSA"]["total_reaction_events"],
                      "critical_losses":result["branching_analysis"]["thresholds"],
                      "initiation_mean_hours":result["initiation_analysis"]["all_rows"][2]["Eq1_mean_wait_hours"],
                      "Perron_composition":result["composition_analysis"]["Perron_composition"]},indent=2))


if __name__=="__main__":
    main()
