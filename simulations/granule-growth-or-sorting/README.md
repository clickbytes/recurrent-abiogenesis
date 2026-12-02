# granule-growth-or-sorting

**Every number in this model, in its inputs and in its output, is synthetic.** None is read from a source and none describes a real glacier.

## Question

Large cryoconite granules are reported to hold a larger share of carbon than small ones (Q-050; the report is secondary and not compared with its source). Aggregation alone does not enrich. Can the means of size fractions tell apart (B) aggregation that favours carbon-rich particles from (C) carbon added inside growing granules? And which observation would?

## How to run

From the repository root, standard library only, Python 3:

```sh
python simulations/granule-growth-or-sorting/run.py --self-test
python simulations/granule-growth-or-sorting/run.py
python simulations/granule-growth-or-sorting/run.py [scenario.json] [--out results.csv]
```

Seed 20261202 and all sizes are in `scenario.json`. The default scenario has 3000 particles, 30 rounds of 180 candidate pairs, 20 replicates per grid row, 100 blind cases and 50 reference simulations per world; it ran in about 12 seconds on one core (wall clock). The shared code is `simulations/lib/core.py`. `SPEC.md` is the specification.

## Assumptions

- Four worlds from one starting population: A random aggregation, B aggregation favouring carbon-rich particles (weight exponent beta), C carbon added in growing granules (rate g), D both.
- Starting masses are lognormal; carbon share is a two-valued mixture. All placeholders.
- **Density assumption.** Diameter is d = d_ref * (m / m_ref)^(1/3), one parameter pair (d_ref = 80 micrometres at m_ref = 1, arbitrary mass unit). Every object has the same bulk density, whatever its carbon content, and none has pore space.
- **Added matter is carbon share 1.** In worlds C and D each aggregate (an object made of two or more starting particles; the number of constituents is tracked) gains carbon mass g * m per round and its mass grows by the same amount; single particles gain nothing. The added matter is treated as pure carbon, a simplification. Total mass and total carbon are checked after every round (`core.check_balance`).
- Merge probability is k * w_i * w_j / w_max^2 with w = (carbon share / mean)^beta, capped at 1; w_mean is the mean weight of the current objects, recomputed each round.
- The observer breaks objects above `fragile_min_um` into two equal halves with probability p_break, sieves them, pools each fraction, applies multiplicative lognormal noise and loses samples at random. The extra observation of Table 3 is the standard deviation of single-particle carbon share in the smallest fraction.
- Classifier: nearest neighbours (k = 7, per-dimension scaling by the reference library, missing entries skipped), answering unresolved below a majority of 0.5. The reference library seed is the run seed plus one.
- The target in `scenario.json` has status `synthetic`; it is a placeholder.

## Expected output (default scenario; all numbers synthetic)

```
granule-growth-or-sorting: ALL NUMBERS BELOW ARE SYNTHETIC
seed=20261202  n_particles=3000  steps=30

Table 1. Reproduction: carbon share of largest / smallest fraction (SYNTHETIC)
  replicates per row: 20; range is 5-95 percent of replicates
  world param     value   pop %C  ratio mean            5-95%  valid
  B     beta     0.0000    1.459       0.982    0.737 -  1.306     18
  B     beta     0.2500    1.462       1.461    1.167 -  1.890     19
  B     beta     0.5000    1.456       1.864    1.545 -  2.225     17
  B     beta     1.0000    1.471       1.990    1.683 -  2.458     19
  B     beta     1.5000    1.466       2.177    1.583 -  3.025      5
  C     g        0.0000    1.464       1.085    0.828 -  1.380     18
  C     g        0.0002    1.458       1.168    0.789 -  1.487     19
  C     g        0.0005    1.462       1.476    1.159 -  1.966     19
  C     g        0.0008    1.466       1.637    1.330 -  2.058     19
  C     g        0.0010    1.463       1.681    1.321 -  2.251     19
  target ratio [status: synthetic]: 3.00 (range 2.00 - 4.00)

Table 2. Blind test on fraction means alone (SYNTHETIC)
  true \ answer            A           B           C           D  unresolved
  A                       20           2           0           0           3
  B                        0          26           0           1           0
  C                        0           0          15           3           1
  D                        0           5           1          23           0
  n=100  correct=84  wrong=12  unresolved=4
  B and C cases unresolved or wrong: 5 of 46 (10.9 percent)

Table 3. Blind test, means plus spread of single small particles (SYNTHETIC)
  true \ answer            A           B           C           D  unresolved
  A                       25           0           0           0           0
  B                        0          27           0           0           0
  C                        0           0          18           0           1
  D                        0           4           0          25           0
  n=100  correct=95  wrong=4  unresolved=1
  B and C cases unresolved or wrong: 1 of 46 (2.2 percent)
```

