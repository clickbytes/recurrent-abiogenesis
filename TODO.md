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

## 2. Measurements, in the order version 3.2 puts them

**[work] Q-020 — the controlled detection test. This is now first.** Until it is done, an appearance in a time series and a change in what the method can see are indistinguishable (D-0015). The material is one deposit of 41 runs with positive and negative derivatives of a known obelisk host plus medium controls; nine total-RNA libraries are enough to begin. Metadata checked, no reads analysed. The honest first product is a map of where a known presence becomes a negative and where a negative control produces an apparent positive.

**[work] Q-016 — the mechanistic question, in parallel.** Whether the product of a first copying becomes a productive template for a second, for one specified RNA in one specified setting, with continued transcription from DNA excluded. This tests W24 directly, and a negative result that names the stage at which the cycle stops settles it as well as a positive one. Two recent results point at the host apparatus rather than at the RNA, and neither shows a sustained cycle.

**[work] Q-001 — the appearance rate, now blocked on Q-020 and Q-017.** Still the quantity the hypothesis most needs, and the datasets are named. Two constraints are now recorded in the question itself: the event must be defined before anything is counted — first detection, colonisation, activation, a new variant, or a new propagation route are different events — and three sampling dates with a fixed similarity threshold do not identify the parameters of a two-state model. Presence-only data cannot separate arrival from origination in any case.

**[work] Q-017 — is the RNA appearing, or its host?** Paired dynamics where the data allow it; for host-unknown candidates, the uncertainty stated rather than omitted.

**[work] Document the register's searches, record by record.** No natural record carries the dated double search Supplement E.2 requires, and for several a protein criterion cannot apply at all, which should be stated per record. Three records changed in version 2.6; the rest need the applicable searches run and dated.

**[work] Q-019 — discovery against recovery.** Two tests on the same material, plus a per-stage loss record for every candidate. A general statement that methods carry biases is far less useful than naming the stage.

**[work] The retrozyme measurement, from scratch.** Not reproducible as a count (D-0010); the matching rules are implemented so a fresh measurement applies the same ones. Needs the read accessions, an assembler and the public host genome.

**[work] The obelisk error rate and the neutral-site comparison — reclassified, not dropped.** Both were called cheap and are not, for the reasons in Section 24.1. They stay on the list below the questions above.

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
