## Supplement E. Criteria of assessment


This supplement states the rules by which the claims above are graded. It is separable from the hypothesis: the rules apply to anyone assessing a claim that something is not derived from known life, whatever they expect the answer to be. Several of them were produced by the verification pass for version 1.8, and two of them weakened this paper's own instruments.

### E.1 Four claims, four standards

As Section 1.4 sets out: an RNA detected, an RNA copied, an RNA replicating, and a replicon originating are four claims with four evidentiary requirements, and evidence at one level never establishes the next.

The discipline this imposes is unforgiving in one direction. Detection is cheap and now industrial: metatranscriptome mining returns candidate elements by the thousand. Demonstrating replication requires work on one entity at a time. Establishing an origin has never been done for any natural system. So the volume of available material grows fastest at the level where it means least, and a register that counts records rather than grading them will appear to strengthen while standing still.

### E.2 Orphan status is a property of a search, not of an organism

A claim of no detectable homology must state what was searched. Two independent controls establish why.

Pandoravirus shows that orphan genes arise by divergence and by de novo gene formation inside existing genomes, so a gene without relatives need not come from outside the tree. The Asgard archaea show that homology survives below the sequence-detection floor: their proteins reach a median identity to eukaryotic counterparts of 2.5 percent or less, the stem separating the lineages is among the longest in the tree of life, and hundreds of further homologies were recovered only by structural modelling after sequence methods had failed.

Two rules follow, and this paper adopts both.

**Both searches, named.** A sequence search alone does not establish orphan status. A structural search must be run and named. Obelisk Oblin-1 survives this test; records resting on sequence comparison alone do not qualify for the orphan signature.

**Dated to the reference.** Every orphan claim must record the databases searched, their versions, the date, and the thresholds used. This is not pedantry. As references fill, an orphan either resolves or stops looking exceptional, so an undated orphan claim describes a search frontier at an unspecified moment and cannot be checked or reproduced. No current practice in this literature does this, and adopting it costs nothing.

**The reference figures, updated in version 2.6.** The clustering of the predicted-structure archive has been re-run for a later release, and the numbers this paper quoted are from the earlier one. In the newer release the unannotated clusters number **1,080,862 of 2,597,930, or 41.60 percent**, against 711,705 and 30.90 percent before — so the dark *share of clusters* rose by a third as the archive grew, which is the opposite of the direction a filling reference is usually assumed to move. The structure of that fraction did not change: median membership 2, interquartile range 2 to 4, median representative length 144 amino acids against 181 for the rest. Counted over every entry rather than every cluster, dark representatives account for **9,662,857 of 241,070,489, or 4.01 percent**. The two denominators give very different impressions and the paper should always say which it means. Neither distinguishes divergence from separate origin; both say that structural darkness lives in small, short, sparsely populated clusters.

A third control was added in version 1.9, and it applies to this paper's own signature OR. Weisman, Murray and Eddy (2020) modelled how similarity scores decay with evolutionary distance. They found that 55 percent of the lineage-specific genes of budding yeasts and 46 percent of those of fruit flies are fully explained by relatives that exist and fall below the detection threshold, and that 10 to 20 percent are not explained that way. For a register of entities the lesson is that the absence of a detectable relative has to be compared with the absence expected from divergence alone before it counts as a signature. For short, fast-evolving sequences the expected absence is high. An OR flag in Supplement D should therefore carry, where the inputs exist, the probability that a relative of the stated age would have been detected. No current record carries one. Section 14.1 gives the calculation for RNA replicons, where the answer is that a relative older than a thousand to a million years would not be detected at all.

### E.3 The neutral-site test, and the limit on it

The test that separates independent origin from common descent is that independent origin cannot reproduce neutral-site history. Two systems may match in function and in architecture, but they cannot share synonymous-site patterns, codon bias, gene order, intron positions or pseudogenes unless they share ancestry.

Version 1.8 records a limit on this test which the paper discovered by checking its own source rather than by reasoning. In the de novo replicator experiments, the sequence that emerges is set by the conditions of the reaction: identical conditions gave similar fingerprint patterns, altered conditions gave different ones, and inhibitory conditions produced RNAs adapted to the inhibitor. If a newly arisen replicator's sequence is a function of its environment of origin, then two independent origins under similar conditions could share sites that look neutral.

