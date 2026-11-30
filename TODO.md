# Outstanding work

State at **v3.1**, after the restructure was audited against itself and closed. Run `python build.py --check` before trusting any count in this file. The authoritative list of corrections and their history is Supplement H.6, in `manuscript/supplements/H-revision-history.md`; this file is the working view of it, ordered by what unblocks what. Section numbers refer to the assembled manuscript, `build/paper.md`.

Three kinds of item, marked throughout:

- **[blocked]** waiting on an answer from outside this document set
- **[decide]** needs the author's judgement, not more work
- **[work]** can be done now by whoever picks it up

---

## 1. Answered: the item that could have changed the method

**Q11 is settled (Supplement I), and the answer was not the one this file predicted.**

The question split in two. The number of roots represented by RNA we can sample **is** recoverable in principle, because the two models differ at every finite branch length; what decays exponentially with branch length is the power of any fixed test, so there is no uniformly powerful test. Separately and more sharply, the **total historical number of origins is formally non-identifiable** whatever the data quality, because origins that left no sampled descendants change nothing in the observed distribution. And origin can be established retrospectively, which is how this paper's own level 4 records were made — so the claim that the question is decidable only prospectively was wrong.

**What this means for Supplement D: rebuild it, but not for the reason anticipated.** The register does not have to be abandoned as addressed to an unanswerable question. It has to be rebuilt because the audit found that **none of its sixteen natural records carries the dated double search its own criteria require**, and three records changed outright. The work is documentation, not demolition.

**What is permanently closed:** counting. Register records, unannotated clusters and first detections estimate nothing about the number of origins, whatever the sampling effort. Any future argument of that shape fails for a structural reason rather than for want of data.

## 2. The track, in the order version 3.4 puts it

The object search has failed from six independent directions; the transition has worked five times. Section 27 is the consequence, and it reorders everything below.

**[work] Q-021 — Stage 0, archaeology. The first move, and the cheapest consequential item in the project.** Two papers from 1973 and 2001, absent from this repository entirely, reporting RNA that propagates on a cell's own polymerase rather than a phage replicase or T7. An afternoon of reading, no materials. Either the project inherits a mechanistic model and skips three stages, or it learns exactly what it must measure itself. No other cheap result can reset the rest.

**[work] Q-022 — Stage 1, the rate in a closed vessel.** Events per unit of polymerase per unit of template pool per hour. **This dissolves the identifiability problem rather than working around it**: influx is zero by construction, so it yields the quantity no time series can. It would be the first value this paper has ever had for *p* in Section 25.

**[work] Q-023 — Stage 2, the signature.** What the five level 4 products share. Anything they share is searchable in genomes, which is why it is worth more than a sixth specimen. Blocked on Q-021 for two of the five.

**[work] Q-024 — the one prediction influx cannot imitate.** Signature density in a transcriptome predicting where replicons occur. Register the prediction before looking.

**[work] Q-026 — the effective exposure of every search ever run.** Without E there is no bound at all, in any setting, including from the searches this paper proposes. This is what makes Stage 3 different from Section 20.

**[work] Q-020 — the controlled detection test**, still needed for anything observational, and Q-001 still blocked on it. Demoted below the track, because a calibrated detector for an object search is worth less than a rate.

**[work] Q-025, Q-027.** Whether competence is gained and lost in one lineage — which decides whether the register was the wrong instrument for a deep reason. And a cheap sweep of the enzymology literature for reactions whose authors called the product an artefact.

**[work] Document the register's searches**, now as maintenance of an annex rather than of the centre of the argument.

**[work] The retrozyme measurement and the two tests reclassified in 3.2** as not cheap — below everything above.

## 3. Transcription and verification

**[work] Supplement B's 50 rows.** The harness is at `analysis/error_load.py`: run with no table it prints the schema, the sources per block of rows, and every aggregate the filled table must reproduce. The work is transcription from the compilations cited in the Data declaration. The `unit` column carries the most weight and must come from the source row by row, never inferred from the class.

**[work] Citation verification, ten items.** The prompt lists them. Three cannot stand as they are: the 2026 mirror-life proposal is cited through two secondary reports and needs its primary reference; the quoted 15 percent figure for described species with sequence data is a secondary citation whose origin was not identified; the 83 percent cell-free RNA recovery figure in Section 20.2 has no reference at all and should be dropped if none is found.

**[work] Moody et al. 1994 full text.** Unread since version 1.9. It is one of the paper's three level-4 records, so the record rests on an abstract.

**[work] The audit of about thirty primary de novo claims (Q12).** Tests Line 14 and can refute it. Code each paper for which of the four meanings of *new* it uses, whether it states a numerical detection floor when invoking or excluding contamination, and whether it separates the ancestry of the sequence from the ancestry of the capacity to replicate.

---

## 3a. The structure — closed at v3.1, with what remains

The restructure is finished and consistent with itself: 164 records in six kinds, four tables rendered from them, every claim linked to the bibliography by key, expectations held in data, and a validator each of whose checks has been seen to fail. What remains is transcription and decisions, not structure.

