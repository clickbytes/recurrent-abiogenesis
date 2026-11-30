# Open questions

**Generated from `questions/` by `tools/questions.py`. Do not edit by hand.**

This is the branch point: where the thinking forks, what each fork would need to close, and what closing it would unblock. The same records render Section 22 of the manuscript.

| Status | Count | Meaning |
| --- | --- | --- |
| `open` | 12 | work can start now |
| `proposed` | 4 | raised, not yet argued in the manuscript |
| `answered` | 2 | settled as posed, residual task remains |
| `closed` | 2 | nothing left |

19 of 64 steps complete across 20 questions.

## The dependency graph

```
Q-001  At what rate do replicon lineages appear and disappear in nature?
  └─ unblocks Q-007  Is there any detector that does not assume the answer?
  └─ unblocks Q-010  Can a precursor and its product be captured in one series…
Q-020  Which presences and absences in the public data can be trusted?
  └─ unblocks Q-001  At what rate do replicon lineages appear and disappear in…
Q-013  Are species boundaries in the simplest organisms set by data or by a…
  └─ unblocks Q-001  At what rate do replicon lineages appear and disappear in…
Q-018  Which appearance events survive a change in the definition of a…
  └─ unblocks Q-001  At what rate do replicon lineages appear and disappear in…

independent: Q-004, Q-005, Q-006, Q-008, Q-009, Q-016, Q-019, Q-014, Q-015, Q-002, Q-003, Q-011, Q-012
```

## The questions

### [ ] Q-001 · At what rate do replicon lineages appear and disappear in nature?

**open** · threads T-03, T-11 · unblocks Q-007, Q-010 · blocked by Q-017, Q-020

Where it stands: The design is standard in virome work and the adjacent rates are published. The quantity itself has never been reported — including in the cohort where obelisk-alpha was first found, where persistence was measured and acquisition was not. Datasets: PRJNA398089 (762 runs, 104 donors, 98 with 3 or more dates), PRJEB90671 and PRJEB90631 (33 dates, one station, polyA-selected), PRJEB12234, ERP000118.

Closes when: A fitted appearance rate with an interval, against a measured detection floor — including a rate indistinguishable from zero, which would be the first real upper bound on origination in the present.

- [ ] **The event defined before anything is counted**: first detection, colonisation of a host, activation of material already present, appearance of a variant, or acquisition of a propagation route. These are different events and the model must say which
- [ ] Detection calibrated on positive and negative material (Q-020), without which an appearance and a change in what the method can see are indistinguishable
- [x] Qualifying public series identified with accessions (v2.6)
- [ ] Detection floor measured by matched-matrix spike-in dilution
- [ ] Per-visit catalogue built with the circularity and strand-co-occurrence detector
- [ ] Appearance and loss rates fitted with detection probability as a separate parameter
- [ ] Each appearance tested for a precursor that itself replicated

> ⚠ **Added in version 3.2, and it is a constraint on the model rather than on the data.** Three sampling dates and a fixed similarity threshold do not by themselves identify the parameters of a two-state model, and the quantity being modelled must be fixed first: the presence of one unit is not the same quantity as the number of units, and the two are not interchangeable. Published work on occupancy models also shows…

Full entry: [`questions/Q-001.md`](questions/Q-001.md)

### [ ] Q-020 · Which presences and absences in the public data can be trusted?

**open** · threads T-06 · unblocks Q-001

Where it stands: **The first task in the programme as of version 3.2 (D-0015).** One deposit is suitable: 41 sequencing runs — 27 RNA-seq, 8 whole-genome and 6 amplicon — covering derivatives of a known obelisk host that the original authors describe as positive and negative, together with medium controls. Nine total-RNA libraries, three of each kind, are enough to begin. Metadata have been checked; no raw reads have been analysed.…

Closes when: A map of the conditions under which a known presence becomes a negative result, and under which a negative control produces an apparent positive, reported per pipeline stage. A finding that every pipeline tested is stable across a stated range is equally useful, since it is what later dynamics…

