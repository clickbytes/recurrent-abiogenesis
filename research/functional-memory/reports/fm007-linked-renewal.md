# FM-007: linking object identity, active material and function

Date: 2026-11-30. Completed under the [FM-007 plan](../FM-007-PLAN.md), committed before quantitative reanalysis but after initial source discovery. [Polish results](../FM-007-PL.md), [source audit](../SOURCES-FM007.md), and [reproducible calculation](../analysis/fm007/README.md) are complementary parts of this iteration.

## Scope and result

The target is a longitudinal observation of one natural gel or explicitly bounded organisation. Natural aquatic particles, engineered gels, biological matrices and inorganic catalysts were screened separately. No retained natural-gel dataset closes identity, quantified old/new active-material discrimination, and the same functional endpoint through that interval. This is a bounded retrieval result, not a universal absence claim or evidence against chemical renewal.

Chung's electrode-scale preparation provides a quantitative exchange/function comparator. Rovers's microgels are the closest screened platform for a carrier-specific extension. Reichhardt's aggregate and Nakashima's droplets reveal why stain history and local fluorescence recovery cannot substitute for molecular history. The primary-source details, denominators, supplement corrections and uninspected archives are recorded once in the source audit rather than combined into a fictitious cross-publication trajectory.

## Two inferences with different requirements

**A. Co-observed exchange and function.** A defined organisation persists, a measured part of its relevant material is replaced, and its function is measured before and after the exchange. Partial exchange can satisfy this observation. Neither complete replacement nor a universal percentage is required.

**B. Functional renewal beyond the old-material explanation.** The function cannot be explained by residual old active material and measured environmental support alone. This is stronger than A. It requires a causal control or a justified bound, not merely a smaller residual tracer signal. It also does not by itself establish autonomous synthesis, historical memory, reproduction or independent origin.

This distinction protects against moving the criterion after reading a promising paper. A can be recorded positively without claiming B. A missing specimen-level join remains a data limitation even if the group-level mechanism is persuasive.

State the level at which material is called old or new. A newly assembled polymer can reuse old monomers; it need not contain newly imported atoms. Conversely, exchanging a proton or a companion dye does not establish a newly assembled functional polymer. Recycling, chain rebuilding and external replacement are different mechanisms to trace, not automatic grounds for excluding renewal.

## A quantitative null that can actually fail

Let `O_max` bound remaining old active material, let `E` describe allowed environmental support, and let `B_old(O_max, E)` be a justified upper envelope of function under the specified old-material explanation. Let `F_min` be a lower bound for the measured post-exchange function on the same measurement scale. Then

`F_min > B_old(O_max, E)`

rejects that particular old-material-plus-environment explanation, provided the bounds cover the relevant uncertainties and alternatives. It is not automatically a proof of the proposed renewal mechanism. Unmeasured enzymes, changed geometry or incoming already active molecules can require an expanded null.

Do not silently substitute `B_old = O_max × constant`. Mechanical cohesion, catalysis and adhesion can be nonlinear, cooperative or saturated. A persistent minority can supply disproportionate function. The bounding control should match organisation, accessible sites, environment and possible selection of the residual population. Equal total masses need not imply equal functional capacities.

In the conditional additive case, write `F = O a_old + N a_new + F_environment`. Without an independent constraint on `a_old`, one observed value of `F` and estimates of `O` and `N` cannot allocate the contributions. This is an identifiability statement, not an assertion that the old-material explanation is biologically or chemically most likely.

### Numerical illustration, not a fitted mechanism

The archived calculation divides Chung's group-level activity retention by group-level residual 56Fe signal. It yields approximately 3.82. If the signal were proportional to the relevant old pool and that pool supplied all activity at both endpoints, this would be the required ratio of average activity per unit residual pool to average activity per unit initial pool. Selective retention of initially more active constituents can explain the ratio without activation of any individual site.

This calculation assumes comparable normalisations and groups. It is not a measured site turnover frequency, a universal activity ceiling, a paired estimate or evidence that old sites actually carry all activity. The source's separate coverage/activity relationship supports Fe involvement; it does not automatically bound a selected residual subset. No isotope-purity correction, full-carrier replacement fraction or uncertainty interval was inferred from incomplete calibration metadata.

## Minimum linked record for the next archive

| Field | What must be preserved |
| --- | --- |
| `organisation_id`, `specimen_id`, `preparation_id` | The physical object, terminal assay specimen and independent preparation must remain distinguishable. |
| Organisation boundary | State whether the object includes a substrate, neighbouring gel, mineral, solution region or associated cells. |
| Time and tracking events | Record mergers, splits, departures, reappearance and ambiguity; never silently reconnect a new particle. |
| Functional endpoint | Same calibrated observable and unit before/after; distinguish continuity from later recovery. |
| Active carrier | Polymer backbone, active motif, enzyme, bound ion or other causal constituent; record how its role was established. |
| Old and new material | Age level (atom, molecule, polymer or organisation), actual tracer target, absolute/relative scale, feed purity, residual inventory, detection limits and losses. |
| Tracer validity | Separate material loss from bleaching, tag detachment, epitope accessibility, exchangeable hydrogen and local diffusion. |
| Inputs and outputs | External ready-made polymer, simpler precursors, energy, soluble catalysts, recapture and waste. |
| Cells and support | Producer activity and extracellular products, plus controls for resident cells and support surfaces. |
| Join and replication | Explicit matching between imaging, function and terminal composition; images and cycles are not independent preparations. |

A final destructive assay can be linked to the preceding function history of the same specimen. It precludes later fate observation, but it does not invalidate the endpoint. Comparing independently destroyed specimens instead requires an explicit exchangeability assumption. The current catalyst workbook does not supply the required function–composition crosswalk.

## Decision for the next iteration

Prioritise a **carrier-specific test of one microgel function**, using isotope/material accounting as the measurement reference. Before any curve fitting, determine whether the candidate archive contains the required joins and measures the carrier rather than a companion stain. If it does not, write the missing measurement as a prospective protocol and retain the result as partial.

For natural gels, biochemical databases can narrow carrier selection and environmental confounding. They cannot reconstruct an individual object's absent history. Do not equate imported ready-made active material, local synthesis from precursors and recovery of released old molecules. Each can sustain an organisation but bears differently on the precursor hypothesis.

If A or B is later demonstrated, a comparison of different histories under common later conditions is still required for functional memory. Propagation and independent origin retain their separate gates. FM-Q10 stays open, and FM-Q06, FM-Q16 and FM-Q20 are not closed by this work.

## Execution boundary

No laboratory measurements, natural discoveries, messages to authors or field rates are reported. Only the original Chung Fig. 2 numerical workbook was reanalysed in FM-007. Missing microscopy trajectories were not invented or digitised into a replacement-rate fit. Search queries, reading levels and rejected near-matches are archived. The manuscript, evidence grades and master branch remain outside this iteration's changes.