Table 1 grid, changed from the first run only so that it spans the response: beta 2.0 gave no valid ratio (the largest fraction was empty) and was replaced by 0.25, where the response is rising; the g grid is unchanged.

## First run, under the specification as first written (superseded)

Two defects of the specification, production added to every object alike (so it could not make large objects richer than small ones) and normalisation of the merge probability by the largest weight (so world B barely aggregated), were found at review after this run was seen. Output of that run, verbatim:

```
granule-growth-or-sorting: ALL NUMBERS BELOW ARE SYNTHETIC
seed=20261202  n_particles=3000  steps=30

Table 1. Reproduction: carbon share of largest / smallest fraction (SYNTHETIC)
  replicates per row: 20; range is 5-95 percent of replicates
  world param     value   pop %C  ratio mean            5-95%  valid
  B     beta     0.0000    1.459       0.982    0.737 -  1.306     18
  B     beta     0.5000    1.456    no valid
  B     beta     1.0000    1.471    no valid
  B     beta     1.5000    1.466    no valid
  B     beta     2.0000    1.454    no valid
  C     g        0.0000    1.464       1.085    0.828 -  1.380     18
  C     g        0.0002    1.458       1.006    0.693 -  1.218     19
  C     g        0.0005    1.462       1.059    0.867 -  1.334     19
  C     g        0.0008    1.466       1.033    0.812 -  1.304     19
  C     g        0.0010    1.463       0.986    0.842 -  1.145     19
  target ratio [status: synthetic]: 3.00 (range 2.00 - 4.00)

Table 2. Blind test on fraction means alone (SYNTHETIC)
  true \ answer            A           B           C           D  unresolved
  A                       17           8           0           0           0
  B                        6          21           0           0           0
  C                        0           0           4          14           1
  D                        0           0           7          18           4
  n=100  correct=60  wrong=35  unresolved=5
  B and C cases unresolved or wrong: 21 of 46 (45.7 percent)

Table 3. Blind test, means plus spread of single small particles (SYNTHETIC)
  true \ answer            A           B           C           D  unresolved
  A                       17           8           0           0           0
  B                        4          21           0           0           2
  C                        0           0           4          13           2
  D                        0           1           8          14           6
  n=100  correct=56  wrong=34  unresolved=10
  B and C cases unresolved or wrong: 21 of 46 (45.7 percent)
```

`--self-test` checks S1 to S4 of SPEC and exits 1 on any failure.

## Expectations, written 2 December 2026 before anything was run

- E1. In world A the carbon share of every fraction equals that of the starting population, within sampling noise.
- E2. Worlds B and C can each reproduce a larger carbon share in the largest fraction; B only if the starting population is heterogeneous in carbon.
- E3. On fraction means alone, more than a third of the B and C cases come out unresolved or wrong.
- E4. Adding the spread of carbon between single small particles separates B from C clearly better than means alone.

## What would be needed to apply this to nature

- The per-fraction carbon values of the source, read from it with a reading level, to replace the synthetic target.
- Measured carbon share of single particles or small subsamples in the smallest fraction, to test whether the spread is observable at all.
- Independent evidence of the size, density and carbon content of the particles before aggregation, and of whether the sieve breaks granules.
- Any measurement of carbon added to granules over time, or of which particles stick together, so that beta and g are not free parameters.

None of this is in the repository yet; the model by itself says nothing about real glaciers.