- [x] Deposit identified and its metadata checked (v3.2)
- [ ] Nine total-RNA libraries analysed through each candidate pipeline
- [ ] Stage at which a known signal is lost, located by read-level dilution
- [ ] Apparent positives in negative controls counted
- [ ] The map written up, including the case where everything proves stable

> ⚠ The derivatives and the preparation variants are not independent instances of an obelisk arising, and the preparation variants differ in working day and fragmentation, so comparing them evaluates whole procedures rather than single factors. Six of the long-read sets are sequenced RT-PCR products rather than native long RNA. Read-level dilution locates a computational failure point; it does not reproduce extraction…

Full entry: [`questions/Q-020.md`](questions/Q-020.md)

### [ ] Q-004 · Does protein-state heredity occur outside cells?

**open** · threads T-03

Where it stands: The assay is established for one known agent; the novelty is its use as a discovery screen for unknown self-templating states. This remains the paper's strongest unexplored line.

Closes when: A seeded-amplification screen on environmental samples with serial transfer, against a floor established per matrix.

- [x] Method confirmed mature and already applied to soil and water (v2.3)
- [ ] Floor established per matrix
- [ ] Screen run with serial transfer

> ⚠ Soil matrices inhibit these assays and performance depends on clay and silt content, so the threshold must be recalibrated per texture. Cheaper in water and pore fluid than in sediment.

Full entry: [`questions/Q-004.md`](questions/Q-004.md)

### [ ] Q-005 · How many particles are active but yield no reads?

**open** · threads T-06

Where it stands: The method is mature: activity labelling with sorting and sequencing raised the estimate of the translationally active soil fraction to 25 to 70 percent against earlier figures of 0.1 to 2 percent.

Closes when: A count of labelled particles against particles yielding assignable sequence, from data already collected.

- [x] Method located; the paper's standing complaint that none existed withdrawn (v2.3)
- [ ] Re-analysis for labelled particles yielding no assignable reads

> ⚠ Published studies compare activity with read abundance within known taxa. The quantity this line needs is the count that yields no assignable reads at all.

Full entry: [`questions/Q-005.md`](questions/Q-005.md)

### [ ] Q-006 · Would a polymer of the other handedness be detectable at all, and at what abundance?

**open** · threads T-06

Where it stands: Open as a measurement, closed as an idea. Cite the proposal and drop any implication of novelty.

Closes when: A spike-in of a defined mirror-image polymer into a real sample, recording the pipeline stage at which it disappears.

- [x] Primary reference for the chiral-detection proposal identified (v2.6)
- [ ] Spike-in through a standard pipeline
- [ ] Chiral measurement on an environmental polymer fraction

> ⚠ The chiral half of this question duplicates a published proposal, which reports no detection and no validated field threshold. The spike-in half appears unreported.

Full entry: [`questions/Q-006.md`](questions/Q-006.md)

### [ ] Q-007 · Is there any detector that does not assume the answer?

**open** · threads T-06, T-13 · blocked by Q-001

Where it stands: Answered as a statistic and standing as a warning. Annotation rates run from about 2 to 16 percent depending on method and definition.

Closes when: A detector keyed on a physical property rather than on similarity, with its recall for known entities measured.

- [x] Two classes identified: physical-property detectors and untargeted chemistry (v2.3)
- [ ] Recurring unassigned features in untargeted archives screened for polymer-consistent mass and isotope pattern

> ⚠ **The unassigned fraction of any archive is a reservoir of artefacts before it is a reservoir of unknowns.** One re-analysis raised annotation of a data set from 9 percent to over 50 percent by assigning dark signals to reactions occurring during the measurement itself. This is the nanobacteria lesson in a second discipline.

Full entry: [`questions/Q-007.md`](questions/Q-007.md)

### [ ] Q-008 · Has the rate ever been zero?

**open** · threads T-05

Where it stands: A borrowed frame, not a novelty, for the deep past. Untouched for the present.

Closes when: An upper bound on *r* per epoch, and whether any proposed sterilisation interval leaves a detectable signature.

- [x] Established as a live debate in the Hadean-impact literature (v2.3)
- [ ] Bounds per epoch for the occupied Earth
- [ ] The present-day form, where the limiting factor is an occupied biosphere rather than sterilisation