- **[work] DOIs and reading levels in `references.bib`.** 23 of 172 entries carry a DOI and 46 a reading level; `python tools/refs.py --render` prints the current coverage. The older entries never had either field, so this is transcription against the sources. Three entries are known by DOI alone and carry no title or authors rather than invented ones: `hsvd2009`, `hdvwithinhost2016`, `chao1994`, the last with a year inferred from its PubMed record.
- **[work] `introduced` is coarse.** Three clues are dated to v1.9 and the conjectures from W16 to v2.2, because the revision history says so; everything else reads `v1.7-or-earlier`. Refining it needs the earlier manuscript versions, which are in the dossier under `sources/`.
- **[work] The three proposed questions are rendered, not argued.** Q-013 on species thresholds, Q-014 on deep-crust transport and Q-015 on architecture saturation now appear in Section 22 from their records. None has a section of its own, a conjecture, or a programme step, and each needs the literature pass the first twelve had.
- **[work] What-if and programme cross-links.** Conjectures name their clues and that is checked; programme steps name the conjectures they serve only in prose, in Section 18.
- **[decide] A DOI for the repository.** `CITATION.cff` is in place. A Zenodo deposit makes unpublished work publicly citable, which is a decision rather than a step.
- **[decide] Preregistration of the Q-001 analysis.** Specified enough to register before running, which is the one defence against criteria that move after the result is seen.

## 3b. Tooling — what is left after v3.3

- **[work] `life new` and `life set`.** Mutations that are valid by construction, replacing the scratchpad scripts entirely: `life set 11.3 certainty=C` would update the record, recompute `EXPECT.json`, name the sentence in the prose to fix, and regenerate the figure — or refuse.
- **[work] Tests for `check.py` and `assemble.py`.** The gate has two test files; the validator and the assembler have none, and were verified by breaking inputs by hand. One passing and one failing input per check would institutionalise the rule that a check unseen to fail is not a check.
- **[work] Prose citations as keys.** The records cite by key, the prose still cites by string, so `references.bib` is the source of truth for the records and not for the narrative. Worth doing when the bibliography has more than 30 DOIs of 182.
- **[decide] Whether `life orphans` findings are defects.** 28 of 81 claims underpin no conjecture and 16 of 20 questions unblock nothing. Either the arguments should reach more of the evidence, or the register holds observations that no longer serve an argument and should say so.

## 4. Needs the author

**[decide] Does the Y-Sat line stay in scope?** Section 18.4 is specified down to the dataset and is a separate research project rather than part of the thesis.

**[blocked by the author] The GEO metadata contradiction.** The series title describes a 2b-deletion mutant; its own detailed description says the virus carried no satellite RNA. These are different experiments and only one is the control the test needs. Only the depositors can resolve it, and only you can write to them. Until then Section 18.4 has no control.

**[decide] Do the ladder and H0b stay at all?** Section 16 already allows a reader to reject the ordering, Section 26.3 lists *the ladder* among the words to drop, and Figure 1 no longer draws it. If they go, Section 3 halves.

**[decide] The title.** Section 26.3 records the honest alternative: *Is life still arising? A hypothesis and its case file*. The current title asserts recurrence the paper states it has not shown.

**[decide] Should v2 keep its memory of v1?** About 43 version references remain in the sections under `manuscript/`. Most are now load-bearing — the verdicts in Section 22, the outstanding items — but the question of whether the main text should carry any at all is open.

**[decide] An independent second grading of the register.** Recommended since version 1.7 and never done. Until it happens, Figure 8 and every count derived from it are self-assessment. This needs a second person, not more analysis.

---

## 5. Smaller, bounded

- **[work] Figure 7.** Still a brief rather than a drawing. Sixteen steps, with those needing only public data marked, and step 11 rather than step 1 highlighted — dating a clade no longer decides how the others are weighted.
- **[work] Figures 2 and 3.** The charts exist but do not display the cautions their captions now carry: mixed units and non-independent estimates for Figure 2, and for Figure 3 that it bounds nothing.
- **[work] The ten unmatched retrozyme fragments** against raw read quality, including the one 265-nucleotide fragment that stays unmatched at every threshold tested.
- **[work] The Jain et al. 2020 supplementary file.** Unread; the record L3 depends on it.
- **[missing, probably unrecoverable] The two analysis packages.** Recorded in Section 23.4 and the reference list. The remedy is reproduction rather than recovery, and for the satellite case it is already done.

---

## What was closed, and when

Kept here so that this file is not read as the whole picture.

| Closed | What |
| --- | --- |
| v2.4 | The satellite comparison rebuilt from specification and reproduced exactly, with code, inputs and checksums deposited |
| v2.4 | Seven citations restored from the dossier, including the two that are controls rather than ornament |
| v2.4 | Two numeric inconsistencies found by parsing the tables: fifteen conjectures against twenty-three, and ten of sixteen records without a host against seven flagged |
| v2.5 | The analysis package completed: three further scripts, two of which state the input they lack when run |
| v2.5 | Figures 1 and 8 drawn, Figure 8 computed from the clue tables so it cannot drift from them |
| v2.5 | The retrozyme count reclassified from unaudited to not reproducible, which is a stronger statement against the paper than the one it replaced |
| v2.6 | Six questions put to a literature audit. It overturned four claims, corrected one calculation, supplied a rate the paper said was unmeasured, closed two citation items, named the datasets for Q1, and found that no primary paper in a set of thirty claims origination from never-living matter |
