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
- Merge probability is min(1, k * w_i * w_j / w_mean^2) with w = (carbon share / mean)^beta; w_mean is the mean weight of the current objects, recomputed each round.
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

## Comparison with the published ranges (`--published`, version 5.192)

```sh
python simulations/granule-growth-or-sorting/run.py --published
```

The ranges are those found in the full text of Uetake et al. (2016), over five sites: 0.81 to 1.19 percent total carbon in granules of 30 to 100 µm and 2.10 to 4.54 percent in granules of 250 to 1000 µm, the model's smallest and largest fractions. The pairing by site is in the paper's Table S1, not held, so the ratio at one site lies anywhere between 2.10/1.19 = 1.76 and 4.54/0.81 = 5.60, the window used. The starting population is not fitted to the absolute levels; the comparison is on the ratio. Two choices were made after the first run was seen and are marked in `scenario.json`: the prior of `g` is extended to 0.004, and the window is used to condition the blind test. Tables P1 to P4 run on the shared starting level; table P5 draws the starting carbon level per case, lognormally with a standard deviation of 0.5 in the logarithm, so that the classifier does not know it. The expectations H1 to H8 are in `questions/Q-050.md`, written before the runs that they concern. About 25 seconds on one core. All numbers are synthetic.

### Expected output of --published

```
granule-growth-or-sorting --published: ALL NUMBERS BELOW ARE SYNTHETIC
seed=20261202  window for the ratio of the largest to the smallest fraction: 1.76 - 5.6
published ranges [ranges over five sites found in uetake2016 (full text, 2016, FEMS Microbiology Ecology); the per-site values, its Table S1, are not held]:
  30-100 um: 0.81 - 1.19 percent carbon; 250-1000 um: 2.1 - 4.54 percent; ratio of centres 3.32

Table P1. Ratio of largest to smallest fraction, extended grids (SYNTHETIC)
  replicates per row: 20
  world param     value  ratio mean  valid  in window  >= centre
  B     beta     0.5000       1.867     19         11          0
  B     beta     1.0000       2.066     19         17          0
  B     beta     1.5000       2.039      6          5          0
  C     g        0.0010       1.603     18          6          0
  C     g        0.0020       2.072     20         17          0
  C     g        0.0030       2.310     19         17          0
  C     g        0.0040       2.786     19         19          4

Table P2. Prior draws whose observed ratio falls in the window (SYNTHETIC)
  extended prior: beta [0.25, 1.5], g [0.0001, 0.004]
  world   kept (library)  tries  share %    kept (test)  tries  share %
  A                    0    300      0.0              1    300      0.3
  B                   50     98     51.0             40     75     53.3
  C                   50     76     65.8             40     88     45.5
  D                   50     87     57.5             40     77     51.9
  (tries stop at 300 per world; a world with fewer than 10 kept in the library is left out of the classifier)

Table P3a. Conditional blind test, fraction means alone (SYNTHETIC)
  worlds in the classifier: B, C, D; left out: A
  true \ answer            B           C           D  unresolved
  B                       40           0           0           0
  C                        0          40           0           0
  D                        5           0          35           0
  B and C cases unresolved or wrong: 0 of 80 (0.0 percent)

Table P3b. Conditional blind test, means plus spread of single small particles (SYNTHETIC)
  worlds in the classifier: B, C, D; left out: A
  true \ answer            B           C           D  unresolved
  B                       40           0           0           0
  C                        0          40           0           0
  D                        5           0          35           0
  B and C cases unresolved or wrong: 0 of 80 (0.0 percent)

Table P4. Mean carbon share of each fraction relative to the population's, default priors (SYNTHETIC)
  replicates per world: 30; sieve edges [30.0, 100.0, 250.0, 1000.0] um
  world       fraction 0      fraction 1      fraction 2
  A         1.015 (n=29)    0.994 (n=29)    1.005 (n=28)
  B         0.598 (n=29)    1.041 (n=30)    1.148 (n=16)
  C         1.227 (n=29)    1.782 (n=30)    1.866 (n=30)
  D         0.666 (n=29)    1.634 (n=28)    1.860 (n=20)

Table P5. Conditional blind test with the starting carbon level unknown (SYNTHETIC)
  starting shares multiplied per case by a lognormal factor, sd 0.5 in the logarithm
  kept in the library / tries: A 0/300, B 50/100, C 50/81, D 50/101
  worlds in the classifier: B, C, D; left out: A
  absolute means alone  
    true \ answer            B           C           D  unresolved
    B                       33           1           3           3
    C                        0          29           8           3
    D                        5           4          31           0
    B and C cases unresolved or wrong: 18 of 80 (22.5 percent)
  absolute means + spread
    true \ answer            B           C           D  unresolved
    B                       32           1           7           0
    C                        0          34           5           1
    D                        5           3          32           0
    B and C cases unresolved or wrong: 14 of 80 (17.5 percent)
  relative means alone  
    true \ answer            B           C           D  unresolved
    B                       28           4           0           8
    C                        8          18           7           7
    D                        2           9          24           5
    B and C cases unresolved or wrong: 34 of 80 (42.5 percent)
  relative means + spread
    true \ answer            B           C           D  unresolved
    B                       35           2           1           2
    C                        1          35           4           0
    D                        5           5          29           1
    B and C cases unresolved or wrong: 10 of 80 (12.5 percent)
```

