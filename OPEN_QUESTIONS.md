# Open questions

**Generated from `questions/` by `tools/questions.py`. Do not edit by hand.**

This is the branch point: where the thinking forks, what each fork would need to close, and what closing it would unblock. The same records render Section 22 of the manuscript.

| Status | Count | Meaning |
| --- | --- | --- |
| `open` | 24 | work can start now |
| `proposed` | 9 | raised, not yet argued in the manuscript |
| `answered` | 17 | settled as posed, residual task remains |
| `closed` | 3 | nothing left |

151 of 264 steps complete across 53 questions.

## The dependency graph

```
Q-001  At what rate do replicon lineages appear and disappear in nature?
  └─ unblocks Q-007  Is there any detector that does not assume the answer?
  └─ unblocks Q-010  Can a precursor and its product be captured in one series…
Q-029  Does conditional replication make this paper's category of an origin…
  └─ unblocks Q-001  At what rate do replicon lineages appear and disappear in…
  └─ unblocks Q-022  In a closed vessel, what is the rate at which a product…
Q-033  Is Line 11's mechanism incapacity or removal: do beginnings stall,…
  └─ unblocks Q-026  What is the effective exposure of every search ever run?
  └─ unblocks Q-009  Does the biosphere raise or lower the rate, and can the…
Q-013  Are species boundaries in the simplest organisms set by data or by a…
  └─ unblocks Q-001  At what rate do replicon lineages appear and disappear in…
Q-017  Is an RNA appearing, or is its host?
  └─ unblocks Q-001  At what rate do replicon lineages appear and disappear in…
Q-020  Which presences and absences in the public data can be trusted?
  └─ unblocks Q-001  At what rate do replicon lineages appear and disappear in…
Q-021  What did Biebricher and Orgel (1973) and Wettich and Biebricher…
  └─ unblocks Q-022  In a closed vessel, what is the rate at which a product…
Q-022  In a closed vessel, what is the rate at which a product becomes a…
  └─ unblocks Q-023  Do the laboratory products share a recognisable property?
Q-023  Do the laboratory products share a recognisable property?
  └─ unblocks Q-024  Does the density of a competence signature predict where…
Q-032  Has any single particle or microgel been watched keeping an activity…
  └─ unblocks Q-029  Does conditional replication make this paper's category of…
Q-044  For every lineage with both an assumed and a measured age, what is…
  └─ unblocks Q-008  Has the rate ever been zero?
Q-018  Which appearance events survive a change in the definition of a…
  └─ unblocks Q-001  At what rate do replicon lineages appear and disappear in…
Q-031  On a soda lake shore watched through one re-flooding, does a…
  └─ unblocks Q-026  What is the effective exposure of every search ever run?
Q-042  What is the longest functional structure recoverable twice from…
  └─ unblocks Q-038  Inside a group joined by its form, is the members'…
Q-028  Are the three reports of RNA appearing without an added template one…
  └─ unblocks Q-022  In a closed vessel, what is the rate at which a product…
  └─ unblocks Q-023  Do the laboratory products share a recognisable property?
Q-030  Should what was never done be a kind of record, and what else is the…
  └─ unblocks Q-001  At what rate do replicon lineages appear and disappear in…
  └─ unblocks Q-022  In a closed vessel, what is the rate at which a product…
Q-026  What is the effective exposure of every search ever run?
  └─ unblocks Q-020  Which presences and absences in the public data can be…
Q-038  Inside a group joined by its form, is the members' likeness nested,…
  └─ unblocks Q-039  Is there one object for which all four links of the…
Q-040  Which features shared by all known life follow from chemistry, and…
  └─ unblocks Q-039  Is there one object for which all four links of the…
Q-041  How hard has anyone looked for a genetic code that does not derive…
  └─ unblocks Q-040  Which features shared by all known life follow from…

independent: Q-004, Q-005, Q-006, Q-008, Q-009, Q-014, Q-016, Q-019, Q-027, Q-034, Q-046, Q-036, Q-047, Q-050, Q-051, Q-052, Q-053, Q-002, Q-003, Q-025, Q-035, Q-037, Q-043, Q-045, Q-048, Q-049, Q-011, Q-012, Q-015
```

## The questions

### [ ] Q-001 · At what rate do replicon lineages appear and disappear in nature?

**open** · threads T-03, T-11 · unblocks Q-007, Q-010 · blocked by Q-017, Q-020

Where it stands: **Whole-cohort stage completed, 2 December 2026.** The [verified manifest, per-run counts and registered results](../analysis/obelisk-appearance/reads-cohort/README.md) cover all 762 metatranscriptomes of 104 donors. An independent implementation reproduced the four fragment counts for every run and verified all 768 retained-file digests. The 756 SRA exports and six complete ENA pairs each contributed one input set…

Closes when: A fitted appearance rate with an interval, a measured detection floor and evidence that separates local origination from import and earlier occupancy. A limit on independent origination also requires a measured opportunity to observe and confirm that endpoint. **[Added under task T-0362.]** *Sense…

- [x] **The event defined before anything is counted** (defined in version 5.15, in the section of that version below): first detection, colonisation of a host, activation of material already present, appearance of a variant, or acquisition of a propagation route. These are different events and the model must say which
- [ ] Detection calibrated on positive and negative material (Q-020), without which an appearance and a change in what the method can see are indistinguishable
- [x] Qualifying public series identified with accessions (v2.6)
- [x] The narrowed measurement run on one element in one cohort, from the survey's table and the archive's read counts (version 5.16, in the section of that version below)
- [x] Reads of the element counted in the four runs named in the section of version 5.16 below, against the prediction written there (version 5.18: the prediction failed for one run, and one of the two first detections fell)
- [x] Reads counted in the three runs the remaining return and losses rest on, against the prediction written in the section of version 5.18 below (version 5.20: the prediction held; the return and one loss fell)
- [x] Reads counted in a sample of the runs of donors the survey reports as without the element, and in the nine zeros of its table not yet examined (version 5.97: the zeros were ten; one held two fragments and one loss moved; none of thirty donors holds a fragment)
- [ ] Detection floor measured by matched-matrix spike-in dilution
- [x] A first catalogue of the whole class from the survey's own assemblies, with the test of the restated hit of step 11 applied to it (designed in version 5.117; run in version 5.118: two clusters, four first assemblies, and neither of the two that can be checked is an appearance)
- [x] The reads of the second cluster counted in the ten metatranscriptomes of the two donors it was assembled in, by the rule of version 5.79 (version 5.122: in the first sample of one donor; an appearance and a loss in the other)
- [x] The appearance of the second element tested against an artefact of preparation: the other samples received with it, counted (criterion fixed in version 5.123; version 5.124: the two donors' samples stand under different orders and none shares both order and date, so the five of the same date are to be counted; version 5.125: none of the five holds a fragment, and the appearance stands by the criterion)
- [ ] Complete the two-element count across all 762 runs and record C1–C6 with a separate same-date sensitivity check
- [ ] Per-visit catalogue built with the circularity and strand-co-occurrence detector
- [ ] Appearance and loss rates fitted with detection probability as a separate parameter
- [ ] Each appearance tested for a precursor that itself replicated

> ⚠ **Added in version 3.2, and it is a constraint on the model rather than on the data.** Three sampling dates and a fixed similarity threshold do not by themselves identify the parameters of a two-state model, and the quantity being modelled must be fixed first: the presence of one unit is not the same quantity as the number of units, and the two are not interchangeable. Published work on occupancy models also shows…

Full entry: [`questions/Q-001.md`](questions/Q-001.md)

### [ ] Q-029 · Does conditional replication make this paper's category of an origin event incoherent?

**open** · threads T-11, T-13 · unblocks Q-001, Q-022

The question: A large class of nucleic acids replicate in one setting and are inert in another, **with no change to the molecule.** Satellite RNAs and satellite viruses need a helper virus. Deltaviruses need a helper for transmission. Virophages need a giant virus co-infecting the same cell. A prophage replicates passively as part of a chromosome until induction makes it autonomous. An endogenous element replicates or does not…

Closes when: - A statement of what distinguishes an acquisition of competence that is a beginning from one that is the permitting of an existing capacity — as a criterion that can be applied to a record, not as a definition in prose. This is a reformulation and therefore a decision. - Either a fourth part…

- [ ] Obtain Miller, Ingmer and Cohen 1995 in full and record what the 310-bp result does and does not show (version 5.151.1: tried by six routes and not reached; its abstract, not held before, was read and bears out what Section 4.3 says of it)
- [x] The test of Section 4.3 gains a fourth part (D-0022)
- [x] Record, per register record, which of the four meanings of *new* it reaches (D-0022)
- [x] Record, per register record, what its replication is conditional on (version 5.134, as a table in this question and not as a field: stated for ten of the 21 in a record or an abstract held, not stated for eleven)
- [ ] Establish whether any measured rate of appearance of conditionally competent replicons exists, in units with a denominator
- [ ] State the consequence for V12 in Supplement F, as a decision if it changes the variant's standing
- [x] [decide] Third meaning or fourth: author choice recorded in D-0043
- [ ] Build the negative control set: things that pass parts 1 to 3 and are known not to be beginnings

Full entry: [`questions/Q-029.md`](questions/Q-029.md)

### [ ] Q-033 · Is Line 11's mechanism incapacity or removal: do beginnings stall, or are they eaten before capacity is tested?

**open** · threads T-11, T-08 · unblocks Q-026, Q-009

The question: Line 11 says **most beginnings cannot evolve without limit**, and supports it with a mechanism: the error threshold, limited heredity, and the two known ways across the gap. That is a claim about **capacity** — a simple system is simple by necessity. There is an alternative with the same prediction about what we see and a different prediction about what is there. **Most beginnings may be removed before their…

Closes when: - A loss rate for an unmaintained nucleic acid in a setting where a beginning is proposed — sediment above all, where the project has recorded that no figure exists. - A test that separates the two readings. The most promising: under incapacity, simple hereditary systems should be **abundant and…

- [x] A literature pass for loss rates of free nucleic acids in sediment and in biologically active water, with the queries recorded (version 5.158: seven abstracts with a rate, for water, soil and a sheltered surface; none for sediment, with the queries)
- [x] The three half-lives obtained at full-text level; they are currently held from an audit (done in version 5.35, by the pass on the numbers of the manuscript: all three are in Table 1 of the full text of `endo2025`, and `manuscript/NUMBERS.json` records it. The step stood unticked, and version 5.156 repeated its second half as if it were still so; ticked and corrected in version 5.156.1)
- [ ] Abundance of the simplest replicons tested against local loss rate and against their own error load, as competing predictors
- [ ] [decide] Which reading Line 11 asserts, and what Section 3 is for if it is the second
- [x] The *q* ceiling written into Q-026's statement of what a search can bound (version 5.156)
- [x] The slowest copying a setting allows, computed from its loss rate by `analysis/exposure.py` for the three half-lives held and for any the literature pass finds (added in version 5.23; the section of that version below) (version 5.156, for the three held: 5.7 hours for a doubling in natural water, about 13 days at most for a thousand copies; the literature pass has not been made)
- [x] Marker identity, media and first-day interval checked against Endo et al., Table 1 (1 December 2026).
- [x] Q-026 distinguishes fixed-age signal, sampling phase and detection probability (1 December 2026).

> ⚠ Both readings are probably true in part, and a result that only says so is worth little. What would be worth something is their relative size in one named setting, which is why the first step is a loss rate rather than an argument. ~~And the *q* ceiling is computed from three half-lives for ribosomal RNA, which is not the molecule of interest and sits inside a biologically active matrix that may not resemble the…

Full entry: [`questions/Q-033.md`](questions/Q-033.md)

### [ ] Q-013 · Are species boundaries in the simplest organisms set by data or by a threshold?

**open** · threads T-13 · unblocks Q-001

Where it stands: **A first pass is designed in version 5.132, in the section of that version below, on records held since version 5.110.** As this section was first written: Proposed in conversation, not yet written into the manuscript. The 90 percent threshold the paper leans on comes from the taxonomy of viroids and was never calibrated for detecting ancestry.

Closes when: A threshold sweep: recompute the cluster counts this paper relies on at several identity cutoffs, and report which conclusions survive. Separately, whether a discontinuity exists in the pairwise identity distribution at all.

- [x] Threshold sweep over the viroid-like cluster set (version 5.133: over the named viroids of one database; 25 groups at 0.85, 39 at 0.90, 79 at 0.95, and no stretch on which the count holds still)
- [x] The same sweep over the viroid-like RNAs of `lee2023`, which the paper's own counts of clusters come from and whose sequences are not held here (version 5.174: the sequences are public in the survey's Zenodo record; by the rule fixed beforehand the answer is by the data, the opposite of the first sweep; the count still moves by a third from 0.80 to 0.97)
- [x] Gap-or-continuum test for selected groups (version 5.133: 22 of 50 names have a gap; the pairs of two names thin out steadily across 0.90)
- [ ] Cryptic-pair screen against the claims that a form recurs (touched in version 5.133: four of 50 names hold two records less alike than 0.80; the screen against the clues that a form recurs is not made)

