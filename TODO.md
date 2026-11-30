# Outstanding work

State at **v2.5**. The authoritative list of corrections and their history is Supplement H.6 in `supplements.md`; this file is the working view of it, ordered by what unblocks what. Section numbers refer to `paper.md`.

Three kinds of item, marked throughout:

- **[blocked]** waiting on an answer from outside this document set
- **[decide]** needs the author's judgement, not more work
- **[work]** can be done now by whoever picks it up

---

## 1. The one item that could change the method

**[blocked] Q11: is the number of independent origins recoverable from sequence at all?**

Two literature searches failed to complete and the question is recorded as unchecked, not as open. It matters more than anything else here: the calculation in Section 14.1 gives a sequence horizon of a thousand to a million years for short replicators, and if that holds, then one old origin and many independent ones are observationally identical beyond it. A large part of this paper's method — the register in Supplement D, the precursor searches, the cluster arguments — would then be addressed to a question its evidence cannot reach, and the honest response would be to stop inferring backwards and monitor forwards.

The prompt for it is written. What it must establish: whether the horizon calculation has been published for viroid-like RNAs; whether anyone has tested the statistical identifiability of one-origin against many-origin models; the state of the critique of formal tests of common ancestry after 2014; whether an equivalent of the orphan-gene expected-absence calculation exists for non-coding RNA; measured substitution rates beyond the one viroid; and whether prospective monitoring has been proposed as the alternative.

**Do this before any further work on Supplement D.** A rebuild is cheaper than an extension that has to be undone.

---

## 2. Measurements that are specified and unstarted

**[work] Q1: the appearance and loss rate of replicon lineages.** Section 22.3 gives it as a seven-step procedure. This is the quantity the hypothesis most needs and nobody has reported it — persistence of obelisk subspecies within donors is published, acquisition is not, in the same longitudinal cohort of about a hundred people. Needs: a series with at least three dated time points per unit, RNA libraries rather than DNA virome only, raw reads public. Step 4 of the procedure, the spiked detection floor, is the step that makes a negative result mean anything and the one most often skipped.

**[work] Apply the published structural clustering to the sixteen register records.** Supplement E.2 has required both a sequence and a structural search since version 1.8, and only Oblin-1 survives it. The clustering of the predicted-structure archive is published; what is undone is running the register's records against it and recording the database version and date for each. A day's work, and it will probably remove the orphan signature from several records.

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
