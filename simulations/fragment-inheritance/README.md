# fragment-inheritance

All inputs and all outputs of this model are **synthetic**: the numbers come from `scenario.json`, chosen by the model's author, and from simulation. None was measured or read from a source.

## Question

It has been proposed that cryoconite granules break and that the fragments grow again. If fragments regain a capacity to bind grains, what carries it: (F) living filaments transferred with the fragment, which keep the parent's character; (S) an inherited sticky sheath whose effect fades as it is replaced; or (R) recolonisation from the shared pool of the hole, with nothing inherited? The model asks which observation, of what size, would tell F, S and R apart. Its result is a prescription for a measurement, not a statement about any real system. Specification: `SPEC.md` in this directory.

## How to run

From the repository root, Python 3, standard library only:

```sh
python simulations/fragment-inheritance/run.py                 # tables only
python simulations/fragment-inheritance/run.py --out results.csv   # also writes every row
python simulations/fragment-inheritance/run.py --self-test     # checks, exit code 1 on any FAIL
python simulations/fragment-inheritance/run.py other.json      # another scenario
```

Seed `20261202`, `replicates` = 200 for the ICC table, `n_blind` = 600 cases per design. The default run takes about 7 seconds on one core.

## Assumptions

- One hole, `n_granules` parents. Binding trait `b = E + u`: `E` is one value per hole (`Normal(env_mean, sd_env)`), `u ~ Normal(0, sd_parent)` is the granule's own effect.
- Each parent breaks into `n_fragments` (2) fragments. One `e ~ Normal(0, sd_regrow)` is drawn per fragment and kept for all times (it is that fragment's own regrowth effect). Trait at time `t` after breakage: F `E+u+e`; S `E+u*exp(-t/tau)+e`; R `E+e`. The draw order is the same in every world, so the same streams give the same `E`, `u`, `e`.
- Observer: measures each fragment at each time with noise `Normal(0, sd_measure)`, loses a measurement with probability `p_missing` (`core.drop`). Only fragments and their parent labels are used; the parent itself is measured only if `observe_parent` is true (then it enters its own family as one more member).
- Statistic: one-way ANOVA intraclass correlation over parents, at each time. With k parents having n_i usable measurements, N = sum n_i, family means m_i, grand mean M:
  MSB = sum n_i (m_i - M)^2 / (k - 1); MSW = sum (x_ij - m_i)^2 / (N - k); n0 = (N - sum n_i^2 / N) / (k - 1);
  **ICC = (MSB - MSW) / (MSB + (n0 - 1) MSW)**. Lost measurements are skipped; the ICC is undefined (and the classifier answers unresolved) if fewer than two families remain or N = k. It can be negative by sampling.
- Classifier, applied in this order to the ICC series: F if the ICC is above `icc_threshold` (0.4) at every time; S if it falls by more than `fall_threshold` (0.25) from the first to the last time; R if the first ICC is below `icc_threshold`; otherwise `"unresolved"`. With one time point F and S cannot be separated, so it answers R if the ICC is below the threshold and `"unresolved"` otherwise. The thresholds are inputs chosen by the author before any run; they were not tuned.
- Blind test: `core.blind_test` over worlds F, S, R; the classifier never receives the true world. Design grid: `n_granules` 10, 20, 40, 80; `sd_measure` 0.5, 1.0, 2.0 (with `sd_parent` = 1.0); time points 1 (t = 0), 2 (t = 0, 4) or 4 (t = 0, 1, 2, 4), with `tau` = 2. Every design uses the same random streams for the same case (common random numbers).
- "Smallest design": for each `sd_measure`, the design with the fewest granules (then fewest time points) at which correct >= 80% and wrong <= 5%.
- `wrong` is a confident wrong answer; `unresolved` is reported separately.

## Expected result that checks the implementation

Self-test (`--self-test`): S1 world R with `sd_measure` = 0 has mean ICC within 3 standard errors of 0; S2 world F with `sd_regrow` = 0 and `sd_measure` = 0 has ICC = 1 to 1e-9; S3 world S at t = 0 gives the same fragments as F, and at t much greater than `tau` is within sampling error of R; S4 the same seed gives identical output. An additional check S5 confirms the one-time-point classifier answers `"unresolved"` for a high ICC.

## Expected output (default scenario, copied from an actual run; synthetic)

`--self-test`:

```
PASS S1 world R, sd_measure=0: ICC mean ~ 0: mean=0.01092 se=0.01106 (|mean| < 3 se)
PASS S2 world F, sd_regrow=0, sd_measure=0: ICC == 1: max |ICC-1|=0.00e+00
PASS S3a world S at t=0 equals world F, same streams: identical traits in 20 runs
PASS S3b world S at t >> tau is within sampling error of world R: |mean_S - mean_R|=0.000000 se_R=0.01180
PASS S4 same seed, identical output: 33 lines compared
PASS S5 one time point, high ICC: classifier answers unresolved: answer='unresolved'
ALL PASS
```

Default run:

```
fragment-inheritance (all numbers synthetic)

1. ICC by time, mean and 5-95% range over replicates
n_granules=40 sd_measure=0.5 sd_parent=1.0 sd_regrow=0.5 tau=2.0 replicates=200  [synthetic]
world   time  mean ICC     p05     p95
F        0.0     0.657   0.484   0.789
F        1.0     0.657   0.471   0.776
F        2.0     0.666   0.519   0.790
F        4.0     0.653   0.480   0.771
F        8.0     0.665   0.508   0.789
S        0.0     0.657   0.484   0.789
S        1.0     0.413   0.164   0.609
S        2.0     0.226   0.010   0.489
S        4.0     0.034  -0.218   0.287
S        8.0     0.022  -0.257   0.251
R        0.0     0.007  -0.311   0.255
R        1.0     0.002  -0.293   0.285
R        2.0     0.015  -0.261   0.308
R        4.0     0.002  -0.262   0.268
R        8.0     0.021  -0.260   0.246

2. Blind test over worlds F, S, R, n_blind=600 per design
sd_meas n_gran n_times  correct%  wrong%  unres%
   0.50     10       1      30.8     8.0    61.2
   0.50     10       2      79.7    19.0     1.3
   0.50     10       4      73.8    18.3     7.8
   0.50     20       1      34.3     2.0    63.7
   0.50     20       2      84.5    13.0     2.5
   0.50     20       4      83.7    12.2     4.2
   0.50     40       1      34.8     0.5    64.7
   0.50     40       2      94.2     5.5     0.3
   0.50     40       4      93.3     5.7     1.0
   0.50     80       1      35.7     0.0    64.3
   0.50     80       2      98.3     1.7     0.0
   0.50     80       4      97.8     2.2     0.0
   1.00     10       1      30.8    25.2    44.0
   1.00     10       2      61.3    34.8     3.8
   1.00     10       4      52.5    35.2    12.3
   1.00     20       1      33.3    24.3    42.3
   1.00     20       2      64.0    31.0     5.0
   1.00     20       4      59.2    30.3    10.5
   1.00     40       1      35.2    24.2    40.7
   1.00     40       2      69.7    24.7     5.7
   1.00     40       4      65.2    25.0     9.8
   1.00     80       1      35.7    21.8    42.5
   1.00     80       2      78.0    17.0     5.0
   1.00     80       4      70.0    17.2    12.8
   2.00     10       1      31.3    47.7    21.0
   2.00     10       2      45.2    52.3     2.5
   2.00     10       4      41.8    52.2     6.0
   2.00     20       1      33.2    53.3    13.5
   2.00     20       2      41.3    56.0     2.7
   2.00     20       4      41.8    53.5     4.7
   2.00     40       1      35.7    58.0     6.3
   2.00     40       2      41.0    57.0     2.0
   2.00     40       4      43.3    54.8     1.8
   2.00     80       1      35.7    62.2     2.2
   2.00     80       2      45.5    54.2     0.3
   2.00     80       4      43.5    56.2     0.3

3. Smallest design reaching the target
Target: correct >= 80% and wrong <= 5%  [synthetic]
sd_measure=0.5: smallest design n_granules=80, time points=2
sd_measure=1.0: no design in the grid reaches the target
sd_measure=2.0: no design in the grid reaches the target
```

## Expectations, written 2 December 2026 before anything was run

- E1. With one time point, F and S cannot be told apart, at any size.
- E2. R separates from F and S with a few tens of parent granules when `sd_measure` is not larger than `sd_parent`.
- E3. Separating S from F needs at least two time points spanning about `tau`, and at that, more granules than separating R.
- E4. When `sd_measure` is twice `sd_parent`, no design in the default grid reaches the threshold.

## Applying it to nature: the observation that would be needed

The model prescribes a measurement design; it does not say which of F, S or R occurs. To apply it, one would need: individual granules identified and tracked through breakage, so that each fragment carries a parent label; a repeatable measurement of the binding capacity (or a proxy for it) of each fragment, taken at two or more times after breakage that span the time over which a sheath, if any, would fade; an estimate of the measurement noise relative to the spread between parent granules (here `sd_measure` against `sd_parent`), obtained from repeated measurements of the same fragment; and a number of parent granules from one hole, not pooled across holes. The synthetic numbers here (sizes, thresholds, `tau`) are placeholders and would have to be replaced by values from such measurements.

## The result beside the expectations (coordinator, version 5.190)

Written by the coordinating assistant on 2 December 2026, after the run above; the expectations were not changed.

- **E1 holds, by construction, so it tests nothing.** At the first time point world S is world F (self-test S3a), and the classifier answers *unresolved* whenever one time point would have to separate them.
- **E2 holds in part.** At `sd_measure` half of `sd_parent`, the 5–95 percent range of R's ICC (−0.31 to 0.25 at time 0) does not overlap F's (0.48 to 0.79) with 40 granules. The blind test does not print R against the other two separately, so E2 at `sd_measure` equal to `sd_parent` cannot be read from the output.
- **E3 holds.** One time point leaves 61 to 65 percent unresolved at the lowest measurement noise, at any size; with two time points spanning twice `tau`, 80 granules reach the target at the lowest measurement noise and nothing smaller does.
- **E4 holds, and more than was expected.** No design reaches the target at `sd_measure` twice `sd_parent`, nor at `sd_measure` equal to it. At twice, 48 to 62 percent of answers are confidently **wrong**, not unresolved: a noisy measurement of fragments does not stay silent, it misleads. That is a property of this classifier's thresholds as much as of the measurement, and a classifier that knew the noise would say *unresolved* more often.

**What it prescribes.** To say what carries a fragment's capacity to bind grains, a record needs fragments known to come from one parent, measured at least twice over the time in which an inherited sheath would be replaced, on several tens of parents, with a measurement error clearly smaller than the differences between parents. Irvine-Fynn et al. (2011) tracked the movement of 50 granules a day on Svalbard and not their breakage; no record read here follows fragments.

## Extension of version 5.192

Specified in `SPEC.md` ("Extension of version 5.192"), whose expectations Y1 to Y3 were written before the run. Two additions: X1, the confusion matrix per true world for n_granules in {40, 80} x sd_measure in {1.0, 2.0} at two time points (t = 0, 4); X2, a noise-aware classifier (bootstrap standard errors, `n_boot` = 100 resamples of the parents, drawn from the case's `observer` stream, so the dynamics stream is untouched) run on the same 600 cases per design beside the first classifier, with the same thresholds, nothing retuned. Self-test S6 (added to `--self-test`): with `sd_measure` = 0 and `sd_regrow` = 0 the bootstrap SE of an F-world ICC is 0 and the aware classifier answers F. The parameters are under the `extension` key of `scenario.json`; the default run is unchanged. All numbers are synthetic.

```sh
python simulations/fragment-inheritance/run.py --extension     # about 35 s on one core
python simulations/fragment-inheritance/run.py --self-test     # now also S6
```

This README does not say whether Y1 to Y3 held.

### Expected output of --extension

```
fragment-inheritance, extension of version 5.192 (all numbers synthetic)

n_blind=600 cases per design, n_boot=100 bootstrap resamples of the parents, thresholds as in the default scenario (icc_threshold=0.4, fall_threshold=0.25), time points=[0.0, 4.0]

X1. Confusion matrices (counts of cases; rows true world, columns answer)
sd_measure=1.0 n_granules=40 time points=2  [synthetic]
first classifier:
true        ans F      ans S      ans R  ans unres
F              84         15         62         25
S               0        154         37          8
R               0         34        180          1
noise-aware classifier:
true        ans F      ans S      ans R  ans unres
F              32          0         18        136
S               0         86         23         90
R               0          7        186         22

sd_measure=1.0 n_granules=80 time points=2  [synthetic]
first classifier:
true        ans F      ans S      ans R  ans unres
F              93          5         63         25
S               0        176         18          5
R               0         16        199          0
noise-aware classifier:
true        ans F      ans S      ans R  ans unres
F              27          1          8        150
S               0        118         13         68
R               0          1        212          2

sd_measure=2.0 n_granules=40 time points=2  [synthetic]
first classifier:
true        ans F      ans S      ans R  ans unres
F               4         23        147         12
S               1         69        129          0
R               0         42        173          0
noise-aware classifier:
true        ans F      ans S      ans R  ans unres
F               0          3        119         64
S               0         15        131         53
R               0          6        184         25

sd_measure=2.0 n_granules=80 time points=2  [synthetic]
first classifier:
true        ans F      ans S      ans R  ans unres
F               0         13        171          2
S               0         77        122          0
R               0         19        196          0
noise-aware classifier:
true        ans F      ans S      ans R  ans unres
F               0          1        149         36
S               0         12        157         30
R               0          1        213          1

X2. First and noise-aware classifier on the same cases (percent)
sd_meas n_gran  1st corr 1st wrong 1st unres   aw corr  aw wrong  aw unres
   1.00     40      69.7      24.7       5.7      50.7       8.0      41.3
   1.00     80      78.0      17.0       5.0      59.5       3.8      36.7
   2.00     40      41.0      57.0       2.0      33.2      43.2      23.7
   2.00     80      45.5      54.2       0.3      37.5      51.3      11.2

Target: correct >= 80% and wrong <= 5%  [synthetic]
sd_measure=1.0 n_granules=40: first: does not reach, aware: does not reach
sd_measure=1.0 n_granules=80: first: does not reach, aware: does not reach
sd_measure=2.0 n_granules=40: first: does not reach, aware: does not reach
sd_measure=2.0 n_granules=80: first: does not reach, aware: does not reach
```

## The result of the extension beside the expectations (coordinator, version 5.192)

Written on 2 December 2026 after the run above; the expectations Y1 to Y3 (in `SPEC.md`) were not changed.

- **Y1 failed.** At `sd_measure` 2.0 the share of confidently wrong answers with the noise-aware classifier is 43.2 percent at 40 granules and 51.3 at 80, against 57.0 and 54.2 for the first classifier; 25 percent or less was expected. Unresolved rose from 2.0 to 23.7 and from 0.3 to 11.2.
- **Y2 failed.** At `sd_measure` 1.0 and 80 granules, correct answers fall from 78.0 to 59.5 percent, 18.5 points, where less than 10 was expected. Wrong answers fall from 17.0 to 3.8 percent and unresolved rise from 5.0 to 36.7.
- **Y3 holds.** No design reaches 80 percent correct with 5 percent or fewer wrong, with either classifier. The aware classifier reaches the wrong-answer limit at 80 granules and `sd_measure` 1.0 (3.8 percent) and not the correct-answer one (59.5).
- **X1, read per world.** At `sd_measure` 1.0, R is told from the others (180 of 215 correct at 40 granules, 199 of 215 at 80), and F is the hard case: 62 of 186 answered R at 40 granules and 63 of 186 at 80. At `sd_measure` 2.0, R is the answer for most cases of every true world: F to R 147 of 186 at 40 granules and 171 of 186 at 80, S to R 129 of 199 and 122 of 199.

**A reading made after the result, not tested.** Measurement noise lowers the ICC toward 0 whatever the world, so F and S read as R. That is a bias, and a bootstrap standard error measures a spread around the biased value, so it cannot reveal it: the aware classifier became less often wrong only by becoming silent more often. A classifier told the measurement noise, correcting for the attenuation, is the next step and has not been written.

## A classifier told the measurement noise (`--corrected`, version 5.193)

```sh
python simulations/fragment-inheritance/run.py --corrected     # about 2 s on one core
```

The classifier of the default run, applied to ICCs corrected for the measurement noise it is told (`sd_measure`): `ICC_true = ICC_obs * V / (V - sd_measure^2)`, with `V` the variance of all measurements at that time; the answer is *unresolved* when `V` does not exceed the noise variance. It is not told `sd_regrow` or `sd_parent`. Thresholds are those of the default scenario, not retuned. The designs and the cases are those of `--extension`. The expectations W1 to W3 are in `SPEC.md`, written before the run. Self-test S7: with no noise it equals the first classifier on 180 cases. All numbers are synthetic.

### Expected output of --corrected

```
fragment-inheritance, corrected classifier of version 5.193 (all numbers synthetic)

n_blind=600 cases per design, time points=[0.0, 4.0]; the classifier is told sd_measure and corrects the ICC for it; thresholds as in the default scenario (icc_threshold=0.4, fall_threshold=0.25)

C1. Confusion matrices of the corrected classifier (counts; rows true world, columns answer)
sd_measure=1.0 n_granules=40 time points=2  [synthetic]
true        ans F      ans S      ans R  ans unres
F             169          8          7          2
S              70        109          7         13
R              15         68         84         48

sd_measure=1.0 n_granules=80 time points=2  [synthetic]
true        ans F      ans S      ans R  ans unres
F             182          2          1          1
S              55        137          1          6
R              13         72        108         22

sd_measure=2.0 n_granules=40 time points=2  [synthetic]
true        ans F      ans S      ans R  ans unres
F              94         28         35         29
S              33         63         21         82
R               9         35         28        143

sd_measure=2.0 n_granules=80 time points=2  [synthetic]
true        ans F      ans S      ans R  ans unres
F             123         24         32          7
S              44         68         13         74
R              15         38         44        118

C2. First and corrected classifier on the same cases (percent)
sd_meas n_gran  1st corr 1st wrong 1st unres  cor corr cor wrong cor unres
   1.00     40      69.7      24.7       5.7      60.3      29.2      10.5
   1.00     80      78.0      17.0       5.0      71.2      24.0       4.8
   2.00     40      41.0      57.0       2.0      30.8      26.8      42.3
   2.00     80      45.5      54.2       0.3      39.2      27.7      33.2

Target: correct >= 80% and wrong <= 5%  [synthetic]
sd_measure=1.0 n_granules=40: corrected: does not reach
sd_measure=1.0 n_granules=80: corrected: does not reach
sd_measure=2.0 n_granules=40: corrected: does not reach
sd_measure=2.0 n_granules=80: corrected: does not reach
```

## The result of the corrected classifier beside the expectations (coordinator, version 5.193)

Written on 2 December 2026 after the run above; the expectations were not changed.

- **W1 holds, narrowly.** At `sd_measure` 2.0 the wrong answers are 26.8 percent at 40 granules and 27.7 at 80, above 25 as expected, against 57.0 and 54.2 for the first classifier.
- **W2 failed.** At `sd_measure` 1.0 and 80 granules the corrected classifier gets 71.2 percent correct, as expected, and 24.0 percent wrong, where 10 or fewer was expected; the first classifier has 78.0 and 17.0, the error-aware one 59.5 and 3.8.
- **W3 holds.** No design reaches 80 percent correct with 5 percent or fewer wrong.

**A reading made after the result, not tested.** Knowing the noise removes about half of the confidently wrong answers at the higher noise, by going silent (42.3 and 33.2 percent unresolved), and it makes the classifier **worse** at the lower noise (wrong 29.2 and 24.0 against 24.7 and 17.0): dividing by `V - sd_measure^2` multiplies the sampling error of the ICC, and the thresholds then lie inside it. The attenuation was a bias, as supposed in version 5.192, and removing it trades it for variance. What the design needs is less noise or more fragments per parent, not a cleverer classifier.


## Variant of 3 December 2026: R against F and S, and a classifier told the noise that also abstains (T-0292)

Predictions were written first and committed alone (`predictions-3dec2026.txt`). **A model of this repository's own assumptions on synthetic inputs, not a measurement.** Scenario `scenario-3dec.json` (the default scenario plus a block `variant_3dec`). Seed 20261202, 600 blind cases per cell (186 F, 199 S, 215 R per cell: the same cases in every cell of one design), time points 0 and 4 (twice tau).

- `python simulations/fragment-inheritance/run.py simulations/fragment-inheritance/scenario-3dec.json --per-world --out results/per-world.csv` prints, per true world, how many cases were answered F, S, R or unresolved by the first classifier and the corrected one (version 5.193), for sd_measure 0.5, 1.0, 2.0 and 20, 40, 80 granules. About 10 seconds. Output in `results/per-world.txt`.
- `... --corrected-aware --out results/corrected-aware.csv` adds a fourth classifier, told the noise and abstaining by a margin: the ICC is corrected for the noise and a bootstrap over parents (100 resamples) gives the standard error of the corrected ICC; a threshold has to be cleared by one standard error. It is run beside the first, the corrected and the version-5.192 aware classifier on the same cases. About 2 minutes. Output in `results/corrected-aware.txt`; its first, corrected and aware rows reproduce the numbers of versions 5.192 and 5.193.

**E2 read per world (first classifier).** R answered R: 75, 86, 96 percent at sd_measure 0.5 with 20, 40, 80 granules (161/215, 185/215, 206/215); 72, 84, 93 at 1.0; 72, 81, 91 at 2.0. F answered R: 3, 0.5, 0 percent at 0.5; 32, 33, 34 at 1.0 (59/186, 62/186, 63/186); 70, 79, 92 at 2.0. S answered R: 0.5, 0.5, 0.5 at 0.5; 19, 19, 9 at 1.0; 54, 65, 61 at 2.0. So R is found at every noise level (80 percent or more from 40 granules), but R "separates from F and S" only at 0.5: at sd_measure equal to sd_parent a third of F and a fifth of S are answered R, and at twice, most of them. The correct reading of E2 is: it holds at sd_measure 0.5 from 40 granules, holds in part at 1.0, fails at 2.0. R is also taken for S: 30/215 at 0.5 with 40 granules, because the fall rule fires.

**Corrected classifier per world.** It cuts F and S answered R (at 1.0 and 40 granules: F 62 to 7, S 37 to 7) but at the price of calling R, S and F by each other: at 1.0 and 40 granules R answered R falls from 180 to 84 of 215 and 48 are unresolved, and S answered F rises to 70 of 199.

**Corrected + aware classifier (told the noise and abstaining).** Wrong answers: 0.7 and 0.5 percent at sd_measure 1.0 (40 and 80 granules), 1.5 and 0.8 percent at 2.0. The price: 79.7, 66.3, 97.8, 97.7 percent unresolved; correct answers 19.7, 33.2, 0.7, 1.5 percent. So the confident wrong answers do become unresolved, and nearly everything else does with them. No classifier in these cells reaches correct >= 80 with wrong <= 5.

**Predictions against results.** A1 held for the first classifier (R answered R at least 80 percent and F and S answered R below 1 percent from 40 granules at sd_measure 0.5) and failed for the corrected classifier (R answered R 68 and 78 percent at 40 and 80 granules). A2 held. A3 held for the first classifier (F and S answered R 79 and 65 percent at 40 granules, 92 and 61 at 80; 70 and 54 at 20). A4 held. B1 held (wrong below 15 percent at 2.0, below 8 at 1.0 with 80 granules: 1.5, 0.8 and 0.5). B2 held, far more strongly than predicted (66 to 98 percent unresolved). B3 held.

**What this is not.** It does not show that a smarter classifier can recover the F/S/R answer at high noise; it shows that in this model the information is not there at 2.0 and a classifier told so says nothing. It does not read any real granule.

**For T-0296, what observation would tell the carriers apart, in the terms of this model.** The three worlds are the three things a fragment can carry: F, a parental trait that stays (read as transferred filaments or anything permanent); S, an inherited trait that fades with time constant tau (read as an inherited sheath); R, no parental trait, only the environment (read as recolonisation). The observation that separates them is the same in every case: the binding capacity of several fragments of each of many identified parent granules, measured at least at two times that span about tau, with the measurement error known from repeats of the same fragment and smaller than the spread between parents (sd_measure at most about half of sd_parent), on at least 40 parents (80 at that noise to reach the target in the earlier grid) from one setting. Fragments from one parent staying alike at both times says F; alike at first and not at the second says S; not alike from the first measurement says R. The model cannot tell filaments from a permanent sheath, because both are F here, and it cannot give tau: that distinction would need a measurement of the material itself (stained filaments, labelled sheath), which this model has no input for. T-0296 is answered to this extent only; no field data follow fragments (see above).