> ⚠ This cuts both ways and must be reported as such. Morphology under-splits, which strengthens the detectability line but **undermines this paper's own clues that the same forms recur**. Thresholds over-split, which undermines the cluster scatter. Neither direction favours the hypothesis.

Full entry: [`questions/Q-013.md`](questions/Q-013.md)

### [ ] Q-017 · Is an RNA appearing, or is its host?

**open** · threads T-03, T-06 · unblocks Q-001

Where it stands: Not asked anywhere in this paper before version 3.2, and it bears directly on every appearance event Q-001 would record. If an RNA depends on a particular microorganism, a rise in its signal may be a rise in that organism. For the entities this paper points at, a host is demonstrated for one obelisk lineage only, so for the rest the absence of host information is itself part of the uncertainty and should be…

Closes when: Paired dynamics of a candidate RNA and its potential host across the same samples, separating three situations: more hosts, more RNA per host, or a new association between them.

- [x] Candidate RNA and host abundance tracked together where paired data exist (version 5.104: for Obelisk-alpha, against every species of the cohort's metagenome tables, by presence; no host is known and none was found)
- [ ] The three situations distinguished for at least one event
- [x] For host-unknown candidates, the uncertainty stated rather than omitted (version 5.104, for the one element followed: here and in Section 4.2)

> ⚠ Each of the three situations leads to a different next study, so collapsing them loses the direction of the work as well as the interpretation.

Full entry: [`questions/Q-017.md`](questions/Q-017.md)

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

### [ ] Q-021 · What did Biebricher and Orgel (1973) and Wettich and Biebricher (2001) actually establish?

**open** · threads T-02, T-03 · unblocks Q-022

Where it stands: **Stage 0 was begun in version 3.5 and it cost the review that raised it its central claim.** Both abstracts were obtained; **neither full text is reachable from this machine.** The open-access route fails because the 1973 article is in PMC but outside the machine-readable subset, Europe PMC returns an error for its full text, the scanned PDF is behind a bot check, and the 2001 paper is behind a publisher paywall.…

Closes when: Full texts of both, read for: how many molecular generations were demonstrated, what contamination controls were run, and what the history of the starting material was.

- [x] Both abstracts obtained verbatim (v3.5)
- [ ] Both full texts obtained — **not reachable from this machine**; needs a browser session or institutional access
- [x] Starting material and reaction conditions recorded for each, from the abstracts (v3.5)
- [ ] Molecular generations, serial-transfer count and total dilution recorded
- [ ] Any quantitative bound on residual template in the enzyme preparation recorded
- [x] Verdict: **it must make the measurement itself.** One product is a genuine template-free result on a cellular enzyme (L4); two are selections from supplied libraries under non-cellular conditions (K1)

> ⚠ An afternoon of reading with no material cost, and the stake is that the project either inherits a model and skips three stages, or learns precisely what is missing. Either outcome moves it; no other cheap result can.

Full entry: [`questions/Q-021.md`](questions/Q-021.md)

### [ ] Q-022 · In a closed vessel, what is the rate at which a product becomes a template for a second round?

**open** · threads T-02, T-11 · unblocks Q-023 · blocked by Q-021

Where it stands: ~~This is the measurement that dissolves the influx problem rather than working around it. In a closed vessel λ influx is zero by definition. It would also be the first value this paper has ever had for *p*.~~ **All three claims withdrawn in version 3.6; this entry was left contradicting the decisions taken in the same version and is corrected in 3.7.** What stands instead: - Closure removes influx **from the…

Closes when: Events per unit of polymerase per unit of template pool per hour, with a cellular polymerase and a defined pool of non-replicating RNA — **against a measured process background**, without which a rate is not interpretable (D-0018).

- [x] Q-028 answered from the literature first: copying in *trans* is shown for one variant of one system, and extension in *trans* for another (v3.9)
- [ ] *Cis* and *trans* distinguished by a validated read-out, before any rate work
- [ ] One event defined, and a minimum interesting rate stated — both marked `[decide]`, neither derivable from the records
- [ ] Process background and detection delay calibrated across the whole preparation and read-out (D-0018)
- [ ] Vessel, polymerase and template pool specified
- [ ] A rate with an interval, or a measured zero with a stated floor **and a stated background**

> ⚠ Zero events with modern enzymes is a real negative result and must be reported as one. The rate obtained is for the enzymes and conditions used and does not transfer to a natural setting without the exposure term of Q-026.

Full entry: [`questions/Q-022.md`](questions/Q-022.md)

### [ ] Q-023 · Do the laboratory products share a recognisable property?

**open** · threads T-11, T-12 · unblocks Q-024 · blocked by Q-022

Where it stands: Raised by the audit of version 3.4, which observed that the five agree in shape: an ordinary molecule that was doing something else becomes a template in the presence of a polymerase already present for another reason. Anything they share is searchable in genomes, which is what makes this worth more than a sixth specimen. **As of version 4.1 the set is thinner and the use of any result is conditional.** The two…

Closes when: A shared property across RQ135, the transfer-RNA-derived template, the two products of the 1973 and 2001 work, and the DNA-seeded replicons: length, structural class, end chemistry, or a motif.

- [ ] The five products assembled with their sequences and context
- [ ] Candidate shared properties tested against a matched background
- [ ] Any signature stated in a form that can be searched

> ⚠ Two of the five rest on papers not yet obtained (Q-021), and those full texts are unreachable from this machine, so this is blocked on the author's access. A shared property among five laboratory products may reflect the conditions of the laboratory rather than anything general — the null that must be excluded is the one Supplement E.3 already names, that sequence is set by the environment of origin.

Full entry: [`questions/Q-023.md`](questions/Q-023.md)

### [ ] Q-032 · Has any single particle or microgel been watched keeping an activity while its active material was replaced?

**open** · threads T-02, T-11 · unblocks Q-029

The question: Find published measurements of **one** mineral particle, one microgel or one surface layer whose catalytic or other activity was followed **while the material carrying that activity was exchanged.** Not an ensemble average, and not a composition measured before and after: a single object, tracked. The case this project needs is narrower than that and should be stated first, because it is what would make the answer…

Closes when: - A published single-object time series with activity and composition measured together, and the exchange of material demonstrated rather than assumed. - Or the recorded absence of one, with the queries used to look for it. Either answer bears on Q-029, which asks what distinguishes a beginning…

- [x] A literature pass for single-particle and single-microgel activity tracked across material exchange, with the queries recorded (version 5.171: two passes, the archived one of 30 November and six queries of this version; none follows a single object)
- [x] The cobalt-catalyst result obtained in full and its claim stated in the authors' words rather than at second hand (version 5.171: the abstract of its source read here; its Fig. 1 and supplement read by the archived pass of 30 November, whose report is not repeated here)
- [ ] For any candidate: whether the earlier history predicts later activity under equalised conditions, or only under the conditions that produced it (version 5.171: at the level of an ensemble by the archived pass; at the level of a tracked object, no candidate)
- [ ] The outcome written into Q-029's criterion, or the absence recorded with its queries
- [ ] For any candidate this question finds: the time for which it keeps its organisation under turnover, recorded as a distribution that includes the objects that did not keep it

> ⚠ Both findings quoted above are **at second hand**: the cobalt result from another agent's report, and the model from a branch audit that this repository has still not integrated. Nothing in this question has been read in full here, and the first step is to fix that rather than to build on it. And an object that keeps an activity through material exchange is a long way from the paper's claim. Adsorption, slow…

Full entry: [`questions/Q-032.md`](questions/Q-032.md)

### [ ] Q-044 · For every lineage with both an assumed and a measured age, what is the ratio, and what does each assumed age's calibration rest on?

**open** · threads T-10 · unblocks Q-008

The question: Line 10 says that age is assumed more often than measured. Section 13.2 gives the strong form of the argument, which survived review: a molecular clock needs a calibration, bacteria have almost none of their own, and for most microbial and replicator lineages **no number of years has ever been measured**. The sources are read in full or at abstract level and say it in their own words: "Because bacteria do not have…

Closes when: A table, one row per lineage, with: - the **assumed** age in circulation and the publication it comes from; - the **calibration chain** behind it, to its anchor: a fossil of a host, a geological event, a rate borrowed from another domain of life, or another molecular estimate. Section 13.2 already…

- [x] The set of lineages fixed in advance: those with a measured age from dated material, which is the limiting side (version 5.152 fixed the rule; version 5.153 found seven rows of six lineages with both ages in one abstract)
- [ ] For each, the assumed age and its publication, read at least as an abstract (version 5.153: the assumed age is the measuring abstract's own account of what it replaces; the publication each comes from is named in no abstract and was not sought)
- [ ] Each calibration chain followed to its anchor, and the anchor's kind recorded; chains with no independent anchor counted
- [x] The ratio reported per lineage and as a distribution, with the direction of each (version 5.153: three younger, three older, one in agreement; a factor where both are numbers)
- [x] The result written into Section 13 and into W6, whichever way it comes out, and the figure that Section 13.2 currently argues without replaced by it (version 5.153)
- [x] The set of lineages fixed in advance, from the record: one, the tuberculosis bacterium (clue 10.3)
- [ ] For each, the assumed age and its publication read at least as an abstract (the abstracts of `bos2014` and `sabin2020` are held; the publication that gives *70,000 years* as an assumed age and not as an estimate of `bos2014` is not identified)
- [ ] Each calibration chain followed to its anchor
- [ ] The ratio per lineage and as a distribution (one lineage only so far)

> ⚠ The set of lineages with a measured age is small and selected: material is dated where it survives and where someone looked, which is pathogens of humans and their hosts. A ratio measured on that set does not transfer to a viroid, and the entities this paper cares about are precisely those with neither an assumed nor a measured age. For them the answer is already known and is not a ratio: no age at all. And Section…

Full entry: [`questions/Q-044.md`](questions/Q-044.md)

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
- [ ] The same count on a label that does not presuppose translation, the uptake of an isotope into mass, wherever such data were collected with sorting and sequencing (added in version 5.23; the caveat below says why)
- [ ] A literature audit of which routine steps of marine sampling and analysis are documented to fragment or lose delicate aggregates, with the studies, the queries and the reading level of each, as the input to step 8's blind-spot calibration

> ⚠ A genome classifier labels an assembly. Counting reads with no assignment requires read-level results. A raw count of zero additionally requires a recorded sequencing attempt. **Added in version 5.23.** The figure this question quotes is for the *translationally* active fraction. A label that reads the making of protein marks only what translates, and what translates has a ribosome. So the count as posed measures…

Full entry: [`questions/Q-005.md`](questions/Q-005.md)

### [ ] Q-006 · Would a polymer of the other handedness be detectable at all, and at what abundance?

**open** · threads T-06

Where it stands: Open as a measurement, closed as an idea. Cite the proposal and drop any implication of novelty.

Closes when: A spike-in of a defined mirror-image polymer into a real sample, recording the pipeline stage at which it disappears.

- [x] Primary reference for the chiral-detection proposal identified (v2.6)
- [ ] Spike-in through a standard pipeline
- [ ] Chiral measurement on an environmental polymer fraction (this is the measurement the handedness row of Q-040 needs: of seven features shared by all known life, one handedness is one of the four placed as contingent in version 5.149, and nothing held would show the other hand)
- [ ] The same added polymer followed in time in natural water, beside an ordinary polymer of the same length: whether what is not of the common chemistry is eaten at all. The reading of Q-033 by removal assumes that it is, and nothing held here has measured it (added in version 5.23 from the assessment of 1 December 2026, `sources/audit/assessment-2026-12-01-seven-claims.md`)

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

Where it stands: Open, with both factors partly measured and the product unmeasured. The loss side has a gradient: ribosomal RNA half-lives of 5.72, 18.71 and 30.70 hours in 50% natural, 1% natural and artificial seawater (22 °C, light). **3 December 2026 (version 5.202, T-0204).** The nucleotide concentration at which an extension is demonstrated is 1 to 4 mM (the audit's reading of `rnatemplated2025`); the highest free ATP…

Closes when: A curve of origination and establishment against biological density, measured with one detector across a graded series of settings.

- [x] Supply and loss values located in the primary literature (v2.6)
- [x] One measured gradient of loss against microbial density found (v2.6)
- [ ] The supply side on the same gradient
- [ ] The product measured against density
- [ ] The comparison of whole water against filtrate specified so that it separates being eaten from a changed chemistry: taking the cells out also takes out what they supply, so the two differ in more than who eats. At the least a third arm with the cells returned inactivated, and the supply side measured in every arm (added in version 5.23 from the assessment of 1 December 2026, `sources/audit/assessment-2026-12-01-seven-claims.md`)

> ⚠ **The two factors are not separable from their product**: every supply value has a loss value consistent with the same measurement. And if the rate in a lifeless setting is identically zero, no finite supply term describes a route that exists only because the biosphere does — which is the paper's own central claim. The multiplicative form cannot represent it.

Full entry: [`questions/Q-009.md`](questions/Q-009.md)

### [ ] Q-010 · Can a precursor and its product be captured in one series of observations outside a flask?

**open** · threads T-03, T-11 · blocked by Q-001

Where it stands: Open. Archived series are the only place it could be met retrospectively. 4 December 2026 (task T-0361): capture defeats every homology criterion by construction. A protocell that takes up nucleic acids of existing life carries homologous genes, so a series that looks for relatives misses it, and only its chemical core (membrane, cofactors, energy) could distinguish it.

Closes when: An appearance in a dated series whose precursor is identified in the same material and shown not to have replicated.

- [x] Established as part 2 of the three-part test, met by no natural record (v2.1)
- [ ] Archived series searched for the pairing

> ⚠ This is the same work as Q-001 done twice over, once for rates and once for lineage. It is the only part of the three-part test that no natural record meets.

Full entry: [`questions/Q-010.md`](questions/Q-010.md)

### [ ] Q-014 · Could origination happen deep in the crust, with slow transport explaining the geography?

**open** · threads T-05, T-07

Where it stands: Proposed in conversation. Its distinguishing feature is that it supplies a clock: transit time bounds the age of a lineage independently of molecular clocks. It also competes with the designed experiment of Section 20, which looks in biosphere debris rather than in the deep crust, and that fork should be stated rather than hidden.

Closes when: A depth gradient in unplaceable sequence, and a biogeography that follows flow paths rather than chance.

- [ ] Depth gradient tested on existing drilling data (version 5.172: not reported in the abstracts of a pass of 31 records; would have to be made on drilling reads)
- [ ] Flow-path biogeography tested: the same lineage in sites sharing a path, absent from sites that do not share one (version 5.172: two abstracts bear in part, one for connectivity and one for isolation; neither tests it)
- [ ] Isolation age against divergence from surface relatives (version 5.172: one bacterium, whose authors allow isolation for hundreds of millions of years with little change, or dispersal by spores; no divergence from a surface relative in the abstracts)

> ⚠ **Continental deep fracture water cannot be the venue**: water isolated for hundreds of millions of years transports nothing, so that part of the deep biosphere is compartmentalised rather than a conveyor. Oceanic crust with ridge-flank circulation is the candidate. The paper's clue about a bacterium identical across three continents is continental and therefore does **not** support this mechanism.

Full entry: [`questions/Q-014.md`](questions/Q-014.md)

### [ ] Q-016 · What distinguishes an RNA that yields a single product from one that sustains successive generations?

**open** · threads T-03, T-11

Where it stands: **The central mechanistic question, and the one this paper would now put first.** Two results point at the host apparatus rather than at the RNA: a bacterial polymerase extends RNA on an RNA template, reportedly without visible inhibition by promoter-bearing DNA; and a plant polymerase is reported to reorganise while copying a viroid, with a host factor mediating the RNA contact, the structural part resting on…

Closes when: A demonstration, for one specified RNA in one specified setting, that products of a first copying become productive templates for a second — distinguished from a continued supply of transcripts from DNA. A negative result that names the stage at which the cycle stops is equally decisive.

- [ ] The stage at which the cycle stops identified for one RNA: template recognition, completion, separation of products, end processing, or re-use
- [ ] Products shown to act as templates, with continued transcription from DNA excluded
- [ ] The result placed against W24, which it tests directly
- [x] What the full text of `rnatemplated2025` says of where the cycle stops, taken into the record (version 5.25; the section of that version below)
- [ ] The count of reads carrying the mark of an extension in cis repeated on the public data the authors used, PRJNA640168, with a control for extensions made while the library is prepared, and on any public data from cells lacking the Gre factors (both runs counted, in versions 5.49 and 5.53, with the 5' control; a control that covers the 3' end, and data lacking the Gre factors, remain)

> ⚠ An increase in the amount of an RNA has several possible causes, and the quantity alone does not separate them. This question replaces a general one — are such beginnings possible — with a specific one that a negative answer also settles: which step forbids them.

Full entry: [`questions/Q-016.md`](questions/Q-016.md)

### [ ] Q-019 · Can the pipeline discover the object, or only recover it when given its sequence?

**open** · threads T-06, T-13

Where it stands: A method can recover an RNA reliably when handed its exact reference and still fail to flag the same object as a novel candidate. The two abilities are routinely reported as one. This question also carries the stage-by-stage loss record: for each candidate, where it is lost — library preparation, reads, assembly, filtering, interpretation, or comparison across time. A general statement that methods carry biases is…

Closes when: Two separate tests on the same material: recovery of a known target given its reference, and detection of the same object as an unknown candidate with its sequence and family hidden until the result is scored.

- [ ] Recovery test with the reference supplied
- [ ] Discovery test with the reference withheld until scoring
- [ ] A per-stage loss record kept for every candidate

> ⚠ High diagnostic sensitivity is not the same as the ability to discover a new class of object, and this paper's claims about the blind spot of Line 6 need the second, not the first.

Full entry: [`questions/Q-019.md`](questions/Q-019.md)

### [ ] Q-027 · How many unrecognised events of this kind lie in the enzymology literature?

**open** · threads T-02, T-13

Where it stands: Cheap, and it tests the second of the audit's three challenges: that the boundary between origins research and molecular biology is a faculty boundary rather than a natural one. If a cellular polymerase can make RNA that propagates, those events were happening on laboratory benches before prebiotic chemistry settled its vocabulary, and were filed in another drawer. The two papers of Q-021 were found this way, by an…

Closes when: A search of enzymology papers for reactions in which an RNA became a template and the authors described it as an artefact, a contaminant, or an unexplained product.

- [ ] Search terms designed around the words enzymologists would have used
- [ ] Candidate reports collected with what their authors concluded
- [ ] Count reported, including zero (twelve reports and a zero, as abstracts; version 5.40)
- [x] A first pass from the reference list of `rnatemplated2025`: ten reports, seven read as abstracts, and a count with its zero (version 5.25; the section of that version below)

> ⚠ A reaction described as an artefact is usually an artefact, and this search will return mostly those. Its value is in whether any case has the controls to be read otherwise — and a handful would turn the second challenge from speculation into a finding.

Full entry: [`questions/Q-027.md`](questions/Q-027.md)

### [ ] Q-034 · Are prokaryotes and eukaryotes two rungs, and in which sense: a step of integration, or a different limit on heredity?

**open** · threads T-07, T-08

Where it stands: Proposed, with no literature pass of its own. What the records already hold that bears on it, none of it read for this question: - clue 8.3: organelles arising a second time (Paulinella's chromatophore, the nitrogen-fixing UCYN-A), which is the integration step observed again in living lineages; - clue 9.1: Parakaryon myojinensis, one cell that fits neither plan; - the atlas's case 19, Lokiarchaeum, "innovation…

Closes when: The author saying which reading is meant. If the first, the answer is already in Section 3 and the question closes as answered. If the second, it becomes a conjecture: that the transition to the eukaryotic cell is a case of the third meaning that this paper can study, because it is the…

- [x] [decide] The author states which reading of *rung* is meant. Answered on 1 December 2026: the second, integration, and wider than the one case. In the author's words, perhaps these were two separate beings that developed separately, or, as the better hypothesis, perhaps there were more such examples
- [x] If integration: state what an observation of the step would look like under the test of Section 4.3, and which of its four parts the organelle cases of clue 8.3 meet (version 5.148, from the abstracts: both reach the third meaning, both meet continuity best, neither meets the order of events)
- [ ] If integration: read the sources of clue 8.3 in full; they are held at abstract level only (tried in version 5.148 and not reached: one answers 403 to an automated client and is free to a browser, the other is by subscription)
- [x] A literature pass for an integration followed through its taking-in within one series: a partnership from two free-living lines to a unit that divides as one, with the queries recorded (named in version 5.148; done in version 5.159: one series exists, of bacteria in an amoeba from 1966, and meets the order of events; no single series holds every part of the test)

> ⚠ Under either reading this question concerns the second or third meaning of *new* and not the fourth. An integration of two existing lineages is a transition inside life; it cannot count toward the claim that life arises again from matter that was never alive.

Full entry: [`questions/Q-034.md`](questions/Q-034.md)

### [ ] Q-046 · Does the satellite RNA that appeared in 2009 have a precursor in its helper virus or in the genome of its host?

**open** · threads T-03, T-06

Where it stands: ~~Not run.~~ **Run in versions 5.44 and 5.52, and this section was not brought up to it until version 5.102.** The thresholds and the prediction above were written on 1 December 2026 before any comparison of the real query was made. No candidate precursor was found in the helper, and none in four assemblies of other cultivars of the host; both were predicted. The cultivar of the experiment has not been searched,…

Closes when: The table of every alignment reaching the thresholds, or the statement that there is none, with the helper, the assemblies and their dates, and the result for D. Section 23.1 is then extended by what it says whichever way it comes out. A negative result reads as **"no stretch of 40 nucleotides at…

- [x] Thresholds, method and prediction recorded before the comparison
- [x] The query compared with the three genomic RNAs of CMV-Fny (version 5.44: none)
- [x] The query's 16-nucleotide words searched in the assemblies (version 5.52: none)
- [x] Each candidate examined for whether it is itself a replicator (version 5.102: there was no candidate to examine, in the helper or in the four assemblies)
- [x] The result entered in Section 23.1, whichever way it comes out (version 5.102)
- [ ] The cultivar of the experiment, Ky 14, searched in the same way, if an assembly of it is deposited; none of the four assemblies named above is of it (version 5.157: none is deposited at NCBI or at the European Nucleotide Archive as of 2 December 2026; a fifth assembly of another cultivar was screened, with no candidate. The step needs a sequence of Ky 14 that does not exist)

> ⚠ The second instance of step 2, the series GSE63586, is not in this question: it is blocked by a contradiction in the depositors' metadata that only they can resolve, and `TODO.md` holds it. The paper's own helper was a molecularly cloned derivative of Fny and the public records may differ from it at some positions, so the identity of a hit has to be read with that in mind. A reference of another cultivar cannot…

Full entry: [`questions/Q-046.md`](questions/Q-046.md)

### [ ] Q-018 · Which appearance events survive a change in the definition of a lineage?

**proposed** · threads T-11, T-13 · unblocks Q-001 · blocked by Q-013

Where it stands: Raised in version 3.2 as the sharper, event-level form of Q-013. Sequences counted as one lineage at one identity threshold are separate lineages at another, and a change in the length of the assembled region can move the assignment too. If an apparent birth disappears under a small change in the grouping rule, that is information about the stability of the unit of measurement rather than about biology.

Closes when: The same series analysed under several defensible clustering rules, reporting which appearance and loss events persist under all of them.

- [ ] Several defensible lineage definitions specified in advance
- [ ] Appearance and loss events recomputed under each
- [ ] Only the events stable under all of them carried forward

> ⚠ This may matter more than increasing the number of samples analysed, and it is cheaper. It is listed as proposed because it has had no literature pass.

Full entry: [`questions/Q-018.md`](questions/Q-018.md)

### [ ] Q-031 · On a soda lake shore watched through one re-flooding, does a boundary form around matter that was already there?

**proposed** · threads T-01, T-02 · unblocks Q-026

Where it stands: 4 December 2026 (task T-0361): capture defeats every homology criterion by construction. A boundary that takes in the matter of existing life carries that life's homologous genes where it has any, so a search for relatives misses it, and only its chemical core (membrane, cofactors, energy) could distinguish it.

- [ ] [decide] Whether a field observation is in this project's scope at all; it needs travel, equipment and a season
- [ ] The blinded calibration set assembled, and the sensitivity of each read-out attributed to the phenomenon it detects
- [ ] The calibration set to hold, as the negative for shape, mineral assemblies of living form made from natural alkaline silica-rich water with nothing living in the making (`garciaruiz2017`, named by the assessment of 1 December 2026 and read here as an abstract; added in version 5.23)
- [ ] Local boundary-forming compounds and their concentration on the observed surface measured — **both quantities together**, before the site is credited with any particular capacity
- [ ] One re-flooding episode recorded from before it began
- [ ] The held-out episode, with the simple-process models fitted on independent data

> ⚠ This question concerns **boundaries, not heredity.** A boundary forming around dispersed matter is not a hereditary system, and the ladder above says so at every rung: only the transmission of a difference between separate units makes a candidate, and even then where the capacity to transmit came from is a further question. Under the four meanings of *new* in Section 1.4, nothing in this question reaches the fourth…

Full entry: [`questions/Q-031.md`](questions/Q-031.md)

### [ ] Q-042 · What is the longest functional structure recoverable twice from independent random pools?

**proposed** · threads T-12 · unblocks Q-038

Where it stands: 4 December 2026 (task T-0361): capture defeats every homology criterion by construction. A pool seeded with nucleic acids of existing life carries their homologous sequences, so homology cannot show that a structure recovered from it arose independently; for such pools only a source-free control, not a homology search, can exclude carried-over material.

Closes when: Independent in vitro selections from separate random pools, run for a defined activity, with the longest structure recovered more than once reported as a length. Published selections may already supply part of it: every selection that recovered a known motif from a random pool is one trial, and…

- [ ] The floor assembled from published selections: for each, the activity, the pool size, the length of the structure recovered, and whether another selection recovered the same one (version 5.175: one length from random sequence in an abstract, 93 nucleotides, for the class I ligase, with its pool size and the independence of its recovery not stated)
- [x] The arithmetic of what a pool can sample written out, so that the ceiling of 1,500 nucleotides in Section 15.2 has a stated basis instead of being an assertion (version 5.128: `analysis/pool_arithmetic.py`; the basis is the number of positions that must be right, about 21 to 30 for a laboratory pool)
- [x] Where 399 and about 1,000 nucleotides fall relative to the floor and the ceiling, stated plainly (version 5.128: beyond any laboratory pool if more than eight and three in a hundred of their positions must be right together; how many must is not held here)
- [ ] [laboratory] If the interval is still open: two independent selections from separate pools for one activity, at a length above the floor
- [ ] The consequence written into Sections 15.2, 15.3 and 16.5, including the case where the threshold proves low, which weakens all three (version 5.176: written into 15.2 and 15.3 for the ligase of 93 nucleotides; 16.5 says only *tens of nucleotides* and is left, since the 93 is of the same order of magnitude; the case where the threshold proves low is not reached by one abstract)
- [x] A first search for published selections, with its queries, kept as received
- [ ] The longest structure recovered by two independent selections, with the pool size and the activity (not stated in any abstract found; needs the full texts of the hammerhead and biotin papers)

> ⚠ A structure recovered twice from random pools under selection is recovered under conditions chosen to recover it. Nature has no experimenter, and a threshold measured this way is an upper bound on what convergence can reach, not a statement that it reaches it anywhere. And a length is not a diagnosis. Even above the threshold, a shared structure at 400 nucleotides is consistent with descent as well as with…

Full entry: [`questions/Q-042.md`](questions/Q-042.md)

### [ ] Q-036 · What stands next to each not-yet-living structure on the living side, and has any crossing between them been measured?

**proposed** · threads T-03, T-05

Where it stands: Proposed. On the present records the chain breaks between maintenance and heredity: nothing that is not already alive is documented to pass a state on. FM-007 looked for the step before that, a natural gel keeping a measured function after its active material had been replaced, and found no case. **[Added under task T-0362.]** *Sense note (task T-0362): "heredity" here is ambiguous between `heredity:composition`…

Closes when: - The table above completed from the records, each cell citing the entry of the index it rests on, and marked where a cell is empty. - For each pair of neighbouring steps, a statement of whether any single study follows one object across, under the criterion of D-0031 (turnover measured, histories…

- [x] Complete the table from the index of objects, cell by cell, with the empty cells marked (version 5.99: the table as it stands, in the last section; ~~five~~ six rows rest on the author's second manuscript and say so, a count corrected in version 5.100)
- [ ] For each neighbouring pair, search for one study that follows a single object across the step
- [x] Say what measurement on a natural gel would fill the first empty cell, in the terms of D-0031 (said in the article since version 5.100, Sections 3.4 and 7.1: one gel followed through the replacement of its material, by a label, with a property measured before and after, under the four conditions of D-0031; this line stood unticked until version 5.131)
- [x] (version 5.131, as this project's proposal, in the section of that version below) For each object placed at formation or maintenance, the transition named before the object is called a precursor: the capacity it lacks, what would supply it, the observation that would show a state passed on under D-0031, and the result that ends the reading. Q-016 has this for one RNA and nothing has it for the rest (added in version 5.23 from the assessment of 1 December 2026, `sources/audit/assessment-2026-12-01-seven-claims.md`)
- [ ] For each object that copies itself slowly or is not seen to, what would tell three kinds of slowness apart, stated before the object is examined: a way of copying not yet efficient, an adaptation to scarcity, and a missing partner. A first proposal, made in version 5.23 and unchecked: copying that resumes when the partner or what it supplies is given back shows the third; the common machinery of translation in an object that stays slow under every supply shows the second; only an object with neither is left for the first

> ⚠ A table of counterparts invites the reading that the left column *becomes* the right one. Nothing in the records shows that. A living counterpart can be the producer of the non-living structure, its user, or merely something that looks alike, and the report cited above keeps those three apart.

Full entry: [`questions/Q-036.md`](questions/Q-036.md)

### [ ] Q-047 · Which clades of obelisks, viroid-like RNAs and mycoviroids can be dated by their sequence, and which can only be bounded?

**proposed** · threads T-03, T-10

Where it stands: Not run. The obelisk sequences are public (Zheludev et al. 2024); sequence sets for viroid-like RNAs and mycoviroids have not been looked for in this question. No clade has been assembled here, and no horizon has been computed for any class. The rate of the obelisks, which step 3 asks for, is not measured.

Closes when: For each named clade, one row: how many sequences are held and under which accessions; the largest distance within the clade; a substitution rate measured in that class, with its source and the level it was read at, or none; the age bound that follows, written as the distance over twice the rate;…

- [ ] The clades named, with the accessions each rests on
- [ ] For each, the largest within-clade distance and a rate with its source, or none
- [ ] The horizon of Section 14.1 computed per class and not once
- [ ] Each clade marked dated or bounded from below only
- [ ] Whether the hit of step 1 can be met by a rate alone, stated for each class
- [x] Figure 7's caption brought to what the result is, in its own pass (version 5.101: the caption says step 1 has no hit of its own, D-0037)

> ⚠ A within-host rate applied to a lineage is an assumption, and a molecular clock for a recombining or host-switching RNA may not exist at all. Nothing in this question dates an origin: it dates, or fails to date, a clade, and a clade is what is left of descent after the horizon.

Full entry: [`questions/Q-047.md`](questions/Q-047.md)

### [ ] Q-050 · Does the carbon enrichment of large cryoconite granules require organic matter to be added, or can sorting of particles already rich in carbon produce it?

**proposed** · threads T-03, T-06

Where it stands: **Open; the simulation is run, the data are not in hand (version 5.190).** On fraction means alone the simulated worlds were told apart far better than expected: of 46 cases of sorting or growth, 5 came out wrong or unresolved, where more than a third was expected (E3 failed). Adding the spread of carbon between single small particles brought it to 1 of 46. So in the model the kind of measurement published can tell…

Closes when: A simulation (`simulations/granule-growth-or-sorting/` on the branch `research/cryoconite-simulations`) of four worlds from one starting population, A random aggregation, B aggregation favouring carbon-rich particles, C carbon added within growing granules, D both, each passed through an observer…

- [x] Identify the Qaanaaq source (version 5.190: uetake2016, abstract only; the full text answered 403; the per-fraction values not found)
- [x] Read the per-fraction carbon and nitrogen values from the full text of uetake2016 (version 5.191: the PDF supplied by the author; the ranges found, the per-site values in Table S1 not held)
- [ ] Table S1 of uetake2016, the Supporting Information, for the per-site values
- [x] The shared core `simulations/lib/` with tests seen to fail on broken copies (version 5.190, nine cases)
- [x] The model, with a self-test: in world A the carbon share of every fraction equals that of the starting population (version 5.190)
- [x] The blind test of the four worlds on fraction means alone (version 5.190; result below)
- [ ] ~~The blind test again with only the two size classes the source's abstract gives, 30–249 and over 250 µm, which is the resolution actually published~~ (version 5.191: the full text reports six cut-offs and gives its ranges for 30–100 and 250–1000 µm, the classes the model already uses; the step is not needed in that form)
- [x] Why the means discriminate: the mean carbon share of each fraction per world (version 5.192, Table P4 of `--published`; the reading was half wrong)
- [x] The published ranges set against it, the result written beside the expectations (version 5.192; the per-site values are still not held)
- [x] A variant of the growth rule in which only granules above a size grow (version 5.193, `--variant-growth`; the smallest fraction at 0.985 in C, the separation without the starting level weaker still)
- [x] ~~The starting level against the source's own totals over all sizes for all five sites (its Table S3, Supporting Information, not held): two sites can be read from its text~~ **Withdrawn in version 5.194:** the totals of a sample are of the final material and do not give the starting level; see the section of version 5.194.

> ⚠ The simulation is synthetic: its rates are parameters and its time has no calibration. It can say what fraction means could or could not tell apart, and how strong a sorting would have to be to reproduce them; it cannot say which process happened on the glacier. The species names attached to cryoconite cyanobacteria are uncertain between publications, and this question is posed so that it does not depend on them.

Full entry: [`questions/Q-050.md`](questions/Q-050.md)

### [ ] Q-051 · Which substitutes for time (space, archives, acceleration, accumulated traces) can refute a conjecture about events rarer than the window of observation?

**proposed** · threads T-10, T-07

Where it stands: Raised 4 December 2026 (task T-0361) from the assessment of distant look-alikes. **[Added under task T-0362.]** 4 December 2026 (task T-0362): paleontology has a name and methods for the limit this question treats. The Signor–Lipps effect, named for Signor and Lipps (1982; read at metadata level and from secondary summaries only), is the effect of sparse sampling that last occurrences appear earlier than the true…

Closes when: For each conjecture the hypothesis rests on, a stated refutation route through at least one substitute for time, or a recorded finding that it has none. Which conjectures need such a route, and what each route is, is the work of the pass that takes this question; none is assigned here.

- [ ] Space for time: many sites at different stages, read as one cross-section
- [ ] Archives: dated cores, fluid inclusions, ice and old sample collections, read on the ladder of isotope clocks
- [ ] Acceleration: simulation and reactors with accelerated cycles
- [ ] Accumulated traces: the cumulative record of undemonstrated descent and neutral-site tests; flows (turnover) measured with tracers
- [ ] Apply confidence intervals on ranges (Strauss and Sadler) to the first appearance of a candidate.

> ⚠ Space for time assumes that sites at different stages stand for one site over time. That is an ergodic assumption, and it must be stated and tested.

Full entry: [`questions/Q-051.md`](questions/Q-051.md)

### [ ] Q-052 · Which pattern of the D1-D9 vector, and which cause of likeness, would mark an independent start, and does any known pair show it?

**proposed** · threads T-07, T-12

Where it stands: Raised 4 December 2026 (task T-0362) from the vocabulary of likeness.

Closes when: **[Added under task T-0362.]** A stated pattern, with the rival causes each dimension must exclude. The pattern proposed here: likeness in function or structure (D2 or D3) with a difference in sequence (D1) that a method able to see distant homology reports; the neutral-site comparison on D1 run,…

- [ ] Fill the vector for T1 to T5: each dimension D1 to D9 marked same, different or unknown
- [ ] List the unknown dimensions for each of T1 to T5
- [ ] Name the measurement that would decide each unknown dimension

> ⚠ **[Added under task T-0362.]** Meeting the pattern only moves a candidate to unresolved; it does not establish an independent start, because cause III is not established until I, II, IV, V and VI are excluded. Homology-blind detection (cause V, on D1 and D2) and abiotic mimicry (cause IV) can make the pattern appear met: a method that cannot see a relation reports two things as unrelated, and an abiotic route can…

Full entry: [`questions/Q-052.md`](questions/Q-052.md)

### [ ] Q-053 · Does a cell built from biosphere-derived parts give the additive term of D-0020 something to be measured against, or only its units?

**proposed** · threads T-05, T-11

Where it stands: Raised 7 December 2026 from the sibling project FORMULA-OF-LIFE, where the same source is recorded as S-0008 and the balance equation's own version of this gap is open as its Q-0019. `gaut2026` is read in full, but the tables that would carry the inventory (S6, S8 and Figure 3o) are images on the saved page and were not read as values, so the first step is owed before the question can be answered.

Closes when: Two readings, and the evidence that would pick one. The term has a referent if the supplied inventory of that cell can be written as a quantity with a unit that a natural setting could also be measured in: organised material delivered per compartment per cycle, at a stated rung. The paper gives…

- [ ] Read Table S6, Table S8 and Figure 3o of `gaut2026` as values, and write the supplied inventory per compartment per cycle, at a stated rung.
- [ ] Say in the same units what a natural deposit would have to supply, and compare with what deposits are measured to hold.
- [ ] Either draft the decision D-0020 defers, with the falsifier it demands, or record that the inventory is not measurable in nature and why.

> ⚠ Nothing in that paper arose by itself: the mutation under selection was introduced, not spontaneous, and the authors say so. This question therefore cannot bound *p₀*, *S* or *C*, and no clue is recorded from the source — it discriminates between no two hypotheses of this programme. It bears only on whether a deferred repair has something to be measured against. The source is a preprint and has not been peer…

Full entry: [`questions/Q-053.md`](questions/Q-053.md)

### [~] Q-028 · Are the three reports of RNA appearing without an added template one mechanism, namely elongation of a folded-back 3' end on an intramolecular template?

**answered** · threads T-02, T-11 · unblocks Q-022, Q-023 · blocked by Q-021

The question: Three papers, three enzymes, one described mechanism: | Paper | Enzyme | What the authors say | | --- | --- | --- | | Wettich and Biebricher, 2001 | *E. coli* holo RNA polymerase | evidence of 3'-terminal elongation **on an intramolecular template** | | Gholamalipour and colleagues, 2018 | T7 | 3' additions match the sequence of **the existing RNA**; self-templated, not untemplated | | Galls and colleagues, 2025 |…

Closes when: - Each of the three read in full text, with the *cis* and *trans* evidence tabulated separately for each. - For 2001 specifically: whether the autocatalytic amplification the abstract reports is compatible with the intramolecular mechanism the same abstract reports. These cannot both describe the…

- [x] Read Galls 2025 for the cis/trans experiments specifically
- [x] Obtain Gholamalipour 2018 full text, with its supplement
- [ ] Obtain Wettich 2001 full text — see Q-021; not reachable from this machine
- [x] Tabulate and record the verdict against L4's level
- [x] Check whether the published samples can trace the third product in Fig. S20C. S5 entry 4 denotes different RNA references on days 1 and 5. Both libraries are identified, but the records leave their physical vessel relationship unresolved and supply no individual template-to-product link. [Source tables and accessions](https://github.com/clickbytes/recurrent-abiogenesis/blob/master/analysis/jain-s20c-provenance.md)
- [ ] Reopen the trace for this product if new evidence connects an individual precursor, its first separate complementary strand and that strand's subsequent use as a template in one reaction.
- [ ] Finish the full-library check of SRR10059936 if a complete second-read file becomes available; the sampled result stands as its own measurement
- [ ] A wider query, not closed: any case of copying in *trans* on material that had no prior replicon architecture

Full entry: [`questions/Q-028.md`](questions/Q-028.md)

### [~] Q-030 · Should what was never done be a kind of record, and what else is the structure failing to hold?

**answered** · threads T-13 · unblocks Q-001, Q-022

Where it stands: **Answered in version 5.137, and the answer cost the paper the grades of five of its clues.** The question had three parts. *Should what was never done be a kind of record?* No: decided in version 5.61, and since version 5.98 the scattered negative record is gathered in one generated view, `EVIDENCE_GAPS.md` (decision D-0036), which is a view and not a kind. *The fourteen threads* said what they argue and not what…

Closes when: A decision, because a new kind is a reformulation of the structure and not a piece of work. Three alternatives, with costs: | | Do nothing | Fields on existing kinds | A new kind `attempts/` | | --- | --- | --- | --- | | Cost | none | small: a falsifier section on claims, bodies on threads | a…

- [x] [decide] Which of the three, and if the third, whether `attempts/` is the right name for it (version 5.61: the first, do nothing; the three obligations of `CLAUDE.md` stand in place of a kind)
- [x] A falsifier for each of the 81 clues, or a stated reason why a clue needs none (version 5.136, decision D-0041: a section *What would end it* in each clue; 15 of the 81 say they have no weight to lose)
- [x] A falsifier and a status rationale for each of the 14 threads; they already record what they argue (version 5.135, decision D-0040: a section *What would end it* in each thread, with where the records stand against it)
- [x] If a kind is added: the backfill, beginning with the dozen items already identifiable from the prose (no kind is added, by the decision of version 5.61 recorded two steps above, so this step has nothing to do; marked in version 5.136)
- [x] If a kind is added: the check that refuses a high-certainty claim resting on an incomplete attempt (no kind is added; marked in version 5.136)
- [ ] The grades of the clues set against what would end them: each clue whose section says it ends on its own standard explanation, or has no weight to lose, regraded or left as it is with the reason given (named in version 5.136; done in version 5.137: 24 such clues, 16 of them at 0 already, five regraded from 1 to 0, three left with the reason)

> ⚠ The gap is real and the remedy is not obviously worth its cost. This project's surface area has grown faster than its evidence for ten versions: twenty-three decisions, thirty questions (counts as of version 4.6), nothing established. A seventh kind adds surface. The argument for it is that the two losses it would prevent have both already happened, and that neither was found by us.

Full entry: [`questions/Q-030.md`](questions/Q-030.md)

### [~] Q-026 · What is the effective exposure of every search ever run?

**answered** · threads T-06 · unblocks Q-020

Where it stands: **Answered in version 5.156: there is no bound, and the reasons are three.** The exposure of each published search held here is computed, and each is too small by a factor of 5.5 to 219 to bound one event per litre-year even at perfect detection. None of them looked for the event in question. ~~And for a product that is not maintained, the loss rate of its setting puts a ceiling on detection that falls to nothing…

Closes when: E in litre-years, or an equivalent unit, for each published search for unplaceable replicating material, including every search this paper proposes.

- [x] Exposure computed for the published surveys of unassigned material (version 5.156, from `analysis/exposure.py`: five cases, 0.014 to 0.55 litre-years; for the surveys of circular RNA no volume or time is held)
- [x] Exposure computed for the searches this paper proposes, before they are run (version 5.156: 0.024 litre-hours for the vessel of Q-022 as sketched; step 10 of the programme gives no volume or duration)
- [x] The resulting bound stated, or its absence stated as such (version 5.156: no finite bound from any search published or proposed)

> ⚠ Exposure is not volume: it needs the suitable fraction and the detection floor, and both are the subject of other questions (Q-020, Section 25.1). An exposure computed from volume alone would reproduce the error of the scale argument, which Section 8.1 already concedes.

Full entry: [`questions/Q-026.md`](questions/Q-026.md)

### [~] Q-038 · Inside a group joined by its form, is the members' likeness nested, as descent leaves it, or flat, as convergence would?

**answered** · threads T-12, T-13 · unblocks Q-039

The question: The first link of the hypothesis the author put on 1 December 2026: new beginnings come to look like what already exists, because few forms are possible (Line 12). If that happens, somewhere a group of small replicators is held together by a shared form, a rod-like fold or a self-cleaving motif, while its members do not descend from one another. There is a way to tell the two apart that does not need a date.…

Closes when: For one group joined by form, a statement of whether the likeness of its members carries nested structure beyond what the shared form and the shared composition alone would produce, with the comparison stated in advance: - the members against each other, and - the members against sequences that…

- [x] One group chosen and the comparison set specified, before any computation (version 5.95 for the first method; version 5.164 for the second, where four families the first took for groups are moved to the controls)
- [x] The criterion for nested beyond form stated as a number, with what would count as flat, written down before looking (version 5.95; again in version 5.164 for the second method)
- [x] The test run on the chosen group, and the result recorded whichever way it comes out (version 5.96 for the first method, which gave no verdict; version 5.165 for the second: eight of ten readable families nested)
- [x] The consequence stated for clues 12.1, 12.2 and 12.7 if the likeness proves nested (version 5.165: stated, and applied to none; 12.2 needs one more step, of what the type III family holds)
- [x] Whether the published work on the group already reports it: `lee2023` built clusters and no tree, and whether it tested nestedness inside a cluster was not read (version 5.170: read in its open copy, searched for the words that would say so; it does not: no tree of the circular RNAs and no test of nestedness within a cluster, one tree only, of the HDV antigen homologs as proteins)
- [ ] The pair of clue 12.2: the hammerheads of obelisks and of viroids aligned together and read by the second method, with the obelisk sequences taken from the source of clue 12.2 and a design written before it is run (entered in version 5.166) (version 5.168: **not doable on this machine as it stands.** None of the programs that align a structured RNA to a covariance model, `cmsearch`, `cmalign`, `cmbuild`, is installed, nor `hmmsearch`, `mafft`, `muscle` or `clustalo`; no obelisk hammerhead sequence or alignment is held in the repository; and the program of the second method needs an alignment as its input. What would complete it: the alignment or the sequences from the supplementary material of the source of clue 12.2, or a covariance-model aligner installed here, which is the author's to choose, since no short script replaces it). **Version 5.169:** the first route was read and half completes the step; see the end of this record)

> ⚠ Short sequences saturate. The mutation rate of a viroid rewrites unconstrained positions within about a thousand rounds of copying (clue 10.1, our estimate), so flat likeness is also what descent leaves after enough time, and a flat result is therefore not evidence of separate origins by itself. That is the same horizon Section 14.1 and Q-011 record, and it is why this question asks about nestedness against a…

Full entry: [`questions/Q-038.md`](questions/Q-038.md)

### [~] Q-040 · Which features shared by all known life follow from chemistry, and which are inherited?

**answered** · threads T-12, T-07 · unblocks Q-039 · blocked by Q-041

Where it stands: **Answered in version 5.149, from the records alone, and the answer narrows one of the paper's own sentences.** Of seven features shared by all known life, none can be placed as forced by chemistry on anything held here. Three are shown to be available without life: the bases, polymers forming at all, and a short functional fold. Four are contingent: one handedness, the genetic code, the machinery that reads it and…

Closes when: Each shared feature placed in one of three classes, with the source that places it: - **forced**: a second beginning in this biosphere would arrive at it, and its presence is no evidence of descent - **contingent**: alternatives exist or are demonstrated, so its presence is evidence of descent -…

- [x] The table above completed from the records, every cell citing an entry, and marked where the cell is this paper's inference (version 5.149: three features unmeasured, four contingent, none forced)
- [x] For each feature in the contingent class: what a second beginning doing it differently would look like in data already held, and which step of the programme would see it (version 5.149: steps 5, 6, 7 and 8 of Section 18.1, and Q-006, Q-041 and Q-048)
- [x] Section 15.2's table given a source per row, or marked as the authors' judgement (version 5.149; one row corrected, which had cited a clue withdrawn in version 5.77)
- [x] The handedness row carried into Q-006 as the measurement it needs: an enantiomeric measurement on an environmental polymer fraction, which Q-006 holds as a step and nobody has reported (version 5.149: named in that step of Q-006)

> ⚠ **This question cannot support the paper's title claim and must not be read as doing so.** A feature forced by chemistry is shared by a second beginning *inside a biosphere that already supplies the material*, which is strength S2 at most and S1 in most readings. Abiogenesis in the strong sense is not reached by anything in the table, and clue 4.3 is about two lineages of cells, both of which descend from a common…

Full entry: [`questions/Q-040.md`](questions/Q-040.md)

### [~] Q-041 · How hard has anyone looked for a genetic code that does not derive from the standard one, and could the search have found it?

**answered** · threads T-06, T-07 · unblocks Q-040

Where it stands: **Answered in version 5.150, from the full texts of the two methods, and it narrows a sentence the paper leaned on.** The surveys that found every variant genetic code to derive from the standard one read a code by first translating the sequence under the standard code and aligning known protein families to it. Their authors say that protein domains "could fail to align in organisms using radically different…

Closes when: For the methods that have surveyed codes at scale, taken from their own publications: 1. **What the method takes as given.** Whether it assumes the standard assignment of any codon, the standard set of twenty amino acids, the standard start and stop, or homology to known proteins. 2. **What it…

- [x] The two or three methods that have surveyed codes at scale identified, with the publications read at least as abstracts (version 5.150: two, both from their full texts, searched and not read through)
- [x] For each: what it assumes, recorded in its authors' words (version 5.150: a first translation under the standard code, likeness to known protein families, and the twenty amino acids)
- [x] Whether any publication reports what the method does with sequence that has no detectable homology (version 5.150: both say it would return nothing, and neither reports trying)
- [x] Section 2.2's sentence narrowed to what the search supports, or confirmed as written, and the result marked in clue 4.4 under `Against the source` (version 5.150: narrowed)
- [ ] The spike-in form, if it is cheap: a constructed sequence under a code with no standard assignments, run through a published pipeline, recording what it returns (version 5.150: not cheap here; it needs the program that aligns domain models and the collection of models, and neither is on this machine)

> ⚠ This asks about a detection limit, so a positive answer gives a weaker statement and not a candidate. It would say that the absence of unrelated codes is partly a property of how codes are read, which is Line 6's argument and proves nothing about what is there. And the question cuts against this paper too. If a code outside the standard one cannot be read, then the paper's own hope of recognising a second lineage…

Full entry: [`questions/Q-041.md`](questions/Q-041.md)

### [~] Q-002 · How much of the catalogue has never been tested by sequence?

**answered** · threads T-13

Where it stands: Not a new question. This is the dark-taxa subfield's own question and the paper cites it rather than proposing it. The residual is narrow: the rate at which placements are reopened.

Closes when: A count by kingdom and year of description, which the dark-taxa literature already provides.

- [x] Literature located (v2.3)
- [x] Novelty claim withdrawn (v2.3)
- [x] Reopening rate of placements per year, which nobody appears to report: **for viruses, 1.27 percent of species a release** changed placement above the genus between 2015 and 2025, from 0 to 2.53 percent a release (version 5.29, Q-037, `analysis/ictv-revisions/results.txt`)
- [ ] The same for prokaryotes and for eukaryotes, under their own codes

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

### [~] Q-024 · Does the density of a competence signature predict where replicons are found?

**answered** · threads T-06, T-11 · blocked by Q-023

Where it stands: ~~**The only test in the programme that influx cannot imitate**, which is why it matters more than its position in the queue suggests. Arrival from outside knows nothing about the sequence composition of a host. If signature density predicts where replicons occur, that is a difference between hypotheses rather than another candidate.~~ **Refuted in version 4.0 and struck here in version 5.4.6:** influx plus…

Closes when: A prospective test: signature density measured in host transcriptomes, used to predict which hosts carry replicons, scored against the outcome.

- [ ] A signature available from Q-023
- [ ] Prediction registered before the outcome is examined
- [ ] Scored against hosts with and without known replicons

> ⚠ The prediction must be recorded before looking, or it becomes the post-hoc pattern-finding this project has caught itself in before. Host range is confounded with sampling depth, so the comparison needs hosts matched for how well they have been sequenced.

Full entry: [`questions/Q-024.md`](questions/Q-024.md)

### [~] Q-025 · Is competence gained and lost within one lineage?

**answered** · threads T-11, T-13

Where it stands: **The question that decides whether the register is the wrong instrument for a deep reason or a shallow one.** If competence is a state a lineage enters and leaves, then independent origin is not a property of an entity, the register groups things by something none of them has on its own, and D-0016 follows for the whole project rather than for a word. Raised in version 3.4.

Closes when: One lineage observed to acquire replication competence and later to lose it, or the reverse, with the lineage identity independent of the competence.

- [x] A candidate lineage with competence varying across conditions or time
- [x] Lineage identity established independently of competence
- [ ] Gain and loss distinguished from the appearance and disappearance of the molecule

> ⚠ Loss of competence and loss of the molecule look identical in sequence data, which is the same conflation Q-017 raises for hosts. A conditional competence demonstrated in vitro is weaker evidence than one observed to vary in a lineage that persists.

Full entry: [`questions/Q-025.md`](questions/Q-025.md)

### [~] Q-035 · Is the formation of new genes inside existing genomes common, and which meaning of new does it reach?

**answered** · threads T-08, T-10

Where it stands: **Answered in version 5.151, from abstracts.** A rate at which new genes arise from sequence that was not a gene has been measured in three lineages: 51.5 per million years in rice and its relatives, about 12 in mouse, and in fruit flies five to 11 new genes per million years by all routes, of which about one in eight from non-coding sequence. Each is a count of genes that arose and were kept, over a time taken…

Closes when: - A statement, from sources read at least as abstracts, of whether a rate of gene birth has been measured in any lineage, with its denominator. - A decision on where it enters the paper: as a clue under Line 8, as a fourth measured rate in Section 4, or not at all. - Which of the four meanings of…

- [x] Find and read the primary reports on genes arising from non-genic sequence, and record whether any gives a rate (version 5.151, from abstracts: three do, in rice, mouse and fruit flies, each per million years of a lineage's divergence)
- [x] Decide where it enters: Line 8, Section 4, or nowhere (version 5.151: named in Section 4 in one paragraph and not counted among its rates; no clue, while decision D-0011 stands)
- [x] State which meaning of *new* it reaches, and say so wherever it is cited (version 5.151: the second, said in Section 4 where it is named)

> ⚠ This lead is attractive because it sounds like the hypothesis. It is evidence about how much novelty arises *inside* life, which the standard view also expects. It cannot count toward the claim that life arises again from matter that was never alive.

Full entry: [`questions/Q-035.md`](questions/Q-035.md)

### [~] Q-037 · When the catalogue of viruses and small replicators is revised, does it divide what it had joined, or join what it had divided, and at which rank?

**answered** · threads T-13, T-04

Where it stands: **Answered in version 5.155.** For the catalogue of viruses, 2015 to 2025, the prediction held: 49 divisions against 17 unions above the genus, two realms divided and none joined. Three things found since narrow what that means. The one movement out of a realm was the correction of a clerical error (version 5.140). Both divisions of a realm were of groups the committee had itself called unrelated or had joined as…

Closes when: For every pair of consecutive master species lists of the International Committee on Taxonomy of Viruses from 2015 to 2025, the species present in both whose placement at each rank above the genus changed, and for each change whether it was a division, a union, a first assignment to a rank that…

- [x] The master species lists of 2015 to 2025 obtained, with their checksums, and the change in placement of every species present in two consecutive lists counted by rank and by kind (version 5.29; the section of that version below)
- [x] The realm counted apart: every taxon that entered, left or divided a realm (version 5.29)
- [x] The reason the committee gave for each change at the realm, from the proposals the lists name; none was read (version 5.141: the five documents that made the other realms searched; version 5.140: the three proposals read through; the one movement out of a realm was the correction of a clerical error, and both divisions were made because the parts proved unrelated to one another)
- [x] The groups this paper relies on reported on their own: viroids, deltaviruses, ambiviruses, narnaviruses and mitoviruses (version 5.29)
- [x] The prediction scored, each part as held or failed (version 5.29: one failed, three held)
- [x] The prokaryotes: whether the published comparison of the taxonomy by phenotype with the taxonomy by genome reports divisions and unions separately, and if not, whether its files allow them to be counted (version 5.154: it reports both and counts neither, and its files allow it; version 5.155: counted, 117 divided against 114 joined)

> ⚠ A revision of a catalogue measures the catalogue. A division may reflect a change of method or of committee as much as a change of knowledge, and the introduction of four new ranks in 2018 and 2019 will dominate any count that does not keep first assignments apart. And none of this reaches cells: the classification of prokaryotes is governed elsewhere, and the common descent of cells is not in question (Section…

Full entry: [`questions/Q-037.md`](questions/Q-037.md)

### [~] Q-039 · Is there one object for which all four links of the invisibility route are documented at once?

**answered** · threads T-13, T-12 · blocked by Q-040, Q-038

Where it stands: **Answered in version 5.127: no object of the register or of the index has the four links documented at once, 0 of 31, and the link missing in every row is the age.** The two tables and the answer are in the sections below. As this section was first written: ~~Proposed, with no pass of its own.~~ The pieces are in the records and have never been laid in one row: the register's 21 records with their levels and…

Closes when: A table of the objects in the register and the index, each against the four links, with the entry that documents each link or the word *none*: 1. **Molecules shared**: the object uses the common bases, backbone and handedness. For most of the register this is documented and trivially true, and…

- [x] The four columns defined so that each can be filled only from a record or a publication, never from inference (version 5.42)
- [x] The table filled for the 21 register records, with *none* where a link is undocumented (version 5.42, a first table made before its six blockers are closed)
- [x] The same for the candidates of the index of objects placed at formation or maintenance (version 5.127: the second table, ten objects, none complete)
- [x] Any complete row carried to step 2 of the programme as the precursor search it calls for, and nothing more (version 5.127: no row of either table is complete, so nothing is carried)
- [x] If no row is complete: the consequence stated in Sections 13, 15 and 21, each of which argues one link alone (version 5.127: a dated paragraph in each)

> ⚠ This question adds surface, which Q-030 records as this project's standing defect: the records have grown faster than the evidence for ten versions. Its defence is that it adds no claim and removes one kind of argument, the kind that holds four separate mechanisms up as though their conjunction were documented. And the conjunction can be satisfied by a diverged member of an old group as easily as by a beginning.…

Full entry: [`questions/Q-039.md`](questions/Q-039.md)

### [~] Q-043 · Is being left unplaced a property of the object or of the effort spent on it, and does the unplaced set grow or shrink?

**answered** · threads T-13, T-04

Where it stands: **Answered in version 5.140, and the sentence this question opened on was this project's misreading.** The set of species with no taxon at a rank does not empty steadily (version 5.38), so being unplaced is not simply a stage of work. But the one case the paper cared about, the viroids taken out of a realm in 2019, was the correction of a clerical error: the committee's document says their inclusion had never been…

Closes when: From the twelve master species lists already held and checksummed for Q-037, and from the equivalent for other codes if they publish one: 1. **The unplaced set per release**, at each rank: how many species have no taxon at that rank, as a count and as a share. 2. **Its fate**: of the species…

- [x] The unplaced count per release per rank printed by `analysis/ictv_revisions.py`, with the saved run updated (version 5.38, `--unplaced`)
- [x] The fate of each unplaced species followed to the next release, and a half-life computed or its absence stated (absent: between revisions almost nothing moves, at them almost everything does)
- [x] Movements out of a placement into no placement listed in full, with the proposal each list names (counted per pair and rank in version 5.38; listed by species in version 5.140, 254 movements with 17 proposals named, six of them fetched and three read through)
- [x] Whether the unplaced set is concentrated in small replicators or spread across the catalogue (enriched thirty-four times, and not the main residue)
- [x] The consequence written into Section 21, including the case where the set empties steadily (version 5.38)

> ⚠ One catalogue, one domain of life, and a catalogue governed by a committee whose ranks changed four times in the decade: the introduction of the realm, kingdom, phylum and class from 2018 created most of the movement in the record, and any count of placement over this interval measures that reorganisation as much as it measures knowledge. And an object's placement is not a claim about its origin, which D-0008…

Full entry: [`questions/Q-043.md`](questions/Q-043.md)

### [~] Q-045 · Of the candidates closed against a separate origin, what closed each, and could the closing method err in the same direction?

**answered** · threads T-13, T-14

Where it stands: **Answered in version 5.139. The number holds, and for one case it does not mean what the paper took it to mean.** Of the seven candidates, six have reached a conclusion and one was reopened in version 5.60; none resolved in favour of an independent origin. For two of the six, the nanobacteria and the satellite RNA, the closing evidence is held here and tells the two readings apart: a control that reproduced the…

Closes when: For each of the seven, from the record of how it was closed: 1. **What closed it**: a relative found by sequence, a relative found by structure, a control that reproduced the result without life, a reanalysis of the original data, or a direct observation of descent. 2. **Whether the method…

- [x] The seven identified by name from Supplement D.5 and Section 19.2, with the version that closed each (version 5.39, by name and by the year D.5 gives; this line stood unticked until version 5.128.1)
- [x] For each, the four points above filled from the record and from the source that closed it (versions 5.39 to 5.60: from D.5 for all seven, and from a source read as an abstract for each, the sources confirmed by the author; no full text of a closing source has been read)
- [x] The lengths on which each sequence-based closure rested, against the floor of Q-042 (version 5.131.1: set against the arithmetic of version 5.128, the floor not being measured; decisive for the satellite at 306 of 318 positions, and for the HDV ribozyme narrowed to a count of shared positions that is not held)
- [x] Any closure that no outcome could have failed marked as a decision rather than a test (version 5.39: one, the fourth domain in metagenomes, which version 5.60 reopened)
- [x] The base rate restated in the form the evidence supports, in Section 19.2, whichever way it comes out (version 5.60)
- [x] The positions that the HDV ribozyme and the ribozyme of the human CPEB3 gene share, counted from the two public sequences, which is what the closure of that case by a relative turns on (named in version 5.131.1; designed in version 5.138 before the data were fetched, counted in version 5.139: at most about 16 beyond chance, under what a pool of random sequences holds)
- [x] The seven identified by name from Supplement D.5, with the year each closed
- [x] For each, the four points filled from the record and from the source that closed it (filled from D.5 for all seven; from a held source for two; from an abstract for each by version 5.60)
- [x] The lengths on which each sequence-based closure rested, against the floor of Q-042 (the satellite 318 nt and the HDV ribozyme 70 to 90 nt; the floor is not measured; set against the arithmetic instead in version 5.131.1)
- [x] Any closure that no outcome could have failed marked as a decision rather than a test (one, the fourth domain in metagenomes, closed by *likely*, is marked here; reopened in version 5.60)
- [x] The base rate restated in Section 19.2 (version 5.60: zero of six closed, one open, in the section too)

> ⚠ This question is of the kind that can be used to explain away a record, and it must not be. A closure stands until something overturns it, the pass that asks this question corrects nothing by itself (D-0032's rule), and Section 19.2's sentence stays as it is unless a specific closure is shown to rest on evidence that cannot distinguish the two cases. And the asymmetry runs the other way too. Three of the seven…

Full entry: [`questions/Q-045.md`](questions/Q-045.md)

### [~] Q-048 · How many core cellular systems exist in two unrelated versions, and are they more than replication alone?

**answered** · threads T-07, T-08

Where it stands: Not run. The only doubled system with a source read here is replication, at the level of an abstract. **Version 5.160:** the design is fixed, at the end of this record; no source has been fetched. **Version 5.161:** run. Four of thirteen systems are said by a source to exist in two unrelated versions, three of them beyond replication. One step is left, the two conjectures, in a pass of their own. 4 December 2026…

Closes when: A table of core cellular systems, one row each, with: the system; whether it exists in one version, in two unrelated versions or in two distantly related ones across the domains; the source for each, with the level it was read at; and whether the unrelatedness is demonstrated by structure or…

- [x] The list of core systems fixed before any is classified, with the reason for each (version 5.160: thirteen systems, the rule for the count, the queries and a prediction row by row, committed before any source was fetched)
- [x] Each system classified, with a source and its reading level, and structure told from sequence (version 5.161: eleven of thirteen classified on an abstract's words, two left unclassified)
- [x] The search near the root for genes entering from outside the tree set out as its own part (version 5.161: nothing found, and no method that could show one; with the queries)
- [x] The count against replication alone stated, whichever way it comes out (version 5.161: four of thirteen, three beyond replication, one of them dividing bacteria from archaea)
- [x] Conjectures W8 and W9 brought to what it shows, in their own pass (version 5.162: both stand as they did; the census does not test W8, and for W9 it gives a hit that every source explains inside one descent)

> ⚠ Two versions of a system are the same event as one origin with a divergence that erased their likeness, or as two origins, and a sequence method cannot tell them apart below its threshold (Q-042). A doubled system is the hypothesis's test and not its proof, and a count of one, replication alone, is the paper's standing result and is not made worse by this question.

Full entry: [`questions/Q-048.md`](questions/Q-048.md)

### [~] Q-049 · Which measurements can tell beginnings that are frequent and get stuck from beginnings that were few and long ago?

**answered** · threads T-06, T-13

Where it stands: **Answered in version 5.112, and against the programme as it stood.** No measurement the programme has in hand can tell the two pictures apart. Five cannot as a matter of kind. The step it marked as most decisive had a hit, a rate above zero, that arrival meets under either picture; it is restated (D-0038). What could tell them apart is a cohort with every lineage catalogued, read against a calibration made on the…

Closes when: A table of the measurements the programme names: what each picture predicts for it, whether it can tell them apart, and at what amount of observation. For the measurements where it is a matter of amount, the amount comes from a simulation of the design under both pictures. For those where it is a…

- [x] The two pictures written as a model with parameters, and the designs to be simulated named (version 5.105)
- [x] The simulation run, and its tables set beside what was expected (version 5.106: three of four expectations held in whole or in part, one failed)
- [x] The calibration that the first design needs, specified against a real database: which known lineages, hidden how (version 5.111: taken once, for the viroids; it has to be made again on the class a cohort would catalogue, and that is not done)
- [x] The verdict for each step entered where the programme lists it, in Section 18.1, in a pass of its own (version 5.108)
- [x] The hit of step 11, *any non-zero appearance rate*, restated: it is met by arrivals under both pictures (found in version 5.108; restated in version 5.112, D-0038)
- [x] The calibration made on the class that a cohort of people would catalogue, with lineages defined by sequence before anything is hidden (a residual task; version 5.111 says why the one on viroids cannot be borrowed; done in version 5.115 on the obelisks: 1,441 of 1,744 clusters keep a relative when hidden)

> ⚠ A simulation says what a design could see if the world were like the model. Every input here is a parameter and none is measured. It can show that a design cannot tell the pictures apart; it cannot show that one which could, will.

Full entry: [`questions/Q-049.md`](questions/Q-049.md)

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

### [x] Q-015 · Does the number of distinct architectures saturate while sequence families keep growing?

**closed** · threads T-12

Where it stands: **Closed against the proposal in version 3.4, by the audit that raised it.** The prediction was that frequent beginnings in a small set of attractors make the number of architectures saturate while sequence families keep growing, and that a single old origin makes both grow together. It does not discriminate: **structural conservation under sequence divergence produces the same curve.** One origin whose descendants…

Closes when: Accumulation curves for architecture against sequence family, over increasing metatranscriptome sampling.

- [x] Architecture classes defined independently of sequence — the premise, and it is where the prediction fails
- [x] Accumulation curves plotted for both — withdrawn: the two hypotheses predict the same curve
- [x] The positive pattern of a laboratory-born replicator applied to catalogued entities — moved to Q-023, where it is about a signature rather than a count
- [x] The environment-signature prediction tested on obelisks from three habitats — moved to Q-024, which is prospective and cannot be mimicked by influx

> ⚠ Convergence is demonstrated only at the scale of tens of nucleotides. An obelisk is about a thousand, thirty times above the demonstrated range, so the claim that whole architectures recur needs a threshold nobody has measured.

Full entry: [`questions/Q-015.md`](questions/Q-015.md)