> ⚠ One analysis finds no plausible situation in which the early Earth's habitable zone was fully sterilised, and subsurface habitability is modelled as growing continuously. This removes the cleanest mechanism for a gap.

Full entry: [`questions/Q-008.md`](questions/Q-008.md)

### [ ] Q-009 · Does the biosphere raise or lower the rate, and can the two effects be separated?

**open** · threads T-05, T-11

Where it stands: Open, with both factors partly measured and the product unmeasured. The loss side has a gradient: ribosomal RNA half-lives of 5.72, 18.71 and 30.70 hours in natural, diluted and artificial water.

Closes when: A curve of origination and establishment against biological density, measured with one detector across a graded series of settings.

- [x] Supply and loss values located in the primary literature (v2.6)
- [x] One measured gradient of loss against microbial density found (v2.6)
- [ ] The supply side on the same gradient
- [ ] The product measured against density

> ⚠ **The two factors are not separable from their product**: every supply value has a loss value consistent with the same measurement. And if the rate in a lifeless setting is identically zero, no finite supply term describes a route that exists only because the biosphere does — which is the paper's own central claim. The multiplicative form cannot represent it.

Full entry: [`questions/Q-009.md`](questions/Q-009.md)

### [ ] Q-010 · Can a precursor and its product be captured in one series of observations outside a flask?

**open** · threads T-03, T-11 · blocked by Q-001

Where it stands: Open. Archived series are the only place it could be met retrospectively.

Closes when: An appearance in a dated series whose precursor is identified in the same material and shown not to have replicated.

- [x] Established as part 2 of the three-part test, met by no natural record (v2.1)
- [ ] Archived series searched for the pairing

> ⚠ This is the same work as Q-001 done twice over, once for rates and once for lineage. It is the only part of the three-part test that no natural record meets.

Full entry: [`questions/Q-010.md`](questions/Q-010.md)

### [ ] Q-016 · What distinguishes an RNA that yields a single product from one that sustains successive generations?

**open** · threads T-03, T-11

Where it stands: **The central mechanistic question, and the one this paper would now put first.** Two results point at the host apparatus rather than at the RNA: a bacterial polymerase extends RNA on an RNA template, reportedly without visible inhibition by promoter-bearing DNA; and a plant polymerase is reported to reorganise while copying a viroid, with a host factor mediating the RNA contact, the structural part resting on…

Closes when: A demonstration, for one specified RNA in one specified setting, that products of a first copying become productive templates for a second — distinguished from a continued supply of transcripts from DNA. A negative result that names the stage at which the cycle stops is equally decisive.

- [ ] The stage at which the cycle stops identified for one RNA: template recognition, completion, separation of products, end processing, or re-use
- [ ] Products shown to act as templates, with continued transcription from DNA excluded
- [ ] The result placed against W24, which it tests directly

> ⚠ An increase in the amount of an RNA has several possible causes, and the quantity alone does not separate them. This question replaces a general one — are such beginnings possible — with a specific one that a negative answer also settles: which step forbids them.

Full entry: [`questions/Q-016.md`](questions/Q-016.md)

### [ ] Q-017 · Is an RNA appearing, or is its host?

**open** · threads T-03, T-06 · blocked by Q-001

Where it stands: Not asked anywhere in this paper before version 3.2, and it bears directly on every appearance event Q-001 would record. If an RNA depends on a particular microorganism, a rise in its signal may be a rise in that organism. For the entities this paper points at, a host is demonstrated for one obelisk lineage only, so for the rest the absence of host information is itself part of the uncertainty and should be…

Closes when: Paired dynamics of a candidate RNA and its potential host across the same samples, separating three situations: more hosts, more RNA per host, or a new association between them.

- [ ] Candidate RNA and host abundance tracked together where paired data exist
- [ ] The three situations distinguished for at least one event
- [ ] For host-unknown candidates, the uncertainty stated rather than omitted

> ⚠ Each of the three situations leads to a different next study, so collapsing them loses the direction of the work as well as the interpretation.

Full entry: [`questions/Q-017.md`](questions/Q-017.md)

