# persistence-through-exchange

All numbers in this model and in the output below are **synthetic**: every input is an assumption chosen for the model (`scenario.json`, `"synthetic": true`), none is read from a source. Nothing here states anything about real objects.

## Question

An object that keeps a function while its material is replaced (persistence, P) is easily confused, in a record, with an object that ended and a new, similar one formed in its place (replacement, R). Which measurement tells P from R, and how much of it is needed? The result is the minimal measurement. The model is specified in `SPEC.md`; files and CLI follow `simulations/granule-growth-or-sorting/SPEC.md`.

## How to run

From the repository root, standard library only:

```sh
python simulations/persistence-through-exchange/run.py                 # tables
python simulations/persistence-through-exchange/run.py --self-test     # S1 to S3, exit 1 on any FAIL
python simulations/persistence-through-exchange/run.py --out r.csv     # tables and every row as CSV (core.write_csv)
```

An optional first argument is another scenario file. Seed 20261202; 300 blind cases per design, 48 designs. Default run: about 2 seconds on one core.

## Assumptions

- Time is in arbitrary units; the horizon is 60 and the observer samples at integer times, equally spaced, `n_samples` of them, the first at t = 0 and the last at the horizon. The sampling interval is `horizon / (n_samples - 1)`.
- An object holds 100 units. Each unit is replaced per unit time with probability `turnover`, so the share of original units at time t is `(1 - turnover) ** t` in expectation. This is the discrete-time form; the classifier uses it and not `exp(-turnover * t)`.
- Function: in P, `F0 + drift`, a random walk with step `sd_drift` per unit time (F0 = 10, sd_drift = 0.1). In R the object ends at `T_end`, uniform over the horizon, function is 0 for `gap` (6 time units, chosen to lie between the intervals of the 7-sample and the 13-sample designs), then a new object with all units new and its own function `Normal(F0, sd_new)` (sd_new = 1) and its own drift. The share of original units is 0 from `T_end` on.
- The observer always measures function with noise `sd_measure` = 0.5. Optionally it measures the original share with noise `sd_label` = 0.03, clipped to [0, 1], and continuity: for each pair of consecutive samples, whether the gap overlapped the interval between them (perfect, no observer error).
- The classifier is told the turnover of the design and the nominal `F0` and `n_units`. It is never told the world.
- The world draws (`T_end` from `params`; units, drift and the new object's function from `dynamics`) are made identically in P and R, so with the same streams the two worlds differ only once the object ends.

## Classifier rules

Applied in this order; every threshold is in `scenario.json` under `classifier`. Let `keep = 1 - turnover`, `t_k` the sample times, `L_k` the measured original share, and `tol(p) = label_tol_sd * sqrt(max(p(1-p), label_tol_var_floor) / n_units + sd_label^2)`.

1. **Function zero.** Any measured function below `function_zero_frac * F0` (0.25 of F0) means R.
2. **Continuity break.** If continuity is observed and any interval is flagged, R.
3. **Abrupt fall of the label.** If labels are observed: for a pair of consecutive samples with `L_{k-1} > label_floor` (0.1), let `expected = L_{k-1} * keep ** (t_k - t_{k-1})`. If `L_k <= label_zero` (0.08) and `expected - L_k > tol(expected)`, i.e. decay alone does not account for the fall, R.
4. **Unbroken record.** If continuity is observed and no interval is flagged anywhere over the horizon (rule 2 did not fire, and rule 3 did not fire), P. In this model R always ends inside the horizon, so an unbroken record excludes R. Added after review; an R signal (rules 1 to 3) still wins.
5. **Smooth decline.** P if, among samples k >= 1 with `keep ** t_k > label_floor` (those where a decline can be seen above the floor), (a) there is at least one with `keep ** t_k <= 1 - label_min_drop` (0.2), so that the expected decline is large enough to be told from no decline, and (b) every one of them has `abs(L_k - keep ** t_k) <= tol(keep ** t_k)`.
6. Otherwise `"unresolved"`.

With function only, and no sample inside the gap, P and R look alike and the classifier answers `"unresolved"`: it never answers P from function alone. A consequence worth stating: with turnover 0 the label share stays at 1, rule 5(a) fails, and the answer is `"unresolved"` for both worlds (self-test S1, which is run with continuity not observed, because with continuity observed and no end the unbroken record would answer P under rule 4; the observations are still checked identical with continuity observed).

## Output

1. Blind test (`core.blind_test`) for each design: turnover in {0.005, 0.03, 0.15} × `n_samples` in {3, 7, 13, 31} × labels on/off × continuity on/off. Counts of correct, wrong (confident and wrong) and unresolved.
2. The smallest design reaching correct >= 80 percent and wrong <= 5 percent: first by number of samples, then by number of kinds of observation. Given per turnover, and for a design that must work at every turnover in the grid.

### Expected output (synthetic), from `--self-test`

```text
PASS S1 turnover 0, no end: P and R observations identical, classifier unresolved (continuity not observed) -- 50 runs, answers ['unresolved']
PASS S2 sd_label 0: label share follows (1 - turnover)**t within 3 SE and observer adds nothing -- t=10: mean 0.7381 vs 0.7374, z=+1.04; t=30: mean 0.4013 vs 0.4010, z=+0.32; t=50: mean 0.2172 vs 0.2181, z=-1.30
PASS S3 same seed gives identical output (and another seed differs) -- 40 blind cases
```

### Expected output (synthetic), from the default run

```text
synthetic inputs: synthetic: every value below is an assumption chosen for the model, none is read from a source
seed 20261202, horizon 60, n_units 100, gap 6.0, n_blind 300 per design (P and R drawn at random)

Table 1. Blind test per design (counts out of n; percent in brackets)
turnover n_samp interval label contin        correct          wrong     unresolved
   0.005      3     30.0     0      0     27 (  9.0)      0 (  0.0)    273 ( 91.0)
   0.005      3     30.0     0      1    300 (100.0)      0 (  0.0)      0 (  0.0)
   0.005      3     30.0     1      0    299 ( 99.7)      0 (  0.0)      1 (  0.3)
   0.005      3     30.0     1      1    300 (100.0)      0 (  0.0)      0 (  0.0)
   0.005      7     10.0     0      0     88 ( 29.3)      0 (  0.0)    212 ( 70.7)
   0.005      7     10.0     0      1    300 (100.0)      0 (  0.0)      0 (  0.0)
   0.005      7     10.0     1      0    300 (100.0)      0 (  0.0)      0 (  0.0)
   0.005      7     10.0     1      1    300 (100.0)      0 (  0.0)      0 (  0.0)
   0.005     13      5.0     0      0    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
   0.005     13      5.0     0      1    300 (100.0)      0 (  0.0)      0 (  0.0)
   0.005     13      5.0     1      0    300 (100.0)      0 (  0.0)      0 (  0.0)
   0.005     13      5.0     1      1    300 (100.0)      0 (  0.0)      0 (  0.0)
   0.005     31      2.0     0      0    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
   0.005     31      2.0     0      1    300 (100.0)      0 (  0.0)      0 (  0.0)
   0.005     31      2.0     1      0    299 ( 99.7)      0 (  0.0)      1 (  0.3)
   0.005     31      2.0     1      1    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.03      3     30.0     0      0     27 (  9.0)      0 (  0.0)    273 ( 91.0)
    0.03      3     30.0     0      1    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.03      3     30.0     1      0    262 ( 87.3)     37 ( 12.3)      1 (  0.3)
    0.03      3     30.0     1      1    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.03      7     10.0     0      0     88 ( 29.3)      0 (  0.0)    212 ( 70.7)
    0.03      7     10.0     0      1    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.03      7     10.0     1      0    293 ( 97.7)      7 (  2.3)      0 (  0.0)
    0.03      7     10.0     1      1    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.03     13      5.0     0      0    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
    0.03     13      5.0     0      1    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.03     13      5.0     1      0    299 ( 99.7)      0 (  0.0)      1 (  0.3)
    0.03     13      5.0     1      1    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.03     31      2.0     0      0    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
    0.03     31      2.0     0      1    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.03     31      2.0     1      0    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.03     31      2.0     1      1    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.15      3     30.0     0      0     27 (  9.0)      0 (  0.0)    273 ( 91.0)
    0.15      3     30.0     0      1    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.15      3     30.0     1      0     27 (  9.0)      0 (  0.0)    273 ( 91.0)
    0.15      3     30.0     1      1    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.15      7     10.0     0      0     88 ( 29.3)      0 (  0.0)    212 ( 70.7)
    0.15      7     10.0     0      1    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.15      7     10.0     1      0    253 ( 84.3)     47 ( 15.7)      0 (  0.0)
    0.15      7     10.0     1      1    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.15     13      5.0     0      0    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
    0.15     13      5.0     0      1    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.15     13      5.0     1      0    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.15     13      5.0     1      1    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.15     31      2.0     0      0    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
    0.15     31      2.0     0      1    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.15     31      2.0     1      0    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.15     31      2.0     1      1    300 (100.0)      0 (  0.0)      0 (  0.0)

Table 2. Smallest design with correct >= 80 percent and wrong <= 5 percent (smaller = fewer samples, then fewer kinds of observation)
  turnover 0.005: n_samples 3, label 0, continuity 1 (correct 100.0, wrong 0.0, unresolved 0.0)
  turnover 0.03: n_samples 3, label 0, continuity 1 (correct 100.0, wrong 0.0, unresolved 0.0)
  turnover 0.15: n_samples 3, label 0, continuity 1 (correct 100.0, wrong 0.0, unresolved 0.0)
  at every turnover in the grid: n_samples 3, label 0, continuity 1

Table 3. Designs lacking both labels and continuity (function only)
  reaching the threshold: 0 of 12
  best correct percent: 49.0; lowest wrong percent: 0.0
```

### First run, under the rules as first written (superseded)

The rules as first written had no rule by which continuity could answer P: an unbroken record fell through to "unresolved", so continuity alone could not exceed the share of R cases. This was found at review, after this run was seen, and rule 4 above was added in a new commit; nothing else in the rules changed. The first run, kept as it was (the first self-test passed S1 to S3 with 400 replicates in S2; its S2 values were t=10 z=-1.01, t=30 z=-0.65, t=50 z=-2.79):

```text
synthetic inputs: synthetic: every value below is an assumption chosen for the model, none is read from a source
seed 20261202, horizon 60, n_units 100, gap 6.0, n_blind 300 per design (P and R drawn at random)

Table 1. Blind test per design (counts out of n; percent in brackets)
turnover n_samp interval label contin        correct          wrong     unresolved
   0.005      3     30.0     0      0     27 (  9.0)      0 (  0.0)    273 ( 91.0)
   0.005      3     30.0     0      1    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
   0.005      3     30.0     1      0    299 ( 99.7)      0 (  0.0)      1 (  0.3)
   0.005      3     30.0     1      1    300 (100.0)      0 (  0.0)      0 (  0.0)
   0.005      7     10.0     0      0     88 ( 29.3)      0 (  0.0)    212 ( 70.7)
   0.005      7     10.0     0      1    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
   0.005      7     10.0     1      0    300 (100.0)      0 (  0.0)      0 (  0.0)
   0.005      7     10.0     1      1    300 (100.0)      0 (  0.0)      0 (  0.0)
   0.005     13      5.0     0      0    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
   0.005     13      5.0     0      1    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
   0.005     13      5.0     1      0    300 (100.0)      0 (  0.0)      0 (  0.0)
   0.005     13      5.0     1      1    300 (100.0)      0 (  0.0)      0 (  0.0)
   0.005     31      2.0     0      0    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
   0.005     31      2.0     0      1    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
   0.005     31      2.0     1      0    299 ( 99.7)      0 (  0.0)      1 (  0.3)
   0.005     31      2.0     1      1    299 ( 99.7)      0 (  0.0)      1 (  0.3)
    0.03      3     30.0     0      0     27 (  9.0)      0 (  0.0)    273 ( 91.0)
    0.03      3     30.0     0      1    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
    0.03      3     30.0     1      0    262 ( 87.3)     37 ( 12.3)      1 (  0.3)
    0.03      3     30.0     1      1    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.03      7     10.0     0      0     88 ( 29.3)      0 (  0.0)    212 ( 70.7)
    0.03      7     10.0     0      1    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
    0.03      7     10.0     1      0    293 ( 97.7)      7 (  2.3)      0 (  0.0)
    0.03      7     10.0     1      1    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.03     13      5.0     0      0    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
    0.03     13      5.0     0      1    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
    0.03     13      5.0     1      0    299 ( 99.7)      0 (  0.0)      1 (  0.3)
    0.03     13      5.0     1      1    299 ( 99.7)      0 (  0.0)      1 (  0.3)
    0.03     31      2.0     0      0    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
    0.03     31      2.0     0      1    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
    0.03     31      2.0     1      0    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.03     31      2.0     1      1    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.15      3     30.0     0      0     27 (  9.0)      0 (  0.0)    273 ( 91.0)
    0.15      3     30.0     0      1    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
    0.15      3     30.0     1      0     27 (  9.0)      0 (  0.0)    273 ( 91.0)
    0.15      3     30.0     1      1    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
    0.15      7     10.0     0      0     88 ( 29.3)      0 (  0.0)    212 ( 70.7)
    0.15      7     10.0     0      1    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
    0.15      7     10.0     1      0    253 ( 84.3)     47 ( 15.7)      0 (  0.0)
    0.15      7     10.0     1      1    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.15     13      5.0     0      0    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
    0.15     13      5.0     0      1    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
    0.15     13      5.0     1      0    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.15     13      5.0     1      1    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.15     31      2.0     0      0    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
    0.15     31      2.0     0      1    147 ( 49.0)      0 (  0.0)    153 ( 51.0)
    0.15     31      2.0     1      0    300 (100.0)      0 (  0.0)      0 (  0.0)
    0.15     31      2.0     1      1    300 (100.0)      0 (  0.0)      0 (  0.0)

Table 2. Smallest design with correct >= 80 percent and wrong <= 5 percent (smaller = fewer samples, then fewer kinds of observation)
  turnover 0.005: n_samples 3, label 1, continuity 0 (correct 99.7, wrong 0.0, unresolved 0.3)
  turnover 0.03: n_samples 3, label 1, continuity 1 (correct 100.0, wrong 0.0, unresolved 0.0)
  turnover 0.15: n_samples 7, label 1, continuity 1 (correct 100.0, wrong 0.0, unresolved 0.0)
  at every turnover in the grid: n_samples 7, label 1, continuity 1

Table 3. Designs lacking both labels and continuity (function only)
  reaching the threshold: 0 of 12
  best correct percent: 49.0; lowest wrong percent: 0.0
```

## Expectations, written 2 December 2026 before anything was run

- E1. Function alone, sampled less often than the gap, cannot tell P from R: wrong or unresolved in most cases.
- E2. Labels alone separate P from R when turnover is slow relative to the sampling interval, and fail when turnover is so fast that the original share is near 0 before the first sample after `T_end`.
- E3. Continuity observation alone separates them whenever the gap is longer than the sampling interval, whatever the turnover.
- E4. No design that lacks both labels and continuity reaches the threshold.

## What observation would be needed to apply this to nature

For a real record, at least: repeated measurements of the same object's function over time, with their times; for the same object, a marker that tells original material from material added later (an isotopic or other label, with its own noise and the turnover it implies, measured and not assumed); and an observation of whether the object was continuously present between measurements, including the length of any possible gap relative to the sampling interval. The turnover and the gap length would have to be known or measured, because the classifier here is told the turnover. None of these is in this model's inputs from any source: all are synthetic here.

## The result beside the expectations (coordinator, version 5.190)

Written by the coordinating assistant on 2 December 2026, after the run above; the expectations were not changed. The rules were corrected once after the first run had been seen (see `SPEC.md`); both runs are above.

- **E1 holds.** Function alone never reaches the target: at sampling intervals of 30 and 10, longer than the gap of 6, 91 and 71 percent are unresolved; at shorter intervals 51 percent, because function alone can show that an object ended but never that it persisted.
- **E2 holds, with a qualification.** Labels alone give 99.7 to 100 percent at the slowest turnover, and 9 percent at the fastest with three samples; but at the fastest turnover 13 or 31 samples restore 100 percent. What fails is sampling slower than the replacement of material, not fast turnover as such. Labels alone also give 2 to 16 percent confidently wrong answers in three designs, where an object that ended after the last informative sample looks like one that persisted.
- **E3 holds under the corrected rules, and more broadly than expected, by construction.** Continuity alone gives 100 percent at every interval and every turnover, including intervals longer than the gap, because continuity here is an unbroken watch observed without error, and the replaced object always ends inside the horizon. Under the rules as first written it gave 49 percent, which was the defect corrected. The result says that an unbroken watch decides; it does not say how good a real one is.
- **E4 holds.** None of the 12 designs with function only reaches the target; the best gives 49 percent correct.

**What it prescribes.** For the second step of the classification, a record that one object kept a function through the replacement of its material needs either an unbroken watch of the object over the whole interval, or labelled material sampled faster than it is replaced. Repeated measurements of the function alone, however many, do not suffice.

## Extension of version 5.192

Specified at the end of `SPEC.md` (with the expectations Z1 to Z3, written before this was run). All numbers are **synthetic**, as above. This section states the model of the noise and the output; it does not state whether Z1 to Z3 held.

### How to run

```sh
python simulations/persistence-through-exchange/run.py --noisy-continuity   # the noisy-continuity grid
python simulations/persistence-through-exchange/run.py --self-test         # S1 to S4
```

Default run and `--self-test` S1 to S3 are unchanged; with both rates 0 the default run's output is byte-for-byte the block above. Grid: 4 `n_samples` x 3 `p_miss_break` x 3 `p_false_break` = 36 cells, 300 blind cases each, seed 20261202. It runs in about 1.3 seconds on one core (measured, wall time).

### The model of the noise

- Two parameters, `p_miss_break` and `p_false_break`, in `scenario.json` (top level, default 0; the grid is under `noisy_continuity`). Each is a probability **per interval between two consecutive samples**.
- The true continuity flag of an interval is unchanged: it is true when the gap overlaps the interval. The observer then reports it: a true break is reported as unbroken with probability `p_miss_break`; an unbroken interval is reported as broken with probability `p_false_break`. Intervals are independent of one another and of the world.
- The error draws come from the `observer` stream, after every other observer draw, and one uniform draw is made for an interval only if the rate that applies to it (`p_miss_break` for a true break, `p_false_break` otherwise) is above 0. Rate 0 therefore consumes no draws.
- The classifier is unchanged: a reported break means R (rule 2), and a record with no reported break anywhere means P (rule 4). The same observer draws are used in every design, so a cell with rates above 0 differs from the rate-0 cell of the same `n_samples` only through the flipped flags.
- Label observation is off, continuity on, turnover 0.03.
- Self-test S4: with both rates 0, the counts of the noisy-continuity path equal those of the corrected run for the same design, at each `n_samples` of the grid (40 blind cases each).

### Expected output of --self-test

```text
PASS S1 turnover 0, no end: P and R observations identical, classifier unresolved (continuity not observed) -- 50 runs, answers ['unresolved']
PASS S2 sd_label 0: label share follows (1 - turnover)**t within 3 SE and observer adds nothing -- t=10: mean 0.7381 vs 0.7374, z=+1.04; t=30: mean 0.4013 vs 0.4010, z=+0.32; t=50: mean 0.2172 vs 0.2181, z=-1.30
PASS S3 same seed gives identical output (and another seed differs) -- 40 blind cases
PASS S4 both error rates 0: noisy-continuity output equals the corrected run for the same design -- 40 blind cases per design, n_samples [3, 7, 13, 31]
```

### Expected output of --noisy-continuity

```text
synthetic inputs: synthetic: every value below is an assumption chosen for the model, none is read from a source
seed 20261202, horizon 60, n_units 100, gap 6.0, n_blind 300 per design (P and R drawn at random)
noisy continuity: turnover 0.03, label 0, continuity 1; error rates are per interval between two samples

Table N1. Blind test per cell (counts out of n; percent in brackets)
p_miss p_false n_samp interval        correct          wrong     unresolved
   0.0     0.0      3     30.0    300 (100.0)      0 (  0.0)      0 (  0.0)
   0.0     0.0      7     10.0    300 (100.0)      0 (  0.0)      0 (  0.0)
   0.0     0.0     13      5.0    300 (100.0)      0 (  0.0)      0 (  0.0)
   0.0     0.0     31      2.0    300 (100.0)      0 (  0.0)      0 (  0.0)
   0.0    0.02      3     30.0    294 ( 98.0)      6 (  2.0)      0 (  0.0)
   0.0    0.02      7     10.0    275 ( 91.7)     25 (  8.3)      0 (  0.0)
   0.0    0.02     13      5.0    265 ( 88.3)     35 ( 11.7)      0 (  0.0)
   0.0    0.02     31      2.0    233 ( 77.7)     67 ( 22.3)      0 (  0.0)
   0.0     0.1      3     30.0    273 ( 91.0)     27 (  9.0)      0 (  0.0)
   0.0     0.1      7     10.0    212 ( 70.7)     88 ( 29.3)      0 (  0.0)
   0.0     0.1     13      5.0    192 ( 64.0)    108 ( 36.0)      0 (  0.0)
   0.0     0.1     31      2.0    155 ( 51.7)    145 ( 48.3)      0 (  0.0)
   0.1     0.0      3     30.0    284 ( 94.7)     16 (  5.3)      0 (  0.0)
   0.1     0.0      7     10.0    293 ( 97.7)      7 (  2.3)      0 (  0.0)
   0.1     0.0     13      5.0    300 (100.0)      0 (  0.0)      0 (  0.0)
   0.1     0.0     31      2.0    300 (100.0)      0 (  0.0)      0 (  0.0)
   0.1    0.02      3     30.0    273 ( 91.0)     27 (  9.0)      0 (  0.0)
   0.1    0.02      7     10.0    269 ( 89.7)     31 ( 10.3)      0 (  0.0)
   0.1    0.02     13      5.0    265 ( 88.3)     35 ( 11.7)      0 (  0.0)
   0.1    0.02     31      2.0    233 ( 77.7)     67 ( 22.3)      0 (  0.0)
   0.1     0.1      3     30.0    255 ( 85.0)     45 ( 15.0)      0 (  0.0)
   0.1     0.1      7     10.0    208 ( 69.3)     92 ( 30.7)      0 (  0.0)
   0.1     0.1     13      5.0    192 ( 64.0)    108 ( 36.0)      0 (  0.0)
   0.1     0.1     31      2.0    155 ( 51.7)    145 ( 48.3)      0 (  0.0)
   0.3     0.0      3     30.0    259 ( 86.3)     41 ( 13.7)      0 (  0.0)
   0.3     0.0      7     10.0    284 ( 94.7)     16 (  5.3)      0 (  0.0)
   0.3     0.0     13      5.0    300 (100.0)      0 (  0.0)      0 (  0.0)
   0.3     0.0     31      2.0    300 (100.0)      0 (  0.0)      0 (  0.0)
   0.3    0.02      3     30.0    254 ( 84.7)     46 ( 15.3)      0 (  0.0)
   0.3    0.02      7     10.0    261 ( 87.0)     39 ( 13.0)      0 (  0.0)
   0.3    0.02     13      5.0    265 ( 88.3)     35 ( 11.7)      0 (  0.0)
   0.3    0.02     31      2.0    233 ( 77.7)     67 ( 22.3)      0 (  0.0)
   0.3     0.1      3     30.0    237 ( 79.0)     63 ( 21.0)      0 (  0.0)
   0.3     0.1      7     10.0    203 ( 67.7)     97 ( 32.3)      0 (  0.0)
   0.3     0.1     13      5.0    192 ( 64.0)    108 ( 36.0)      0 (  0.0)
   0.3     0.1     31      2.0    155 ( 51.7)    145 ( 48.3)      0 (  0.0)

Table N2. Smallest design (fewest samples) with correct >= 80 percent and wrong <= 5 percent, per (p_miss, p_false)
  p_miss 0.0, p_false 0.0: n_samples 3 (correct 100.0, wrong 0.0, unresolved 0.0)
  p_miss 0.0, p_false 0.02: n_samples 3 (correct 98.0, wrong 2.0, unresolved 0.0)
  p_miss 0.0, p_false 0.1: none does
  p_miss 0.1, p_false 0.0: n_samples 7 (correct 97.7, wrong 2.3, unresolved 0.0)
  p_miss 0.1, p_false 0.02: none does
  p_miss 0.1, p_false 0.1: none does
  p_miss 0.3, p_false 0.0: n_samples 13 (correct 100.0, wrong 0.0, unresolved 0.0)
  p_miss 0.3, p_false 0.02: none does
  p_miss 0.3, p_false 0.1: none does
```

## The result of the extension beside the expectations (coordinator, version 5.192)

Written on 2 December 2026 after the run above; the expectations Z1 to Z3 (in `SPEC.md`) were not changed.

- **Z1 holds.** With `p_false_break` 0 and `p_miss_break` 0.3, wrong answers are 13.7 percent at 3 samples, 5.3 at 7, and 0.0 at 13 and at 31, where about 15 and a few percent were expected.
- **Z2 holds.** With `p_miss_break` 0 and `p_false_break` 0.02, wrong answers rise with the number of samples: 2.0, 8.3, 11.7 and 22.3 percent at 3, 7, 13 and 31, where about 1 and above 15 were expected.
- **Z3 holds.** With `p_false_break` 0.1 no design reaches the target; wrong answers are 9.0 percent at 3 samples and 48.3 at 31.

**What it prescribes.** The unbroken-watch rule is robust to missed breaks if the watch is dense (0.3 missed per interval costs nothing from 13 samples) and fragile to false alarms the denser it is, because every interval of an unbroken object is another chance of a false break. A record offered for the second step on the strength of an unbroken watch needs the false-break rate of its method stated: at 0.02 per interval three samples do, at 0.1 no number does.

## An audit note (coordinator, version 5.194)

Made on 2 December 2026. In this model the continuity observation is the truth itself, reported per interval with two error rates, so the noisy-continuity table can be had without simulating: a persisting object is called replaced with probability `1 - (1 - p_false_break)^(n_samples - 1)`. Run on 6000 cases with another seed, the shares of persisting objects called replaced were 0.035, 0.108, 0.217 and 0.445 at 3, 7, 13 and 31 samples, against 0.040, 0.114, 0.215 and 0.455 from the formula (that run is not kept in a script). The table above rests on 300 cases per design and carries about two percentage points of sampling error: its 8.3 percent at 7 samples is 5.5 on 6000. **The prescription stands; it is arithmetic, and the model adds nothing to it.**


## Variant of 3 December 2026: the watch observed with error, and a classifier told the error (T-0291)

Predictions were written first and committed alone (`predictions-3dec2026.txt`, before this code). **This is a model of this repository's own assumptions, run on synthetic inputs; it is not a measurement and says nothing about any real object.** Run: `python simulations/persistence-through-exchange/run.py simulations/persistence-through-exchange/scenario-3dec.json --told-error --seed 20261202 --out results/told-error-20261202.csv` (and seed 20261203). About 20 seconds each. Output and CSV in `results/`.

**What it is.** The existing noisy-continuity model of version 5.192 (`p_miss_break`, `p_false_break` per interval, label off, turnover 0.03), with a second classifier that is told `p_false_break` and the number of intervals: R if the reported breaks number at least k, the smallest count whose binomial tail under the false-break rate is 0.05 or less; P if there are none; otherwise unresolved. It is compared with the naive rule (one reported break means R) on the same cases. Grid: 6 false-break rates x 4 miss rates x 4 sample counts, 600 blind cases per cell (denominator: 600 per cell, P and R drawn at random), seeds 20261202 and 20261203. The classifier is told the false-break rate only, never the miss rate. **What it is not:** the error is independent per interval and does not depend on the object; a real watcher's errors would be correlated (a camera down for a day), and no value here is read from a source.

**Result (target correct >= 80 and wrong <= 5 percent; "lost" = no sample count in the grid reaches it).** Seed 20261202; seed 20261203 in brackets where it differs.

- With misses 0: naive rule keeps the classification up to a false-break rate of 0.02 per interval (only at 3 samples; 3 and 7 on the other seed) and loses it at 0.05. The told rule keeps it at 0.02 (3 and 13 samples on both seeds) and loses it at 0.05. The largest tolerable false-break rate is between 0.02 and 0.05 per interval, in both classifiers.
- With misses 0.1: told rule keeps 0.01 (13 and 31 samples) and loses 0.02 (13 samples on the other seed); with misses 0.3, it keeps 0.01 only at 31 samples and loses 0.02; with misses 0.5 it keeps 0 and loses 0.005 and above. Misses of 0.5 with no false breaks are survived only at 31 samples.
- At false-break rate 0.1 the classification is lost in every cell, for both classifiers.
- At 31 samples, false-break rate 0.02 and no misses, the naive rule gives 136 and 133 confidently wrong answers of 600 (seeds 20261202, 20261203); the told rule gives 7 and 6, and 142 and 140 unresolved. That is the sense in which the told classifier turns confident wrong answers into unresolved.

**Predictions against results (written before the run).** V1 failed as written: the told rule has wrong above 5 percent in 31 of 80 cells with false-break rate up to 0.05, all of them with a miss rate above 0 (miss rates 0.1 at 3 samples; 0.3 and 0.5 at 3, 7 and 13), none with miss rate 0. Confident wrong answers from false breaks become unresolved; those from missed breaks do not, because a missed break looks like an unbroken record and the classifier is not told the miss rate. V2 held (lost at 0.05 and 0.1 for every miss rate, both seeds). V3 held for miss 0 (tolerable rate between 0.02 and 0.05); for miss 0.3 it held (kept at 0.01, lost at 0.02); for miss 0.5 it was predicted lost at 0.02 and perhaps 0.01 and in fact it is lost already at 0.005. V4 (arithmetic, correct limited by unresolved) held for false alarms and not for misses, where wrong is the limit. V5: the two seeds differ in single cells near the line (for example miss 0.1, false 0.02: lost on the first seed, kept at 13 samples on the second; naive miss 0.1, false 0.01 likewise), so a verdict within a few points of 80 percent is not stable at 600 cases.

**How large may the watcher's error be before the classification is lost, in this model.** About 0.02 false breaks per interval between samples when the miss rate is small; about 0.01 at a miss rate of 0.1 to 0.3; and below 0.005 at a miss rate of 0.5, with the design (31 samples) chosen to the error. These are thresholds of this model and this target, from 600 cases per cell; they are arithmetic more than dynamics (see the audit note above) and carry no information about a real watch.

**For T-0295, the minimal measurement in the terms of this model.** Either an unbroken watch of the one object across the whole interval whose false-break and miss rates are stated (the rates above give the limits), or labelled material sampled faster than it is replaced; repeated measurements of the function alone never suffice (Table 3 above). The model does not say what a real labelled-material or watching measurement would cost or whether one exists for any object; that is a design question for the laboratory, not answered here. T-0295 is therefore answered only to this extent.
