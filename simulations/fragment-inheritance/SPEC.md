# Specification: `fragment-inheritance`

Written by the coordinating assistant in version 5.190, on 2 December 2026, before any code. A change is made here first.

## Question
It has been proposed that cryoconite granules break and their fragments grow again. If fragments regain a capacity to bind grains, what carries it: (F) living filaments transferred with the fragment, which keep the parent's character; (S) an inherited sticky sheath, whose effect fades as it is replaced; or (R) recolonisation from the shared pool of the hole, with nothing inherited? No field record follows fragments. The model asks **which observation, of what size, would tell F, S and R apart**, so that the result is a prescription for a measurement.

## Files and CLI
As in `simulations/granule-growth-or-sorting/SPEC.md`: `run.py`, `scenario.json`, `README.md`, import `core`, standard library only, default run under two minutes, `--self-test`, `--out`.

## Model (all inputs parameters; defaults synthetic)
- One hole, `n_granules` parent granules. Each has a binding trait `b = E + u`, where `E` is the hole's shared environment (one value per hole, `params` stream) and `u ~ Normal(0, sd_parent)` the granule's own effect.
- Each parent breaks into `n_fragments` fragments (default 2).
- Fragment trait at time `t` after breakage, with `e ~ Normal(0, sd_regrow)` new for each fragment:
  - F: `E + u + e`
  - S: `E + u * exp(-t / tau) + e`
  - R: `E + e`
- Observer: measures every fragment at the times `times` with additive noise `Normal(0, sd_measure)`, and may lose a measurement with `p_missing` (`core.drop`). Only fragments and their parent labels are seen; the parent's own trait is not measured, unless `observe_parent` is true.
- Statistic: the correlation of sister fragments relative to non-sisters (an intraclass correlation, ICC, from a one-way ANOVA over parents), at each time in `times`.

## Outputs
1. ICC at each time for F, S and R, mean and 5–95 percent range over `replicates`, at the default sizes.
2. Blind test (`core.blind_test`) over worlds F, S, R for a grid of designs: `n_granules` in the scenario's list, `sd_measure` in its list, and number of time points 1, 2 or 4. Classifier: F if ICC stays above `icc_threshold` at every time, S if it falls by more than `fall_threshold` between the first and last time, R if the first ICC is below `icc_threshold`, else `"unresolved"`. With one time point S and F cannot be separated by construction, and the classifier must say `"unresolved"` there rather than guess. Print for each design: correct, wrong, unresolved.
3. The smallest design, in granules and time points, at which correct ≥ 80 percent and wrong ≤ 5 percent, or the statement that none in the grid reaches it.

## Self-test
- S1. World R with `sd_measure = 0`: ICC within its sampling error of 0 (|mean| < 3 standard errors over replicates).
- S2. World F with `sd_regrow = 0`, `sd_measure = 0`: ICC equals 1 to 1e-9.
- S3. World S at `t = 0` gives the same fragments as F for the same streams; at `t ≫ tau` it is within sampling error of R.
- S4. Same seed, identical output.

## Expectations, written 2 December 2026 before anything was run
- E1. With one time point, F and S cannot be told apart, at any size.
- E2. R separates from F and S with a few tens of parent granules when `sd_measure` is not larger than `sd_parent`.
- E3. Separating S from F needs at least two time points spanning about `tau`, and at that, more granules than separating R.
- E4. When `sd_measure` is twice `sd_parent`, no design in the default grid reaches the threshold.

## Extension of version 5.192, written on 2 December 2026 before it is run

Two additions, because the first run showed a noisy measurement gives confidently wrong answers and the table did not show worlds one by one.

- **X1.** For the designs `n_granules` in {40, 80} x `sd_measure` in {1.0, 2.0} x two time points, print the confusion matrix: rows true F, S, R; columns answer F, S, R, unresolved. This makes E2 readable per world.
- **X2.** A noise-aware classifier, run on the same designs and the same 600 cases per design as the first one. It computes the ICC at each time with a bootstrap standard error (`n_boot` resamples of the parents, with replacement, from the stream `observer`; default 100) and answers: R if `icc_threshold - ICC(t0) > 1 SE`; else F if `ICC(t) - icc_threshold > 1 SE` at every time; else S if `(ICC(t0) - ICC(t_last)) - fall_threshold > 1 SE` of that difference; otherwise `"unresolved"`. With one time point the F/S rule is not applied, as before. Print, for each design, correct, wrong and unresolved for the first and for this classifier side by side. Same thresholds, nothing retuned.
- **Self-test S6.** With `sd_measure = 0` and `sd_regrow = 0` the bootstrap standard error of an F-world ICC is 0 and the aware classifier answers F.

Expectations, written before the run:
- **Y1.** At `sd_measure` 2.0, the share of confidently wrong answers falls to 25 percent or less with the aware classifier (from 52 to 57 percent in the first run at two time points), and unresolved rises.
- **Y2.** At `sd_measure` 1.0 and 80 granules, the aware classifier loses less than 10 points of correct answers against the first.
- **Y3.** No design in the grid reaches 80 percent correct with 5 percent or fewer wrong at `sd_measure` 1.0 or 2.0.