## The result beside the expectations (coordinator, version 5.192)

Written on 2 December 2026 after the run above; the expectations were not changed. H1 to H5 were written before Tables P1 to P4 were run, H6 to H8 before Table P5.

- **H1 holds in part.** World B does not reach the centre of the window: its mean ratio stays between 1.87 and 2.07, no replicate reaches 3.32, and at `beta` 1.5 only 6 of 20 replicates have a largest fraction at all. World C **did not reach it either**: its mean ratio rises 1.60, 2.07, 2.31, 2.79 over `g` of 0.001 to 0.004 and is still rising at the top of the grid, with 4 of 19 replicates at or above 3.32. The prediction that C reaches a mean ratio of 3.3 failed.
- **H2 holds.** Of draws from the extended prior, 0 of 300 for world A fall in the window (1 of 300 in the second set), against 51, 66 and 58 percent for B, C and D.
- **H3 failed, and strongly.** Among simulations in the window, fraction means alone leave **0 of 80** B and C cases wrong or unresolved, against more than 20 percent expected. Direction: against the expectation. Table P5 shows the size of this depended on the known starting level (H6).
- **H4 cannot be read.** It asked that the spread halve a share that is zero; the spread changed nothing in Table P3.
- **H5 holds for B and fails for C.** B's smallest fraction is 0.60 of the population's carbon share, as predicted. C's is 1.23, where 0.97 to 1.03 was predicted: the 30 to 100 µm fraction holds aggregates of two or three starting particles, which grow in world C, so small objects are not left alone. In C every fraction is richer than the population (1.23, 1.78, 1.87); in B the smallest is poorer and the largest slightly richer (0.60, 1.04, 1.15); in D the smallest is poorer and the middle one richer (0.67, 1.63, 1.86).
- **H6 holds.** With the starting level unknown, means alone in absolute form leave 18 of 80, 22.5 percent, wrong or unresolved.
- **H7 holds.** In relative form, 34 of 80, 42.5 percent.
- **H8 fails as stated and holds in one form.** The spread takes the absolute form from 22.5 to 17.5 percent, not half; it takes the relative form from 42.5 to 12.5 percent, under a third of it.