So the test discriminates only where the two candidates arose under conditions different enough to have driven different sequences. For obelisks and hepatitis delta virus in different hosts that is plausible. For two populations of similar organisms in similar habitats, which is what most claims of this kind rest on, it is not safe.

The partial rehabilitation is also worth stating. In those same experiments, parallel reactions from identical stocks gave mostly unrelated dominant sequences within a shared architecture, with occasional relatedness between runs. Shared architecture with mostly unrelated sequence is therefore the expected signature of independent origination, and it is the signature the obelisk and delta-virus pair presents.

**[Added under task T-0361.]** The limit stated in this section rests on the de novo replicator experiments with the Qβ system. Biebricher, Eigen and Luce (1986) report de novo products that are RNA species of defined lengths "which differ between experiments". Hill and Blumenthal (1983) argued that these de novo products were contaminating template RNA. Both sources were read at abstract level. The limit therefore stands on disputed evidence. Section 15 supports it from independent in vitro selections from separate random pools, which do not depend on the disputed products.

**[Added under task T-0361.]** **A compositional analogue.** The neutral-site test needs a sequence. A lineage that inherits only composition has no neutral sites, so the test is empty for it. A compositional analogue would use features that are contingent but heritable. Candidates include ratios of trace components that do not affect function, isotope ratios, a chance chiral excess in small compartments, and drift of composition between sister lineages. If origins were independent, convergence in function with divergence in these features would be the expected pattern under similar conditions; this is an expectation, not a result. No such test has been run.

### E.4 Detection depends on assuming the answer

Almost every method used to find new organisms presupposes homology: ribosomal primers, polymerase profiles, marker-gene trees. An entity with no shared marker is invisible to all of them by construction, which means the emptiness of a category may be a property of the instruments.

Three observations make this concrete rather than rhetorical. Obelisks were missed until a search was run on circularity and strand co-occurrence instead of similarity. A further family was found by sequencing double-stranded RNA rather than by querying databases. And Inocles, circular elements averaging about 350 kb present in roughly three quarters of people, went unseen until long-read assembly.

This paper therefore records, for every entity-level clue, whether its discovery method was homology-dependent, and treats the unassigned fraction of metatranscriptomes as a reservoir rather than as an absence.

**[Added under task T-0361.]** Detection by sequence similarity can be widened by profile searches and by comparison of predicted structures. Barrio-Hernandez et al. (2023) clustered the AlphaFold Database with Foldseek into 2.30 million non-singleton clusters. In that analysis 31 percent of the clusters lacked annotations, and these dark clusters cover only about 4 percent of the proteins. A claim of orphan status should therefore state whether such remote-homology methods were applied. It should also be calibrated on a negative control: fast-evolving elements whose ancestry is known.

**[Added under task T-0361.]** Capture defeats every homology criterion by construction. A protocell that takes up nucleic acids of existing life carries homologous genes. Only its chemical core (membrane, cofactors, energy) could distinguish it.

### E.5 What the control sets predict

Assessment requires two reference patterns, and most registers of unusual organisms carry only one.

**The negative pattern** is what descent can achieve unaided. A derived entity retains the universal core even when almost everything else is gone, and its oddity lies in what is missing rather than in what is unrecognisable. Sukunaarchaeum keeps both ribosomal RNA subunits at 238 kb. Reduced endosymbionts reach sizes no prior expectation allowed, by loss alone.

**The positive pattern** is what a newly originated replicator looks like, and it is available only from the in vitro systems — **which, since version 3.9, this paper no longer holds to be observed origins**, so the pattern describes RNAs that emerge and propagate in polymerase reactions and not RNAs whose origin was watched: short, no protein needed at the outset, structure-defined rather than sequence-defined, replication dependent on a polymerase it did not bring with it, and sequence set by the environment of origin rather than inherited.

The fifth property is the one worth having, because it is testable and has never been tested on any natural candidate. It predicts that genuine candidates from similar environments should resemble each other more than candidates from different environments, independently of any phylogeny.

