# Specification: `persistence-through-exchange`

Written by the coordinating assistant in version 5.190, on 2 December 2026, before any code. A change is made here first.

## Question
The second step of the classification by steps asks that one object keep a function while its material is replaced. In a record, that is easily confused with an object that ended and a new, similar one forming in its place. **Which measurement tells persistence (P) from replacement (R), and how much of it is needed?** The result is the minimal measurement, so that the criterion of the article can name what a record must hold.

## Files and CLI
As in `simulations/granule-growth-or-sorting/SPEC.md`.

## Model (all inputs parameters; defaults synthetic)
- An object holds `n_units` units of material. Per unit time each unit is replaced with probability `turnover` (`dynamics` stream). Every unit carries a label: original or new.
- Function `F(t)`: in P, `F0 + drift`, where `drift` is a slow random walk with step `sd_drift`; function is continuous.
- In R: the object ends at a time `T_end` drawn uniformly over the horizon (`params` stream). Function falls to 0 for a gap `gap` (possibly shorter than the sampling interval). A new object then forms at the same place with all units new and its own function drawn from `Normal(F0, sd_new)`.
- `horizon` time units.
- Observer, at `n_samples` equally spaced times, measures one or more of:
  - `function`: `F(t)` with noise `sd_measure` (always);
  - `label`: the share of original units, with noise `sd_label` (if `observe_label`);
  - `continuous`: whether the object was seen continuously between samples, i.e. whether a gap fell between two samples (if `observe_continuity`).

## Outputs
1. Blind test (`core.blind_test`) over P and R, for a grid of designs: `n_samples` in a list, `observe_label` on or off, `observe_continuity` on or off, `turnover` in a list. Classifier rules, stated in the README:
   - a sampled function of 0, or a break in continuity, means R;
   - with labels: a share of original units that falls to 0 between two samples while the previous sample was above `label_floor` means R; a smooth decline consistent with `exp(-turnover * t)` means P;
   - with continuity observed: no break anywhere over the horizon means P (added in version 5.190, see below);
   - otherwise `"unresolved"`. With function only and no gap sampled, P and R look alike; the classifier must say so.

   **Correction of version 5.190, made after the first run had been seen, 2 December 2026.** The rules as first written had no rule by which continuity could ever answer P: an object seen without a break over the whole horizon came out `"unresolved"`, so continuity alone could reach at most the share of R cases, 49 percent of the first run. That is a defect of the rules, not a property of the observation: in this model R always ends inside the horizon, so an unbroken record excludes it. The rule above is added; the first run's tables are kept in the README beside the corrected ones. The expectations below are not changed.
2. For each design: correct, wrong, unresolved. Then the smallest design reaching correct ≥ 80 percent and wrong ≤ 5 percent, or the statement that none does.

## Self-test
- S1. With `turnover = 0` and no end (`T_end` beyond the horizon), P and R give identical observations for the same streams, and the classifier answers `"unresolved"` for both. (From the correction of version 5.190: the answer is checked with continuity not observed, because an unbroken record observed now answers P by the added rule; the identity of observations is still checked with continuity on.)
- S2. With `sd_label = 0`, the label share in P follows `(1 - turnover) ** t` in expectation (within 3 standard errors over replicates).
- S3. Same seed, identical output.

## Expectations, written 2 December 2026 before anything was run
- E1. Function alone, sampled less often than the gap, cannot tell P from R: wrong or unresolved in most cases.
- E2. Labels alone separate P from R when turnover is slow relative to the sampling interval, and fail when turnover is so fast that the original share is near 0 before the first sample after `T_end`.
- E3. Continuity observation alone separates them whenever the gap is longer than the sampling interval, whatever the turnover.
- E4. No design that lacks both labels and continuity reaches the threshold.

## Extension of version 5.192, written on 2 December 2026 before it is run

The unbroken-watch rule decided every case because continuity was observed without error. Two error rates are added, **per interval between two samples**: `p_miss_break` (an interval in which a break fell is reported as unbroken) and `p_false_break` (an unbroken interval is reported as broken). Both default to 0, which must reproduce the corrected run exactly. The classifier is unchanged.

Grid, label observation off, continuity on, `turnover` 0.03: `n_samples` in {3, 7, 13, 31} x `p_miss_break` in {0, 0.1, 0.3} x `p_false_break` in {0, 0.02, 0.1}. Print correct, wrong and unresolved for each, and the smallest design reaching 80 percent correct with 5 percent or fewer wrong, if any. Self-test S4: with both rates 0 the output equals the corrected run's for the same design.

Expectations, written before the run, from arithmetic on the model's own definitions and not from a run, so approximate:
- **Z1.** With `p_false_break` 0 and `p_miss_break` 0.3, the share of wrong answers is about 15 percent at 3 samples, where the gap falls in one interval, and falls to a few percent at 31 samples, where the gap spans several intervals and must be missed in each.
- **Z2.** With `p_miss_break` 0 and `p_false_break` 0.02, the share of wrong answers **rises** with the number of samples: about 1 percent at 3 and above 15 percent at 31, because each of the intervals of an unbroken object is another chance of a false break. Watching more often makes the rule worse.
- **Z3.** With `p_false_break` 0.1, no design in the grid reaches the target, at any number of samples.