~~**A reading made after these results, not predicted.** What separates B from C in this model is where the smallest fraction stands against the starting population: poorer in B (0.60), richer in C (1.23). The starting level of a real population is not given by the published ranges, but the paper's totals over all sizes are in its text: 47 g m-2 of granules holding 0.73 g m-2 of carbon at QA4, 1.55 percent, and 6.2 g m-2 holding 0.08 g m-2 at QA1, about 1.3 percent (1.2 to 1.4 given the rounding of 0.08). Every small-fraction value over the five sites is at most 1.19 percent, so at those two sites the smallest fraction is poorer than the whole, by a factor of at most 0.77 at QA4. In this model that is the side of sorting. **It is weak:** two of five sites, a bulk of the material of 30 µm and over only, a post hoc look, and a model in which the growth rule is one of several that could be written; a rule that let only larger granules grow would leave the smallest fraction near 1 in world C. It is a reason to run that variant, not a finding about glaciers.~~ **Withdrawn in version 5.194.** The comparison set the paper's small fraction against the whole of its sample, and the model's small fraction against the *starting* population. They are different things: the whole of a field sample is the final material, and wherever large granules are richer than small ones the whole lies between them, so the small fraction is below the whole in every world of this model that is not world A (Table W of `--whole`: 0.59 in sorting, 0.70 and 0.87 under the two growth rules). The published observation follows from the published ratio alone and says nothing about sorting against growth.

**What it does not show.** The model's priors and its truth are the same model, so every figure here is the best a classifier could do with that observation, not an estimate for a glacier.

## A variant: only large granules grow (`--variant-growth`, version 5.193)

```sh
python simulations/granule-growth-or-sorting/run.py --variant-growth
```

The same tables as `--published`, with one change: in worlds C and D only aggregates of 10 or more starting particles grow (`growth_min_n`, from `variant_growth_min_n` in `scenario.json`; the default of 2 is every other run). An object of 10 particles is about 180 µm across, so the 30 to 100 µm fraction is left out of growth except for rare heavy particles. The expectations V1 to V4 are in `questions/Q-050.md`, written before the run. About 20 seconds on one core. All numbers are synthetic.

### Expected output of --variant-growth

```
granule-growth-or-sorting --variant-growth: ALL NUMBERS BELOW ARE SYNTHETIC
VARIANT: only aggregates of 10 or more starting particles grow in worlds C and D
seed=20261202  window for the ratio of the largest to the smallest fraction: 1.76 - 5.6
published ranges [ranges over five sites found in uetake2016 (full text, 2016, FEMS Microbiology Ecology); the per-site values, its Table S1, are not held]:
  30-100 um: 0.81 - 1.19 percent carbon; 250-1000 um: 2.1 - 4.54 percent; ratio of centres 3.32

Table P1. Ratio of largest to smallest fraction, extended grids (SYNTHETIC)
  replicates per row: 20
  world param     value  ratio mean  valid  in window  >= centre
  B     beta     0.5000       1.867     19         11          0
  B     beta     1.0000       2.066     19         17          0
  B     beta     1.5000       2.039      6          5          0
  C     g        0.0010       1.289     18          0          0
  C     g        0.0020       1.678     20          8          0
  C     g        0.0030       2.052     19         16          0
  C     g        0.0040       2.443     19         18          1

Table P2. Prior draws whose observed ratio falls in the window (SYNTHETIC)
  extended prior: beta [0.25, 1.5], g [0.0001, 0.004]
  world   kept (library)  tries  share %    kept (test)  tries  share %
  A                    0    300      0.0              1    300      0.3
  B                   50     98     51.0             40     75     53.3
  C                   50    105     47.6             40    124     32.3
  D                   50     54     92.6             40     53     75.5
  (tries stop at 300 per world; a world with fewer than 10 kept in the library is left out of the classifier)

Table P3a. Conditional blind test, fraction means alone (SYNTHETIC)
  worlds in the classifier: B, C, D; left out: A
  true \ answer            B           C           D  unresolved
  B                       40           0           0           0
  C                        1          39           0           0
  D                        9           2          28           1
  B and C cases unresolved or wrong: 1 of 80 (1.2 percent)

Table P3b. Conditional blind test, means plus spread of single small particles (SYNTHETIC)
  worlds in the classifier: B, C, D; left out: A
  true \ answer            B           C           D  unresolved
  B                       40           0           0           0
  C                        0          39           0           1
  D                        8           1          30           1
  B and C cases unresolved or wrong: 1 of 80 (1.2 percent)

Table P4. Mean carbon share of each fraction relative to the population's, default priors (SYNTHETIC)
  replicates per world: 30; sieve edges [30.0, 100.0, 250.0, 1000.0] um
  world       fraction 0      fraction 1      fraction 2
  A         1.015 (n=29)    0.994 (n=29)    1.005 (n=28)
  B         0.598 (n=29)    1.041 (n=30)    1.148 (n=16)
  C         0.985 (n=29)    1.100 (n=30)    1.242 (n=30)
  D         0.606 (n=29)    1.112 (n=28)    1.439 (n=20)

Table P5. Conditional blind test with the starting carbon level unknown (SYNTHETIC)
  starting shares multiplied per case by a lognormal factor, sd 0.5 in the logarithm
  kept in the library / tries: A 0/300, B 50/100, C 50/113, D 50/61
  worlds in the classifier: B, C, D; left out: A
  absolute means alone  
    true \ answer            B           C           D  unresolved
    B                       19           8           3          10
    C                        8          13           9          10
    D                        5           5          23           7
    B and C cases unresolved or wrong: 48 of 80 (60.0 percent)
  absolute means + spread
    true \ answer            B           C           D  unresolved
    B                       23           2           6           9
    C                        2          20           9           9
    D                        4           1          31           4
    B and C cases unresolved or wrong: 37 of 80 (46.2 percent)
  relative means alone  
    true \ answer            B           C           D  unresolved
    B                       20           5           1          14
    C                        8           7          15          10
    D                        7           3          20          10
    B and C cases unresolved or wrong: 53 of 80 (66.2 percent)
  relative means + spread
    true \ answer            B           C           D  unresolved
    B                       33           2           3           2
    C                        2          24          11           3
    D                       10           2          27           1
    B and C cases unresolved or wrong: 23 of 80 (28.8 percent)
```