### [ ] Q-019 · Can the pipeline discover the object, or only recover it when given its sequence?

**open** · threads T-06, T-13

Where it stands: A method can recover an RNA reliably when handed its exact reference and still fail to flag the same object as a novel candidate. The two abilities are routinely reported as one. This question also carries the stage-by-stage loss record: for each candidate, where it is lost — library preparation, reads, assembly, filtering, interpretation, or comparison across time. A general statement that methods carry biases is…

Closes when: Two separate tests on the same material: recovery of a known target given its reference, and detection of the same object as an unknown candidate with its sequence and family hidden until the result is scored.

- [ ] Recovery test with the reference supplied
- [ ] Discovery test with the reference withheld until scoring
- [ ] A per-stage loss record kept for every candidate

> ⚠ High diagnostic sensitivity is not the same as the ability to discover a new class of object, and this paper's claims about the blind spot of Line 6 need the second, not the first.

Full entry: [`questions/Q-019.md`](questions/Q-019.md)

### [ ] Q-013 · Are species boundaries in the simplest organisms set by data or by a threshold?

**proposed** · threads T-13 · unblocks Q-001

Where it stands: Proposed in conversation, not yet written into the manuscript. The 90 percent threshold the paper leans on comes from the taxonomy of viroids and was never calibrated for detecting ancestry.

Closes when: A threshold sweep: recompute the cluster counts this paper relies on at several identity cutoffs, and report which conclusions survive. Separately, whether a discontinuity exists in the pairwise identity distribution at all.

- [ ] Threshold sweep over the viroid-like cluster set
- [ ] Gap-or-continuum test for selected groups
- [ ] Cryptic-pair screen against the claims that a form recurs

> ⚠ This cuts both ways and must be reported as such. Morphology under-splits, which strengthens the detectability line but **undermines this paper's own clues that the same forms recur**. Thresholds over-split, which undermines the cluster scatter. Neither direction favours the hypothesis.

Full entry: [`questions/Q-013.md`](questions/Q-013.md)

### [ ] Q-018 · Which appearance events survive a change in the definition of a lineage?

**proposed** · threads T-11, T-13 · unblocks Q-001 · blocked by Q-013

Where it stands: Raised in version 3.2 as the sharper, event-level form of Q-013. Sequences counted as one lineage at one identity threshold are separate lineages at another, and a change in the length of the assembled region can move the assignment too. If an apparent birth disappears under a small change in the grouping rule, that is information about the stability of the unit of measurement rather than about biology.

Closes when: The same series analysed under several defensible clustering rules, reporting which appearance and loss events persist under all of them.

- [ ] Several defensible lineage definitions specified in advance
- [ ] Appearance and loss events recomputed under each
- [ ] Only the events stable under all of them carried forward

> ⚠ This may matter more than increasing the number of samples analysed, and it is cheaper. It is listed as proposed because it has had no literature pass.

Full entry: [`questions/Q-018.md`](questions/Q-018.md)

### [ ] Q-014 · Could origination happen deep in the crust, with slow transport explaining the geography?

**proposed** · threads T-05, T-07

Where it stands: Proposed in conversation. Its distinguishing feature is that it supplies a clock: transit time bounds the age of a lineage independently of molecular clocks. It also competes with the designed experiment of Section 20, which looks in biosphere debris rather than in the deep crust, and that fork should be stated rather than hidden.

Closes when: A depth gradient in unplaceable sequence, and a biogeography that follows flow paths rather than chance.

- [ ] Depth gradient tested on existing drilling data
- [ ] Flow-path biogeography tested: the same lineage in sites sharing a path, absent from sites that do not share one
- [ ] Isolation age against divergence from surface relatives

> ⚠ **Continental deep fracture water cannot be the venue**: water isolated for hundreds of millions of years transports nothing, so that part of the deep biosphere is compartmentalised rather than a conveyor. Oceanic crust with ridge-flank circulation is the candidate. The paper's clue about a bacterium identical across three continents is continental and therefore does **not** support this mechanism.

Full entry: [`questions/Q-014.md`](questions/Q-014.md)

