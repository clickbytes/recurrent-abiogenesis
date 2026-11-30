# FM-002 — Before replication. English translation of the Polish research synthesis

**30 November 2026. Working material. Theoretical study and data reanalysis, unpublished and without peer review.** The Polish record preserves the substance of the discussion after FM-002, replacing conversation links with durable DOIs and repository paths. The technical report, code and data were committed at ed27b25. The synthesis introduced no new computation or empirical result. [Polish original](FM-002-PL.md) · [Original technical commit](https://github.com/clickbytes/recurrent-abiogenesis/commit/ed27b25cde2f66a4e577237566c74143f4ef0aef)

## Principal result

Looking upstream of replication has a specific research rationale. An experiment shows a transition between a nonreplicating organisation and a replicator. New calculations identify points where such a transition can stall.

> Prior chemical organisation can change the conditions for replication to arise and become established. Transmission of acquired functional differences is a further transition requiring its own explanation.

This develops the original hypothesis. Contemporary recurrent abiogenesis remains unproven. The mechanism to seek, model and attempt to falsify is now more specific. FM-002 reviewed primary sources, audited published models, recalculated experimental data and produced mathematical analyses and simulations. [Technical report](FM-002.md) · [Source ledger and reading levels](SOURCES-FM002.md) · [Code and data](analysis/fm002/README.md)

## 1. What needs explanation?

| Transition | Research question | Insufficient observation |
| --- | --- | --- |
| Seed formation | Where does the first constituent or organisation enabling self-replication come from? | Growth after supply of a ready-made seed. |
| Establishment | Does renewal outweigh degradation, dilution and material loss? | A brief increase in abundance or a feasible reaction balance. |
| Transmission of differences | Can a new function or organisation persist as a recognisable variant through transmission? | Repeated recreation of one state by the environment. |

This gives the “seed” intuition a precise meaning. A precursor merits study before it copies a genome or possesses heredity. It might retain catalysts, concentrate substrates, organise a surface or change which reactions are accessible. It might later acquire the capacity to copy some organisation.

A changing composition alone cannot establish Darwinian evolution, which requires inherited differences and differential success of their carriers. Earlier stages concern chemical transformations, emergence of functions and selection by persistence. Demonstration of transmission would justify speaking of heritable variation. We can test each capacity before deciding whether a precursor is alive. [FM-001](THEORY.md)

## 2. Closest experimental counterparts

### Nonreplicating organisation can precede a replicator in the same chemistry

In Jin and colleagues' 2024 study, one designed building block forms a folded 15-unit structure (a foldamer) and six-membered rings that assemble into self-replicating fibres. The foldamer can appear first and its material can subsequently feed replicator formation. Changes in pH, stirring and addition of a photoacid allow the dominant organisation to switch. The process can be reversible. [Jin et al., JACS 2024](https://doi.org/10.1021/jacs.4c09114)

Replication can thus be a property of a later organisation. The experiment shows redistribution of a material pool between structures. Transfer of the foldamer's identity, information or beneficial function remains unproven. It could simply store feedstock. Does prior organisation increase the probability of first successful establishment at comparable later conditions and resources?

The larger structure need not replicate more readily. The smaller oligomer is the replicator here, and energy supply can favour the nonreplicating state. Size, energy and time provide no single measure of progress.

### A mineral can carry the effects of a previous environment

In de Jong and colleagues' 2025 study, prior exposure of a mineral to catalysts changes the later formose reaction, a network converting formaldehyde into a mixture of sugar-related compounds. The surface retains catalytic material and can support subsequent reaction without fresh catalyst in solution. Reagents and an initiating sugar were still supplied. This is measured chemical history dependence. Retained catalyst leaves self-renewing memory and heredity open. [de Jong et al.](https://doi.org/10.1002/anie.202504659)

Conditions relevant to a precursor need not coincide. A surface could accumulate constituents in one environment and use them in different chemistry after conditions change. The microenvironment's history itself becomes an object of study.

Vinogradoff and colleagues (2024) demonstrated olivine-assisted glycolaldehyde formation from formaldehyde without an initial supply of glycolaldehyde, addressing a difficult initiation step. Compatibility of the two experimental systems still needs to be tested. [Vinogradoff et al.](https://doi.org/10.1016/j.epsl.2023.118558)

## 3. Reanalysis of the reaction database

Peng, Linderoth and Baum (2022) provided a network and example balances for seed-dependent autocatalytic systems. They distinguish network structure from kinetics. We independently reconstructed the source tables. [Peng et al.](https://doi.org/10.1371/journal.pcbi.1010498)

| Check | Result |
| --- | ---: |
| Directed reactions | 717 |
| Named network entities | 277 |
| Reachability from the authors' input set alone | 5 entities, 0 reactions enabled |
| After addition of hydroxyl radical | 96 entities, 220 reactions |
| After subsequent seeding with glycolaldehyde | 14 additional entities and 35 additional reactions |
| Published positive net-production balances for internal constituents checked | 40 of 40 valid |

Here OH denotes the hydroxyl radical. Distinguish it from hydroxide ion. The entity count includes labelled energy carriers. We reconstructed reachability and checked the 40 supplied balances. The authors' full optimisation was outside this reanalysis.

### Effect of an omitted reaction

The original model omits a direct reaction from two formaldehyde molecules to glycolaldehyde:

$$
2\,\mathrm{H_2CO}\rightarrow\mathrm{C_2H_4O_2}.
$$

In a sensitivity test we added only this hypothetical entry. Once the first tier was active, the second became reachable without an externally supplied second-tier seed. Exactly the same 14 additional entities and 35 reactions became reachable, plus the new reaction. This establishes a structural property. No rate was assigned or adequate natural frequency demonstrated.

“Does this tier need an external seed?” can therefore become “Can a rare reaction produce a seed before the local opportunity for its maintenance ends?” A missing reaction, an unknown rate and a practically negligible rate have different meanings.

### Why these inputs cannot yield a realistic time simulation

All 717 entries in the Dummy_rate_const column have the placeholder value 0.01. The network supports structural questions. Measured kinetic constants would be required to predict persistence for a minute, a year or a million years. [Network audit](reports/autocatalytic_transition.md) · [Results](analysis/fm002/sdas/results.json)

## 4. A feasible autocatalytic network can fail to grow from a very small seed

The principal theoretical result concerns the network's first tier. Under mass-action kinetics, constant availability of the specified resources, no further internal sources and positive loss of every internal constituent, the state without internal constituents is locally stable.

There is a neighbourhood of low concentrations from which the system tends back towards extinction. A favourable network balance cannot guarantee growth from an arbitrarily small seed. The conclusion holds independently of the choice of positive reaction rates. Only 36 of the 220 reactions can contribute at first order in internal constituents. The other 184 require at least two internal reactants. In the relevant closed parts of the network, first-order reactions cannot sustain multiplication above losses. Treating water as a constant resource preserves the result. [Proof and structural verification](reports/autocatalytic_transition.md)

The theorem permits transient growth, persistence after larger seeding, surface concentration, confinement and different reagent or energy inputs. It supplies no minimum seed dose. A single molecule in a small volume has finite concentration. It cannot automatically be identified with a mathematically infinitesimal perturbation.

Mechanisms of concentration, retention and local supply that allow the threshold to be overcome are therefore worth studying. They may matter more to the earlier precursor than production of additional molecular species.

## 5. Seeded growth can mask difficult initiation

We independently implemented Liu and Sumpter's (2018) small chemical model, in which a network reproduces collectively without one molecule carrying out the whole copying process. It is an artificial chemistry with specified energies and rates. Its times have no natural-environment calibration. [Liu and Sumpter](https://doi.org/10.1074/jbc.RA118.003795)

### Growth after seeding

Across 32 independent stochastic realisations from the same initial state, we simulated 693,295 reaction events. Starting with one molecule of the constituent of interest, its median final abundance was about 2,726. Amplification was possible under these conditions. The model contains no heritable variants that would make these evolutionary histories.

### First seed formation

| Quantity | Model result |
| --- | ---: |
| Observation window for growth after seeding | $2\times10^{-7}$ seconds |
| Mean waiting time for first initiation through the high-barrier channel | About 14.8 hours |
| Probability of initiation in the short window above | About $3.75\times10^{-12}$ |

This disparity follows from the assumed energy barriers. It gives no duration for abiogenesis. Rapid seeded growth can reveal little about spontaneous initiation frequency.

### Losses and a longer cycle

We next examined a simplified cycle of successive reactions ending in a split into two seeds, with possible loss at every stage. For $m$ steps at rate $a$, a final split at rate $b$ and loss at rate $d$, the probability of completing a cycle before loss is

$$
p=\left(\frac{a}{a+d}\right)^m\frac{b}{b+d}.
$$

The mean number of new seeds is $2p$. Positive long-term survival probability under the branching approximation requires $2p>1$. At equal individual step rates and $b/a=1001.001$:

| Steps before the split | Critical loss/step-rate ratio | Survival probability at $d/a=0.1$ |
| --- | ---: | ---: |
| 2 | About 0.414 | About 79% |
| 12 | About 0.0595 | 0% |

The longer cycle tolerates roughly sevenfold smaller relative losses. Complexity can increase if benefits cover the extra kinetic cost, for example through retention, faster reactions or more efficient supply.

We checked these relationships in 90,000 branching-process realisations. At criticality the probability of lasting survival is zero, yet the probability of reaching 64 active lines is 1/64 (1.5625%). A conspicuous transient bloom can precede extinction. The model assumes unlimited resources and independent lineages. [Original-code audit and model](reports/liu_audit.md) · [Results](analysis/fm002/liu_results.json)

## 6. A new function must benefit its carrier

Liu and colleagues (2025) studied events after replication appears. Synthetic replicators differ in activation of a supplied photocatalyst. Reaction products support formation of replication precursors, and controls address local use by the fibres that produce them. Does a function improve its carrier's prospects, or do its products disperse into the environment? [Liu et al.](https://doi.org/10.1038/s41929-025-01409-3)

### Recalculation

We retrieved final source tables and recomputed ratios from peak areas.

| Readout | With photocatalyst, mean | Control, mean | Ratio of means |
| --- | ---: | ---: | ---: |
| Figure 4e, hexamer/trimer ratio, 6 replicates per group | 1.235 | 0.502 | 2.46 |
| Figure 5e, ratio of two specified hexamer variants, 3 replicates per group | 0.463 | 0.239 | 1.94 |

For each dataset every treatment value exceeded every control value. The ratios quantify **compositional enrichment**. They cannot be read as fold changes in replication rate or in origin probability. The original chromatograms were not reprocessed. Small replicate counts and unverified batch independence limit further inference.

Local retention of benefits could link function with carrier success. Surfaces, fibres and condensates offer settings for this linkage before a cell membrane.

### Limit of the published model

The authors' archived model omits nucleation and starts with replicators present. It uses fractions including

$$
h_i=\frac{H_i}{\sum_j H_j}.
$$

Scaling all replicator abundances down by a factor of one trillion leaves some fraction-dependent coefficients unchanged. At exactly zero the expression becomes $0/0$. The model addresses population composition and leaves the transition from zero to the first replicator undefined. This extrapolation limit does not invalidate the experiment. We checked the code algebraically without running MATLAB. [Archived code](https://doi.org/10.5281/zenodo.15104674) · [Experimental audit](reports/empirical_bridge.md) · [Reanalysis results](analysis/fm002/empirical_results.json)

## 7. A specific candidate for modelling initiation

Kan et al. (2026) published a computational study of formose reaction mechanisms and barriers with an available microkinetic model. These are model inputs. A full set of measured environmental rates remains unavailable. We analysed a pinned input containing 28 reversible reactions and 28 constituents and checked the carbon balance throughout. [Kan et al.](https://doi.org/10.1021/jacsau.5c01359)

Although the example starts with added glycolaldehyde, the first three reactions include a route to it from simpler reagents. Removing the initial seed leaves an initiation channel. For this subsystem we derived the probability that an activated intermediate yields first product before returning to an earlier state. At the published parameters most attempts fail.

Shifting one barrier by ±2 kcal/mol changes the calculated success-weighted initiation-attempt flux about 21.5-fold in the respective direction. Both forward and reverse barriers were shifted to preserve the energy difference between states. This is sensitivity analysis. Experimental uncertainty requires separate measurements. Small changes in the catalytic environment could matter, so a unique origination frequency cannot be assigned without checking the barriers.

The input specifies 55 °C, a methods passage gives 65 °C and the energy-profile figure refers to 55 °C. We left this discrepancy unresolved. We did not repeat the quantum calculations, molecular dynamics or original Rust integration. [Microkinetic audit results](analysis/fm002/microkinetics/results.json) · [Technical report](FM-002.md)

## 8. Two directions with the strongest current basis

### FM-A. How prior organisation enables seed formation and establishment

This was the first choice for the next theoretical iteration. Mineral surfaces can preserve effects of prior conditions, specific initiation routes exist, and losses can prevent establishment despite favourable network structure.

Does surface history, concentration or catalyst retention increase the chance of establishing a regenerative module under explicit losses? Separate these factors:

$$
\text{rate of successful establishments}
\approx
\text{rate of seed formation}
\times
\text{probability of seed establishment}.
$$

This approximation applies to rare, approximately independent attempts under suitably specified conditions. A finite observation window also requires times for development and detection. Compare histories at comparable total resources and identical later forcing. Matching the entire microscopic state would remove the physical record of memory.

If longer retention explains the entire advantage, that narrows the stronger renewed-memory hypothesis and identifies a possible initiation mechanism. A useful result is a specified chemical module, explicit parameter range and calculated difference in first-establishment probability across histories. A well-supported absence of difference or lack of a feasible range also qualifies.

### FM-B. How an acquired function becomes locally beneficial and heritable

This harder question is more discriminating for the transition to evolution. The starting points are foldamer/replicator switching and local use of catalysis products. When does a function benefit its carrier, and can the difference pass to subsequent units?

A model needs a defined replicator-free state, explicit formation of first structures, absolute material quantities, product exchange and loss, at least two distinguishable organisational variants and a physical transfer mechanism. Compare equal total productivity with different local benefit retention. After transfer test whether the variant retains function while bounding passive carryover and common forcing.

In the simple cycle analysed here, different initial states converge on the same composition. The system amplifies material while losing alternative compositional identities. A discriminating result would show an acquired functional difference, its effect on propagation and its persistence across successive transfers. Establishing such heredity calls for deriving it from explicit physical mechanisms. Both tracks and their stopping or narrowing conditions remain recorded alongside unresolved earlier questions. [Question register](QUESTIONS.md)

## 9. Data priorities following FM-002

| Resource | Next extraction or recalculation |
| --- | --- |
| SDAS network and reaction sources | Assign conditions and evidence to initiating reactions. Distinguish unknown, omitted, slow and environment-specific reactions. |
| ChemOrigins | Use annotations to locate primary sources and reconstruct compatibility of temperature, pH, phase, concentration, catalysts and time for one small module. |
| Formose kinetic models | Reconcile barrier provenance, temperature, reversibility and externally maintained resources before joining modules. |
| Replicator-selection data | Retain independent preparation IDs. Separate composition from growth rate and first-structure formation. |
| Small-ribozyme data | Examine sensitivity of a defined copying function to sequence changes and errors. A single measured activity leaves complete replication open. |

One example is QT45, a 45-nucleotide ribozyme reported in 2026 that can catalyse synthesis of its sequence and complement under specified conditions. The reported yield (about 0.2% after 72 days), prepared substrates and laboratory selection illustrate the remaining requirements for sustained replication. The public sequencing archive was identified but not fully analysed. [Gianni et al.](https://doi.org/10.1126/science.adt2760)

## Deliverables and strength of the result

FM-002 recorded the [technical synthesis](FM-002.md), three audits of the [autocatalytic network](reports/autocatalytic_transition.md), [Liu–Sumpter model](reports/liu_audit.md) and [experimental transitions](reports/empirical_bridge.md), [four reproducible computational modules](analysis/fm002/README.md), source tables, versions and checksums, FM-A and FM-B with success and narrowing conditions, and a [reading, access and outstanding-analysis ledger](SOURCES-FM002.md).

All four modules reproduced their recorded results and python build.py --check passed in that iteration. Post-commit verification at ed27b25 confirmed 39 changed or added files and preservation of the other files from the earlier branch. This is the historical validation record. [Validation details](analysis/fm002/VALIDATION.md)

The most promising missing link is a mechanism by which prior chemical organisation increases the chance of replication arising and persisting and then connects a new function to a transmissible identity. The first part can already be examined with specified reactions, surfaces and loss models. FM-A therefore takes priority as a small, source-grounded model of initiation and establishment. FM-B supplies the further test for heritable variation.