## The result of the variant beside the expectations (coordinator, version 5.193)

Written on 2 December 2026 after the run above; the expectations were not changed.

- **V1 holds, nearly by construction.** The smallest fraction of world C stands at 0.985 of the population's carbon share, where 1.23 stood with growth in every aggregate.
- **V2 failed, and the other way.** World C's mean ratio at `g` 0.004 is 2.44, **lower** than the 2.79 with growth in every aggregate, and 1 replicate of 19 reaches the centre, where 4 did. A reading made after the result, not tested: each granule now begins to grow only when it has reached 10 particles, so it grows for fewer rounds, and the largest fraction loses more than the smallest does.
- **V3 holds.** With the starting level unknown, means alone leave 60.0 percent of the B and C cases wrong or unresolved in absolute form and 66.2 percent in relative form (22.5 and 42.5 with growth in every aggregate).
- **V4 failed as stated.** The spread of carbon between single small particles takes the relative form from 66.2 to 28.8 percent, which is less than half, and the absolute form from 60.0 to 46.2. It helps more than expected and does not restore what the known level gave.
- With the starting level known (Table P3a) the share is 1 of 80, 1.2 percent: the smallest fraction in absolute form separates B (0.60) from C (0.985), as before.

~~**What it adds.** The separation of sorting from growth in this model rests on the smallest fraction standing below the starting level in B and at it in C, and on the starting level being known. In relative form the three fractions of B (0.60, 1.04, 1.15) and of this C (0.985, 1.10, 1.24) have nearly the same shape, which is why means alone cannot tell them apart without the level. In the paper's text the two sites whose totals it gives put the smallest fraction below the whole, at most 0.77 of it at QA4; under both growth rules of this model a growth world puts it at or above the whole (0.985 and 1.23). **That is still a weak observation and not a finding about glaciers**: two sites of five, a model with a growth rule of its own, and the starting level here being the bulk of the material of 30 µm and over only.~~ **Withdrawn in version 5.194.** The comparison set the paper's small fraction against the whole of its sample, and the model's small fraction against the *starting* population. They are different things: the whole of a field sample is the final material, and wherever large granules are richer than small ones the whole lies between them, so the small fraction is below the whole in every world of this model that is not world A (Table W of `--whole`: 0.59 in sorting, 0.70 and 0.87 under the two growth rules). The published observation follows from the published ratio alone and says nothing about sorting against growth. What stands of this paragraph: in relative form the three fractions of B and of this C have nearly the same shape, which is why means alone cannot tell them apart without the starting level; and the starting level of a population that has grown is not what a sample of it gives.

