## 22. Open questions, and what has already been asked of them


Sections 18 and 20 give the programme and the one designed experiment. This section is different in kind: it lists questions this paper did not think to ask before version 2.2, with the public material that bears on each. Seven of the first twelve need no new sample. They are ordered by what they would settle, not by cost.

**Version 2.2 called these questions unasked, and version 2.3 withdraws that.** A literature search was run against the first twelve and is reported in Supplement G. Four of the claims of novelty failed: Q2 has a subfield of its own, Q3 is substantially answered, Q5 has an established method with published results, and Q7 is both answered and a warning. Q6 duplicates a proposal published before this version. Q8 is a long-running debate in another field for the deep past, though not for the present. Four questions survive in narrowed form and two survive intact, and the narrowing makes them better questions than they were. Each entry below now carries the verdict; the evidence for it is in Supplement G, and the headings there state what was read and what was not.

### 22.1 The questions

The entries below are rendered from the question records under `questions/`, which also produce the dependency graph in the repository's open-questions file. Twelve were written for version 2.2 and carry the verdict of the search and audit passes; those raised since are marked *proposed* and have had neither. **From version 5.32 each entry gives the opening of its record and the three sections that say where it stands, and Supplement L gives every record whole**, in the order its sections stand. Until then an entry that had a discussion gave that and nothing else, so what would close the central question, Q1, was in its record and in no output.

<!-- questions -->

### 22.2 The data that has never been searched for them

| Body of data | What it holds | Which question |
| --- | --- | --- |
| Longitudinal microbiome series, public | Repeat samples from the same subjects over months to years, which is the only design in which an appearance can be dated | Q1, Q10 |
| Time-series ocean and soil stations | Decades of repeat sampling at fixed sites, with the dsRNA fraction unexamined | Q1, Q9 |
| Public taxonomy joined to the sequence archives | Which named taxa have ever been sequenced | Q2 |
| Predicted-structure archives and structure search | Fold-level relationships below the sequence-detection floor | Q3 |
| Unassembled and discarded fractions of public sequencing runs | The short, unplaceable contigs that Section 9.2 says are thrown away, retained in the raw reads | Q5, Q7 |
| Untargeted metabolomics archives | Recurring unidentified molecular features, assigned to nothing | Q7 |

Three of these were searched for other purposes by the studies that produced them. None has been searched for this one. That is the honest statement of where the subject stands: not short of data, short of questions put to it.

### 22.3 Q1 written as a procedure

Q1 is the only question in this section that can be answered with a download, and an unspecified question of that kind stays unanswered for another three versions, as Section 23.3 shows. It is therefore written out here at the level of detail at which someone could begin.

1. **Choose series, not samples.** The requirement is repeat sampling of the same unit over time, with dates. The audit of Supplement I identified the qualifying public series and their accessions, so this step no longer needs scoping. The strongest is **PRJNA398089**, the iHMP stool metatranscriptomes: 762 runs, 104 donors, one to twenty-one distinct dates each, and **98 of the 104 with at least three dates** — and it is the dataset in which obelisk-alpha was first identified, so the entity and the series are already matched. Next are **PRJEB90671** and **PRJEB90631**, a single Baltic station sampled on 33 dates across 2016 and 2017, where the libraries are polyA-selected and that must be weighed before any zero is interpreted; **PRJEB12234** at four dates; **ERP000118** at eight. Soil and infant cohorts are listed in the supplement with their qualifications. **None of these has been examined for circular RNA.**
2. **Build a per-visit catalogue.** Assemble each visit separately, and apply the detector that does not presuppose ancestry: apparent circularity together with the co-occurrence of both polarity strands. Keep the assemblies separate. Pooling visits is what destroys the information this question needs, and it is standard practice.
3. **Define a lineage, and define appearance.** Cluster across visits at a stated identity threshold. A lineage appears at the first visit where it is detected above a stated abundance and absent at every earlier visit of the same unit. Both thresholds are set before looking.
4. **Measure the detection floor.** This is the step that makes a negative result meaningful, and it is the step most often skipped. Spike known elements at a graded series of abundances into the same material and record the abundance at which recovery falls below a stated fraction. Without this number, an absence is uninterpretable, which is the defect this paper criticised in the 2009 satellite study and should not repeat.
5. **Fit the rates.** With lineages scored as present or absent per visit, fit the appearance rate lambda and the loss rate mu of Section 16.2, and report both with intervals against the expected standing count lambda over mu. The method exists and should be borrowed rather than invented: multi-season occupancy models estimate colonisation, local extinction **and detection probability** as separate parameters, which is the structure this problem has, and implementations are standard. For two states with constant intensities in continuous time, P01(d) = lambda/(lambda+mu) x [1 - exp(-(lambda+mu)d)], which lets the actual uneven intervals between visits be used rather than binned ones.
6. **Accept what presence-only data cannot do.** This limit is structural rather than practical and the first version of this procedure missed it. With observations of presence and absence alone, **the fitted lambda merges arrival from outside with local origination, and no quantity of such data separates them.** Every appearance has three explanations before it has an interesting one: it was below the floor, it arrived, or it arose. Step 4 addresses the first and searching every other unit and earlier visit addresses the second, but neither converts the rate into an origination rate. What Q1 can deliver is a measured bound on **appearance from any cause** — still the first such number in nature, and still an upper bound on origination, which is one of its components. Converting it into a statement about origination requires the question of Section 4.3 asked of each appearance separately: whether any precursor in the same material was itself a replicator.
7. **Report the whole distribution, not the hits.** The useful output is the rate, including a rate of zero with a stated floor. A paper reporting only the unexplained appearances would repeat the error this one has spent five versions correcting.

What makes this worth doing is that all three outcomes are publishable and two of them are bad for the hypothesis. A measurable appearance rate with unexplained cases is the first evidence for S2 in nature. A measurable rate whose every case traces to another unit shows the pool is closed and transmission explains it, which is the standard view confirmed with numbers for the first time. A rate indistinguishable from zero, with a floor stated, is the first real upper bound on *r* in the present, which is the quantity Section 1.1 says the dispute actually turns on.

### 22.4 What this section does to the paper's standing

It lowers it in one respect and raises it in another. Lower, because a paper that can list six unsearched public datasets has not earned its conclusions; the register in Supplement D should be read as a provisional sample, not a survey. Higher, because every question above has a stated answer condition, and three of them can be answered without funding, fieldwork or permission. A hypothesis whose next step is a download is in better standing than one whose next step is a grant.