**And the hardest control of all is negative in a different way.** Nanobacteria could be serially passaged, appeared to grow, and showed round, dividing and budding forms, and all of it was autocatalytic mineral chemistry. The authors' conclusion is the one that should govern any register of this kind: morphological and immunological criteria alone cannot establish that something is alive.

### E.6 Rank is not placement

Classification is not a neutral container for the evidence. It is part of what a hypothesis of this kind is tested against, and the evidence that it is incomplete is in this paper's own material.

The Asgard archaea went from superphylum to phylum to kingdom between 2015 and 2024, and the lineage that gave the group its name was demoted to a family, while the organisms did not change. Ambiviruses were given a phylum in 2024. Obelisks have no rank at all and are filed as an enigmatic taxon. The position of Parakaryon myojinensis is described by its own discoverers as pure conjecture. Synechococcus is a genus delimited by cell shape that does not correspond to shared recent ancestry. Two genetic codes had to be added to the standard tables. This paper's own boundary between non-coding and protein-coding replicons failed on contact with data, because protein-coding replicons turned out to exist at 286 nucleotides.

The consequence is a rule. **A taxonomic rank records a decision about where to file something; it is not evidence about ancestry.** If obelisks are given a phylum tomorrow, nothing about their descent will have been established. A classification system absorbs a novel entity by granting it a new rank rather than by leaving it outside the system, which is what happened to the Asgard archaea and to the ambiviruses, and what will happen to the obelisks.

This paper therefore declines to use rank as a signal anywhere. The relevant question is never where an entity has been filed, but whether any shared marker places it.

### E.7 What a candidate must supply

A claim that something is not derived from known life should come with all of the following, and this paper holds its own clues to the same standard.

1. The evidentiary level reached, from 1 to 4.
2. The searches run, sequence and structural, with database versions, dates and thresholds.
3. The discovery method, and whether it presupposed homology.
4. Host status: demonstrated, predicted, or unknown.
5. The minimal information content, in nucleotides, that specifies the function.
6. Clade depth, distinguishing no shared marker from a long branch.
7. Class I or class II: not derived and recent, against not derived and of unknown age.
8. One kill criterion: the single observation that would remove the record.

The eighth is the one that separates a register from a collection of anomalies. A claim with no stated way to fail is not a claim about the world. Where the claim is that a replicator originated, a ninth item is required: the three-part test of Section 4.3.

### E.8 The twin vector

**[Added under task T-0362.]** A claim that two things are alike must state, for each of nine dimensions, whether they are the same, different or unknown, with the method used and its limit. The dimensions are sequence, structure, function, morphology, chemistry, space, time, scale and name, labelled D1 to D9 ([VOCABULARY Section 2](../../docs/VOCABULARY.md)). The claim then names one cause of the likeness: homology (I), xenology (II), homoplasy (III), abiotic mimicry (IV), a method artefact (V), or a catalogue and time artefact (VI) ([Section 1](../../docs/VOCABULARY.md)). If no cause can be named, the record says *unresolved*, lists the causes excluded and the method for each, and states what would decide the matter ([Section 5](../../docs/VOCABULARY.md)). The completed form is the twin vector ([Section 6](../../docs/VOCABULARY.md)).

**[Added under task T-0362.]** Degeneracy sets a general limit on this reasoning. Edelman and Gally (2001) define it as the ability of structurally different elements to perform the same function or yield the same output. Different structures can therefore do one job. Two solutions to one function are not by themselves evidence of separate origin, since both may follow from the same functional constraint. The function alone cannot show which case holds.

**[Added under task T-0362.]** An independent start would show a specific pattern. It would be the same in the dimensions that function forces, which are function, morphology and sometimes chemistry. It would be different in every contingent dimension, such as sequence and the historical parts of chemistry. Meeting this pattern is not proof, because it can be met in two false ways. The first is homology-blind detection: the method cannot see a remote relation, so a related sequence reads as different. The second is abiotic mimicry or convergence: another route gives the same form or function, so the forced dimensions read as the same. Meeting the pattern therefore moves a candidate only to *unresolved*. The five exclusions in [Section 1](../../docs/VOCABULARY.md) still apply.