## An audit of the model's own readings (`--whole`, version 5.194)

```sh
python simulations/granule-growth-or-sorting/run.py --whole
```

Made on 2 December 2026 at the author's request to look for what is wrong with the simulation. Not a prediction: the table was written after the error it shows had been noticed. A few seconds on one core. All numbers are synthetic.

### Expected output of --whole

```
granule-growth-or-sorting --whole: ALL NUMBERS BELOW ARE SYNTHETIC
means over replicates in which the smallest and the largest fraction both exist; observer noise and missing values off

Table W, growth in aggregates of 2 or more starting particles (SYNTHETIC)
  world       small/start small/whole large/whole  small %C  large %C  whole %C  n small  objects  valid
  A                 1.002       1.002       1.001      1.46      1.46      1.46       38      293     30
  B                 0.592       0.592       1.152      0.86      1.68      1.46      330      715     18
  C                 1.231       0.703       1.023      1.79      2.70      2.64       37      291     30
  D                 0.654       0.438       1.171      0.96      2.64      2.27      328      666     21
  C g=0.004         2.356       0.387       1.034      3.43      9.16      8.85       35      291     30

Table W, growth in aggregates of 10 or more starting particles (SYNTHETIC)
  world       small/start small/whole large/whole  small %C  large %C  whole %C  n small  objects  valid
  A                 1.002       1.002       1.001      1.46      1.46      1.46       38      293     30
  B                 0.592       0.592       1.152      0.86      1.68      1.46      330      715     18
  C                 0.993       0.870       1.077      1.45      1.80      1.67       37      291     30
  D                 0.592       0.543       1.255      0.87      2.02      1.61      264      621     20
  C g=0.004         0.993       0.514       1.271      1.45      3.57      2.81       37      291     30
```

**What it overturns.** Versions 5.192 and 5.193 read the paper's small fraction, poorer than the whole of its sample, as the side of sorting. Table P4 divides by the *starting* population, which no sample gives; a sample gives the whole of the final material. Against that whole (column `small/whole`) the smallest fraction is below 1 in every world but A: 0.59 in sorting, 0.70 and 0.87 under the two growth rules, 0.39 and 0.51 at the top of the growth grid. The published 0.77 at most lies among all of them. A whole is a mass-weighted mean of its fractions, so the small fraction is below it whenever the large one is richer: the observation follows from the published ratio and carries nothing more. Both readings are struck above.

**Three properties of the model found in the same audit, none of them corrected here.**

- **The worlds do not aggregate equally.** After the same 30 rounds world B leaves about 715 objects and 330 in the smallest fraction, where A and C leave about 290 and 37. The merge probability is capped at 1, so rich pairs cannot make up for poor pairs that seldom merge. The classifier never sees counts, so its figures do not use this; but sorting in this model is also slower aggregation, and a size distribution, which samples do give, would separate B from C here for a reason that is the cap's and not sorting's.
- **The smallest fraction is small.** It holds about 37 objects in A and C, so its mean and above all its spread are estimates from a few dozen objects before any measurement noise.
- **The absolute levels of the growth world are far from the published ones** where its ratio is in the published window: at `g` 0.004 the largest fraction holds 9.2 percent carbon under the first rule (published 2.10 to 4.54) and the smallest 3.4 (published 0.81 to 1.19). The README says the comparison is on the ratio only; this is what that costs. Added matter is counted as pure carbon, which organic matter is not.

## The counts as a figure (version 5.197)

```sh
python simulations/granule-growth-or-sorting/run.py --published --out simulations/granule-growth-or-sorting/results/published.csv
python simulations/granule-growth-or-sorting/run.py --variant-growth --out simulations/granule-growth-or-sorting/results/variant-growth.csv
python analysis/make_figures.py
```

The two saved runs in `results/` are those of `--published` and `--variant-growth` above, written with `--out`; `analysis/make_figures.py` draws `figures/figure-09-sorting-or-growth.svg` from them and the build checks that the drawing is the one those files give. The figure adds no result and every number in it is synthetic.

![Sorting or growth: how often the model cannot tell](../../figures/figure-09-sorting-or-growth.svg)
