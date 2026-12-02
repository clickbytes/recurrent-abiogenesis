# Specification: `granule-growth-or-sorting` (Q-050)

Written by the coordinating assistant in version 5.190, on 2 December 2026, before any code. The implementation follows it; a change is made here first. The expectations are those of Q-050 (E1 to E4) and are repeated at the end so that the model directory carries them.

## Question
Large cryoconite granules are reported to hold a larger share of carbon than small ones. Aggregation alone does not enrich. Can the reported means of size fractions tell apart (B) aggregation that favours carbon-rich particles from (C) carbon added inside growing granules? And which observation would?

## Files
`run.py`, `scenario.json`, `README.md` (written last, from the actual output), all in this directory. Imports `core` from `simulations/lib` (see `simulations/lib/SPEC.md`). Standard library only. The default scenario must finish in under two minutes on one core.

CLI: `python simulations/granule-growth-or-sorting/run.py [scenario.json] [--self-test] [--out results.csv]`. Without `--out` it prints the tables only. With `--out` it also writes every row through `core.write_csv`.

## Model (every input a parameter in `scenario.json`; all defaults synthetic and labelled so)
- **Starting population.** `n_particles` particles. Mass `m` lognormal (`mass_median`, `mass_sigma`), arbitrary mass unit. Carbon share `c`: a mixture, with share `rich_share` of particles at `c_rich` and the rest at `c_poor` (the whole population's mass-weighted mean is reported). `c_rich == c_poor` makes the population homogeneous. Carbon mass of a particle `= c * m`. Drawn from the `params` stream.
- **Diameter.** `d = d_ref * (m / m_ref) ** (1/3)`, in µm. The density assumption is the single parameter pair `(d_ref, m_ref)`, stated in the README.
- **Aggregation**, `steps` rounds, `dynamics` stream. In each round, `pairs_per_step` candidate pairs `(i, j)` are drawn uniformly; they merge with probability `k * w_i * w_j / w_max**2`, with weight `w = (c / c_mean) ** beta`. Mass and carbon mass add. `beta = 0` in worlds A and C, `beta > 0` in B and D.
- **Production.** In worlds C and D, after every round each **aggregate**, an object made of two or more starting particles, gains carbon mass `g * m` (mass grows by the same amount; the added matter is carbon-rich organic matter of carbon share 1, a stated simplification). Single particles gain nothing. The carbon added is accumulated as `produced_carbon`. ~~each object gains carbon mass `g * m`~~ — corrected in version 5.190 after the first run had been seen, 2 December 2026: added to every object alike, production shifts every object's carbon share by the same amount whatever its size, so world C could not make large granules richer at any `g`, ratio about 1 in the first run. That is a defect of the specification, not a property of growth: the organisms that make organic matter in cryoconite live in granules, not on bare mineral particles, and an aggregate's production accumulates with the time since it formed.
- **Merging weight, corrected at the same time.** ~~`k * w_i * w_j / w_max**2`~~ → `min(1, k * w_i * w_j / w_mean**2)`, with `w_mean` the mean weight of the current objects. Normalised by the largest weight, nearly every pair had a negligible chance in world B and aggregation almost stopped, so the largest fraction was empty at every `beta ≥ 0.5` in the first run.
- **Balance**, checked with `core.check_balance` after every round: total mass and total carbon before the round plus the produced amounts equal those after. A failure stops the run with the quantity named.
- **Observer**, `observer` stream. At sampling, each object larger than `fragile_min_um` breaks into two equal halves with probability `p_break` (the sieve breaks fragile granules). It is then sieved with `core.sieve` at `sieve_edges_um`. Each fraction is pooled with `core.pool`, giving a carbon share in percent = 100 × carbon / mass. Multiplicative measurement noise, lognormal with `noise_cv`, and `core.drop` with `p_missing`. A missing fraction stays `None`.

## Worlds
A: `beta = 0, g = 0`. B: `beta > 0, g = 0`. C: `beta = 0, g > 0`. D: both. In the blind test `beta` and `g` are drawn from the prior ranges in `scenario.json` from the `params` stream.

## Outputs (printed tables, deterministic for the default seed)
1. **Reproduction.** For a grid over `beta` (world B) and over `g` (world C), the ratio of the carbon share of the largest fraction to that of the smallest, mean and 5–95 percent range over `replicates`. Next to it the target ratio from `scenario.json` (`target`, with field `status`: `"synthetic"` until the coordinator replaces it with values read from the source; the table prints the status).
2. **Blind test**, `core.blind_test` over worlds A to D, `n_blind` cases. Classifier: nearest neighbours against a reference library of `n_reference` simulations per world made with a different seed. The observation is the vector of fraction carbon shares, with missing entries skipped in the distance. Answer the majority world among `k` neighbours if its share is at least `min_majority`, else `"unresolved"`. Print the confusion matrix, correct, wrong and unresolved.
3. **Blind test with a richer observer**: the same, with the observation extended by the standard deviation of carbon share between single particles of the smallest fraction. This tests E4.

## Self-test (`--self-test`), each check printed with PASS or FAIL, exit 1 on any FAIL
- S1. Homogeneous population, world A, no noise, no breakage: every fraction's carbon share equals the population's to 1e-9 relative.
- S2. Heterogeneous population, world A, no noise: every fraction within 3 standard errors of the population share, the errors estimated over replicates.
- S3. A deliberately corrupted round (carbon of one object changed after merging) makes `check_balance` raise with `carbon` in its message.
- S4. Same seed gives identical output; changing only `noise_cv` leaves the simulated state (before the observer) identical.

## Expectations, written 2 December 2026 before anything was run
- E1. In world A the carbon share of every fraction equals that of the starting population, within sampling noise.
- E2. Worlds B and C can each reproduce a larger carbon share in the largest fraction; B only if the starting population is heterogeneous in carbon.
- E3. On fraction means alone, more than a third of the B and C cases come out unresolved or wrong.
- E4. Adding the spread of carbon between single small particles separates B from C clearly better than means alone.
