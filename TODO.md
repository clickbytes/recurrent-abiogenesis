# Outstanding work

State at **v2.6**, after the literature audit recorded in Supplement I. The authoritative list of corrections and their history is Supplement H.6 in `supplements.md`; this file is the working view of it, ordered by what unblocks what. Section numbers refer to `paper.md`.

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

## 2. Measurements that are specified and unstarted

**[work] Q1: the appearance and loss rate of replicon lineages. Now the first item, and now fully specified.** Section 22.3 gives the procedure and the audit supplied the datasets: **PRJNA398089**, the iHMP stool metatranscriptomes, with 762 runs, 104 donors and **98 of them at three or more dated visits** — the very series in which obelisk-alpha was first identified, never examined for circular RNA. Then **PRJEB90671** and **PRJEB90631**, one Baltic station on 33 dates across two years, where polyA selection must be weighed before any zero is read; **PRJEB12234** at four dates; **ERP000118** at eight.

Two limits are now known and must be built in from the start. **Presence-only data cannot separate arrival from origination** — the fitted appearance rate merges them, so what Q1 delivers is an upper bound on origination rather than a measurement of it, and converting it requires the precursor question of Section 4.3 asked of each appearance separately. And **no calibrated detection limit exists for any circular RNA in a matched matrix**, so step 4 of the procedure has to be done before the result means anything; without it a prior negative means only "not detected by this method". Use multi-season occupancy models, which estimate detection probability as a separate parameter, rather than inventing a method.

**[work] Document the register's searches, record by record.** The audit establishes that none of the sixteen natural records carries the dated, double, sequence-and-structure search that Supplement E.2 has required since version 1.8 — and that for several records a protein criterion cannot apply at all, which should be stated per record rather than left as a silent gap. Three records already changed: the Borg backbone lost its orphan signature when 10 of its 40 marker families turned out to have hits above 200 bits, the obelisk record now rests on the absence of an ancestor outside its own superfamily, and the zeta and betaviroid-like reading frames have only low-confidence predictions with no external search. The remaining work is to run and date the searches that are applicable and to mark the rest inapplicable.

**[work] The retrozyme measurement, from scratch.** The count of 202 of 212 is not reproducible: the fragments were assembled contigs and the assembly was not kept (Section 23.4). The matching rules are implemented in `analysis/retrozyme_matching.py` and self-tested. Needs the read accessions — recorded in the dossier as two RNA-seq datasets under one BioSample — an assembler, and the public host genome. The result will be a new measurement with its own denominator, not a reproduction.

**[work] The error rate of an obelisk.** Called the single cheapest test in this paper since version 1.7 and still unmeasured. The prediction is about one error per thousand nucleotides copied, which would place obelisks where Line 11 says they must be, or break the line.

**[work] The neutral-site comparison between obelisk-alpha and hepatitis delta virus.** Both sequences exist, the test is specified in Supplement D.4, and record T1 has called it the cheapest outstanding task for two versions.

---

## 3. Transcription and verification

**[work] Supplement B's 50 rows.** The harness is at `analysis/error_load.py`: run with no table it prints the schema, the sources per block of rows, and every aggregate the filled table must reproduce. The work is transcription from the compilations cited in the Data declaration. The `unit` column carries the most weight and must come from the source row by row, never inferred from the class.

**[work] Citation verification, ten items.** The prompt lists them. Three cannot stand as they are: the 2026 mirror-life proposal is cited through two secondary reports and needs its primary reference; the quoted 15 percent figure for described species with sequence data is a secondary citation whose origin was not identified; the 83 percent cell-free RNA recovery figure in Section 20.2 has no reference at all and should be dropped if none is found.

**[work] Moody et al. 1994 full text.** Unread since version 1.9. It is one of the paper's three level-4 records, so the record rests on an abstract.

**[work] The audit of about thirty primary de novo claims (Q12).** Tests Line 14 and can refute it. Code each paper for which of the four meanings of *new* it uses, whether it states a numerical detection floor when invoking or excluding contamination, and whether it separates the ancestry of the sequence from the ancestry of the capacity to replicate.

---

## 3a. Repository as a research compendium — proposed, awaiting a decision

A restructure was proposed in conversation and **nothing has been built yet** beyond `CLAUDE.md`. Recorded here so the proposal is not lost the way the hop-viroid plan was.

- **[decide] The three-layer split.** Evidence append-only, claims with status, hypothesis reformulated by dated decision records. This is the part that addresses a fluid hypothesis with many argument paths, and it changes how every file is written. Needs a yes before anything moves.
- **[work] `OPEN_QUESTIONS.md`** as the branch point: questions with checkboxes, each carrying what would close it, which claims it feeds, and which thread it belongs to. The schema is drafted in conversation. **Not created yet** — it was deliberately left until the directory layout is decided, because its links point into that layout.
- **[work] Atom files with YAML frontmatter** under `claims/`, `evidence/`, `questions/`, `decisions/`, `threads/`. The migration is mechanical from `supplements.md` D, G and I plus `references.md`, but it is a one-way move and should happen in one pass.
- **[work] A build step** that assembles the atoms into the versioned document. `python` 3.14 with `yaml` and `jinja2` is present; **pandoc, LaTeX, quarto and make are not**, so the assembler is ours and has no dependencies. Output: `build/paper.md` and `build/paper.html`.
- **[work] A validator** extending what already exists ad hoc: frontmatter schema, every citation key resolves, every claim has a status, every question has a next action, and the counts in prose match the tables they come from.
- **[decide] `CITATION.cff` and a DOI.** A machine-readable citation file costs nothing. A DOI per release means a public deposit, which is a decision about making unpublished work citable, not a technical step.
- **[decide] Preregistration of the Q1 analysis.** The plan is specified enough to register before running, which is the one defence against the failure mode this paper keeps catching in itself — criteria that move after the result is seen. Needs a decision about where, and about whether to register at all.
- **[work] Reference format.** `references.bib` in BibLaTeX as the single source of truth, DOI as the key where one exists, reading level held in the evidence atom rather than in the bibliography. The current `references.md` would become generated output rather than a hand-maintained file.

## 4. Needs the author

**[decide] Does the Y-Sat line stay in scope?** Section 18.4 is specified down to the dataset and is a separate research project rather than part of the thesis.

**[blocked by the author] The GEO metadata contradiction.** The series title describes a 2b-deletion mutant; its own detailed description says the virus carried no satellite RNA. These are different experiments and only one is the control the test needs. Only the depositors can resolve it, and only you can write to them. Until then Section 18.4 has no control.

**[decide] Do the ladder and H0b stay at all?** Section 16 already allows a reader to reject the ordering, Section 26.3 lists *the ladder* among the words to drop, and Figure 1 no longer draws it. If they go, Section 3 halves.

**[decide] The title.** Section 26.3 records the honest alternative: *Is life still arising? A hypothesis and its case file*. The current title asserts recurrence the paper states it has not shown.

**[decide] Should v2 keep its memory of v1?** 43 version references remain in `paper.md`. Most are now load-bearing — the verdicts in Section 22, the outstanding items — but the question of whether the main text should carry any at all is open.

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