### [ ] Q-015 · Does the number of distinct architectures saturate while sequence families keep growing?

**proposed** · threads T-12

Where it stands: Proposed in conversation. **This is the only test in the register that evades the sequence horizon**, because it compares accumulation curves rather than similarities: frequent beginnings in a small set of attractors predict that architectures saturate while sequence families do not, and a single old origin predicts both keep growing together.

Closes when: Accumulation curves for architecture against sequence family, over increasing metatranscriptome sampling.

- [ ] Architecture classes defined independently of sequence
- [ ] Accumulation curves plotted for both
- [ ] The positive pattern of a laboratory-born replicator applied to catalogued entities
- [ ] The environment-signature prediction tested on obelisks from three habitats

> ⚠ Convergence is demonstrated only at the scale of tens of nucleotides. An obelisk is about a thousand, thirty times above the demonstrated range, so the claim that whole architectures recur needs a threshold nobody has measured.

Full entry: [`questions/Q-015.md`](questions/Q-015.md)

### [~] Q-002 · How much of the catalogue has never been tested by sequence?

**answered** · threads T-13

Where it stands: Not a new question. This is the dark-taxa subfield's own question and the paper cites it rather than proposing it. The residual is narrow: the rate at which placements are reopened.

Closes when: A count by kingdom and year of description, which the dark-taxa literature already provides.

- [x] Literature located (v2.3)
- [x] Novelty claim withdrawn (v2.3)
- [ ] Reopening rate of placements per year, which nobody appears to report

> ⚠ The most quoted global figure, about 15 percent, traces to one marker at one historical database state and must not be extended to all data types or to the present.

Full entry: [`questions/Q-002.md`](questions/Q-002.md)

### [~] Q-003 · How many predicted protein folds have no sequence-detectable relative?

**answered** · threads T-06, T-13

Where it stands: Substantially answered elsewhere: 1,080,862 of 2,597,930 clusters unannotated, or 41.60 percent, against 4.01 percent counted over all entries. Withdrawn as a proposal; the figures become a control.

Closes when: The published clustering applied to this register's own records, with database version and date per record.

- [x] Published clustering located; figures updated to the current release (v2.6)
- [x] Register audited against published searches (v2.6)
- [ ] Applicable searches run and dated for the records where a protein criterion applies

> ⚠ Structural darkness is concentrated in small clusters of short representatives, which is what divergence beyond recognition predicts and not what a separate genealogy at appreciable abundance predicts.

Full entry: [`questions/Q-003.md`](questions/Q-003.md)

### [x] Q-011 · For short replicators, is the number of origins recoverable from sequence at all?

**closed** · threads T-11, T-12

Where it stands: **Answered, and it split in two.** The number of roots represented by sampled RNA is recoverable in principle, because the two models differ at every finite branch length, but no test has uniformly high power. The total historical number is formally non-identifiable whatever the data. And origin is establishable retrospectively, so the earlier claim that the question is decidable only prospectively was wrong.

Closes when: Settled by the audit of version 2.6; see D-0008.

- [x] Identifiability of the two models established (v2.6)
- [x] Non-identifiability of the historical total established (v2.6)
- [x] Earlier formulation withdrawn (v2.6)

> ⚠ The ban on counting survives and is permanent: no count of records, clusters or first detections estimates the number of origins, whatever the sampling effort.

Full entry: [`questions/Q-011.md`](questions/Q-011.md)

### [x] Q-012 · How precise is the primary literature about what it claims?

**closed** · threads T-14

Where it stands: **Answered against the paper.** Fifteen of thirty separate material from capacity, and the earliest paper in the dispute gave a numerical contamination control. Imprecision does not explain a half-century dispute.

Closes when: Thirty primary papers coded on three dimensions.

- [x] Thirty papers coded (v2.6)
- [x] Strong form of Line 14 withdrawn (v2.6)

> ⚠ Across the thirty, **none** claims origination from matter that was never alive, and seventeen claim a propagation unit formed from pre-existing material. That is the clearest available statement of where the boldest strength stands, and it comes from the literature rather than from us.

Full entry: [`questions/Q-012.md`](questions/Q-012.md)
