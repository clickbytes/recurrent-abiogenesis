# Outstanding work

State at **v5.189**. Run `python build.py --check` before trusting any count in this file, and `python life.py stat` for the current ones. The authoritative history of corrections is `manuscript/supplements/H-revision-history.md`; this file is the working view, ordered by what unblocks what. Section numbers refer to the assembled manuscript, `build/paper.md`.

Three kinds of item, marked throughout:

- **[blocked]** waiting on an answer from outside this document set
- **[decide]** needs the author's judgement, not more work
- **[work]** can be done now by whoever picks it up

---

## Versions as branches, and the final paper always built from the newest (raised by the author, 2 December 2026; planned, nothing changed yet)

The author's wish: versioning by branches that are bumped, and a pipeline that always puts out the final PDF on the main branch from the newest version.

**Decided by the author on 2 December 2026, and the plan approved the same day:** one working branch, `next`; `master` renamed `main` as the last step; the whole of it, the items of this file as records included; the work done by agents under one coordinator; `AGENTS.md` and `CLAUDE.md` kept right throughout. Seven stages, each on its own branch into `next`, each with a condition before the following one:

| Stage | What | Done when | State |
| --- | --- | --- | --- |
| 0 | This record; a passing rule in `AGENTS.md`; the decision record (on `next`, since a record is a version) | written, checks pass | **done**: D-0044, version 5.200 |
| 1 | `README.md` generated from a template and the records; the instructions moved to `docs/GUIDE.md` | a README broken on purpose fails the check by name | **done** on `next` |
| 2 | A draft built for every pull request; a release made by a merge of a new version into the main branch, the pipeline setting the tag; `tools/release.py` refusing a changed paper with an old number | a merge of a version releases, a merge of tooling does not, a changed paper without a number is refused | **built and on `next`; the draft seen to build; the release waits for the first merge into `master`, which is the author's** |
| 3 | A version number means a change to the paper or to a record; the `version-bump` skill rewritten without a tag by hand | the skill and the check agree | **done** on `next` |
| 4 | The generated lists moved into `build/`; the two HTML pages no longer tracked and published as a site; one command for every test suite | a fresh clone builds; the site shows the version | **built and on `next`, except that the two generated lists stay where they are**: the paper, a decision and a question name them at those paths, and those are not rewritten for a tidier root. The site is not seen to deploy: it needs Pages set to *GitHub Actions* and the variable `PUBLISH_SITE`, both the author's settings. The site's job does not write the popular summary, so the site has none |
| 5 | The items of this file as records `tasks/T-NNNN.md` with a status; this file generated | every line of this file is in exactly one record, counted by a script | |
| 6 | `CLAUDE.md` and `AGENTS.md` brought to the new form; the passing rule removed | an agent given only `AGENTS.md` answers where to work and what not to do | |
| 7 | `master` renamed `main` | the workflows run on `main` | |

**From the first merge of `next` into `master` no tag is pushed by anyone. The protection of the main branch against a direct push is a setting the author makes; it is not made yet.** Corrections of substance owed elsewhere in this file are no part of this and go in their own passes. What the plan was to settle, kept as first written:

- ~~**[decide]**~~ **Settled: `next`.** The shape. Proposed: one working branch on which versions are closed (the version line and the history row, as now); the main branch only ever receives a closed version, by a pull request the author merges; the merge, not a pushed tag, makes the release, and the pipeline sets the tag itself. A pull request builds the same files as a draft that is public to nobody. Alternative: one short branch for each version number.
- ~~**[decide]**~~ **Settled: yes, last.** Whether `master` is renamed `main`. Three other checkouts are open under `external/` and every link in `README.md`, `AGENTS.md` and the workflow names the branch.
- **[work]** What it has to settle, each a thing that went wrong on 2 December 2026: two branches took version numbers apart (5.188 and 5.189 on one, 5.190 on another); a merge changed the paper with no version and no history row (`3b87378`, repaired in 5.199); a tag pushed by hand is public at once, so nothing is looked at first; the run a tag starts can come twenty minutes late (5.198), and the run started by hand meanwhile made the later one fail on a release that already existed; `build/` and the two generated lists are tracked, so two branches that both rebuild them conflict on merge.
- ~~**[decide]**~~ **Settled: all of it, the task list included.** The wider form of the repository, put to the author on 2 December 2026 with the versioning: `README.md` generated from a template and the records, like every other text an outside reader meets (it is written by hand, and on 2 December 2026 a section with the cohort's counts was typed into it); the generated files gathered in one place and the two large HTML pages no longer tracked but published by the pipeline; a version number that means a change to the paper, so that a change to tooling alone is no public version; the items of this file made records with a status, so that this file is generated (Q-030 names the lack). Moving the seven directories of records under one was weighed and not proposed: every path in the history and the checks would change for a tidier root.
- **[work]** What must move together when it is done: `.github/workflows/release.yml`, `tools/release.py` (which refuses a tag that is not the front page's version), `CLAUDE.md`, `AGENTS.md`, `.claude/skills/version-bump/SKILL.md`, the README's links, and `python life.py diff <tag>`, which needs the tags to go on existing.

## What may be wrong in the follow-up of version 5.199 (written 2 December 2026, on the author's word; nothing here is corrected yet)

Each is a way the result may be inexact or over-read. None was checked.

- **[work] The sentence that a donor with a first detection of alpha "is no more likely to be positive again" says more than 2 of 48 can carry.** Two events cannot exclude a rate several times the background one; the comparison was also made after the result was seen. It stands in Section 4.2, in Q-001 and in the history row of 5.199. Owed: the interval on 2 of 48 beside it, and the wording *no difference was seen* in place of *no more likely*; struck and dated, in its own pass.
- **[work] I did not read how an "own" fragment is told from "any".** The reading that a single own fragment is a true relative of alpha, and not a fragment of a related element sharing a 31-mer, rests on `analysis/obelisk_cohort_count.py` and its references, which another pass wrote. Read it, and look at the twelve single fragments themselves: where on the element they fall, and whether twelve fall in one place.
- **[work] Time at risk ends at the first positive run, but the event lies somewhere between the last empty run and it;** donors with one run give no time; donors positive at their first run are left out although their own beginning is as unknown. The rate assumes it is constant over two and a half years and alike between donors, and the clinical group of a donor was not used at all.
- **[work] The thresholds of two and four fragments were chosen after the counts were seen.** They also move donors between "positive from the first run" and "first detected later", so the 4 and the 15 are not counts of the same donors.
- **[work] "Delta is missing from two thirds of its carriers' later runs" pools six donors.** One donor with many runs can carry it. Per-donor shares are not in the report.
- **[work] Sequencing depth was compared by the median of reads of a run; the reads are those of the whole run, and what share of them is the microbial RNA the element lives in was not looked at.**
- **[blocked] Carry-over between samples sequenced together is not testable without the batch of each run.** Until it is, every statement about alpha's single fragments has two readings.
- **[work] The three failed predictions of the whole-cohort count (C3, C5, C6) were not read against this.** C6 for alpha rests on single fragments; whether C3 does was not computed.

## Smaller things left on 2 December 2026

- The run a version tag starts may begin late. **Do not start the workflow by hand on a tag that has just been pushed:** for 5.198 both ran and the later one failed. Wait; look at the list of runs.
- The local `master` could not be moved because it is checked out in `external/main-integration`, another agent's checkout, which is behind the remote by version 5.199.
- The popular summary of 5.198 took a row of the revision history about the summary tool itself for one of the project's errors. The brief it is given leads with recent history rows whatever they are about. Either the tool's rows stay out of the brief or the instructions say what counts.
- The summary reads as a short report and not as popular science: runs of counts, terms left unexplained. A limit on how many numbers it may hold, and a better model (`TLDR_MODEL`), are the two levers.

## What the completed cohort count can say about a first detection (begun 2 December 2026, on the author's word)

- **Done in version 5.199:** predictions F1 to F6 and their outcome are in `questions/Q-001.md`; `analysis/obelisk_cohort_followup.py` computes them from `by_run.tsv`. The row for the merge `3b87378`, which changed the paper with no version, is in the history under 5.199.
- **[work]** The next step, not begun: the kept reads of each first detection (in the integration checkout's `analysis/obelisk-appearance/reads-cohort/matching/`, not committed) compared with the carriers' sequences at the sites where the element differs between donors (`analysis/obelisk-appearance/lp_SNPs.vcf` lists 59 for alpha). It separates carry-over or transmission from one carrier from a sequence of the donor's own. A prediction is written before it is run. One fragment covers few sites, so most single fragments may decide nothing; say so in the prediction.
- **[blocked]** Whether alpha's single fragments are carried over between samples needs the sequencing batch of each run, which neither the archive's run table nor `by_run.tsv` holds. Where it might be: the cohort's own publication and its data portal; not looked for yet.
- **[work]** `analysis/contemporary-origins.md` says the full-cohort counts *require a denominator derived under the same rules*; that denominator now exists (60.0 and 59.3 donor-years). The sentence is left as written by its pass and is owed an update.

## A release for every version (begun 2 December 2026, on the author's word)

The author asked that a new version compile itself into a release with a PDF, as a research paper, with nothing that matters left behind; and decided on **one large paper for now**, the split into several to be thought about later.

- **[work, begun]** `tools/release.py` gathers what a release holds and writes its notes from the revision history; `.github/workflows/release.yml` checks, builds, prints and publishes on a version tag, and run by hand publishes nothing. ~~Not yet seen to run on the runner when this line was written.~~ **Seen to run on 2 December 2026, at the third attempt:** the first stopped because the Linux runner's browser aborted, the second because one table was two pixels wider than the paper with that runner's fonts, and the workflow now prints on a Windows runner, where the print has 507 pages as it has here. The first twelve pages were looked at. Version 5.196 is the first release.
- **Decided by the author on 2 December 2026:** a release is public at once, without a draft for someone to look at first. The pages of a print are rendered by the run and kept with it, and are looked at after the fact; what the run does measure is that no table is cut off.
- ~~**[work]** The simulations give tables and no figure; a paper with graphics wants generated figures for them.~~ **Begun in version 5.197:** Figure 9, for the growth-or-sorting model, is drawn from two saved runs and stands in Q-050, so in Supplement L of the paper. The other two models have none; the fragment model's result is that its classifiers fail, and the persistence model's is a closed formula.
- **Done in version 5.198, on the author's word (automatic, in English):** a popular summary of five pages at most in each release, `tldr.pdf`, written by an outside agent (OpenCode) from the generated brief and the two abstracts and checked by `tools/tldr.py`. **What the checks do not reach:** whether its sentences are true. The first text read here added one clause that is not in its material (that the rate *could have been higher in the past*); nobody reads the ones that follow before they are public. The model is a free one, because the author's account had no credit for another when this was set up; `TLDR_MODEL`, a variable of the repository, names a better one.
- **[work]** The summary's checks compare numbers and three sentences. A check that every sentence of it has a sentence of the material behind it has not been written.
- **[work]** Later, the split into several papers from the same records: the lead article, the programme record, a paper on the method of the record, the functional-memory track, a note on what a search can bound. Each a directory with its own order, all in one release.
- ~~**[author]** The front page says the names and affiliations of the authors are to be supplied. A release is public and carries that line as it stands.~~ **Settled by the author on 2 December 2026:** Paweł Potępa, independent researcher; on the front page and in the declarations from version 5.197. Contributions and correspondence are still to be completed.
- **[decide]** A persistent identifier for releases (Zenodo archives each GitHub release and gives it a DOI). Public and not undone; left until the author calls the paper ready to be shown.

---

## A branch that held corrections the main line did not (found and merged 2 December 2026, version 5.195)

- **Merged in version 5.195:** `research/sampling-phase-and-object-records`, ten commits based on version 5.61. Clue 11.6 now carries the full-text correction of 1 December 2026 with `statement: found` and keeps the grade A0 of version 5.143; Sections 3, 14 and 25, Q-005, the well analysis, the marine-gel analyses and reports and the `sampling-cadence` model came with it. Seven files conflicted and both sides were kept in each.
- **[work] A correction owed, found by the merge and not made in it.** Q-026 was answered in version 5.156 on a line without the branch's correction. Its table of the ceiling on detection is the share left of a product made at one moment; averaged over release times spread evenly through the wait it is 0.049 and not 1.44e-09 at weekly sampling, and about 0.0009 for a year. The third reason of its answer, and the sentence that a chamber opened once has a detection probability that is zero for every purpose, are too strong as written. The note is in Q-026 beside the table.
- **[work]** The three media of the half-lives are named in two ways: *natural water, a tenth of that water and artificial water* in older text, and 50 percent natural seawater, 1 percent natural seawater and artificial seawater in the correction of 1 December 2026 from the source's Table 1. The older wording stands unstruck in Q-026's table, Q-033, Q-006 and Sections 9, 14 and 19; each wants reading against the table before it is changed.

---

## Lead article and blind review (D-0043)

- **[done]** The author selected *Steps towards life* for development and publication preparation. The other manuscript remains the separate record of the research programme.
- **[ready, not sent]** The [sixteen-case worksheet](review/steps/worksheet.md) is ready to hand off without the [author key](review/steps-author-key.md). The independent classification and the original register's independent grading are both still outstanding.
- **[ready for design review]** The [natural microgel adhesion study](research/functional-memory/reports/k02-adhesion-study.md) specifies how to distinguish persistence through material replacement from decay, including an inconclusive outcome and a separate daughter test. The additional archive documents single observations of field gels and repeat observations of culture gels.
- The author selected [Kepa Ruiz-Mirazo and Peter Godfrey-Smith](review/reviewer-candidates.md) for two independent readings. Contact awaits the author's decision. The [assessment of contemporary origins](analysis/contemporary-origins.md) records separate verdicts for formation, survival and detectability.

---

## A new thread, cryoconite, and the simulations for it (version 5.190, branch `research/cryoconite-simulations`)

Opened on 2 December 2026 from a conversation the author held with another assistant, which moved from the article and Q-001 to cryoconite granules on glaciers, then to a simulation platform. **What is being left while this opens:** the read of the whole cohort for Q-001 (block A below, and on `integration/unify-research` its later state) is not finished and is not abandoned; its count and the six expectations C1 to C6 still come first for the article. This branch was made from `master` at version 5.187, so the work of versions 5.188 and 5.189 on `integration/unify-research` is not in it.

**The map of simulations from that conversation, judged here.** Worth doing, in this order:
- **[work]** *Growth or sorting* (Q-050): whether large granules hold more carbon because organic matter is added as they grow, or because particles already rich in carbon stick together. Data: published means of size fractions, five sites near Qaanaaq, source not yet read here.
- **[work]** *Fragment inheritance*: when a granule breaks, what carries the capacity to bind grains to its fragments, transferred filaments, an inherited sheath or recolonisation. No field data follow fragments; the output is which observation would tell the carriers apart.
- **[work]** *Persistence through exchange*: what measurement shows that one object kept a function while its material was replaced, rather than a new object forming in its place. This is the second step of the article; the output is the minimal measurement.

Conditional, only once a numerical dataset is found: *filaments and grains* (cyanobacteria binding dust, published mostly as images), *rock pores* (concentration in pores; first step only, a crowded field).

Not done, with the reason: *mineral filter* (the public adsorption data measure how much binds at equilibrium, not how long it stays, and bear weakly on the steps); *wet and dry cycles* (first step only, a crowded field); *A/B chains* (rates invented; a technical test only); *100,000 years of growing complexity* (without calibrated rates a long run shows only what was written into its rules); the *Rust, Snakemake and Parquet stack* proposed in the same conversation (the standard library is enough until a measured run says otherwise). *Frequent and stuck against few and long ago* was already done, Q-049.

**Where it stands after version 5.190.** The core and the three models are written, reviewed and run; each result is beside its expectations (Q-050 for the first, the README of each model for the other two). What remains, in order:
- ~~**[blocked]** The full text of `uetake2016` (FEMS Microbiology Ecology, doi 10.1093/femsec/fiw127) answered 403 to an automated client; a person in a browser may reach it. Without it the per-fraction carbon values are not in hand and Q-050 cannot be set against data.~~ **Done in version 5.191:** the author supplied the PDF; the ranges are found. **[blocked]** Its Table S1, in the Supporting Information, holds the per-site values; not held.
- **[work]** Q-050: set the model against the ranges found, in a pass of its own, with what is expected written first.
- **[work]** Q-050: the blind test again with the two size classes the source's abstract gives (30–249 and over 250 µm), which is the resolution actually published; and the fraction means per world printed, to check the reading made after the result.
- **[work]** Fragment inheritance: print R against F and S separately, so that its E2 can be read; a classifier told the measurement noise, to see whether the confident wrong answers become *unresolved*.
- **[work]** Persistence: continuity observed with error, since an error-free watch decides by construction.
- **Done in version 5.192:** the comparison with the published ranges, a per-world confusion matrix and an error-aware classifier for fragment inheritance, and noisy continuity for persistence; the results are beside their expectations in `questions/Q-050.md` and the READMEs of the models.
- ~~**[work]** Q-050: a growth rule in which only granules above a size grow.~~ **Done in version 5.193** (`--variant-growth`): the smallest fraction of world C at 0.985, the separation without the starting level weaker (60 and 66 percent of cases wrong or unresolved), the spread of single small particles cuts it.
- ~~**[work]** Fragment inheritance: a classifier told the measurement noise.~~ **Done in version 5.193** (`--corrected`): it halves the confidently wrong answers at the higher noise by being silent, and is worse at the lower; what the design needs is less noise or more fragments per parent.
- **[work]** A variant that measures what Q-050 now says is missing: the starting carbon level known to a stated error, and the spread of carbon between single small particles observed with a stated error, to see how large each error may be before the separation is lost.
- ~~**[blocked]** Tables S1 and S3 of the Supporting Information of uetake2016: per-site carbon by fraction, and totals for all five sites; two sites can be read from the text.~~ **Corrected in version 5.194:** Table S1 (per-site carbon by fraction) is still wanted and blocked. Table S3 was wanted for a comparison that is withdrawn: a sample's total is of the final material and does not give the starting level.
- **[work]** Q-050, from the audit of version 5.194, none of it done: match the extent of aggregation between the worlds (world B leaves 715 objects where A and C leave 290, an effect of the cap on the merge probability); let the classifier see, or be denied, the size distribution on purpose; fit the absolute carbon levels and not the ratio only; count added matter as organic matter and not as pure carbon.
- **[decide]** Whether the steps classification (Q-036, the article) takes the prescription of the persistence model as the measurement a record must hold for the second step: an unbroken watch of the object, or labelled material sampled faster than it is replaced.
- ~~**[decide]** Whether this branch is merged into `integration/unify-research`, and pushed; nothing of it has been pushed.~~ **Merged on 2 December 2026** on the author's word to bring the branches level: this branch and `integration/unify-research` are one line from that merge on. **[decide]** Whether it is pushed, and whether `master` takes it.

**How the work is divided.** The assistant coordinating writes the specifications, the expectations before each run, every record, and reviews and merges; smaller agents implement the shared core and each model to a specification, in their own worktrees, and others run the self-tests and compare the documented outputs with the real ones. No agent writes to the records.

---

## Stopped here, and what was left half done (version 5.187)

Written on 2 December 2026 on the author's instruction to finish what could be finished, bring every document up to date, push, and put into this file whatever was left or interrupted. It takes precedence over the older block below it where the two differ.

**A. Completed cohort stage of Q-001, 2 December 2026.** All 762 runs passed input verification. The [reproduction package](analysis/obelisk-appearance/reads-cohort/README.md) contains the manifest, per-run counts and C1–C6. Independent replay agreed on 3,048 fragment counts. [Q-001](questions/Q-001.md) remains open because the ancestry of a first detection is unresolved. Earlier transfer checkpoints below are historical.

**B. Left half done, none of it running.**
- **The pair of clue 12.2 (Q-038).** Infernal 1.1.5 is built in the Linux environment (`wsl -d Ubuntu-24.04`, programs in `~/.local/bin`, source checksum in `tools/install_infernal.sh`); the 198 obelisks with the variant hammerhead are in `analysis/obelisk-hammerheads/Ob_HHR3.fa`. To do, in order: write the design, with its expectations, before running anything; fetch the model of the type III family from Rfam (`RF00008`); `cmsearch` it against the 198 sequences to find the hammerhead in each; `cmalign` those and the viroid-type members of the seed together; read them by the second method of version 5.164 with its controls.
- **`init.py` and its manifest (version 5.184).** Add the inputs not yet listed: the four other tobacco assemblies of `host_screen.py`, the reads of `cis_extension_count.py`, the `RF00008` model; let each script default to the place `init.py` puts its input; try `init.py` once on a clean clone on another machine; `--aligner` and `--sra` were run by hand, not through the script, and not on Linux or macOS. The SRA toolkit and Infernal installers pin the checksum of the file fetched here, which was not compared with a published one.
- **The deposit and the registration (version 5.181).** `python tools/deposit.py D:/Temp/deposit` makes the files from the latest tag, and sends nothing. Regenerate it at the tag to be deposited, after the cohort count is in.
- **Q-013, the third step:** the screen of the claims that a form recurs, after two sweeps that disagree (versions 5.133 and 5.174). **Q-014, Q-018, Q-036, Q-047:** proposed or open, with the steps in their own records; Q-047 is trivial for the obelisks at 80 percent clusters and needs a rate and sequence sets for the other classes. **Q-042:** the floor needs the closed full texts; one abstract gives 93 nucleotides (version 5.175). **Q-044, Q-027, Q-033, Q-019, Q-020, Q-017, Q-023:** each has its remaining steps in its record; `python life.py work` says which need a laboratory.
- **Hygiene:** old `[decide]` lines further down this file that the records have settled are struck as they are found (four in version 5.177); more remain.

**C. Only the author can do these.**
- **[decide]** An independent second reader of the register: `python life.py grader > sheet.md`; sent to no one.
- **[decide]** Confirm or change the working definition of one event in the closed-vessel experiment (D-0034, proposed by the assistant).
- **[decide]** A DOI, the registration of the analysis of Q-001, and making the repository public.
- **[decide]** Whether thread T-12 ends for the eight families found nested; kept open by version 5.167 for the objects its clues rest on.
- **[blocked]** Three full texts that an automated client cannot reach and a browser can: `nowack2008` at cell.com and `miller1995` in PMC; `coale2024` is by subscription.

**D. What was learnt on the way and is worth keeping.** The archive's FASTQ road came at 0.2 MB a second a connection and cut connections early without an error; eight at a time earned a 403. The SRA's copy on cloud storage came at 9 MB a second, with checksums inside the file that `vdb-validate` reads. A version is not closed on a time estimate that was not measured. The section below this one, headed "Where things stand" (version 5.183), is kept as it stood, and its item 1 is superseded by A above.

---

## Where things stand, and what remains (version 5.183)

Written on 2 December 2026 on the author's instruction to close this stage, push everything and say what is left. Read the live counts with `python life.py stat`; at this version the questions are 49: 17 answered, 3 closed, 24 open, 5 proposed, and 139 of 239 steps complete.

**1. Running now: the fetch of the whole cohort (Q-001, versions 5.179 to 5.183).** The 762 metatranscriptomic runs of PRJNA398089, 1,492 files, 458.27 GB, fetched eight at a time, checked against the archive's MD5 sum, filtered for exact 31-mers of the two obelisk elements, and deleted. It was authorised by the author's word on 2 December 2026, which reversed the decision of version 5.131.1. At the speed seen at the start, about 1.7 MB a second with four files at a time, it would take about three days; it was restarted with eight files at a time to shorten it, and its real speed is not yet known.
- **Where it is.** The work folder is `D:/Temp/cohort-work` (outside the repository), with `progress.log` and a marker `RUN_MATE.done` for each finished file. The kept reads go to `analysis/obelisk-appearance/reads-cohort/matching/`, which is kept out of commits while the fetch runs by a line in `.git/info/exclude`.
- **If it stops,** run the same command again; a finished file is skipped: `python analysis/obelisk_fetch_count.py --element both --source sra --workers 10 --work D:/Temp/cohort-work --metatranscriptomes` (changed in version 5.186, item 1b; the archive's own road, `--source ena`, is the default and is 40 times slower). **Corrected in version 5.185:** the command said eight files at a time; with eight the archive cut connections early and answered 403, most files failed, and it is three now (see item 1a). The author can stop it by word. Disk: the work folder holds a few gigabytes at a time, and drive D has about 635 GB free.
- **Do not read `progress.log`, or open a kept read file, before the count is made.** The log says for each file how many bytes it kept. The design of version 5.180 was committed before either was looked at, and says so.
- **When it has finished,** in this order: copy `D:/Temp/cohort-work/files_new.tsv` to `analysis/obelisk-appearance/reads-cohort/files.tsv`; remove the line `analysis/obelisk-appearance/reads-cohort/` from `.git/info/exclude`; run `python analysis/obelisk_cohort_count.py`, which refuses a partial cohort and prints the count; write the result into Q-001 beside the six expectations C1 to C6 of version 5.180, whichever way they came out; commit the kept reads and `by_run.tsv` with it. Its answer does not change Section 18's statement of step 11 (the 300 appearances lie some two orders of magnitude beyond this cohort); it gives each element its denominator.

**1a. What went wrong with the fetch on 2 December 2026, and what was done (version 5.185).** Started at four files at a time, then eight. With eight, within half an hour the archive closed connections early and without an error in many attempts (the file arrived short and its MD5 differed), and then answered HTTP 403, which is a refusal for asking too often. The script gave a file four tries and then left it; of the first files, ten finished and many failed. The fetch was stopped at once. It now resumes a dropped file with a range request carrying the file's ETag, requires the answer to be 206 and to begin where the file ends, tests the MD5 of the whole, throws away and refetches from nothing a file that fails it, and waits five minutes at a 403 without counting it as a try; its self-test has a local server that cuts a file short and refuses once. It was restarted at three files at a time. If the archive answers 403 again, stop it and wait a day before asking again; the markers keep what is done.

**1b. The road was changed (version 5.186).** The archive's FASTQ files came down at about 0.2 MB a second a connection, and the speed grew with the number of connections (0.68 MB/s at three, 1.66 at six), which put the cohort at three to eight days. The SRA's copy of each run on public cloud storage came down at 9 MB a second on one connection. The SRA toolkit 3.4.1 was installed in the user's folder of the Linux environment (`python init.py --sra`, source file checksum in `tools/install_sra.sh`), and `tools/sra_filter.sh` takes one run through it: the file is fetched with resumption, its size is compared with the store's, `vdb-validate` must say it is consistent, the spots it declares must be the number the archive gives for the run, the records dumped must be that number or twice it, and every read holding an exact 31-mer of either element is kept. The address, size and MD5 of each run's free file are asked of the SRA's location service: the normalized file in the public bucket when there is one, and otherwise the lite file at the NCBI (the first run found without a normalized file, SRR5949342, had only that; its sequences are the same and its qualities are not kept). The file's MD5 must be the service's. On two runs it passed every check; on one run that the archive's road had finished, the sorted kept sequences of the two roads were identical (only the equality was printed). Both mates of a run go to one file, `RUN_1.txt`, with `/1` and `/2` in the read names, and the counting treats that as it treats two files. At six runs at a time it did 2.6 runs a minute, so ten at a time should take about three hours for the 762. A run whose two mates the archive's road had finished is not done again. Nothing counted, no kept read opened.

**2. The pair of clue 12.2 (Q-038, versions 5.166 to 5.179).** Infernal 1.1.5 is built in the Linux environment of this machine (`wsl -d Ubuntu-24.04`, programs in `~/.local/bin`). The 198 obelisks that carry the variant hammerhead are held in `analysis/obelisk-hammerheads/Ob_HHR3.fa` with the licence. What is missing: a design written before it is run, the model of the type III family (`RF00008`, from Rfam; the seed alignment is held but a model is not), and the position of the hammerhead in each obelisk, which `cmsearch` with that model can give. Then the two kinds of hammerhead are aligned together and read by the second method of version 5.164 with its controls. Nothing has been run with the aligner.

**3. Materials for a deposit and a registration, prepared and not sent (version 5.181).** `python tools/deposit.py D:/Temp/deposit` makes, outside the repository, the metadata, the archive of the latest tag with its checksum, a registration text generated from the record, and a README with a leak check (62 e-mail addresses, all in other people's papers and records). Regenerate it at the tag to be deposited. Whether to deposit, what to register where and whether to make the repository public first are the author's alone.

**4. Only the author can do these.**
- **[decide]** An independent second reader of the register: the blind sheet is `python life.py grader > sheet.md`; it has been sent to no one.
- **[decide]** Confirm or change the working definition of one event in the closed-vessel experiment (D-0034, proposed by the assistant).
- **[decide]** A DOI, the registration of the analysis of Q-001 and making the repository public (item 3 above).
- **[blocked]** Three full texts that an automated client cannot reach and a browser can: `nowack2008` at cell.com and `miller1995` in PMC; `coale2024` is by subscription.
- **[decide]** Whether thread T-12, the line on few possible forms, ends for the eight families found nested; kept open by version 5.167 for the objects its clues rest on.

**5. What the questions still hold that can be worked from here.** None of these needs the author.
- **Q-013:** the third step, a screen of the claims that a form recurs against the thresholds, after the two sweeps of versions 5.133 and 5.174, which disagree.
- **Q-014, Q-018, Q-036, Q-047 and Q-031's non-field parts:** proposed or open with their steps unchecked; Q-014 had its literature pass in version 5.172, and the others have had none or only the obelisks. Q-047 is trivial for the obelisks at 80 percent clusters and needs a rate and sequence sets for the other classes.
- **Q-042:** the floor needs the full texts of the selections (closed); one abstract gives 93 nucleotides for the class I ligase (version 5.175).
- **Q-044, Q-027, Q-033, Q-019, Q-020, Q-017, Q-023:** each has its remaining steps in its own record; the ones that need a laboratory are marked so by `python life.py work`.

**6. Tools and checks run at this version.** `python build.py --check` is green. The self-tests of the programs added in versions 5.164 to 5.183 pass: `nested_split_half.py` 13 of 13, `species_thresholds_survey.py` 6 of 6, `obelisk_hhr3_extract.py` 4 of 4, `obelisk_cohort_count.py` 10 of 10, `obelisk_fetch_count.py` 12 of 12, `tools/deposit.py` 8 of 8.

**7. The first set-up of a clone (version 5.184): `python init.py`, and what is still to do for it.** Done: the script, `tools/inputs.tsv` with seven inputs (three small ones that were checked against their checksums when run for real, the ICTV lists, the GTDB file, one tobacco assembly and the cohort reads), `tools/install_infernal.sh` for the aligner, a line in `CLAUDE.md`, the front page and the analysis guide; its self-test is `python init.py --self-test`, 10 of 10.
- **[work] Add the other inputs to the manifest.** The four tobacco assemblies of `host_screen.py` (their addresses and checksums are in `analysis/host-screen-results.txt` and the folder's README), the public reads of `cis_extension_count.py` (it has its own `--fetch DIR`; the manifest could call it as a command), the model of the type III hammerhead family from Rfam for Q-038 (`RF00008`), and any input that a future analysis names as not committed. Each row needs an address, a size, a checksum read from a fetched copy, and the command that reads it.
- **[work] Let the scripts find their inputs without a path argument.** They take a path today; each could default to the place `init.py` puts it (`external/NAME/...`) and say so when it is absent, which also gives a clone one command to run each analysis.
- **[work] Run `python init.py --self-test` where the other suites are run** (the hook, `build.py --check`, or a line in `CLAUDE.md` as now), and try `init.py` once on a clean clone on another machine; it was run here on the working copy only, with the commit gate and the validator left out of the real run, and `--aligner` was exercised by hand, not through the script, and not on Linux or macOS.
- **[work] The one fetch that takes days has its own command** (item 1). `init.py --only cohort-reads` starts it in a work folder of its own and does not resume the one running now, which is in `D:/Temp/cohort-work`.

---

## What is open now (version 5.45)

There is no longer one hand-kept list here, and the one that stood in this place was out of date by thirty-two versions. The live state is read from the records: `python life.py work` partitions the questions by what each needs, `python life.py blocked` prints the work order, `python life.py statements` lists what was not found in its source, and `python build.py --check` says what disagrees. The sections of this file from **"Left open by the assessment of seven claims (version 5.23)"** to the end are dated and live. The choices that need the author are put together, with their options and costs, in **"The author's decisions, put together (version 5.45)"**, the last section of this file.

~~## What is open now (version 5.12)~~ **Superseded in version 5.45.** What follows under that heading is kept as it stood, because a wrong or stale statement is struck and dated and never deleted; several of its items are overtaken by the sections below it, which says so where it does.

~~The one current list. Everything below it is either the standing work list of earlier versions or, from "Log of passes" on, a dated log in which later sections supersede earlier ones.~~

**Needs the author.**

- ~~Q-034: which reading of *rung* is meant for prokaryotes and eukaryotes.~~ Answered 1 December 2026: integration, and more than one case. Q-034 is open with two steps left, neither needing the author.
- Q-029: whether the paper claims the third or the fourth meaning of *new*; with it, whether the abstract and the fourteen lines are reorganised by step of the axis.
- D-0030 (the axis) and D-0031 (what shows propagation) were taken under general approval and stand until the author says otherwise.
- The older `[decide]` items of section 1 below.

**Found and not yet entered** (a pass stopped part-way in version 5.11; details in the last section of this file): the paper naming the entity of register R4; support for the identification of R5; a rejection of `legendre2018` to be reversed; three title matches to adopt; a secondary source for the details of clue 9.1.

**Needs reading, by a person or in a later pass.**

- ~~Thirteen clues whose sources have no reading level, and the clues read only to the opening of an abstract.~~ **Replaced in version 5.24** by a field on every clue: `python life.py statements` lists the twelve never compared and the 35 found in part, and the last section of this file says what each needs.
- ~~Clue 6.5's phrase "all tested viruses"; clue 1.6's range, which disagrees with its source's abstract; the depth and the worm of clue 9.1.~~ **Marked in version 5.24** as `found in part`, `differs` and `found in part`. Marked is not corrected.
- Register R3, which gives no name to search by.

**Smaller.**

- The field name `stage` against Section 27's Stages; the term *origin* under D-0027, searched but not read for.
- The stale local worktree of the functional-memory branch at `D:/Git/life-functional-memory`; harmless, and the author's to update or remove.

---

## Before integration: what each research branch leaves open

Recorded on 30 November 2026 at the `premerge-*` tags, before any branch is merged, because the first rule of `CLAUDE.md` is to write down what is unresolved before a new thread opens. Collected from the branches themselves. Nothing in this section is repaired by the integration; each item is carried into `master` as it stands.

**The integration plan was written against a different commit.** It names `f29b19b` as the tip of `research/functional-memory-before-template-replication`. The tip is `7b77924`: two merge commits made after the plan was written brought `research/fm-english-synthesis` (`121b18b`) into that branch. So the English branch is already contained in the functional-memory branch, the conflict resolution the plan specified for that merge was done by someone else under an unrecorded rule, and the plan's expected results from its trial merge are indicative only. The author chose to proceed with the current tips.

**`research/functional-memory-before-template-replication` (`premerge-fm`, based on v4.8).**

- **Sixteen live questions**, by the status field of each file: open FM-Q02, Q03, Q04, Q07, Q08, Q09, Q10, Q11, Q12, Q13, Q16, Q17, Q20, Q21; proposed FM-Q06, Q22. Six are answered: FM-Q01, Q05, Q14, Q15, Q18, Q19.
- **`QUESTIONS.md` carries 41 rows beginning `| FM-Q` against 22 question files.** Whether those are repeated update tables or rows without a file has not been checked, and the validator on that branch requires a file for each row. To be read at the merge, not before.
- The track's own ledger of inherited work: the vesicle-XLSX gap is not closed by the coacervate archive; original MATLAB and Rust simulations were never executed; some supplements were unavailable; some metadata are unresolved and some large datasets unanalysed (its FM-002 source ledger).
- Seven branch-local decisions, FM-D001 to FM-D007, of which FM-D003 and FM-D007 call themselves provisional. They are not in `decisions/` and no decision of the main record refers to them.
- **FM-006 exists as two executions of one plan**, `FM-006-PL.md` and `FM-006.md`, which are not translations of each other. They overlap on the droplet-turbidity thresholds and differ elsewhere. The overlapping numbers have not been compared.
- ~~FM-007 exists in Polish only, with its plan.~~ **Overtaken in version 5.4.1:** `FM-007.md` is its English version.
- Two data files are stored twice under different paths: `analysis/fm006/sources/machatzke-source.xlsx` and `analysis/fm006/41467_2026_71024_MOESM7_ESM.xlsx` inside the track, and the track's `matreux-fig4.xlsx` against `analysis/archive/thermal-gradients/matreux-fig4.xlsx`. Neither duplicate is removed by the integration.

**`research/fm-english-synthesis` (`premerge-fm-english`, based on v3.5).** Fully contained in the functional-memory branch as of `7b77924`. It stayed on v3.5 because it never merged `master` back into itself.

**`research/marine-microgels` (`premerge-marine-microgels`).** Fully contained in the functional-memory branch. Nothing of its own left open.

**`research/source-audits` (`premerge-source-audits`).** Adds `analysis/archive/`, 20.2 MB in 41 files including one 11 MB spreadsheet, with a `SHA256SUMS` file that has not been verified from this machine. It lacks v5.0.

**Found by the merges of v5.1, recorded and not repaired.**

- The 41 rows of the track's `QUESTIONS.md` are 22 distinct questions repeated across its dated update tables, and every one has a file. The validator accepts it. Not a defect.
- **The two executions of FM-006 agree on all eighteen threshold times and disagree about the workbook.** One says the panel ends at 20 minutes; the other reports twenty further unlabelled readings and uses them; and the two give different values under the same name "final OD600". Written up in the track's README. Checkable against the workbook and not yet checked.
- The two duplicated data files are confirmed identical by SHA-256: the Machatzke workbook under two names inside the track, and `matreux-fig4.xlsx` in the track and in `analysis/archive/thermal-gradients/`. Removal waits for a pass that first shows every script runs on one copy.
- `analysis/archive/SHA256SUMS` verifies: 33 of 33 entries match. Four files in that directory are not listed — three scripts and a `.gitattributes`.
- All seven reproduction commands of the track ran and passed. `analysis/fm007/reanalyse_chung2020.py` writes its JSON output with the platform's line endings, so running it on Windows marks the file as changed with no number different.
- ~~The merged directories are outside the validator except for the track's questions. That is the next pass (D-0024, point 5).~~ **Closed in version 5.1.1.** A `research` check covers 77 method files: 349 local links and 49 references to the main record, none broken when the check was written. This is the first of the five conditions of D-0024; four remain: one index of objects, one definition per term, the FM-006 comparison resolved against the workbook, and one language.

**On `master` itself (`premerge-master`, v5.0).**

- ~~`sources/audit/pamiec-chemiczna-prog-transferu-2026-11-30.md` is still marked not integrated in `sources/audit/README.md`, and Q-032 and Q-031 both rely on it.~~ **Integrated in version 5.6.3 (D-0029).**
- ~~The header of this file said "State at v4.1" from v4.1 to v5.0. It is stale by nine versions and is corrected in its own pass, not in this one.~~ **Corrected in version 5.4.3.**
- ~~**A change of language is decided and not yet made.** The author has decided that the whole repository is to be in Polish, with the English version kept only in tags, after the integration and not during it. Until that decision is recorded as its own decision, everything here stays in English and no file is translated as a side effect of a merge.~~ **Overtaken in version 5.4:** the translation was made in 5.1.2 to 5.3.1 and reverted at the author's request. The repository is in English; see condition 5 below.

---

## The five conditions of D-0024, and which are still open

D-0024 reports the integration as complete only when all five of its end-state conditions hold. This is the one place they are tracked. Recorded in version 5.4.3; each is closed in a pass of its own.

| # | Condition (D-0024, point 5) | State | What closes it, and where |
| --- | --- | --- | --- |
| 1 | The merged directories come under the validator | **closed in 5.1.1** | The `research` check in `tools/check.py`, with two negative cases in `tools/test_check.py` |
| 2 | Every object named in the atlas, the register and the track has one entry in one index, with one canonical name | **closed in 5.5** | `entities/`, 52 entries, under D-0028; the `entities` check in `tools/check.py` with four negative cases. The axis was set in 5.7 (D-0030): 23 entries on a step, 4 not applicable, 25 unassessed |
| 3 | No term has two definitions and no identifier means two things | **closed in 5.6** | D-0027, approved by the author; the `identifiers` check with two negative cases. One definition per term is a convention no tool can check; the first review against it has not been made |
| 4 | The two executions of FM-006 are compared number by number where they overlap | **closed in 5.4.4** | The workbook read cell by cell; both differences settled in the track's README. **Left open:** which times the unlabelled rows after row 42 correspond to (FM-Q20) |
| 5 | The repository is in one language | **closed in 5.6** | D-0026, approved by the author: English, with the track's Polish originals and `sources/` as stated exceptions |

**All five conditions hold as of version 5.6, so the integration begun in v5.1 is complete under D-0024.** D-0025 is retired and the validator refuses it (D-0027). The next free decision number is D-0032.

---

## 0. Where the paper stands

Read this before choosing anything below, because it decides what is worth doing.

- **No origin has been observed, in nature or in the laboratory**, under the paper's own test (Section 4.3). No register record reaches evidentiary level 4.
- **No rate has been measured, by anyone, and there is no bound.** The rate this paper computed in v3.6 was computed over a preincubation and is withdrawn. For published searches, the detection probability needed to bound one event per litre-year runs from 5.5 to 219, where 1 is the maximum.
- **No test in the programme is proof against arrival** (Q-024, refuted in v4.0).
- **V12 cannot support V10** (D-0021): an acquisition of competence is not an independent origin.
- ~~**Not one of the 81 clues rests on a source this repository can show was read in full** (Section 19.2a).~~ No longer true since version 5.8; Section 19.2a renders the current distribution. Most clues still rest on nothing deeper than an abstract.
- What does stand: RNA copied in trans for one laboratory variant; intermolecular extension by a cellular polymerase; amplifiable molecules forming from fragments that cannot amplify, at about 10⁻⁷ per molecule; one measured rate of a new heritable state, in yeast.

The hypothesis is neither refuted nor supported. The work below is ordered by what could change that.

## 1. Needs the author first

**Clues 6.1, 6.4 and 6.6: resolved in version 5.6.1 by citing a source for each** (option A of the `[decide]` put in 5.4.7, taken under the author's general approval of 1 December 2026). Each clue now cites one publication, and none of the three grades changed. What is left open, and is weaker than it looks:

- All three sources were reached as **search extracts**, not read. The annotations in `references.bib` quote what each extract supports and nothing more.
- **Clue 6.6 is only half sourced.** Bowers et al. 2017 supports that assemblies are judged by expected marker genes. Nothing cited supports its second half, that sequences with no database match are set aside.
- ~~In 6.1 and 6.4 the source supports the observation; the sentence that turns it into an argument (every survey is a survey of two polymers; a harmless prion would never have been noticed) is this paper's inference. If the certainty grade is meant to cover the inference, C is still the honest grade, and that remains the author's call.~~ **Settled in 5.8 by the definition already in Section 1:** certainty grades "how certain the observation is", and the reading under the hypothesis is a separate section of each clue. For 6.1 the source read in full also says a practical L-DNA sequencing technology is unavailable, which is the observation. **Clue 6.6 did not survive the reading and is regraded to C.**


These block more than any item of work does.

**[decide] What is this paper about — V10 or V12?** They are two hypotheses, not two strengths of one (Supplement F.2, D-0021). V10 is the title claim and has nothing; V12 has a measurement in reach and cannot reach the title. Keeping both is the current state; choosing is a scope decision.

**[decide] The two inputs Q-022 cannot be designed without.** **What counts as one event** — a first product capable of a second round, a first lineage persisting a stated time, or a first growth in the number of competent molecules — and **which rate would change a decision of this project**. Without the second, exposure cannot be planned and a zero bounds nothing anyone cares about. Also: whether recombination of supplied RNAs is an admissible mechanism; v3.6 said yes, and D-0021 shows what that admission costs.

**[decide] Repairing the rate model.** Section 25 makes the biosphere-assisted rate a multiple of the biosphere-free one, so it forbids S2 wherever S3 fails (D-0020). The repair is an additive term, which is a reformulation: it needs its own decision, a falsifier, and a statement of what the new parameter is measured against.

**[decide] An evidence layer.** **Taken in version 5.24 in its smallest form, for the clues (D-0032)**: each carries a field saying whether its statement was found in what was read of its source. What follows is what stays open. `CLAUDE.md` recorded a decision against one. The case for revisiting it: reading levels are assertions nothing can check, and that defect has now cost every level 4 record. The first step is small and already proposed — make the tools read the `annotation` field, which more than fifty entries carry and nothing parses — and only then decide whether per-source extract files with verbatim passages are needed. Full texts of paywalled papers must not enter the repository either way.

**[blocked by the author] Four full texts.** Biebricher and Orgel 1973, Munishkin 1991, Moody 1994, Wettich and Biebricher 2001. Every route from this machine is exhausted and recorded in Q-021; they need a browser session or institutional access. What each would settle is listed there. L1, L2 and L4 cannot move without them.

**[blocked by the author] The GEO metadata contradiction.** The series title describes a 2b-deletion mutant; its own detailed description says the virus carried no satellite RNA. Only the depositors can resolve it, and only you can write to them. Until then Section 18.4 has no control.

**[decide] The title.** Section 26.3 records the honest alternative: *Is life still arising? A hypothesis and its case file*. The current title asserts recurrence the paper states it has not shown, and after v4.0 that gap is wider than when this item was first written.

**[decide] Does the Y-Sat line stay in scope?** Section 18.4 is specified down to the dataset and is a separate research project rather than part of the thesis.

**[decide] Do the ladder and H0b stay at all?** Section 16 already allows a reader to reject the ordering, Section 26.3 lists *the ladder* among the words to drop, and Figure 1 no longer draws it. If they go, Section 3 halves.

**[decide] Should the main text keep its memory of earlier versions?** Sections 4, 19 and the abstract now carry struck-through claims in place, by the rule that a wrong claim is never deleted. Section 27 was restructured in v4.1 so that its withdrawn claims sit in one dated table (27.6) and the text reads clean. Whether to do the same everywhere is a question of style with consequences for the rule.

**[decide] An independent second grading of the register.** Recommended since version 1.7 and never done. Until it happens, Figure 8 and every count derived from it are self-assessment. This needs a second person.

**[decide] Whether `life orphans` findings are defects.** 28 of 81 claims underpin no conjecture and 19 of 28 questions unblock nothing.

**[decide] A DOI for the repository, and preregistration of the Q-001 analysis.** `CITATION.cff` is in place; a Zenodo deposit makes unpublished work citable. Q-001 is specified enough to register before running.

## 2. Work that could change where the paper stands

**[decide] Is this paper about new units of propagation, or about abiogenesis in the strong sense?** Both documents now exist, so the decision is to read them and choose, or to keep both and say which is which, which is the present state (D-0023). The costs are tabulated in Q-029 and in companion Section 5. This replaces the item v4.2 filed here, which asked the author to invent a criterion for telling a beginning from the permitting of an old capacity. **That was misfiled: the criterion was already in Section 1.4 and had been wired to nothing**, which v4.3 fixed (D-0022). Every record now states which of the four meanings of *new* it reaches, and none reaches the strong sense. What is left is a scope question with a table of costs in Q-029: the title claims the fourth meaning and the whole evidence base sits at the second and third. Nothing else in Q-029 can be settled first. A large class of nucleic acids replicates in one setting and is inert in another with no change to the molecule, and the project had recorded none of it. Two things follow and both need the author. The three-part test of Section 4.3 can be passed by an event in which nothing originated, so it needs a fourth part or an explicit statement of its limits. And V12 risks being true and empty, since the commonest way into replication competence is for a helper to arrive. Also [work]: obtain Miller, Ingmer and Cohen 1995 in full, and add a field to the register recording what each record's replication is conditional on.

**[decide] Does Line 11 assert incapacity or removal?** Q-033, raised in v5.0. Line 11 says most beginnings cannot evolve without limit and gives the error threshold as the mechanism; the same evidence fits **removal** — eaten before capacity is ever tested. Seven clues hang there and none separates the two. If removal dominates, **H0b changes**: not that one beginning crossed the threshold but that one survived long enough to try, and Section 3's ladder with the fifty-estimate error-load compilation explains something that needs no explaining. It needs the author because it bears on which half of the paper is load-bearing, and data because the first step is a loss rate for sediment, where the project has recorded that no figure exists.

**[work] Q-032: has any single particle or microgel been watched keeping an activity while its active material was replaced?** *(version 5.171: two literature passes made, the archived one of 30 November and one of six queries; none follows a single object; see the question.)* Proposed in v4.9 as the direction out of the S20C closure, and it needs nothing but literature. The precedent: a cobalt catalyst layer lost its labelled cobalt and, on restoring the voltage, **recovered its own atoms** — composition turning over while something about the object persisted. The case worth finding is narrower: new material enters and later activity still follows the earlier history after conditions are equalised. It is the first question here to look **below** heredity, where biology cannot be the explanation, and it is the cleanest test case Q-029 could have. Both findings behind it are at second hand and the first step is to read them.

**[blocked] Individual ancestry of the third product in Fig. S20C.** The public-data check is complete. The two bulk libraries have identifiable sampling days, but neither records which DNA molecule produced a strand or which strand then served as a template. Even confirmation that the samples came from the same tube would leave that question open. Reopen L3 when such a link is documented. The wider Q-028 literature search can proceed on other material. [Source check](analysis/jain-s20c-provenance.md)

**[work] Record how far the sources under the nine discriminating clues were read.** `python life.py provenance` lists them. This is reading, not transcription: it cannot be inferred from anything in the repository. Start with the open-access ones. Each paper read in full and recorded is one row out of the table in Section 19.2a.

**The programme is partitioned from v4.8.** `python life.py work` prints it and Supplement J renders the handover. Of 23 live questions, **11 need nothing but data, literature or this repository**; ten need a bench, a season or access; two wait on a decision. Everything below is ordered inside that split, and the physical items are specified in Supplement J so they can be given to whoever could do them.

**[decide] Is a field observation in this project's scope at all?** Q-031, from the site-selection analysis of v4.7. It needs travel, equipment and a season, and it is the first proposal here with a named site, a measured event to watch, a stated first decision and a fallback. It concerns **boundaries, not heredity** — a boundary forming around dispersed matter is not a hereditary system — so what it could reach is bounded before it starts. The honest arithmetic is in the question: a single season is two orders of magnitude short of bounding anything at the 0.1 level, which is worth knowing before the season.

**[decide] Should what was never done be a kind of record?** Q-030, raised in v4.6. The negative record exists in at least five formats and in no kind: experiments never performed, performed with insufficient data, data existing and unanalysed, retrieval that failed. It cannot be counted, queried or checked, and the two occasions when this project lost work were both unrecorded attempts. Three alternatives with costs are tabulated in Q-030, and the question states honestly that the remedy may not be worth its cost. Two smaller gaps measured with it: the 81 clues carry no falsifier while the 21 register records each carry a kill criterion, and the twelve open threads record nothing about what would end them.

**[done in 5.6.3, D-0029] ~~Integrate `sources/audit/pamiec-chemiczna-prog-transferu-2026-11-30.md`.~~** ~~What it leaves: **[decide]** what replaces persistence through serial transfer~~ **Decided in 5.8 (D-0031)**; inventing a criterion is this project's part, not the author's. The earlier wording follows: what replaces persistence through serial transfer as the sufficient test for propagation in a closed sample; options are the three things the audit names (the trajectory between transfers, independently known kinetics, samples of different history compared under common conditions), singly or together, each costing a harder experiment. The original note follows. Arrived from the functional-memory branch against working version 4.3, swept into the v4.4 commit unread, read in full in v4.5. It is the **formal version of the Q-024 refutation and it is stronger than what v4.0 recorded**: for any pre-fixed number of transfers there exists an interval at which a bistable state looks high through all of them and then collapses, with the critical interval computed (T* about 20.038 model time units, y* about 0.59411) and verified by fourth-order Runge-Kutta at two step sizes. So a criterion based on a run of consecutive positive readings is **never** sufficient, at any length. It bears on Q-001 (a lineage seen in k samplings), Q-022 (where "a lineage persisting a defined time" was one candidate definition of one event, and is defective), Q-025 and companion Section 3.3. It also recomputes an independent result about a published vesicle experiment: the thinning of the lineage tree over ten transfers, mean 13.6162 of 96 wells with 2.5 and 97.5 percent quantiles at 10 and 17, follows from the sampling rules alone. Sources to add: Matsubara and colleagues, Ivan, Szilagyi and Szathmary, and the vesicle paper, all at search-extract or abstract level.

**[work] Build the negative control set, which now tests part 4 of the test.** Assemble entries into replication competence that are known to be *conferred* — a helper arriving, a host allele changing, a silencing mark lifting — and check whether the test of Section 4.3, with the fourth part added in v4.3, classifies them correctly. This is a calibration of our own instrument against known negatives, which Line 13 demands of everyone else's catalogues and has never been applied to ours. The composite literature is the control set, and Margulis, Dyson and Cairns-Smith are not in the bibliography. Companion Section 4.3.

**[work] A wider query the last audit left open:** any published case of copying in trans on material with no prior replicon architecture. A positive answer must separate a previously incompetent precursor from an RNA already shaped as a template.

**[work] Q-022 — the first measurement of a transition rate**, once the two decisions above are made. Order fixed by D-0018 and D-0019: a read-out that tells *cis* from *trans*, then process background and detection delay, then the rate. It measures V12's quantity only.

**[work] Q-026 — the design side.** Q-026b is answered: the published effort is far too small. What remains useful is the inverse for a planned search: the volume and observed time needed for a null to bound a stated rate. `analysis/exposure.py` has the functions.

**[work] Q-025 and Q-027.** Whether one lineage gains and loses competence, with copying rather than infectivity as the measured quantity; two partial precedents so far. And the sweep of enzymology for reactions whose authors called the product an artefact, begun in v3.6.

**[work] Q-024, conditioned.** Signature density means nothing without differential persistence measured in the same hosts. If it is pursued, persistence comes first.

**[work] Q-020 — the controlled detection test**, still needed for anything observational; Q-001 is blocked on it.

**[work] Q-001 — appearance and loss in dated sample series.** Still worth having as an upper bound on appearance, with the limits now stated in Section 4.2: it cannot separate arrival from origination, and an appearance is not an independent beginning.

## 3. Provenance debts

**[work] Nine register records cite no source at all** — M2, M3, P3, P4, P5, R3, R4, R5, X1. `python life.py unsourced` lists them with candidates drawn from claims naming the same entity; the candidates are leads to verify, not citations to adopt.

**[work] Reading levels and DOIs in `references.bib`.** 203 entries, 56 with a DOI, 79 with a reading level, as of v4.1; `python tools/refs.py --render` prints the current coverage. Three entries are known by DOI alone and carry no title or authors rather than invented ones: `hsvd2009`, `hdvwithinhost2016`, `chao1994`.

**[work] Figures held secondhand.** Biebricher and Luce 1996, Miller 2013 and Raup and Valentine 1983 are cited for content that an audit read and we did not. Every number from them is at reading level secondary until obtained.

**[work] Citation verification, the older ten items.** Three cannot stand as they are: the 2026 mirror-life proposal is cited through two secondary reports; the 15 percent figure for described species with sequence data is a secondary citation of unidentified origin; the 83 percent cell-free RNA recovery figure in Section 20.2 has no reference and should be dropped if none is found.

**[work] The full-library check of SRR10059936**, if a complete second-read file can be obtained. The result from the first 100,000 pairs stands as its own measurement. The temporary files of that analysis were on another agent's machine and may not survive.

**[work] `introduced` is coarse.** Three clues are dated to v1.9 and the conjectures from W16 to v2.2; everything else reads `v1.7-or-earlier`. Refining it needs the earlier manuscript versions in the dossier under `sources/`.

## 4. Smaller, bounded

- **[work] Supplement B's 50 rows.** The harness is `analysis/error_load.py`: run with no table it prints the schema, the sources per block and every aggregate the filled table must reproduce. The `unit` column must come from the source row by row.
- **[work] The audit of about thirty primary de novo claims (Q12).** Tests Line 14 and can refute it.
- **[work] Document the register's searches**, as maintenance of an annex.
- **[work] The proposed questions are rendered, not argued**: Q-013, Q-014, Q-018 and Q-027.
- **[work] The retrozyme measurement** and the ten unmatched fragments against raw read quality.
- ~~**[work] Figures 2, 3 and 7.** Figure 7 is still a brief; Figures 2 and 3 do not display the cautions their captions carry. **Measured in version 5.19, from the printed pages:** this item understated it. Figures 2 to 7 are not in this repository at all. The manuscript holds six placeholders where they would stand, each with its caption, and `figures/` holds Figures 1 and 8 only. Six figures are to be drawn from data, not three to be amended.~~ **Narrowed in version 5.22:** Figures 3, 6 and 7 are drawn, from the sentences of Sections 8.1, 16 and 18.1 that state what they show. **Figures 2, 4 and 5 are not, and each lacks an input and not a design.** *Figure 2* needs the table of 50 published rates, which was not carried into this document set; `analysis/error_load.py` is the harness and `analysis/data/error_rates_template.csv` the schema, and filling it also settles the six checks of Supplement B. *Figure 5* needs seven counts of independent origins with their sources; clues 8.2, 8.5 and 8.7 hold three (62 origins of C4 photosynthesis, at least ten contagious cancers in shellfish, at least six splits of a cicada symbiont) and the count for DNA replication, which the caption calls a proposal, is recorded nowhere. **[decide]** *Figure 4* is the authors' own judgement of six classes of possible life against eight methods and no record of its 48 cells exists. The options: state the matrix, which is the author's to do and then draws in an hour; or drop the figure and its caption and say so in Section 9. Neither is a guess this project can make.
- **[work] What-if and programme cross-links.** Programme steps name the conjectures they serve only in prose, in Section 18.

## 5. Tooling

- **[work] `life new` and `life set`.** Mutations valid by construction: `life set 11.3 certainty=C` would update the record, recompute `manuscript/EXPECT.json`, name the sentence to fix, and regenerate the figure — or refuse.
- **[work] Tests for `tools/assemble.py`.** The validator has a negative test for each of its checks (`tools/test_check.py`) and the commit gate has two test files; the assembler has none.
- **[work] A check between decisions and questions.** v3.6 left a question asserting what two decisions of the same version had withdrawn, and v3.9 reported a question answered whose record still said open. The second is now visible in `life stat`; the first has no check.
- **[work] Prose citations as keys.** The records cite by key, the prose still cites by string.
- **Rule for scripts that edit this repository:** no heredocs for anything containing a backslash, and no format strings over prose. Each has put a defect into a tagged version. The validator now refuses an unsubstituted token and a table split from its rows.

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
| v2.5 | The retrozyme count reclassified from unaudited to not reproducible |
| v2.6 | Six questions put to a literature audit: four claims overturned, one calculation corrected, one rate supplied that the paper said was unmeasured |
| v3.0–v3.1 | The repository restructured into records by durability, and the restructure made consistent with itself |
| v3.3 | A query tool, the conventions as skills, and a commit gate |
| v3.4 | The word *replicator* retired as a noun; the register demoted to an annex; architecture saturation closed (Q-015) |
| v3.5–v3.6 | Stage 0 of the track: the 2001 work is not a ready-made measurement; L1 and L2 lowered to level 3 and L4 to level 2; nine secondary citations verified at source |
| v3.7–v3.8 | Register records given machine-readable sources; a negative test for every validator check; the reading-level gap under all 81 clues recorded |
| v3.9 | Q-028 answered: the template-free reports are not one mechanism. L3 lowered; no record at level 4. Q-026b answered: required detection probability exceeds 1 for every published search checked. The supplement of Jain 2020 read |
| v4.0 | The rate from the 1997 experiment withdrawn; Q-024 refuted; V12 separated from V10 (D-0021); the rate model's defect recorded (D-0020) |
| v4.1 | Every section, atom and document brought into line with the above; Q-028's answer written into its own record; two checks added for defects that had reached tagged versions |

## Log of passes, oldest first

Each section below was true as of the version in its heading. Where two disagree, the later one holds, and the list at the top of this file is the current state.

## Found while translating (versions 5.1.2 to 5.3.1), recorded in version 5.4, not repaired

The translation was reverted, but these concern the records themselves, not the translation.

- Clues 6.1, 6.4 and 6.6 carry certainty A or B (put to the author as a `[decide]` in 5.4.7; sources cited in 5.6.1, see section 1) ("uncontested in the literature", "published") with an empty `cites` field and a source described as a property of the method or as our own inference.
- ~~Clue 11.1 cites Li et al. 2010 in its text; that work is in neither its `cites` nor its `sources`.~~ **Fixed in 5.4.6:** `li2010` was already in `references.bib`.
- ~~Q-024: the status line in the body says `proposed`, the field says `answered`; all three steps are unchecked, and the last section says the question was refuted in version 4.0.~~ **Fixed in 5.4.6:** the field `answered` was right; the body line and the refuted claim are struck.
- ~~Q-021: "Where it stands" gives L4 at level 3; the record has been at level 2 since version 3.6. A table row says Chetverin 1997 supplied the rate; the correction is several sections later and the row is not struck through.~~ **Fixed in 5.4.6.**
- ~~Q-026 attributes the split into Q-026a and Q-026b to version 3.8; the section that describes it is headed version 3.6.~~ **Fixed in 5.4.5**; the history shows the split entered in the 3.6 commit.
- ~~Q-029 has two `## Steps` sections with partly repeated steps; `atoms.section()` reads only the first.~~ **Fixed in 5.4.5:** the second is headed "Steps added in version 4.3" and its two repeated steps are struck, so each is counted once.
- ~~Q-030 refers to "the first paragraph of `CLAUDE.md`" and gives record counts from version 4.6; both are out of date.~~ **Fixed in 5.4.5.**
- ~~Q-032 speaks of the closure of Q-028, whose status is `answered` with open steps.~~ **Fixed in 5.4.5.**
- D-0008 (introduced in v2.6) supersedes D-0009 (v1.9), so the numbering runs against the chronology. **Known and left as it is (5.4.5):** decision numbers are not changed. D-0003, D-0016 and D-0024 give three, five and zero records at level 4, each as of its own date.
- ~~D-0020 to D-0024 carry a shorter title in their heading than in their `title` field.~~ **Fixed in 5.4.5.**
- ~~The `entity` field of register record L3 is cut off mid-word ("polyme").~~ **Fixed in 5.4.5.**
- `life unsourced` matches candidate sources on English words from entity names.

## Register records without a source, after version 5.6.2

Nine records cited nothing. **Five now cite a source**: M2, M3, P3, P4 and X1. All the new sources are at search-extract level, and P3 and P4 rest on one 2026 preprint whose title and authors are not in hand. **Four still cite nothing, each with its attempt written in the record**: P5 (papers identified by author and year only), R4 (not found by name), R5 (a lead whose acronym is unconfirmed) and R3 (no name to search by).

## The sources under the nine discriminating clues, after version 5.6.4

Each of the nine now rests on at least one source with a recorded reading level. **The level is "search extract" for every one: none was read.** `python life.py provenance` still flags all nine, correctly. Three wordings in the clues were not confirmed by the extracts and need the full text before they are relied on:

- **10.1**: that Diener "found no unequivocal evidence of ancient origin and suggested that they may have evolved de novo more recently". The extract supports only that he no longer regards viroids as primordial fossils and places them after LUCA.
- **3.3**: "no sequence or structural similarity to any known agent", in those words. The second source of this clue, `obeliskhotspring2026`, was not looked up in this pass and has no reading level.
- **9.1**: "collected from a worm at 1,240 m depth".

Two are supported in nearly the clue's own words: 4.3 (Leipe et al. 1999) and 7.1 (Moody et al. 2024). For 4.3 a later review calls the paper's argument contested, which bears on a certainty of A.

## The axis, after version 5.7

D-0030 sets the axis at four steps and places 23 of 52 objects on a step, each on a quoted statement of the atlas or the track; 4 are not applicable. **It was taken under the author's general approval and on the integration plan's recommendation, not chosen by the author from the plan's three options**; it stands until he says otherwise.

- **Whether the manuscript's narrative is rewritten around the axis: the no-cost option was taken in 5.8.** The fourteen lines stay the spine, and the axis enters as Supplement K, a table rendered from the entries. The rewrite of the abstract by step is still not done and still the author's, because it restates the claim (Q-029). The earlier wording follows. Not done. It would restate the paper's claim, and which claim the paper makes is Q-029. Options: leave the fourteen lines as the spine and cite the axis only in the brief (no cost, and the axis stays outside the argument); or rewrite the abstract and "the case in fourteen lines" by step (the paper then leads with the finding that no candidate is documented beyond formation, which is a weaker paper and a more accurate one).
- **[work] The 25 unassessed entries.** Eighteen are known only from the register, and mapping evidentiary levels onto the axis needs its own decision. Seven are unassessed because their source says the matter is disputed or unresolved; each entry says which.

## The first review against D-0027 (one definition per term), version 5.7.1

Bounded: the terms with the highest stakes, searched by pattern in the manuscript, the records and the tools. Not a complete review, and the next one should start from the terms this one did not reach.

| Term | Defined in | Restated elsewhere | State |
| --- | --- | --- | --- |
| Evidentiary levels 1 to 4 | Section 1.4 | Supplement D points to Section 1.4 and does not redefine | sound |
| What level 4 requires | the test of Section 4.3, under D-0003 and D-0022 | `register/L1.md` and a comment in `tools/check.py` each restated it as it stood in version 3.6, without the fourth part added in 4.3 | **fixed in 5.7.1**: both now point to Section 4.3 |
| The four meanings of *new* | Section 1.4 | D-0022 and the companion use them by name; the validator holds the vocabulary | sound |
| `K1` | three collections | resolved by namespaces (D-0028) | sound |
| "Stage" | Section 27 names Stages 1 to 3 of the measurement track; D-0030 uses `stage` as the field for a step of the axis | **open**: one word, two uses. D-0030 calls its values steps in prose; the field name came from the integration plan. Renaming the field is mechanical and was not done |

Not reached: *origin*, *replicator* (withdrawn as a noun by D-0016), *acquisition*, *competence*, *signature*, and the S1 to S3 strengths.

## FM-006: the times of the unlabelled readings

Still unknown after an attempt recorded in `research/functional-memory/questions/FM-Q20.md` in version 5.7.1. It needs the paper's Methods read in full or the instrument export; nothing in the repository can supply it.

## What was read in version 5.8, and what still was not

Read through a page-fetching tool, with the limits that tool has (verbatim text to a cut-off, quotations to 125 characters):

| Clue | Source | Now read at | Result |
| --- | --- | --- | --- |
| 3.3 | `zheludev2024` (preprint) | full text, to mid-Methods | **confirmed**: "no detectable sequence or structural similarity to known biological agents" |
| 10.2 | `kuo2009`, `ochman1999` | full text; full text in part | confirmed |
| 6.1 | `mirrorimagepcr` | full text | confirmed, and strengthened: L-DNA sequencing "currently unavailable" |
| 7.1 | `moody2024` | abstract | confirmed in the abstract |
| 4.3 | `leipe1999` | abstract | confirmed in the abstract; body not loadable |
| 6.6 | `bowers2017` | abstract and Table 1 | **not supported; regraded B to C** |
| 9.1 | `yamaguchi2012` | abstract | morphology confirmed; depth, worm and specimen count **not in the abstract**, article closed |
| 10.1 | `diener2016` | search extract | **two routes failed**; wording still unconfirmed |
| 6.5 | `nyerges2023` | search extract | one route failed |

`python life.py provenance` now shows which of the nine rest on a source read in full. ~~Not attempted: `gago2009` and `obeliskhotspring2026`.~~ **Attempted in 5.8.1 and failed**: HTTP 403 by two routes for the first, a login redirect for the second.

Register: P5 now cites `bergner2021`, read in part. R4, R5 and R3 still cite nothing; R4's name returns no record in any NCBI database reached, and R5's lead was read and does not use its acronym.

FM-006: the paper's Methods give the run as 30 minutes at 30 s, so the unlabelled rows of seven traces are 20.5 to 30 min. My statement in 5.4.4 that the unequal row counts ruled out a common clock was wrong and is struck through in the track's README.

## The review against D-0027, second part (version 5.8)

| Term | Defined in | Restated elsewhere | State |
| --- | --- | --- | --- |
| Certainty and discriminating power | Section 1, the grading table | every clue's Grade section repeats the wording of its own grade; generated figures read the fields | sound; the repetition is the grade's label, not a second definition |
| Strengths S1 to S3 | Section 2 and Supplement F | D-0003, D-0014 and D-0020 use them by name | not read closely in this pass |
| *Replicator* | withdrawn as a noun for the paper's claims by D-0016 | still used descriptively in clues, conjectures and Section 5, including the upgrade test | **fixed in 5.8.1 where I had written it myself**: the narrowed upgrade test of Section 5 now says replication competence. Older uses in clues and conjectures are descriptive and stay |
| *Acquisition*, *competence* | D-0016, D-0017, D-0021 | Section 27, the companion, W25 | consistent where checked: acquisition of competence is never called an origin after D-0021 |
| *Origin* | the test of Section 4.3 | used throughout | not reviewed; too frequent for a pattern search to settle |

## What cannot be closed from this machine, as of version 5.8.1

Each needs hands, access or the author, and each has its attempts recorded where it lives.

| Item | What was tried | What would close it |
| --- | --- | --- |
| Clue 10.1, Diener 2016 | PMC (browser check); publisher (login) | the PDF obtained by hand |
| Clue 9.1, depth, worm and specimen count | publisher abstract read; article closed | the article through a subscription |
| Clue 6.5, Nyerges 2023; clue 10.1, Gago 2009 | PubMed (cookies); Europe PMC and publisher (403) | a browser |
| `obeliskhotspring2026`, under clue 3.3 and record P1 | publisher (login) | a browser |
| Register R4, DmlaVdlRNA1 | web search; NCBI all-database search, zero records | the paper the record was first written from, which was never recorded |
| Register R5, CCAV | lead read in full; acronym absent | the original use of the acronym |
| Register R3 | nothing: the record gives no name to search by | where the 165-nt figure came from |
| FM-006, traces with 49 and 63 readings; the meaning of 30 in panel 6B | paper's Methods and Figure 6 caption read | the authors |
| The abstract and the fourteen lines by step of the axis | not attempted | the author's choice of claim (Q-029) |
| The field name `stage` against Section 27's Stages | recorded | a mechanical rename, if wanted |
| The term *origin* under D-0027 | not reviewed | a reading of the manuscript, not a search |

## After version 5.9: what is settled, and the residue

**Settled in this version.**

- Clues 10.1, 9.1 and 6.5 now say in their own observation which words are unverified. Nothing in them is asserted beyond what was read.
- Register records R3, R4 and R5 each carry `uncited_because`, and the validator refuses a record that cites nothing without it. Every one of the 21 records now either names a source or says why it cannot.
- FM-006: the 30 in panel 6B is the length of the run, so those three values are right-censored. FM-Q20's step is checked; what remains of it is the question itself.
- The term *origin* was searched for a second definition outside the test of Section 4.3 and none was found. Section 4.3 discusses the effect of its fourth part one paragraph before introducing it, which is an order of presentation and not a second definition.
- The narrative question is decided under the author's general approval: the fourteen lines remain the spine, the axis is Supplement K, and the abstract gains one paragraph saying what the index shows. The abstract is not reorganised by step.

**Residue, which needs a person with a browser or a subscription, and changes nothing that is asserted today:** reading Diener 2016, Yamaguchi 2012, Nyerges 2023, Gago 2009 and the hot-spring Obelisk paper in full would either remove the three "unverified" marks or force a regrade; finding the papers behind R3, R4 and R5 would replace their `uncited_because`. Fifty-seven clues of weaker discriminating power still rest on sources with no reading level.

## After version 5.10: a route that works, and what it changed

The Europe PMC open API returns abstracts and open full texts where page fetches met browser checks and logins. It should be the first route tried from now on.

- **Clue 10.1 is confirmed** against the full text of Diener 2016, word for word, and the "unverified" mark of 5.9 is withdrawn.
- Clue 6.5 is checked against the full abstract; "all tested viruses" is not in it. Clue 9.1's depth, worm and count of one cell remain unverified: that article is not in Europe PMC as full text.
- The hot-spring Obelisk paper was reached and confirms the 3.817 quoted in register record P1.
- **64 sources under the weaker clues now have a reading level of abstract** (65 were matched; one, `legendre2018`, turned out on reading to be a later paper by the same group and was not adopted), retrieved and kept in `sources/abstracts/`. Their openings were read against the clues; details were not checked one by one, and that is what each annotation says. 19 entries were not found by title and 2 returned a record of the wrong year and were not adopted (ratcliff2012, vasas2015).
- **A discrepancy found on the way:** clue 1.6 says RNA chains of 100 to 200 nucleotides; the abstract of its source says they average 100 to 300. Marked in the clue, not corrected.

## A lead from the author, recorded 1 December 2026; a question since version 5.11 (Q-034)

*Prokaryotes and eukaryotes may be two different rungs of evolution.* Not entered as a conjecture in this pass, under the rule that a new record waits while work named earlier stands open. What the records already hold that bears on it: Section 1.4's third meaning of *new*, "several partners form one reproducing organisation", which is what the origin of the eukaryotic cell is on the standard account; the atlas's case 19 (Lokiarchaeum, "innovation within old lineage") and control cases of obligate partnership (TM7x, Nanoarchaeum); clue 9.1 (Parakaryon); and clue 8.3, organelles arising a second time. What would have to be decided before it becomes a conjecture: whether a rung means a step on the ladder of Section 3 (limits on heredity), in which case both kinds of cell sit on the same top rung, or a step of integration, in which case it is a transition inside one lineage and reaches the third meaning, not the fourth.

## Stopped part-way in version 5.11: found, and not yet entered in the records

A second pass on 1 December 2026 was interrupted by the model's safeguards before its results were written. They are recorded here as leads, at the level they were seen, and none is in `references.bib` or in a record yet.

- **Register R4.** A full-text search of Europe PMC for the exact name `DmlaVdlRNA1` returns one paper: *Expanded virome analysis of metatranscriptomes from grapevine downy mildew lesions reveals novel viral segments, novel viruses and viroid-like RNAs*, Virus Research 2026, doi 10.1016/j.virusres.2026.199780. Not read. It would replace the record's `uncited_because`.
- **Register R5.** A full-text search for `"CCAV" AND viroid` returns *Discovery of a novel viroid-like circular RNA in colorectal cancer* (doi 10.1002/cac2.12626), the paper already recorded as a lead. That the acronym occurs in its full text supports the identification. Not read.
- **`legendre2018`.** My rejection of its abstract in version 5.10 was probably wrong: the entry's own title is the paper Europe PMC returned, and the entry's year field looks a year early. To be checked and reversed.
- **Relaxed title searches** found records for `ghafari2021`, `sage2011` and `ratcliff2012`; `barrick2023` matched a different paper on the same experiment. Not adopted yet.
- **Clue 9.1.** An encyclopedia entry, a secondary source, gives the sample as taken from the bristle of a scale worm at about 1,240 m and says the species is known from a single specimen. Not entered.
- **Numbers.** Of 22 clues that quote numbers and whose sources' abstracts are held, 15 quote at least one number that is not in the abstract. That is expected of abstracts and shows nothing by itself; clue 1.6 is the one confirmed discrepancy. The list is in the scratch output of that pass and was not saved to the repository.

## The build framework, reviewed in version 5.13

Asked by the author: is the framework that compiles the paper complete and consistent. One defect was found and fixed, and four limits are recorded.

**Fixed.** The `build` check claimed that the committed build is what the sources produce, and it reran only two of the five generators. A stale `build/BRIEF.md`, `build/references.md`, `build/paper.html` or figure passed. It now reruns all five and compares every generated file; three negative cases alter an output directly and watch the check fire.

**Limits, not repaired.**

- **The commit gate exists only as a Claude Code hook.** `.git/hooks/` has no pre-commit, so a commit made from a plain terminal is not checked. `tools/hooks/pre_commit_check.py` supports that path; installing it is a local choice for the author.
- **`tools/assemble.py`, `tools/compile.py`, `tools/questions.py` and `tools/refs.py` have no tests of their own.** They are covered indirectly: the assembler counts rendered rows against records and refuses an unrendered marker, and the build check now catches any output that differs. A renderer that produced a wrong table consistently would not be caught.
- **Counts in prose are bound only for clues, conjectures and the register** (`manuscript/EXPECT.json`). Sentences that quote other counts, such as the paragraph on the index of objects in the abstract and the closing paragraph of Supplement K, are typed and can drift from the entries.
- **`tools/compile.py` reads three things by their English wording**: the version line, the headings of Supplement H and the words "not yet" in the audit index. A change of wording there breaks the brief silently.

## The four limits of the build framework, repaired in version 5.14

- **The commit gate outside Claude Code.** `python tools/hooks/install.py` installs it as a git pre-commit hook and `--status` reports it. Installed in this checkout. A fresh clone still needs the one command, because git does not version hooks; `CLAUDE.md` says so.
- **Tests for the generators.** `python tools/test_generators.py` reads every rendered table back and compares it with the fields of the records by an independent path, and breaks one renderer in memory to confirm the comparison notices. It covers the tables of clues, conjectures, register, objects, novelty, provenance and handover, the open-questions file, the rendered bibliography and the computed lines of the brief. **Not covered:** the prose cells of the tables, which are copied text, and the HTML page.
- **Counts in prose.** The paragraph of Supplement K that counts candidates beyond formation is bound in `manuscript/EXPECT.json` to three numbers computed from the entries. The abstract's paragraph on the index carries no number. Other sentences with numbers, in the history and in decisions, are dated statements and are not bound.
- **The brief's compiler.** `tools/compile.py` now stops with a message when the version line, the history rows or the audit table cannot be read, where it used to write "unknown" and carry on.

## The author's answers of 1 December 2026, entered in version 5.15

Four thoughts given in conversation after the top-down summary. Each is in a record now.

- **That species today may come from different lineages, and that the forming of genes may be common.** The first half is contradicted by what the records already hold and Q-035 says why; the second half is a real lead and is Q-035, proposed.
- **What to do first: left to this project.** The one measurement that can be run from here is Q-001 in a narrowed form. Its event, its denominator and a dated prediction are written in Q-001 before any table is opened.
- **The gels: whether related kinds exist, whether the links between not-yet-life and life can be joined, and what a gel's successor would be today.** Q-036, proposed, with the table of counterparts drawn from the index of objects and the place where the chain breaks.
- **Prokaryotes and eukaryotes as two separate beings, or more such cases.** The answer to Q-034's first step: the integration reading, generalised.

Not decided by these answers: which claim the paper makes (Q-029).

## The first measurement from public data (version 5.16)

Q-001 in its narrowed form is run: `python analysis/obelisk_appearance.py`. ~~Four appearances of one named element against calibrated prior negatives in 69.2 donor-years, two of them first detections; four losses.~~ ~~**Corrected in version 5.17:** three appearances in 69.0 donor-years, two of them first detections; three losses. One of the survey's zeros holds reads in the survey's own variant file.~~ ~~**Corrected again in version 5.18:** two appearances in 68.9 donor-years, one of them a first detection; three losses. Two of the three zeros examined so far held reads.~~ **Corrected again in version 5.20:** one appearance in 68.6 donor-years, written as a bound of at most 0.081 per donor-year at 95 percent; two losses. Three of the six zeros examined held reads. The prediction written beforehand failed in its main part (the public data could answer), and two defects of the definition are recorded in Q-001.

What it leaves open, in order of what would change the reading most:

- ~~**[work] Count the reads in the runs themselves.** The survey's per-donor summary does not confirm that a 0 in its per-sample table is zero reads, and both first detections rest on that. Four runs settle it, two earlier negatives and two positives as the control; the test and a dated prediction are in Q-001, written before any read file is opened.~~ **Done in version 5.18:** one of the two earlier samples holds two fragments, so one first detection fell and the count is two appearances.
- ~~**[work] Count the reads in three more runs**, SRR5949284, SRR5949586 and SRR5950377, on which the one return and the three losses rest. About 1.6 GB. The prediction is in Q-001, dated before those files are opened.~~ **Done in version 5.20:** 2.70 GB, not 1.6. The prediction held; the return and one loss fell.
- **[work] The other nine zeros of the table, and a sample of the 97 donors reported as without the element.** Two of the three zeros examined so far held reads, so *never positive* means never above a level the table does not state. A count of reads in a random sample of those donors' runs would say how far the denominator can be trusted.
- **[work] The sequencing batches** of the two single-sample first detections, to test the stray-read explanation. Not in either input; the cohort's own metadata may carry them.
- **[work] The other elements and cohorts.** The deposit names eight more longitudinal BioProjects and gives content by sample only for this one. The same script would run on any table of the same shape.
- **[laboratory] A measured detection floor**, Q-001's standing step.
- **[work] Whether the survey searched all 762 runs.** The denominator rests on its statement that seven donors yielded reads; four runs of those donors are missing from its table, so the table is not a complete list of what was searched. The files that would answer it are named in the deposit's small archive and are empty there, 5,867 placeholders of zero bytes; the full copies are inside an archive of 216 GB. **[decide]** Asking the depositor for the list of runs searched and the depth by run is the author's part: the options are to ask, to fetch the 216 GB, or to leave the denominator resting on the survey's sentence.

## Left open by the outside review of version 5.18 (version 5.21)

The review is `sources/audit/review-2026-12-01-v5.18.md`; `sources/audit/README.md` says point by point what was acted on. These were not, and each says why.

- **[work] 27 bibliography entries have no title, and 50 no reading level.** The review names the ones that carry weight: `hsvd2009`, `gholamalipour2018`, `zetabetaviroid2026`, `hdvwithinhost2016`, `miuvig2019`, `quantmeta2025`, `occupancyfalsepositives2013`, `altmann1994`, `elena2001`, `chao1994`, `karl1989`. A title is not invented; each needs its source found. **Titles, version 5.27:** 21 added from the record Europe PMC holds for each entry's DOI, and `altmann1994` in version 5.25; five remain without one, `chao1994`, `jenkins2000`, `karl1989`, `matsubara2022` and `ivan2026`, none with a DOI that Europe PMC holds. The reading levels are not touched by this.
- **[work] `legendre2018`.** The review gives the paper under that key as 2019, Frontiers in Microbiology 10:430, and says a separate 2018 paper of the same group exists which clue 4.9 runs together with it. Not edited in this pass: it is among the items of the section *Stopped part-way in version 5.11*, and stays there with this confirmation.
- **[work] Two works cited in Supplement K are not in the bibliography**: Tena-Solsona and colleagues 2018 (ENT-050) and Chen and colleagues 2026 (ENT-049). D-0023 says one bibliography.
- **[work] `rnatemplated2025` has no authors or volume.** The review gives Galls and Fire, RNA 31(5), 663 to 678, May 2025. Secondary until read off the paper.
- **[work] Clues 3.3, 12.2 and 3.4 name a journal and a year as their source** where the entry they cite has authors.
- **[work] The level of a register record is written twice**, in a field and in the prose of its row, and R2 is the fourth record on which the two parted. The review asks for a generator in which they cannot. Its own pass.
- **[work] Check the review's reading of `rnatemplated2025`** on the 1973 and 2001 products against our copy; entered in Q-021 and Q-027 as unchecked.

## Left open by the assessment of seven claims (version 5.23)

The assessment is `sources/audit/assessment-2026-12-01-seven-claims.md`, and `sources/audit/README.md` sorts it point by point and says where each point went. The author asked for the gaps in research and in knowledge whose closing would establish the seven claims, and then for all of them to be added. Most were already questions here (`python life.py work`, Section 24). The six that were not are steps on Q-033, Q-036, Q-009, Q-006 and Q-031 from version 5.23, Q-005 gained a step and a caveat, and the eleven sources are in the bibliography, read as abstracts.

No gap establishes a claim. A measurement that was never made counts for neither side; a step says where a measurement could.

These are left:

- ~~[blocked] The full text behind clue 11.6. The clue says buried microbes *divide once in tens to hundreds of years* and Section 3.5 gives *generation times of tens to hundreds of years*; the abstract of `starnawski2017` holds no interval. Both are marked in version 5.23 and neither is struck, because the figure is not shown wrong, only not shown. Seven routes to the full text failed from this machine and are recorded in the entry; a browser session reaches PMC5358386. To be read for where the figure comes from, and whether the time in it is an observed division or a turnover inferred through a model, as `lomstein2012` gives for the same kind of sediment. Then the clue's certainty A is to be looked at again.~~ **Resolved on the sampling-phase branch.** See the corrected manuscript section and its source comparison.
- **[work] The slowest copying a setting allows, computed.** Q-033 states the relation in version 5.23 and nothing computes it. It belongs in `analysis/exposure.py` beside the sampling-phase calculation, with its row in `analysis/README.md`.
- **[work] The figures the assessment gives that its sources' abstracts do not hold**: for `imachi2020` the twelve years, the lag phases of 30 to 60 days and the doubling times of 14 to 25 days; for `kashyap2026` the 354 days and the cells labelled late. Both papers are in PMC and were not opened in full.
- **[work] The first proposal for telling three kinds of slowness apart** (Q-036) is this project's own, made in version 5.23, and has had no literature pass.
- **[work] ENT-029 names its organism from the atlas alone.** `imachi2020` is the paper that isolated it and is now in the bibliography; the entry of the index does not cite it.
- **[work] The reply to the criticism of the formal test** (`theobald2011`) is marked in Sections 2.5 and 10.3 from its abstract. Whether the later criticism of `deoliveiramartins2014` and `deoliveiramartins2016` leaves anything of the reply standing has not been read for.

## Left open by the marking of version 5.24 (D-0032)

Every clue now says how its statement stands against what was read of its source; `python life.py statements` prints the list and Section 19.2b renders it. The marking corrected nothing, by its own rule. This is what it leaves, in the order of what it costs the argument.

**Corrections owed, each in a pass of its own.**

- **[work] Clue 6.6, one of the nine that discriminate, is not in its source's abstract.** `bowers2017` presents two standards for reporting genomes; that pipelines reject assemblies without marker genes and set aside unmatched sequences is not there. The clue gives its source as *method property; Bowers et al. 2017*. Either the full text holds it, or the clue rests on the method alone and should say so and cite nothing for it.
- ~~**[work] Clue 11.5 says the largest RNA genome known is 41.1 kb, and the abstract of its own source reports one of 64 kb.**~~ **Done in version 5.26**, in the clue and in Section 3.4.
- ~~**[work] Clue 6.3 gives 161,979 species where the abstract held gives 180,571.**~~ **Resolved in version 5.26 the other way: the clue was right.** The abstract held was the preprint's, because the entry recorded the preprint's title and DOI; the paper in Cell gives 161,979. Left: the clue's second half, that most were already in public databases, is not in the abstract.
- ~~**[work] Clue 8.8 says a finch lineage was isolated in two generations; the abstract says three.**~~ **Done in version 5.26.** Left: 1995 is not in the abstract of `gutekunst2018`.
- ~~**[work] Clue 1.6: 100 to 200 nucleotides against the abstract's 100 to 300.**~~ **Done in version 5.26**, eleven versions after it was found.
- ~~**[work] Other entries may join two publications in one, as `hou2024` did** (version 5.26): a title and DOI of one, a journal and pages of another. Nothing checks it.~~ **Tested in version 5.27**, for the 158 DOIs of 159 entries: Europe PMC holds 151, and for every one of them the journal and the year agree with the entry. No second entry joins two publications as far as that shows. It could not have shown `hou2024` itself, whose title and DOI were both the preprint's. What it found instead is in the revision history: five titles that are not the paper's. The test is a script run once and not a check; nothing stops the next entry from being written the same way.
- **[work] Clues 4.2 and 12.3 assert what the abstract of their source does not contain.** 4.2: that the replication genes defining viral realms have no counterparts in cells (`krupovic2019`). 12.3: the three properties of the map from sequence to shape, which rest on `schuster1994`, held at second hand, and not on `fontana1998`, which is the one read.

**Not yet compared.**

- **[work] Twelve clues were compared with nothing** (eleven from version 5.29, when 4.1 was compared with the virus species list of 2025): 1.2, 1.4, 2.3, 2.4, 2.6, ~~4.1,~~ 4.8, 5.1, 5.6, 5.7, 8.1 and 9.2. For ten the source carries no reading level and no identifier to retrieve it by; 5.7 cites two entries read as abstracts of which no text is held; 9.2 cites nothing by its nature. Twenty-three cited entries carry neither a DOI nor a PMID, and finding those is the first step.
- **[work] Thirty-five clues are found in part.** Each says under `Against the source` which figure or detail is missing. Most are figures an abstract would not carry and a full text would; the list is the reading list.
- ~~**[work] Two abstracts are held under a key whose entry has not adopted them**~~ **Settled in version 5.78.**: `legendre2018` (a paper of 2019) and `ratcliff2012` (a paper of 2024). Clues 4.9 and 8.4 are marked in part for that reason.

**The rule is general and only the clues carry it.**

- ~~**[work] Register records.** Twenty-one records, each with signatures and a level stated from sources; three name no source. No field says whether a record's own sentences were found in what was read.~~ **Done in version 5.33**: see the section at the end of this file.
- ~~**[work] The index of objects.** A placement on the axis rests on *a statement of its source written in the entry*; whether that statement is the source's or the entry's is not marked.~~ **Done in version 5.34**: see the section at the end of this file.
- ~~**[work] Figures in the manuscript's own sentences.** Section 25.2 quotes supply and loss values taken from the audit of version 2.6; Section 9.1 builds a ceiling on three half-lives that Q-033 records as *held from an audit*; Section 3.5 and clue 11.6 were the case that started this.~~ **Done for those three sections in version 5.35**: see the section at the end of this file.
- **[work] Conjectures and questions** quote figures too, and Q-032 already says of two of its own that they are at second hand.

**About the marking itself.**

- **[work] The comparison is one reader's, made once.** The quotations are checked by the script that wrote them against the texts held; the judgement of *found* against *found in part* is not checked by anything. A second reading of the 27 found is the cheap test of it.
- **[decide] Whether a mark should move a grade.** Certainty A means *undisputed in the literature*, and two of the four clues that differ from their source carry it. Three options: leave grades to the correction of each clue, which is what this version does and costs nothing now; cap certainty at B for any clue not `found`, which is mechanical and would regrade many clues on the strength of an abstract alone; or add nothing to the grade and show the mark beside it, which is what the tables now do.

## Left open by the first pass of Q-027 and the reading for Q-016 (version 5.25)

After the author asked for the strongest reasoning the records allow, with errors of classification and incomplete studies assumed wherever they could favour the hypothesis, and then to go on: the one such assumption that could be tested from here was tested. It held for a first step and not for an origin. Q-027 and Q-016 hold what was found; this is what was not done.

- **[work] The count of extensions in living cells, repeated.** `rnatemplated2025` gives about 1 in 100,000 reads in wild-type E. coli from public data, PRJNA640168, as a preliminary analysis with no control named for extensions made in library preparation. It is the first measurement within reach of the companion's claim that needs neither a bench nor access: the same count with that control, and on public data from cells lacking the Gre factors if any exist. A prediction is to be written in Q-016 before any read is counted.
- **[work] The concentration of nucleotides is unstated where the argument needs it.** The reactions of `rnatemplated2025` ran at 1 and at 4 mM nucleotides. The highest concentration of free ATP outside cells that this project holds is 0.48 micromolar, in a granular biofilm, and in sea water it is picomolar (Section 25.2). Whether a polymerase extends anything at those concentrations is not in the records, and the claim that debris outside cells is where S2 happens rests on it. To be said in Section 25.2 and in Q-009, with a source for what concentration the enzyme needs.
- **[access] The full texts of `altmann1994` and `johnson1994`.** Their abstracts report addition at the 3' end and do not say whether a template was followed; `rnatemplated2025` says that was not excluded. Whether either paper tested it is in its text, and neither was opened.
- **[work] The reports this pass could not find by its method.** A reference list holds what a review would cite. The search under the enzymologists' own words ran on 1 December 2026 and its answers were read by title only, eight to a query; Q-027 records them. Two candidates are unread (PMID 23541653 and PMID 30224735), and the literature on double-stranded RNA as an impurity of messenger RNA synthesis, 26 papers under one phrase, has not been read for whether any product is copied again. The search also gives `gholamalipour2018` the title and PMID its entry lacks.
- **[work] The strongest case the records allow is written nowhere in the repository.** It was given to the author in conversation on 1 December 2026, in five steps with the mark of each, with the three places where assuming error helps and the four where it does not. Whether it belongs in the paper, beside Section 24, is the author's.
- **[work] A PMID for the source of clue 2.3 turned up in the search for Q-027**: 41678588, a polymerase ribozyme that makes itself and its complement (Science, 2026). `gianni2026` carries no identifier and clue 2.3 is marked not compared. To be checked against the entry, and the clue then compared with the abstract.

## Left open by the construct of version 5.30 (Q-039 to Q-045)

The author asked on 1 December 2026 to extend the thesis as a construct of about twenty questions in branches. It is built, and Q-039 holds the map of all twenty. Seven are new; the other thirteen were already here. Nothing was measured in this version, and these are what the construct leaves.

- **[work] Q-042 first, because it can take two links away.** The convergence threshold has a floor computable from published selections alone, without a bench: for every selection that recovered a known structure from a random pool, the length, the pool size and whether another selection recovered the same structure. If the floor is well below 400 nucleotides, the first two links of the construct fail for every object this paper holds, and Sections 15.2, 15.3 and 16.5 all weaken.
- **[work] Q-043 is a report the script of Q-037 does not print.** It already follows every species between lists and counts unassignments per rank; the unplaced count per release, and the fate of each unplaced species, need no new input.
- **[work] Section 15.2's table of where convergence stops carries no source per row.** It is this paper's own judgement and does not say so. Q-040 names it; until then the table should be marked.
- **[decide] Whether the construct belongs in the paper.** Section 24 lists what would harden the hypothesis in seven kinds and does not state the conjunction. Putting Q-039's four links in Section 24.7, beside the two questions that would do most, is an editorial choice and the author's.
- **[work] Q-045 has a first pass available from the records alone**: the seven closed candidates are in Supplement D.5 and Section 19.2, and what closed each is recorded. The length each sequence-based closure rested on is the one figure that needs the sources.
- **[work] Seven questions were added and no clue, record or conjecture.** If any of these questions is answered in a way that bears on the hypothesis, the conjecture it supports or withdraws is W6, W7, W15, W17 or W21, and none of those was touched. Whether the construct needs a conjecture of its own, for the conjunction itself, is not decided.


## Stage one of the plan of version 5.31: the corrections owed, and what they left

The plan of 1 December 2026 put the corrections first, by this project's own rule that a pass which finds a gap does not fill it and that corrections come before additions. All five are made. What they left:

- ~~**[work] Clue 6.6, one of the nine that discriminate, is not in its source's abstract.**~~ **Done in version 5.31** from the full text, which the source makes open. The clue is corrected and regraded C2 to C1.
- ~~**[work] Clue 6.3's second half** — that most species were already in public databases.~~ **Done in version 5.31**: struck, and the paper's own framing put in its place.
- ~~**[work] Clue 8.8: 1995 is not in the abstract of `gutekunst2018`.~~** **Marked in version 5.31** where it stands. The paper is closed to this machine, so the date stays unsourced.
- ~~**[work] Clues 4.2 and 12.3 assert what their sources' abstracts do not contain.**~~ **Settled in version 5.31, and one of the two the other way:** 12.3 was right and our mark was wrong, because `schuster1994` had no identifier; 4.2 is narrowed to what its source states.

Left open by it:

- **[blocked] The full text of `krupovic2019`** (closed to this machine). Clue 4.2 now states the scenario the abstract gives. Whether the paper's text also reports a search that found no cellular counterpart to the replication genes is unknown, and that is the stronger claim the clue used to make.
- **[blocked] The date of 1995 in clue 8.8** and the 140 years of its polyploid plants: `gutekunst2018` is closed and `vallejomarin2015` carries no identifier at all.
- **[work] Twenty-two of the thirty-five clues that quote a figure quote at least one that is in no text held.** The list is `analysis/clue-numbers/results.txt`, saved this time. Four of the twenty-two are false positives of a kind the pass cannot avoid, because a source read in full is not held here as a file: 3.3, 3.4, 6.2 and 6.6. The remaining eighteen are the reading list, and most of them need a full text.
- **[work] The pass sees only `What was observed`.** A figure stated in a clue's `Grade` or `Against the source` section is not scanned, and neither is a figure in a register record, a conjecture or a question. Widening it is cheap and was not done here.
- **[decide] Whether a figure this paper computed itself should be marked as such in the clue.** The pass counts such figures as missing, which is correct and unhelpful: clue 10.1's thousand rounds of copying and clue 5.6's one droplet in 20,000 are this paper's own arithmetic and say so in prose, which nothing parses. A field would make them countable; it is the same choice as the one D-0032 took for statements.

## Stage two of the plan of version 5.31: the silent loss, and what it leaves

The records that were dropped are rendered, and the validator refuses a heading nothing reads. What it leaves:

- **[decide] Whether the decisions become a supplement of their own, as the questions now are.** Ninety-seven headings, 55 KB, of decisions, threads and entities are rendered by nothing: `atoms.SECTIONS` declares it, which makes the gap visible and does not close it. The decisions are the part that matters, because a reformulation of the hypothesis is a decision and the paper cites them by number without reproducing them. Three options. A Supplement M that renders every decision whole, as L does for questions, at about 55 KB. Leave them where they are and say in the paper that decisions are read in the repository. Or render only the Decision and Consequence sections. The first is consistent with what was done for the questions and the plan does not include it.
- **[work] Entries of Section 22 now repeat what Supplement L holds.** Both give the opening and the three sections, so the same sentences stand twice in the paper, once in each. That is by design and costs about 30 KB; if the paper's length matters more than the entry being self-contained, Section 22 could give the first paragraph only.
- **[work] The question index gives an opening only where a question has no `Where it stands`.** Fourteen of the seventeen newer questions now show one. A fuller index is possible and would not be an index.
- **[work] `to_html` has no case for a fenced block, a blockquote or an image inside a record body.** None exists today. The first one written into a question record will print its markup, and Supplement L now carries every body.
- **[work] The print of the reading edition and the history were not looked at**, only the main text and the supplements. Their layout does not change with this pass beyond page counts.


## Stage three, part one, of the plan of version 5.31: the register carries the mark (version 5.33)

Every one of the 21 records says how its level and its signatures stand against what was read of its source: 5 found, 11 found in part, 1 differs, 1 not found, 3 not compared. `python life.py statements record` lists them and Supplement D.9 renders them. The marking corrected nothing, by its own rule. What it leaves:

- **[work] Record P2: the source reports replication in fungi and the record says no replicative host is demonstrated.** Marked `differs`. A correction owed, in its own pass. It needs the full text of `forgia2023`, which is closed to this machine, to see whether replication is shown for every group the record covers; if it is, HU goes, and a record without HU has one fewer reason to be in this register.
- **[work] Record R1 rests on a review that holds neither its size nor its level.** Marked `not found`. The primary source of the 250 to 400 nucleotides and of replication, which is the founding literature of viroids, needs to be found and cited, or the record says that its size and level are textbook knowledge held without a source in this repository.
- **[work] Record R2's size.** 150 to 700 bp is not the figure of the abstract, which gives 1.3 to 1.7 kb for the element; which of the two the record means is not said. `cervera2016` is open access and its full text would settle it.
- **[work] Record M2's second source, `salehiashtiani2006`, has no abstract at Europe PMC under its title.** The record is marked on `webb2009` alone, and the entry has no identifier. Search by journal and year.
- **[work] The signatures are the register's own reading.** NC, NH, HU, MI, NP, OR, RC and HF are criteria written in this repository, and a source states a size or a finding, not a signature. For that reason *found* is rare for a record whose signatures matter, and a record can be found in full on its size and level and still not have its signatures compared with anything. A second comparison, of each signature against the literature that would state it, is a different pass and is not planned.
- **[work] Eleven records are found in part, each for what its abstract lacks, and for five of them the full text is open and was not read in this pass.** Europe PMC reports `cervera2016`, `lezzhov2022` and `lezzhov2025` (R2) and `roth2014` and `weinberg2015` (M3) as open access. Those are the cheapest records to move from *found in part* to *found* or to *differs*: the size of R2, the twister ribozymes' homology-free discovery for M3.
- **[work] Record L3 is compared with a passage that an entry's annotation quotes from a full text read in version 3.9.** The full text is not held as a file, so the check of the quotation is against the annotation and not against the paper. The file is the first thing to hold if the paper is reachable.
- **[work] The `Note` of 18 register records and of conjecture W21 is rendered by nothing.** 7,741 characters of the sources of an assignment and the queries that failed to find one. Declared in `atoms.SECTIONS` as NOWHERE, as the decisions are, and unlike them it can be rendered cheaply: a note below each record in Supplement D. `[decide]` together with the decisions.
- **[work] Stages 3b and 3c** of the plan stand: the index of objects (52 entries; rule: a placement is *unassessed* exactly when the entry is *not compared*) and the figures in the paper's own sentences (a parsable file, `<!-- figures -->`, a check that each number's text occurs in the section it names).


## Stage three, part two, of the plan of version 5.31: the index of objects carries the mark (version 5.34)

Every one of the 52 entries says whether the statement written in it is in the source it names: 26 found, 8 found in part, 18 not compared. `python life.py statements entity` lists them and Supplement K.1 renders them. The marking corrected nothing, by its own rule. What it leaves:

- **[work] Eight entries are found in part, each a correction owed in a pass of its own.** ENT-002 attaches "remain unresolved" to a list the atlas does not give it; ENT-028 stops a quotation before "absent extraordinary additional evidence of an independent origin" and closes it with a full stop; ENT-029 says *reported* where the atlas says *estimated*; ENT-038 writes a symbol as words inside quotation marks; ENT-046 gives its own translation as a quotation; ENT-045, ENT-047 and ENT-048 describe a setting or a model in words the track does not use. Each is a sentence of an entry. The most consequential is ENT-028, because it is the only one that changes how firm a control is.
- **[work] The entries rest on the atlas and the track, and neither is a primary source.** `found` means the atlas says it. The atlas names primary sources by title for each case; an entry's statement has not been compared with any of them, and the atlas's own README says nothing in it is entered as evidence. Comparing an entry with its primary source would be a different and larger pass, and for the 12 entries at lineage it is the one that matters, because an entry placed at lineage says that no independent origin is shown for an organism whose ancestry the atlas asserts.
- **[work] Four entries give the atlas's downgrade criterion as its verdict** (ENT-025, ENT-027, ENT-028, ENT-029). A downgrade criterion is a condition, *if this holds, retire the case*, and the entry states it as a finding. The words are the atlas's and the entries are marked by whether they are; the difference between a condition and a finding is not a mark.
- **[work] The track is partly in Polish.** The entries that name the track (ENT-041 to ENT-052) were compared with the English version of its candidate register, and ENT-046 also with the Polish original. The English version links the Polish file as its original, so the two are not independent.
- **[work] Stage 3c, the figures in the paper's own sentences,** stands: a parsable file, a marker `<!-- figures -->`, a check that each number's text occurs in the section it names.


## Stage three, part three, of the plan of version 5.31: the numbers in the paper's own sentences (version 5.35)

`manuscript/NUMBERS.json` lists 18 numbers in Sections 3.5, 9.1 and 25.2: 11 found, 5 found in part, 1 differs, 1 not found. Section 19.2c renders it and the validator checks that each number stands in the section it names. The marking corrected nothing, by its own rule. What it leaves, in the order of what it costs the argument:

- ~~[work] Section 9.1's ceiling extrapolates from one day to seven (N-15). Each half-life comes from a ratio of concentrations after 24 hours, and the table of survival over seven days takes a single exponential to seven times the time measured. Whether RNA of that kind decays exponentially beyond the first day is not in the source. The ceiling is the section's strongest sentence, that for a transient product the published searches could not have worked, and it needs either a decay curve over days or a statement that the shortfall is a bound under one assumption. Q-033 records that the three figures are held from an audit and sets out the same table over 1 hour to 30 days; it does not record that the half-lives are one-day ratios or that a single exponential is assumed. A correction owed, in its own pass.~~ **Resolved on the sampling-phase branch.** See the corrected manuscript section and its source comparison.
- ~~[work] Section 25.2 says the treatments were natural water and a tenth of it (N-12). They were 50% and 1%, with *E. coli* ribosomes added, over 24 hours. The paragraph goes on to call it "the *C* side of the curve, measured". A correction owed, in its own pass, and it touches Q-009 and Q-033, which repeat "natural, diluted and artificial".~~ **Resolved on the sampling-phase branch.** See the corrected manuscript section and its source comparison.
- **[work] Three figures in the same paragraph are not measurements of what the paragraph says (N-01, N-03, N-04).** The 138 and 57 pM are the audit's division; the reactor's 0.48 µM is not a natural biofilm; the tens of picomolar are adenosine's. The paragraph opens "The factors now have measured values, for the first time in this paper".
- ~~[work] Section 3.5 states an interval its source does not give (N-16). The note that says so has stood beside it since version 5.23, and the sentence has not been brought to what the abstract says.~~ **Resolved on the sampling-phase branch.** See the corrected manuscript section and its source comparison.
- **[work] Ten of the 18 rest on the audit's reading of a source this repository does not hold (N-01 to N-05, N-07 to N-10, N-13).** Their DOIs are in `sources/audit/results_1.md`; those open access can be read the way Endo et al. 2025 was in this pass, and each of those would move from *found* by the audit's word to found or not in the text. One of them, N-05, the audit read as a search extract of the authors' table and not as the paper.
- **[work] The list covers three sections and says so.** Section 4.2's rates, Section 3.4's genome sizes, the figures of Section 9.1's table of required q and Section 16's numbers are not in it, and the check cannot say what is missing. The way to extend it is to add entries; the validator then holds each.
- **[work] The listing is one direction.** A number added to the prose and left out of the file is not caught, which Section 19.2c says. A check in the other direction would have to find every numeral in a section and decide which are quoted from a source and which are the paper's own, and that is not a rule a script holds.
- **[work] Conjectures and questions** quote figures too, and Q-032 already says of two of its own that they are at second hand. They are not in this list.


## Stage four of the plan of version 5.31: the programme, and the graph (version 5.36)

Q-046, Q-047 and Q-048 hold steps 2, 1 and 6; the graph of questions has no cycle and the validator refuses one. What it leaves:

- **[work] Step 2 is specified and not run (Q-046).** The comparison with the three RNAs of CMV-Fny needs a local alignment, and `analysis/satellite_comparison.py` is a global one; writing the local one is an afternoon's work in the standard library. The host screen needs the four assemblies, whose sizes were not measured, and a scan for 16-nucleotide words that Python can do for gigabases only slowly; the arithmetic is two orders of magnitude of patience, not a barrier. The comparison with the helper is the cheap half and is the first thing to run, in its own version, with the thresholds as written.
- **[blocked] The second instance of step 2, GSE63586,** stays blocked by the depositors' contradiction in the metadata, as before.
- **[work] Step 3 is held by arithmetic and by no measurement.** Supplement B has the error-load calculation; no question asks for the error rate of any class, the programme's step is to set genome length against the inverse of the rate and to measure it first for obelisks. Q-047 touches the rate only as a clock. A question for it would be a fifth for the programme, and Q-030 is the reason it is not added here: the record grows faster than it is tested.
- **[work] Step 5 is held in half.** Q-041 asks how hard anyone has looked for a code that does not derive from the standard one; nothing holds the other half, the size distribution of all known replicators against whether each proofreads or borrows a ribosome.
- **[work] Step 7 is held by nothing that runs it.** Q-037 and Q-043 ask about the catalogue and the unplaced, Q-019 about the pipeline; none screens the public metagenomes for coherent sequence without ribosomal, universal or viral hallmark genes, which is the step.
- **[work] Whether Q-001 waits on six questions.** Q-013, Q-018, Q-029 and Q-030 declare that they block it and Q-001's own file did not. Either their `blocks` are meant, and the central question sits last in the work order, or some of them mean *informs* and the word is wrong. Reading each of the four is the way to know.
- **[work] A `blocks` declared on one side and not the other is not reported.** The validator now reads both, which makes the omission harmless to the order and still invisible to a reader of the file.
- **[work] Q-047's worry about step 1 is a worry.** Figure 7's caption already demoted step 1 in prose; if the result is that few clades can be dated, the table of steps should say so, in its own pass.
- **[decide] Whether the hits of steps 1 and 2 are the ones the paper wants.** Step 1's is "younger than 100,000 years", which may be met by a rate alone; step 2's is a replicon with no precursor that replicated where the method would have found one, whose power is the limit of the threshold. Step 2 has been named since version 2.1, and neither hit has been reread against a number.


## Stage five, the first measurement: Q-043 (version 5.38)

Four predictions written in version 5.37 failed as worded and the answer is in Q-043 and in Section 21. What it leaves:

- **[work] The proposals behind the withdrawals of placement were not read.** 33 species at the realm in 2019, 106 at the order and 57 at the family in 2021, 56 at the family in 2024. The pair 2020 to 2021 follows only 63 percent of species, so part of that movement may be species the list renamed or replaced and not species that lost a family. Reading the proposals each list names is how a move out of a placement is told from an abolition.
- **[work] The movements are counted and not listed by species.** Q-043's third step stays open.
- **[work] The species with no realm are mostly satellites and the Baculoviridae.** What the Baculoviridae, the Polydnaviriformidae and the satellites have in common as a residue was not examined, and it is the part of the result that bears on Section 21.1's list of categories defined by absence.
- **[work] One catalogue, one domain.** The same count for other codes, if they publish a list, was not made.
- **[work] The unplaced set at the family went up 100-fold in one revision and Section 21.1 does not say so.** Section 21 now says it, with the cause not read.


## Stage five: the first passes of Q-044 and Q-045 (version 5.39)

Both were filled from the record alone and say what it lacks. What they leave:

- **[work] Read the five closing sources.** GFAJ-1, the fourth-domain claim from giant viruses, the fourth domain in metagenomes, the human origin of HDV and the HDV ribozyme: until each is held at some level that contains its closure, the base rate of Section 19.2 is a sentence per case. None has been looked for in this pass.
- **[work] The HDV ribozyme is the case where the length can matter.** Its closure rests on a structure of 70 to 90 nucleotides, from the size of register record M2 and not from the closing paper, and Q-042's floor decides whether that distinguishes descent from convergence.
- **[work] Identify the publication that gives 70,000 years for tuberculosis as an assumed age.** The abstract of `bos2014` states it as an estimate from modern genomes, and Q-044 asks for the assumed age *in circulation* and where it comes from.
- **[work] Direction of the lentivirus case.** If the dated-sample age is the biased one there, clue 10.5's reading of it is wrong in direction and the clue is to be corrected in its own pass.
- **[work] Section 19.2's base rate is not restated in the section.** It is restated in Q-045; the section stays as it is until a specific closure is shown to rest on evidence that cannot distinguish the two cases.


## Stage five: the second pass of Q-027 (version 5.40)

The two unread candidates are read and the impurity literature is scanned. What it leaves:

- **[work] Only four of the 26 abstracts of the impurity literature were read through,** the others scanned for *replicat* and *amplif*. A reading of the rest is a few hours and could change what is said of how often the byproduct is described as copied.
- **[work] The sizes of the byproducts are the measurement Q-027 and Q-016 both need.** The 2024 paper says they are largely unknown; the immuno-northern it describes would give a size distribution of the product that a hairpin could be copied from, in someone's laboratory.
- **[work] `sarcar2018` is open access and was read as an abstract.** Its full text would say whether the additions it calls editing follow the hairpin's own sequence, which is what separates it from the templated extension of the first group.
- **[work] The table of the first pass says ten reports in the text that follows it and the pass now says twelve.** The first pass is left as it was, and the second restates the count.


## Stage five: the first pass of Q-042 (version 5.41)

An absence in abstracts, with its queries, and a doubt about the form of the question. What it leaves:

- **[decide] Is Q-042's quantity a length or an abundance?** The question asks for the longest structure recoverable twice from independent random pools. The abstracts hold two motifs of similar size, the hammerhead and the HDV ribozyme, that are reached with very different ease, and one selection that measures the apparent abundance of a motif and finds it depends on the length of the random tract. If the quantity is an abundance per motif, the floor is a distribution and not a number, and Sections 15.2, 15.3 and 16.5, which the plan of version 5.31 named as depending on the threshold, would depend on a different variable. Options: keep the length and say that it is a ceiling on what is certain; replace it by an abundance with a per-motif estimate; or hold both and say which each is for. The cost of the second is a new question and a reformulation of a falsifier, which is a decision of its own.
- **[work] The full texts of the hammerhead and biotin papers** would give the lengths and the number of independent selections, and are the next step toward the floor. Whether either is open was not looked up.
- **[work] The search was six queries of one service, and the two papers of 2026 it returned were known by title only.** A search for the words that report independent recovery is biased against reports that use other words; searching by the activities, ligase, polymerase, aptamers for a named ligand, would reach more.
- **[work] A selection that recovers a known motif from a random pool is one trial, as Q-042 says, and the count of trials has not been made.** Eleven for one motif in one paper is more than any other count held here.


## Stage six: the first table of Q-039 (version 5.42)

The keystone has its first table and no complete row. What it leaves:

- **[work] The candidates of the index at formation or maintenance have not been tabled.** Ten entries stand at formation or maintenance (Supplement K); the same four links apply to each, and link 3, filed by form, is the one the atlas and the track say least about.
- **[work] Link 4 is the one that decides, and nothing fills it.** Q-044 is the question; its first pass found one pair of ages in the paper's record. A search by lineage for assumed and measured ages, beginning with the viroids, is the work.
- **[work] The cells of links 2 and 3 for most records say *none* because nothing was looked for, not because it was looked for and not found.** Each is an absence without queries and is marked so by the word.
- **[decide] Whether the keystone question stays blocked.** Q-039 declares six blockers; its first table was made without them, and four of the six have had a first pass (Q-042, Q-043, Q-044, Q-045). Whether it is to be re-blocked on Q-040 and Q-038 only, or left as it stands, is a decision about how the work order is read.
- **[work] If no row is complete, the consequence is to be stated in Sections 13, 15 and 21,** each of which argues one link alone (the last step of the question). It is not written here: the pass that finds a gap does not fill it, and the table is a first table.


## Stage seven: the instruments that kept a defect (version 5.43)

What it leaves:

- **[work] Twenty-one cited entries still have neither a DOI nor a PMID:** `aguerayarcas2024`, `barrick2023`, `ghafari2021`, `gianni2026`, `hume2019`, `ictv2026`, `johnson2003`, `katla2025`, `kiguchi2025`, `kretsch2025`, `lezzhov2025`, `ling2025`, `meng2025`, `sage2011`, `salehiashtiani2006`, `schaeffer2022`, `schopf2015`, `sherwoodlollar2021`, `vaitilingom2012`, `vallejomarin2015` and `vasas2010`. A title search found none; a search by author and journal, or the identifiers from a person with the papers, would. `ghafari2021` stands under clue 10.5, `schopf2015` under clue 10.7, `salehiashtiani2006` under register record M2, and for none can the statement be compared until its text is held.
- **[work] Nine DOIs are not in the snapshot** and the entries added after it are not either; the snapshot is taken again when enough are, and the check counts them in the meantime.
- **[work] The check compares year and title and nothing else.** It would not see an entry whose DOI points at the right title and the wrong journal or authors.
- **[work] The register generator.** The level is now checked against its own section, which is a check and not the generator the review asked for; the level is still written twice.
- **[work] `life new` and `life set`, mutation commands correct by construction, and tests for `assemble.py` of its own,** are not done; `tools/test_generators.py` compares the rendered tables with the records cell by cell and is what stands in for the second.


## Stage five: the helper half of step 2 (version 5.44)

What it leaves:

- **[work] The host half of Q-046 is not run.** The four tobacco assemblies are to be scanned for the 16-nucleotide words of the query; the sizes were not measured and Python does gigabases slowly, but the arithmetic is minutes to an hour. If it is run, Section 23.1 is extended with both halves.
- **[work] The short similarity of the satellite's ends to the helper's** was predicted to be expected and is not checked: nothing read here says it, and the threshold of 40 would not show it. A source on how satellites of CMV are recognised by the helper's replicase would turn the prediction into a statement.
- **[blocked] The second instance of step 2, GSE63586,** stays blocked by the depositors' contradiction in the metadata.


## The author's decisions, put together (version 5.45)

Twenty-two items marked `[decide]` stood in this file, filed over many versions, and most of them depend on one another; two pairs say the same thing, and one more is added from the figures item and the plan. They are put here once, as choices between options with their costs, in the order in which one settles another. **None was taken in version 5.45; items 1, 2 (kept as it stands), 21 and 23 were taken by the author in version 5.60, see the last section of this file.** Under each, what happens if it is left as it stands, because that is the state the repository is in now and it is not neutral.

### A. What the paper is about

Settle these first; the rest of the section depends on them.

1. **V10 or V12, new units of propagation or abiogenesis in the strong sense** (two items in section 1 of this file, Supplement F.2, D-0021, D-0023, Q-029). The two are separate hypotheses, not two strengths of one. The evidence base sits at the second and third meanings of *new* and no record reaches the fourth, while the title claims the fourth.
   - *Keep both and say which is which*: the present state; costs a paper whose title claims what its evidence does not reach.
   - *V12 as the claim*: the title, the abstract and the fourteen lines are reorganised by the step of the axis; costs the title's reach and gains a paper whose every sentence has a measurement near it.
   - *V10 as the claim, with the evidence base said to sit at levels two and three*: keeps the title; costs a paper that argues for what it has nothing toward.
   - Left as it stands: every reader has to decide for themselves, and the companion document carries the claim the records support.
2. **The title.** Section 26.3 records the alternative, *Is life still arising? A hypothesis and its case file*. Follows from 1. Left as it stands: the title asserts recurrence the paper states it has not shown.
3. **Does Line 11 assert incapacity or removal** (Q-033). Seven clues hang there and none separates the two. If removal dominates, H0b changes, and the ladder with the fifty-estimate error-load compilation explains something that needs no explaining. The first measurement is a loss rate for sediment, for which no figure exists. Left as it stands: the paper's central mechanism rests on a distinction it has not made.
4. **Do the ladder and H0b stay at all.** Section 16 already allows a reader to reject the ordering, Section 26.3 lists the ladder among the words to drop, and Figure 1 no longer draws it. *Keep*: Section 3 stays as it is; *drop*: Section 3 halves; *keep as one reading among two*: needs 3 decided first.
5. **Is the Y-Sat line (Section 18.4) in scope**, and **is a field observation** (Q-031) **in scope.** Both are separate projects: the first is specified down to the dataset, the second needs travel, equipment and a season and concerns boundaries and not heredity. Left as it stands: both are carried in the paper as work nobody here will do.
6. **Should the main text keep its memory of earlier versions.** Struck-through claims in place (Sections 4, 19 and the abstract) against one dated table with a clean text (Section 27's way). The first follows the rule that a wrong claim is never deleted and costs readability; the second keeps the record in one place and costs the rule's visibility. The reading edition already prints the second without touching the first.

### B. How evidence is graded

7. **Whether a mark moves a grade** (D-0032; section "Left open by the marking of version 5.24"). Certainty A means *undisputed in the literature*. Three options: *leave grades to the correction of each clue*, which costs nothing now and is the state; *cap certainty at B for any clue not found*, which is mechanical and regrades many clues on the strength of an abstract alone; or *show the mark beside the grade and add nothing to it*, which is what the tables now do. Left as it stands: the paper reports a grade and a mark that may disagree.
8. **Whether a figure this paper computed itself should be marked as such in the clue.** The pass counts such figures as missing, which is correct and unhelpful (clue 10.1's thousand rounds of copying, clue 5.6's one droplet). A fifth word for the statement, or a flag, or nothing. Left as it stands: a computed figure and an unsourced one look alike.
9. **An independent second grading of the register.** Recommended since version 1.7, never done. Needs a second person. Left as it stands: Figure 8 and every count derived from it are self-assessment.
10. **Whether the findings of `life orphans` are defects** (28 of 81 claims underpin no conjecture, 19 of 28 questions unblock nothing). Left as it stands: they are counted and not acted on.

### C. What the instruments should hold

11. **Should what was never done be a kind of record** (Q-030). Three alternatives with costs are tabulated in the question, which states honestly that the remedy may not be worth its cost. The 81 clues also carry no falsifier and the twelve open threads record nothing about what would end them. Left as it stands: the two losses of work in this project's history were both unrecorded attempts, and nothing prevents a third.
12. **Whether the decisions become a supplement of their own**, as the questions now are (Supplement L). Ninety-seven headings, 55 KB, of decisions, threads and entities are rendered by nothing. Left as it stands: the decisions are the part of the record that is read least.
13. **Whether the construct is stated in the paper**, in Section 24.7 beside the two questions that would do most, and whether it has a conjecture of its own. After the first table of Q-039 (no complete row, link 4 empty for every record) it would be stated as *a conjunction of four links documented separately and not together, whose last link no question can yet fill*. Left as it stands: the paper's Sections 13, 15 and 21 argue one link each, and the keystone is in Section 22 only.
14. **Whether Q-039 stays blocked by six questions.** Four have had a first pass. *Re-block on Q-040 and Q-038 only*, or leave as it stands.
15. **Whether Q-042's quantity is a length or an abundance.** The abstracts hold two motifs of similar size reached with very different ease. *Keep the length as a ceiling on what is certain*; *replace it by a per-motif abundance*, a new question and a reformulation of a falsifier; or *hold both and say what each is for*. Left as it stands: Sections 15.2, 15.3 and 16.5 depend on a threshold in length that may be the wrong variable.
16. **Whether the hits of steps 1 and 2 of the programme are the ones the paper wants.** Step 1's, a clade younger than 100,000 years, may be met by a rate alone; step 2's has the power of its threshold. Both are in Section 18.1 and neither has been reread against a number.
17. **The two inputs Q-022 cannot be designed without**: what counts as one event (a first product capable of a second round, a first lineage persisting a stated time, or growth in the number of competent molecules), and which rate would change a decision of this project; and whether recombination of supplied RNAs is admissible. Without the second a zero bounds nothing anyone cares about.
18. **Repairing the rate model** (D-0020). Section 25.2's biosphere-assisted rate is a multiple of the biosphere-free one and so forbids S2 wherever S3 fails. The repair is an additive term: a reformulation needing its own decision, a falsifier and a statement of what the new parameter is measured against.
19. **Figures 2, 4 and 5.** Each lacks an input and not a design: the table of 50 published rates (Figure 2), seven counts of independent origins (Figure 5), and for Figure 4 a choice between supplying the 6 x 8 matrix it implies and dropping the figure. Left as it stands: the paper cites three figures that are placeholders.

### D. Outward-facing

20. **A DOI for the repository and preregistration of the Q-001 analysis.** `CITATION.cff` is in place; a Zenodo deposit makes the work citable and cannot be undone as to what was deposited. Q-001 is specified enough to register before it is run. This puts material in front of others and is the author's alone.


### E. Added after the outside conversation of 1 December 2026 (version 5.48)

21. **Is an object at the step of maintenance, with no heredity, within what the paper looks for?** The paper's object is a lineage (V12) or abiogenesis in the strong sense (V10). The author proposed on 1 December 2026 that there may be systems that maintain themselves, and so would count as living in the sense of the autopoiesis tradition, and do not reproduce, and that the classification files them as non-living because it presumes reproduction. In the axis of D-0030 that is steps one and two documented and step three not; the track's FM-005 states it as a working hypothesis. Options:
   - *Leave as it stands*: the paper looks for lineages and records a maintained object at step two as a thing seen and not as a claim of life. Costs the idea its place in the paper's own terms.
   - *State it as a third object*, recurrent maintained systems with no lineage, with its own falsifier, the distribution of persistence times of Q-032. Costs a new variant in Supplement F, and D-0011 says no new record enters while a comparison named in the programme stands undone, which two do (the host half of Q-046, the count of Q-016).
   - *Fold it into V12 as its pre-heredity step*: no new variant; the abstract and Section 1 gain a sentence saying that the object of V12 may fail before heredity and that its failures are what step two sees.
   - Whichever is chosen, the definitional bridge from autopoiesis has to be argued in the paper and not cited, because the two abstracts held on it say that it is not an origin theory and not sufficient for life.

22. **One word, `stage`, for two things.** The field of every entry of the index is `stage` and D-0030 calls the values the *steps* of an axis; Section 27.3 uses *Stages*, numbered 0 to 3, for the four stages of its measurement programme in order of cost. A reader meets two vocabularies for two different ladders under one word. Options: *rename the field to `step`*, which agrees with D-0030's own text and touches 52 entries, the validator, the renderers and their tests, and since decisions are never edited it needs a decision that supersedes D-0030's wording for the field; *rename Section 27.3's word*, which touches prose and every reference to its stages; or *leave both*, with each defined where it is introduced (D-0027 says a term is defined once). Left as it stands: the two are told apart by context only.

23. **Should a register record's level exist once, or stay written twice and checked?** The level stands in the field and at the head of the `## Level` section that the register table renders; they diverged four times, and since version 5.43 the validator refuses a record in which they differ. A generator would make it exist once: the table would take the leading value from the field and the section would hold only what follows it. Options: *keep the check* (the state): costs the duplication, which cannot now go wrong silently; *generate the leading value from the field*: touches the 21 records, whose Level sections carry struck earlier values and dated sentences that begin with the level (R2's, L1's), the renderer, the generator test and the check, and decides what becomes of a struck old level, which is evidence and is never rewritten; or *move the level out of the prose into the field entirely and render only the field*, which loses the sentences that say why each level was lowered. Left as it stands: the duplication is checked and the history of each level stays where it is.

### The order

Items 1 and 2 first; 3 and 4 after them, since 3 decides what 4 may drop; 5 and 6 are independent. B is independent of A except 7, which should follow the first correction of a clue that carries certainty A. C follows A for 13 and 15, and 11 and 12 can be taken at any time. 20 is last.

### What this pass found while collecting them

Items 14, 15 and 16 were added in the stage of measurements, and item 13 was sharpened by the first table of Q-039. Two earlier items are overtaken and are not carried here. The question of which reading of *rung* is meant (Q-034) was answered on 1 December 2026, and the old item on the evidence layer was taken in its smallest form in version 5.24 and is carried as item 7 and the evidence-layer section above.


## A stopping point: what is unfinished, and what the author's data would move (version 5.46)

**Unfinished, and written down because the first rule of this file says to.**

- **[work] Q-016's count on the public reads is started and not finished.** `python analysis/cis_extension_count.py --fetch DIR`, then `python analysis/cis_extension_count.py DIR SRR12047715`, prints one line per run when it ends, and takes about 90 minutes for the 12 million reads of that run and several hours for `SRR12047167_1`. The prediction written in version 5.37 stands: a 3' mark within a factor of ten of 1 in 100,000, and a 5' control at least a third as frequent. The result is entered in Q-016 whichever way it comes out, in a version of its own.
- **[work] The host half of Q-046** (four tobacco assemblies against the 16-nucleotide words of the query).
- **[work] The stages of the plan of version 5.31 that were not reached:** the register generator, `life new` and `life set`, and tests of `assemble.py` of its own (stage 7), and the closing sources of the five cases of Supplement D.5 that rest on one line each (Q-045).

**What data or texts from the author would move the work most, in order of what each changes.**

1. **The depositors' answer about GSE63586, or the series itself.** It is the second instance of the programme's step 2 and is blocked by a contradiction in the metadata that only they can resolve (stage 4, Q-046).
2. **The full texts that this machine cannot reach.** In order of what hangs on each: `forgia2023` (register record P2 differs from its abstract on whether a host is shown), the closing papers of the five cases of Supplement D.5 for which no source is held (GFAJ-1, the fourth domain from giant viruses, the fourth domain in metagenomes, the human origin of HDV, the HDV ribozyme), `krupovic2019` (clue 4.2), `yamaguchi2012` (clue 9.1), `nyerges2023` (clue 6.5), `bos2014` and its 70,000-year figure (Q-044), and the four papers of Q-021. Texts placed in `sources/` as received, with their hash, are enough: the pass that compares them is cheap and quote-checked.
3. **Identifiers for the 21 cited entries that have neither a DOI nor a PMID** (section "Stage seven", version 5.43). A list of DOIs, pasted, closes them and lets the statements be compared.
4. **The table of 50 published mutation rates** (Figure 2 and the 50 rows of Supplement B, which the harness `analysis/error_load.py` is ready to take) and **the seven counts of independent origins with their sources** (Figure 5). Neither is in this document set.
5. **A second reader of the register,** for the independent grading that has been recommended since version 1.7 (decision 9 of the section above).
6. **Dated material for Q-044:** any lineage with an age in circulation and a measured age from dated samples, beyond the tuberculosis bacterium; the viroids first, because Q-039's nearest row stops there.
7. **The decisions of the section above,** at least 1 and 2, since the rest follow from them.


## The report of the stage, versions 5.33 to 5.46, entered at the author's request (version 5.47)

Given on 1 December 2026 at a point where the author can supply new data; the detail of each item is in the section of its own version above and in the revision history.

**What each version did.**

| Version | What it did |
| --- | --- |
| 5.33 to 5.35 | The statement mark of D-0032 reaches the register (21 records), the index of objects (52 entries) and the numbers in the paper's own sentences (Sections 3.5, 9.1 and 25.2, in `manuscript/NUMBERS.json`). |
| 5.36 | The cycle between Q-001 and Q-017 is cut, and the validator refuses any cycle. Q-046, Q-047 and Q-048 hold steps 2, 1 and 6 of the programme. |
| 5.37 to 5.42 | Predictions written before the measurements (Q-043, Q-016); Q-043 measured; first passes of Q-044, Q-045, Q-027 and Q-042; the first table of Q-039. |
| 5.43 | The agreement of every DOI with its entry is a check of the validator and not a script run once; the register level, written twice, is checked. |
| 5.44 | The helper-virus half of step 2 is run at the thresholds fixed beforehand: no candidate precursor, as predicted. |
| 5.45 and 5.46 | The decisions of the author put together once; the top of this file, 32 versions out of date, is superseded; this stopping point. |

**Findings at the time of this audit.** The sampling-phase integration subsequently corrected N-12 and N-15 below, and N-16 in Section 3.5.

- Section 25.2 describes an experiment that was not done as described: the full text of Endo et al. 2025 says dilutions of 50 and 1 percent, purified *E. coli* ribosomes added, and 24 hours of incubation (N-12).
- Section 9.1's table of survival over seven days extrapolates from a measurement at one day, and the shortfall of about 4 x 10^9 rests on that (N-15).
- Q-043: all four predictions failed as worded. Unplaced does not mean not yet placed, and a placement is withdrawn as well as made; Section 21.1 called filing practically irreversible.
- Q-039: no record of the register has the conjunction of the four links documented, and the link missing for all of them is the age.
- The base rate *zero of seven* rests, for five of the seven cases of Supplement D.5, on one line each, with no source held that contains the closure.
- Register record P2 differs from the abstract of its own source on whether a host is shown; record R1's source holds neither its size nor its level; entry ENT-028 stops a quotation before the condition it stands under.

**Unfinished** (written down, with the commands, in the section "A stopping point" above): Q-016's count on the public reads, which needs about 90 minutes for one run and was not completed, so that no count is reported; the host half of Q-046; the register generator, `life new` and `life set`.

**What the author's data would move**: the numbered list of seven in "A stopping point", beginning with the depositors' answer on GSE63586 and the full texts this machine cannot reach, and the decisions of the section "The author's decisions, put together", at least the first two.


## The outside conversation of 1 December 2026, on pre-reproductive life (version 5.48)

Integrated as an outside assessment: `sources/audit/outside-chat-2026-12-01-prereproductive.md` holds its checkable claims one at a time with the mark of D-0032, and the records of the verification are in `sources/abstracts/outside-chat-2026-12-01.json`. What it leaves:

- **[decide] Item 21 of the author's decisions:** whether an object at maintenance, with no heredity, is within what the paper looks for. Three options with costs are in that section.
- **[work] The papers of Luisi of 2016 and 2022, the study of 2022 on aggregates and the review of 2026 on agnostic biosignatures were not found.** The conversation may be right and the queries wrong; the author, who has the conversation, can give their titles or DOIs, and the claims are marked *not found* until then.
- **[work] The abstract of Sokolskyi and Baum (2026) and of the full track's reading of it were not compared** with the conversation's claim of falling heritability. The track holds it at the level of indexed passages.
- **[work] Q-032 and Q-005 each gained one step** (the persistence-time distribution; the audit of sampling steps). Neither is done.
- **[work] The autopoiesis tradition is held as two abstracts** (`luisi2003`, `bitbol2004`). To argue the bridge in the paper, as item 21 requires if the third option is not taken, the primary texts of Maturana and Varela and of Luisi would be read, not their abstracts.


## Stage five: the count of Q-016 (version 5.49)

The first of the two runs is counted and scored; the prediction of version 5.37 held as worded and its bar was not met. What it leaves:

- **[work] The paired run, `SRR12047167_1`, is downloaded in the scratch directory and not counted** (18.4 million reads of 83 nucleotides, about three hours). The directory does not survive the session; the command is `python analysis/cis_extension_count.py --fetch DIR`, then the count.
- **[work] A control that covers the 3' end.** The 3'-specific excess of about 350 reads in 8.1 million cannot be called an extension in cis or a step of the library with the 5' end as the only control. A library made by another method, or a spike-in of a known RNA, would; neither is in the public data of this project.
- **[work] Data from cells lacking the Gre factors,** the authors' own candidate for what suppresses the extension in cells. If any exist in public archives, the same count on them is the direct test, and a rise of the mark there would be the first evidence for the mechanism.
- **[work] The authors' pipeline is not ours.** The figure of 1 in 100,000 is theirs and the count here is of a different definition on a different read length; the two are within a factor of ten and are not the same measurement.


## Stage seven: `life set` (version 5.50)

What it leaves:

- **[work] `life new` is not written.** A new record needs its identifier chosen under D-0027, its required fields and its body headings, and the record skill says what they are; a command that makes one correct by construction would have to carry that table, and `tools/check.py` holds it already. The honest next step is for the skill's table to be read from `check.py` and not typed in both.
- **[work] `life set` changes one field and not the three edits of a regrading.** Whether it should know the three (the atom, `EXPECT.json`, the sentence that quotes the count) is a design choice; as it stands the refusal names the check that disagrees and the regrade skill says the rest.
- **[work] The register generator** that would make a record's level exist once is not written; the level is checked against its own section instead (version 5.43).
- **[work] Tests of `assemble.py` of its own** are not written; `tools/test_generators.py` compares the rendered tables with the records cell by cell and stands in for them.


## Stage seven: tests of `assemble.py` (version 5.51)

What it leaves:

- **[work] The renderers themselves are tested by comparison with the records, not on constructed input.** A constructed record of each kind, with each heading present and absent, would test the renderers' choices (what a cell holds, what is set below the table) directly; `tools/test_generators.py` does it on the real records, which is the stronger test and the harder to read when it fails.
- **[work] `to_html` has no test of its own** and no case for a fenced block, a blockquote or an image, as section "Stage two" already records.


## Stage five: the host half of Q-046 (version 5.52)

All four assemblies were screened. What it leaves:

- **[work] Section 23.1 is not extended.** Both halves of the comparison are done; what they say is to be written into the section in its own pass, with the limits above.
- **[work] The cultivar of the experiment, Ky 14, has no public assembly.** An absence in the four assemblies cannot show that a locus is absent from it; a sequence of Ky 14, or of its leaf RNA, would be a new input.
- **[blocked] The second instance of step 2, GSE63586,** stays blocked by the depositors' contradiction in the metadata.


## Stage five: the second run of Q-016 (version 5.53)

Both runs are counted and neither bar was met. What it leaves:

- **[work] A control that covers the 3' end** is still the one thing that would turn the bound into a finding either way; a library made by another method, or a spike-in of a known RNA. Neither is in the public data of this project.
- **[work] The second mate of the paired run was not counted.** It would give the 3' and 5' ends of the other strand of the same library, and shows whether the 5' excess of this run follows the library or the read.
- **[work] Data from cells lacking the Gre factors,** the authors' candidate for what suppresses the extension in cells, remain the direct test if any are public.


## Stage five: candidate closing sources for Supplement D.5 (version 5.54)

What it leaves:

- **[work] A correction owed to Supplement D.5, in its own pass:** the row for the fourth domain in metagenomes says *resolved* where the only candidate source lists three possibilities and resolves none. If the author confirms the candidate is the source D.5 means, the row is struck and dated, the count of closed cases and the base rate in Sections 19.2 and 26.3 follow, and the sentence that three of the seven closed because wider sampling found the missing relatives is to be checked against it.
- **[work] The year of the giant-virus row (2015 in D.5, 2014 in the candidate) and the phrase that the topology was artefactual** are not in the abstract; the full text of `yutin2014` would say.
- **[work] The two HDV cases still have no source held that contains the closure.** The search found the CPEB3 ribozyme literature of 2010 to 2022 and not the genome search of 2006; the author may know the paper, or a list of DOIs would settle it.
- **[decide] Whether the candidates are what D.5 means.** Only the author, or the version that wrote D.5, knows which paper each line summarises; until then they are candidates.


## Stage seven: `life new` (version 5.55)

What it leaves:

- **[work] The record skill's table of required fields is typed twice,** in `.claude/skills/record/SKILL.md` and in `REQUIRED` in `tools/check.py`, and `life new` now carries a third copy of the question and decision skeletons. Reading the skill's table from `check.py`, or making the skeletons come from it, would make it one.
- **[work] The skeletons say *To be written* in each section,** and a record made by the command renders those words into Section 22 and Supplement L until it is written. That is visible and not a silence, and the record is `proposed` until it has a step done.


## Stage seven: identifiers found by Crossref (version 5.57)

Twelve cited entries still have neither a DOI nor a PMID. What it leaves:

- **[work] Twelve cited entries without an identifier:** `aguerayarcas2024`, `barrick2023`, `ghafari2021`, `gianni2026`, `ictv2026`, `katla2025`, `kiguchi2025`, `kretsch2025`, `ling2025`, `meng2025`, `schaeffer2022` and `vallejomarin2015`. Crossref returned a record for several, none that agrees with the held title and year: `ghafari2021` has a preprint of a different title, `ictv2026` the summaries of the taxonomy changes, `vallejomarin2015` a paper of another subject. A DOI pasted by the author, or the full reference, closes each.
- **[work] The clue marks that can still move.** Clue 1.2 (`sherwoodlollar2021`) has its DOI and no abstract at either service, so stays *not compared*; ten clues are still not compared.
- **[work] The nine new DOIs are not in the snapshot** of the bibliography check, which counts them as unseen; the snapshot is taken again when it is worth it.


## Stage five: candidate sources for the first HDV row (version 5.58)

Both HDV rows of Supplement D.5 now have candidates and neither has an established source. What it leaves:

- **[decide] Whether the candidates are what D.5 means,** for the rows of GFAJ-1, the giant viruses, the fourth domain in metagenomes and the two HDV rows. Only the author, or the version that wrote D.5, knows which paper each line summarises.
- **[work] The years of the HDV row (2018 to 2021)** are of the closure or of the discovery; two of the four candidates are of 2025 and 2026.
- **[work] The full texts** of the candidates would say whether any states that the human origin was refuted, which no abstract does.


## Taken by the author on 1 December 2026 (version 5.60)

Put as questions with options and answered in the session; the options and their costs are in the section "The author's decisions, put together".

- **Items 1 and 2, what the paper is about and its title: keep V10 and V12 side by side, separated.** The state of the paper; the title is left as it stands.
- **Item 21, the maintained object without heredity: fold it into V12 as its pre-heredity step.** Recorded as D-0033; the abstract and Section 1 each gain a sentence.
- **The candidate sources of Supplement D.5 are the sources D.5 means.** D.5 is corrected on them: the base rate is zero of six closed and one open.
- **Item 23, the register level: keep the check of version 5.43.**

What remains for the author: items 3 to 20 and 22 of the list, the twelve cited entries without an identifier, and the full texts. Which three cases the sentence "Three of the seven closed because wider sampling found the missing relatives" counted was never recorded and is not recoverable from the records.


## Taken by the author on 1 December 2026, second set (version 5.61)

- **Item 4, the ladder and H0b: keep them as one reading among two.** A paragraph in Section 3 says so and says that the choice depends on item 3 (Q-033), which stays open.
- **Item 7, whether a mark moves a grade: the mark is shown beside the grade and moves nothing.** Dated note on D-0032.
- **Item 11, what was never done as a kind of record: no.** The three obligations of `CLAUDE.md` stand; ~~Q-030 stays open for the falsifiers of the 81 clues and the twelve open threads.~~ The threads have theirs since version 5.135 (D-0040) and the clues since version 5.136 (D-0041). ~~Q-030 has one step left, the grades of the clues set against their enders.~~ That step was done in version 5.137 and Q-030 is answered.
- **Item 13, the construct: stated in Section 24.7, without a conjecture of its own.**

What remains for the author, of the 23 items of the list: 3, 5, 6, 8, 9, 10, 12, 14 to 20 and 22, the twelve cited entries without an identifier, and the full texts.


## Taken by the author on 1 December 2026, third set (version 5.62)

- **Item 6, the memory of earlier versions in the main text: keep the struck-through claims in place.** The rule that a wrong claim is never deleted stands in its visible form; the reading edition already prints the clean text.
- **Item 12, a supplement for decisions: no.** The 97 headings and 55 KB of decisions, threads and entries stay rendered by nothing, a declared gap.
- **Item 14, the blocks of Q-039: Q-040 and Q-038 only.** Edges cut in Q-042, Q-043, Q-044, Q-045 and Q-039; Q-038 gains the edge to Q-039.
- **Item 22, the word *stage*: leave both, defined separately.** One sentence in Section 27.3.

What remains for the author, of the 23 items of the list: 3, 5, 8, 9, 10, 15 to 20, the twelve cited entries without an identifier, and the full texts.


## Taken by the author on 1 December 2026, fourth set (version 5.63)

- **Item 5, the Y-Sat line and the field observation: described as work not done, which is what the paper now says in Section 19.2 and the abstract.** The author's instruction was that physical work that has to be done is to be described, and so is the part that did not take place or was inexact or wrong. The explanation of what the two are was given in the session: Y-Sat is the search of Section 18.4 for the locus that gave rise to a satellite RNA of a plant virus, in public data; Q-031 is the soda-lake shore.
- **Item 8, marking a computed figure: nothing changes.**
- **Item 15, Q-042's quantity: the length stays as a ceiling,** with a sentence in Section 15.3.
- **Item 19, Figures 2, 4 and 5: Figure 4 withdrawn; 2 and 5 stay as missing data.** The table of 50 rates and the seven counts are what would let them be drawn.

What remains for the author, of the 23 items of the list: 3, 9, 10, 16 to 18 and 20, the twelve cited entries without an identifier, and the full texts.


## Taken by the author on 1 December 2026, fifth set (version 5.64)

- **Item 3, incapacity or removal (Q-033): left open to the measurement.** A note in the question.
- **Item 16, the hits of steps 1 and 2 of the programme: read against numbers.** Both are met by the rate or the age alone; see Q-047 and Q-046 and `analysis/programme_steps.py`.
- **Item 18, the rate model: left as a known defect.** Section 25.2 already says it is not repaired.
- **[done in version 5.101, D-0037]** ~~The wording of the hits of steps 1 and 2 in Section 18.1 is owed in its own pass, since changing a criterion is a decision; this pass found the gap and did not fill it.~~
- **Item 10, the 28 clues that no conjecture rests on: the author said yes, each is to get a conjecture or a written reason.** Done in version 5.65 as a written reason for each; the 19 questions that unblock nothing are left as they are.


## Taken by the author on 1 December 2026, sixth set (version 5.65)

- **Item 10, the clues that no conjecture rests on: each says why** (`no_conjecture_because`, checked). The questions that unblock nothing are not touched.

What remains for the author, of the 23 items of the list: 9 (a second grader of the register), 17 (what counts as one event in Q-022), 20 (a DOI for the repository and preregistration), the twelve cited entries without an identifier, and the full texts.


## Taken by the assistant, to be confirmed (version 5.66)

- **Item 17, what counts as one event in Q-022: a working definition in D-0034, proposed.** The author was asked and said to carry on, and the invention of a criterion is the assistant's part. **[decide] Confirm or change it;** changing it is a decision that supersedes D-0034.
- **Item 20, a DOI for the repository and preregistration of Q-001: not done.** **Version 5.181, on the author's word of 2 December 2026 to prepare the materials without sending them:** `python tools/deposit.py OUTDIR` makes, outside the repository, the metadata of a Zenodo deposit from CITATION.cff, the archive of the latest tag with its checksum, a text of the registration generated from the sections of Q-001 written before a count with their tags and dates, and a README with a leak check of the archive (62 e-mail addresses, all in other people's published papers or records under `sources/` and `analysis/archive/`, none in a file of the project's own). Nothing was sent. Whether to deposit, and what to register where, stay the author's. It puts material in front of others and cannot be undone as to what was deposited, so it waits for the author's word.


## A sheet for the second reader of the register (version 5.67)

- **Item 9, an independent second grading: prepared, not done.** `python life.py grader > sheet.md` prints the blind sheet; `python life.py grader --key` prints the authors' grading for comparison after it comes back. **[decide] Who reads it.** The sheet is sent to no one by this repository.


## Identifiers found by a second search (version 5.68)

Five of the twelve entries without an identifier have one now (`aguerayarcas2024`, `ghafari2021`, `kiguchi2025`, `kretsch2025`, `meng2025`). Seven remain: `barrick2023`, `gianni2026`, `ictv2026`, `katla2025`, `ling2025`, `schaeffer2022`, `vallejomarin2015`; the queries are in `sources/abstracts/identifiers-12-2026-12-01/README.md`.

- **[work] The pass that marks is owed for the five.** Their abstracts were seen and no reading level was changed. Clues 2.6, 4.8 and 1.4 are *not compared* and now have an abstract to be compared with (and 1.4 states *uracil*, which the abstract of `meng2025` does not hold); the change moves counts in `manuscript/EXPECT.json` and Section 19.2a and 19.2b, so it is its own version.
- ~~**[decide] `katla2025`:** is the paper of PNAS 2025 the one clue 2.4 means, or is there another with heritable variation? The held title says *heritable variation*; the abstract of that paper does not.~~ **Settled in version 5.74, and the entry of the bibliography says how: the paper is the one the clue means. Its open full text holds, in the significance statement, vesicles reproducing "exhibiting a loose form of heritable variation", which is the clue's wording; its abstract does not. Reading level set to full text.**
- ~~**[decide] The titles of the other six,** as the held ones may be paraphrases, as four of the five were.~~ **Settled for five of the six: `barrick2023` (version 5.93), `gianni2026`, `ling2025`, `schaeffer2022` and `vallejomarin2015` (versions 5.73 and 5.74) had their identifiers and titles corrected, the held ones having been paraphrases. `ictv2026` is the one still without a reading level in its entry.**


## The pass that marks, for three clues (version 5.69)

- Clues 2.6 (found), 4.8 and 1.4 (found in part) are compared; seven clues remain *not compared*.
- ~~**[work] The abstracts of `ghafari2021` and `kiguchi2025` are held and their clues (10.5, and 4.5 and 6.2) are not re-compared.**~~ **Done in version 5.70;** all three stay found in part and both entries are read as abstracts.
- ~~**[work] Clue 1.4 states *uracil* and its source's abstract does not.**~~ **Done in version 5.71:** the open full text names uracil and the clue is found; no correction was owed.


## Three more identifiers (version 5.73)

Four entries remain without an identifier: `barrick2023`, `katla2025`, `ictv2026`, `ling2025`; the queries are in `sources/abstracts/identifiers-12-2026-12-01/README.md`. Five clues remain *not compared*: 1.2 (no abstract at either service), 2.4 (`katla2025`, no paper shown to be the one cited), 5.1 and 5.6 (this paper's own estimates, with the sources of `johnson2003` and `vaitilingom2012` unread) and 9.2 (this paper's own reasoning).

- ~~**[decide]** The locator held for `vallejomarin2015`, *New Phytol.* 206, 1115-1125, disagrees with the paper identified. Which is the one meant?~~ **Half settled in version 5.73: the paper was identified by its DOI (Evolution 2015, 69, 1487-1500) and the entry records that the held locator disagrees with it, so that its identity rests on the first author, the year and the figure the clue uses. Which paper the author meant by the old locator is the author's to say, and nothing hangs on it now that the entry says what it rests on.**


## Two more identifiers (version 5.74)

Two entries remain without an identifier: `barrick2023` and `ictv2026`. Four clues remain *not compared*: 1.2 (no abstract at either service), 5.1 and 5.6 (this paper's own estimates, the sources of `johnson2003` and `vaitilingom2012` unread) and 9.2 (this paper's own reasoning).

- ~~**[decide]** `barrick2023`: which paper does clue 8.9 mean, with a power-law fit for more than 75,000 generations of the long-term evolution experiment? A search found the earlier fits to 50,000 and to 60,000 generations and the 2023 methods paper, none with that figure.~~ **Settled in version 5.93: the locator the entry already held, J. Vis. Exp. 198, e65342, is the DOI 10.3791/65342, and the paper is one of methods whose abstract does not hold the figure of more than 75,000 generations. The clue cites `lenski2023` beside it, and its statement stays *found in part*.**


## What can be read in full from here (version 5.75)

`python analysis/open_fulltext_survey.py` lists it: 51 of 125 cited sources are open in full, 42 of them read less far than that.

- **[work] The fourteen clues found in part that cite an open full text:** 3.5, 4.4, 4.5, 4.9, 8.5, 10.5, 11.5, 1.3, 1.6, 2.5, 5.5, 8.4, 8.8, 12.6. For each, the part its abstract does not hold is named in its `## Against the source`; the full text is fetched by PMCID through NCBI E-utilities (`sources/abstracts/README.md`) and that part looked for. One pass per batch, each moving counts in `manuscript/EXPECT.json`.
- **[work] The eighteen clues found on an abstract that cite an open full text** could be confirmed on the full text; lower priority, since nothing in them is missing.
- **[blocked] The 31 sources in PubMed Central that are not open, and the 34 not there,** need a browser session or institutional access.


## Ten clues compared with open full texts (version 5.76)

Six are found (3.5, 1.3, 11.5, 2.5, 4.4, 10.5). Four stay found in part (1.6, 8.5, 12.6, 5.5). Of the fourteen listed in version 5.75, four were not taken: 4.5 and 8.8 lack something no open text holds, and 4.9 and 8.4 rest on entries that name the wrong paper (`legendre2018`, `ratcliff2012`).

- ~~**[work] Clue 8.5, a correction owed:**~~ **Done in version 5.77, corrected to five.** *at least ten times in shellfish* is not in its source, which counts five lineages in four species of molluscs in 2016. Either the later source of the count of ten is found and cited, or the clue is corrected to five.
- ~~**[work] Clue 12.6, a correction owed:**~~ **Done in version 5.77, narrowed to the SAR11 clade.** *genomes below 1.5 megabases* is given by the source for the SAR11 clade only. Either a size for Prochlorococcus is found in a source, or the clue is narrowed.
- **[work] Clue 1.6:** which of the five glasses gave the product was not established from the passages read; the results section in full would say.
- ~~**[work] The two entries that name the wrong paper,**~~ **Done in version 5.78: neither named the wrong paper; one had its year a year early.** `legendre2018` and `ratcliff2012`, block clues 4.9 and 8.4.


## The next step of Q-001, predicted and not yet run (version 5.79)

- **[work, started and stopped in version 5.80; see the last section] Sixteen runs to fetch and count,** 14.5 GB: ten zeros of the survey's table and six donors it does not list. The prediction and what each failure overturns are in Q-001, in the section of version 5.79. **Left unresolved if this stops here:** the fetch has been started or not, and no count exists until `analysis/obelisk-appearance/reads/matching/` holds the files and `analysis/obelisk_read_count.py` lists the runs.


## Where this pass stops, and everything that is left (version 5.80)

Closed on 1 December 2026 on the author's instruction: *close what we have, write the rest into the list*. This section is the one place to read; the sections above it are the record of how each item got here.

### Started and not finished

- **[work] The next step of the central measurement (Q-001).** Sixteen runs, 14.5 GB: ten zeros of the survey's table and six donors it does not list. The prediction is committed (version 5.79) and untested. The fetch was started three times and stopped; nothing is counted. To complete: `python analysis/obelisk_fetch_count.py --work WORK SRR5950426 SRR5950375 SRR5950383 SRR5963925 SRR5950464 SRR5950281 SRR5950429 SRR5949267 SRR5950332 SRR5950460 SRR5950270 SRR5949424 SRR5950295 SRR5949484 SRR5949159 SRR5950289`, about three hours, then the steps listed in Q-001 under version 5.80. **Do not write the result before the four parts of the prediction are set beside it.**

### Waiting for the author

- **[decide] Who reads the register a second time.** `python life.py grader > sheet.md` prints the blind sheet, `--key` the authors' grading for afterwards. Until someone does, Figure 8 and every count from the register are self-assessment.
- **[decide] Whether D-0034 stands.** One event in the closed-vessel experiment (Q-022) is a first product used as a template for a second round; joining of supplied RNAs is counted apart. Proposed by the assistant, not confirmed.
- **[decide] A DOI for the repository on Zenodo, and preregistration of the Q-001 analysis.** Not done; it puts the work in front of others and cannot be undone.
- **[decide] `vallejomarin2015`.** The paper identified (Evolution 69, 1487) disagrees with the locator the entry held (New Phytol. 206, 1115). Which was meant?
- **[decide] `barrick2023`.** Clue 8.9 states a power-law fit over more than 75,000 generations; no paper found holds that figure.
- Of the 23 decisions put together in version 5.45, all are answered except these: 9 (needs a person), 17 (proposed, above) and 20 (above).

### What this project can do unaided

- **[done in version 5.101, D-0037]** ~~The wording of the hits of steps 1 and 2 in Section 18.1. Both are met by a rate or an age alone (version 5.64). Changing a criterion is a decision of its own.~~ Step 1 has no hit of its own; a negative of step 2 counts only inside the time its threshold can see and only for the host searched.
- **[work] Eighteen clues found on an abstract that cite an open full text** (`python analysis/open_fulltext_survey.py` lists them). Nothing in them is missing; the reading would confirm the details.
- **[work] Four clues found in part whose full text is held and did not settle them:** 1.6 (which of five glasses gave the product), 5.5 (*soon after the Earth became habitable* is our inference), 8.4 (the 60 days; the article is not open), 8.5 (the 4,000 to 8,500 years; its source is not open).
- ~~**[work] Four clues not compared:** 1.2 (no abstract at either service), 5.1 and 5.6 (this paper's own estimates; `johnson2003` and `vaitilingom2012` unread), 9.2 (this paper's own reasoning).~~ **Version 5.82: three.** Clue 1.2 is found. For 5.1 and 5.6 the abstracts are withheld by the publisher (**[blocked]**, four routes tried); 9.2 cites nothing and is this paper's reasoning, so *not compared* is its right mark and not a debt.
- **[work] Two cited entries without an identifier:** `barrick2023` (above) and `ictv2026`, which is a database release.
- **[work] The snapshot of the bibliography check** predates the DOIs added since version 5.57 and counts them as unseen.
- **[work] Questions with no measurement yet:** Q-047 (no clade assembled; a prediction is recorded), Q-040, Q-038, Q-048. Q-046 lacks the cultivar of the experiment and an exact 16-nucleotide run, and Section 23.1 is not yet extended with its two halves.
- **[work] The falsifiers** of the 81 clues and of the twelve open threads (Q-030), which the author's decision not to add a kind of record left standing.

### Blocked

- **[blocked] Full texts that are not open:** 31 cited sources in PubMed Central under a licence that does not give the body, and 34 not there. A browser session or institutional access.
- **[blocked] The series GSE63586,** whose metadata contradict themselves; only its depositors can say which experiment it is.
- **[blocked] Everything that needs a laboratory or the field** is in Supplement J, and the paper says in Section 19.2 that none of it was done.


## The second repository, and whether the hypothesis is made broader (version 5.81)

The author's second repository, `clickbytes/lifeform-wannabies` (public), holds a manuscript of about 13,000 words on natural objects, laboratory compartments and fossil structures, with three reanalyses of deposited data. Q-036 now has the candidates of both repositories in one table. Nothing was written to that repository.

- **[decide] Is the hypothesis made broader?** The author's remark: candidates compete for a place in a classification of when organic matter is recognised as life. Three options:
  - *Leave the hypothesis as it is,* and keep the table as an answer to Q-036. Costs nothing; the candidates that never reach heredity stay outside what the paper claims, though D-0033 already names them.
  - *Broaden it:* the paper claims that the first steps towards life are still being taken, and asks at which step each candidate stops and how often it gets there. Every candidate then has a place and each step can be measured apart. It costs a weaker claim than the title; it needs an entry rule, since otherwise anything organised counts, and a test for each step that can be failed; and it is a decision that extends D-0033 and touches the abstract and Section 1.
  - *Make the classification the article,* in the second repository's manuscript, which is the size of an article and has its own analyses, with this compendium as the archive behind it. It costs the keeping of two repositories apart: a finding held in both is one finding.
- **[decide] The public repository links to this private one** in its README and its research programme. For an outside reader the link is dead.
- **[decide] Who writes to the second repository.** Its last commit is of 1 December 2026, 21:25, and its plan says one writer at a time for shared files.
- **[work] Forty-six numbers of that manuscript are not in the source text that could be read** and remain to be read by hand (`sources/audit/lifeform-wannabies-2026-12-01/`).
- **[work] Five rows of the table in Q-036 rest on that manuscript's text** and not on a source read here; one figure, the 192 seconds of a filmed division, was looked for in the full text held and not found.
- **[work] The step no natural candidate has reached is the one Q-032 asks about:** a function kept while the object's own material is replaced. That is where a measurement would move the table.


## Said to the author in conversation and written nowhere until now (version 5.83)

On 1 December 2026 the author said: *save all of it*. Three things had been given in conversation and stood in no file. This repository has lost work that way twice.

### When the document is fit to be sent anywhere

Asked by the author, with the worry that too little is analysed and there is too little mathematics. The answer given:

- **It analyses too little.** Almost all of versions 5.33 to 5.82 compared sentences with sources. Of fifteen programs in `analysis/`, one is a measurement on data, and it covers one element in one cohort (Q-001). The mathematics in the paper is one rate formula with a known defect (Section 25.2), the error-load calculation and one exact Poisson bound.
- **To a specialist, for criticism: now.** The companion document (`build/companion.md`, about 3,700 words) states only what the records support, and `build/BRIEF.md` is generated.
- **As a preprint: after four things.** The started step of Q-001 finished; the hits of steps 1 and 2 of Section 18.1 reworded; the register read by a second person; and an article of six to eight thousand words, because the main document is about 77,000 words and is an archive, not something a reviewer reads.
- **To a journal: in addition, one analysis that could have come out against the hypothesis** and covers more than one element.

### Five analyses proposed, none started

| Analysis | What it would tell | Cost |
| --- | --- | --- |
| **A simulation of the two pictures**, *beginnings are frequent and get stuck* against *they were few and long ago* | Which measurements can tell the two apart at all, before any data are fetched. Version 5.64 found after the fact that two steps of the programme cannot | Small: computation only |
| **Appearance and loss with imperfect detection**, for many elements at once | A rate with an interval, with *it appeared* kept apart from *we did not see it* | Large: hundreds of gigabytes, or a sample |
| **Is likeness inside a group nested or flat** (Q-038) | Nested means descent, flat means convergence; it bears on the hypothesis directly | Medium: public sequences |
| **How long a structure can arise twice independently** (Q-042) | Whether the length threshold of Sections 15.2, 15.3 and 16.5 follows from a probability | Small: published selections |
| **What rate the searches so far would have detected** | The largest rate consistent with nobody having seen anything; `analysis/exposure.py` does part | Small |

**The order recommended:** the simulation first, because it is cheap and says which of the others are worth their data; then the started step of Q-001; then the nested-or-flat test. **Not started: the author was asked whether to begin and has not answered.**

### The recommendation on making the hypothesis broader

The three options are in the section of version 5.81 above. The recommendation given to the author was the third: **make the classification of candidates the article**, in the second repository's manuscript, with this compendium as the archive and as the instrument that checks sentences against sources. The reasons given: that manuscript is the size of an article and has its own analyses of data; and the table of Q-036 points at one missing measurement, the following of a single natural gel through the replacement of its own material (Q-032). It is a recommendation and the decision is the author's.

### Where things stand at this version, in one place

- **Counts.** 81 clues: the statement is found for 46, found in part for 32, not compared for 3, and none differs. Nineteen clues rest on a source read in full, 58 on an abstract.
- **Waiting for the author:** whether the hypothesis is made broader (three options); who reads the register a second time; whether D-0034 stands; a DOI on Zenodo and preregistration of Q-001; which paper `vallejomarin2015` and `barrick2023` mean; whether the simulation is begun; the dead link from the public repository to this private one; and who writes to the second repository.
- **Started and stopped:** the next step of Q-001. Predicted in version 5.79, nothing counted. To complete: `python analysis/obelisk_fetch_count.py --work WORK SRR5950426 SRR5950375 SRR5950383 SRR5963925 SRR5950464 SRR5950281 SRR5950429 SRR5949267 SRR5950332 SRR5950460 SRR5950270 SRR5949424 SRR5950295 SRR5949484 SRR5949159 SRR5950289`. **The author was offered its resumption and has not answered; it is not to be started unasked,** since it was stopped on the author's word.
- **Everything else** is in the section of version 5.80, *Where this pass stops*, as amended by versions 5.81 and 5.82.


## The table iterated, first pass (version 5.84)

The author asked that the table of Q-036 be gone over more than once. First pass: the heredity column, on the deposited vesicle data.

- **[done in version 5.85: three parts of the prediction held and one failed; see Q-036] `analysis/vesicle_memory.py`:** resemblance of wells against transfers back to their common ancestor. The prediction is in Q-036 under version 5.84. The archive (Dryad version 422652, 1.5 MB) is downloaded and unopened. **The result goes beside the four parts of the prediction, whichever way each comes out.**
- **[work] Further passes, in the order intended:** the controls (which non-living thing passes each step alone, so that only the conjunction is informative); a number for the second step (the time an object keeps a function over the residence time of its material); and the rows that still rest on the other manuscript's text.


## The heredity column, computed (version 5.85)

- **[done in version 5.86: all three parts of the prediction failed; see Q-036] The thirteen other series of the same deposit** (unfed, not resuspended, shorter generations). The prediction is in Q-036 at the end of the section of version 5.85. The program must first be made to read a series whose number of transfers is not ten.
- **[work] What sisters share that the donor's reading does not capture.** Sisters resemble each other as much as a recipient resembles its donor; carriage of the measured turbidity alone would give about the square. The Nile Red readings of series FR3 and the readings before feeding of FR2 are in the deposit and were not used.


## The heredity column, second pass (version 5.86)

- **[decide] The rule proposed for the third column of the table of candidates** (Q-036, end of the section of version 5.86): an object is entered with the fraction of a difference that survives one generation and the number of generations back at which relatives still resemble each other, and passes the step only if resemblance does not fall with depth.
- **[work] The series run at 30 minutes a transfer without resuspension** is the one place where resemblance did not fall with depth. Five transfers, one series, small correlations. Whether its material was replaced at all is the first thing to settle, from the source's methods.
- **[work] Five series are read by position** because their sheets have no labels. The deposit says the columns run in order; nothing here checks it.
- **[work] The ceiling formula over-predicts the unfed and resuspended series.** Either the slope of the drift arm is not the transmission in the selected arm there, or the model is too simple. Exploratory, and not to be quoted as a result.
- ~~**[work] The third pass intended:** the controls (which non-living thing passes each step alone), and a number for the second step, the time an object keeps a function over the residence time of its material.~~ **Done in version 5.87.**


## The table of candidates after three passes (version 5.87)

- **[decide] The entry rule in four parts** (Q-036, end of the section of version 5.87): *listed* when it forms with no parent of its kind; *candidate* when one strong form is measured with its number; *candidate for a beginning* when both are measured in the same object in one experiment; independence from known life reported beside. On it the classification has listed objects and no candidate today. It replaces the narrower rule proposed in version 5.86, which it contains.
- ~~**[work] The number for the fuel-driven droplets** is computable from the kinetic model of their paper (held in `sources/fulltext/`) and is not computed: does a droplet outlive its own molecules over many refuellings?~~ **Done in version 5.88: at least two to three and a half replacements in three hours.**
- **[work] Three of the four controls cite no source** (a bottle, a diluted dye, a flame). If the entry rule is adopted they need one each, or to be said as the paper's own reasoning where they stand.
- **[work] The working definition named at the end of the pass is not sourced in this repository.**
- **[laboratory] The two measurements that would make a candidate:** one natural gel followed through the replacement of its polymers with a property read before and after (Q-032), and a genealogy of natural objects on which resemblance can be set against generations back.


## The table of candidates after four passes (version 5.88)

- **[laboratory] The experiment the table asks for:** droplets maintained through the replacement of their material, as the fuel-fed ones are, that also divide, with what a daughter keeps of its parent's difference followed for more than two divisions. Both halves exist, in two different models; nobody has them in one.
- **[work] The assumption under the droplets' number,** that every molecule of a droplet is as likely to leave as any other, is not tested by the paper. A source on exchange inside such droplets would settle whether the number holds for all of the material.
- **[work] Further passes that remain open:** the eight natural objects against the entry rule one by one, with what each would need; and the rows of the table that rest on the other manuscript's text.


## The fifth pass, predicted and not yet computed (version 5.89)

- **[done in version 5.90: all five parts held; see Q-036]** The readings before feeding of series FR2 and the dye readings of series FR3. Five predictions are in Q-036 under version 5.89. **The result goes beside them, whichever way each comes out.**


## The table of candidates after five passes (version 5.90)

Five passes, in Q-036 under versions 5.84 to 5.90. What they leave:

- **[decide] The entry rule in four parts** (version 5.87) and **whether the hypothesis is made broader** (version 5.81). Both still wait for the author.
- **[work] The early plates of series FR3,** where resemblance two to four transfers back is about 0.2 on few pairs. One series; not explained.
- **[work] What the carried material does in the recipient,** whether the old vesicles remain or shape the new ones. No reading in the deposit separates the two; a design that would is a recipient fed with and without the carried share, read alike.
- **[laboratory] The experiment the table asks for** (version 5.88): droplets maintained through the replacement of their material that also divide, a daughter's share of its parent's difference followed for more than two divisions.


## What is to be done now, in order (version 5.91)

Written out on 1 December 2026 at the author's request. This section is the plan; the sections above are the record of how each item got here. **It supersedes the order of the section of version 5.80** and keeps its contents.

### First: seven decisions that are the author's, each answerable in a line

1. **Is the hypothesis made broader?** Leave it; broaden it to the steps before heredity; or make the classification of candidates the article, in the second repository, with this compendium as the archive (recommended). Everything in part two depends on this one.
2. **The entry rule in four parts** (Q-036, version 5.87): listed, candidate, candidate for a beginning, independence reported beside. Accept, change or refuse.
3. **Whether D-0034 stands:** one event in the closed-vessel experiment is a first product used as a template for a second round.
4. **Who reads the register a second time,** or nobody. The sheet is printed by `python life.py grader`.
5. **A DOI on Zenodo and preregistration of the Q-001 analysis:** yes, no, or not yet. It cannot be undone.
6. **Two papers to identify:** which paper `vallejomarin2015` means, and which paper holds the 75,000 generations of clue 8.9.
7. **The second repository:** its public README links to this private repository, a dead link for anyone else; and who writes there.

### Second: what this project does unaided, in this order

1. **Finish the step of the central measurement that was started and stopped** (Q-001). About three hours in the background, 14.5 GB; the prediction is committed. `python analysis/obelisk_fetch_count.py --work WORK SRR5950426 SRR5950375 SRR5950383 SRR5963925 SRR5950464 SRR5950281 SRR5950429 SRR5949267 SRR5950332 SRR5950460 SRR5950270 SRR5949424 SRR5950295 SRR5949484 SRR5949159 SRR5950289`. It is not started unasked, because it was stopped on the author's word.
2. **Write the article,** six to eight thousand words, around what the five passes found: the table of candidates; resemblance fading with the transfers back; the material moved as the channel; the ceiling on selection; one model that outlasts its material and does not divide; and the one experiment that would join the two halves. Where it is written follows from decision 1.
3. **Reword the hits of steps 1 and 2 of the search programme** (Section 18.1), which a rate or an age alone satisfies. A decision of its own, proposed by this project.
4. **The simulation of the two pictures,** *beginnings are frequent and get stuck* against *they were few and long ago*: which measurements can tell them apart, before any more data are fetched.
5. **Read by hand what still rests on the second manuscript's text:** forty-six of its numbers, and five rows of the table of candidates.
6. **The open full texts** behind eighteen clues found on an abstract.

### Third: what needs other people

- **A laboratory.** Droplets that are maintained through the replacement of their material and that also divide, with a daughter's share of its parent's difference followed for more than two divisions (Q-036, version 5.88). One natural gel followed through the replacement of its polymers with a property read before and after (Q-032). A genealogy of natural objects.
- **A second reader** of the register (decision 4).
- **The depositors of GSE63586,** whose description contradicts itself.

### When it is fit to send

To a specialist for criticism, now. As a preprint, after items 1 to 3 of the second part, the second reading of the register, and the answers to decisions 1 and 2.


## Forecasts for every live question (version 5.92)

`python analysis/forecasts.py` prints them; the data are `analysis/forecasts/forecasts-2026-12-01.tsv`. Made at the author's request, before the decisions that had been waiting were taken.

- **What they say.** Of 40 live questions, 7.9 are expected to come out for the hypothesis, 10.7 against, 21.4 neither. Of the nine of most weight, 0.9 for. No question is forecast to come out for the hypothesis as its most likely branch except those about what methods cannot see (Q-006, Q-019, Q-026, Q-041) and Q-048.
- **What they are.** Judgements with their grounds, dated. In this session twelve parts of predictions written before data were settled: eight held and four failed, so no probability here should be read as firmer than that record allows.
- **[work] Score them.** When a question closes, add `outcome` to its rows; the script prints a Brier score.
- **[work] The sixteen live questions of the functional-memory track have no forecast.** A separate track with its own list; declared, not forgotten.


## The decisions that had been waiting, taken on the author's delegation (version 5.93)

On 1 December 2026 the author asked for the probability of every standing question and its branches and said: *I would like you to take the decisions afterwards, but I need a summary afterwards.* The forecasts are in the section of version 5.92. The decisions, each with what it rests on:

1. **The hypothesis is stated in steps** (D-0035). The strong reading stays as a stated conjecture. Rests on: of the nine questions of most weight, 0.9 is expected to come out for the hypothesis as stated, 4.1 against; the steps before heredity are where measurements exist.
2. **The entry rule in four parts is adopted** (D-0035). On it there is no candidate in nature today.
3. **The classification is the article,** written here as the companion document rewritten, not in the author's second repository. Rests on the rule that nothing describing this project to an outside reader is written outside the checks.
4. **D-0034 is accepted:** one event in the closed-vessel experiment is a first product used as a template for a second round.
5. **No second reader is named, because this project cannot name a person.** The register and the table stay self-assessed and say so. The first specialist who is sent the article is to be asked to fill the sheet (`python life.py grader`).
6. **No DOI on Zenodo and no preregistration yet.** It cannot be undone. To be taken up again when the article exists, the started step of Q-001 is counted, and a second reading has been made. **This one stays the author's to say yes to.**
7. **`vallejomarin2015`: the paper identified stands,** and the locator in its note is taken as the error. **`barrick2023` is identified** by the locator it already held: a paper of methods, which does not support the second half of clue 8.9.
8. **Nothing is written to the second repository from here,** and its dead link to this private one is left for the author, since making a repository public is the author's act.
9. **The started step of Q-001 is resumed,** in the background, on the delegation; it had been stopped on the author's word.

**The order of work that follows,** from the index of the forecasts and from what an article needs: (1) the step of Q-001, running; (2) whether likeness inside a group is nested or flat, Q-038, the one analysis in reach that could come out against the hypothesis and covers more than one element; (3) the article; (4) the wording of the hits of steps 1 and 2 of the programme; (5) whether an appearing RNA is its host appearing, Q-017; (6) the simulation of the two pictures.

- **[work] Clue 8.9, a correction owed:** *fitness has continued to rise* and *a power law rather than an asymptote* are in neither source held. Read the abstracts of the papers that fit a power law to 50,000 and 60,000 generations and cite them, or narrow the clue.
- **[decide, the author's alone]** A DOI and preregistration; whether this repository is made public; who reads the register.


## The step of Q-001, with its power and a second stage (version 5.94)

- **[done in version 5.97]** Both stages were fetched and counted: 75 files of forty runs; the result is in Q-001 beside the predictions of versions 5.79 and 5.94.
- **[blocked] The second read file of SRR5950270.** The archive lists it and serves an empty directory at its address. The run is counted on its first file. Routes not tried: the same run from the SRA in its own format, which needs a tool that is not on this machine.


## Q-038, nested or flat: designed and predicted, not yet computed (version 5.95)

- **[done in version 5.96: the method failed its control gate and nothing is read from it; see Q-038]** `analysis/nested_or_flat.py` on the seed alignments of Rfam 15.1. The design, the rule, the power it must show and four predictions are in Q-038 under version 5.95. **The result goes beside them, whichever way each comes out; a flat result is not written unless the power is shown.**


## Q-038 after the first method (version 5.96)

The variance test called two of four known cases of descent nested, so by its own rule it gives no verdict.

- **[done in versions 5.164 and 5.165: a second method, which passed the gate with twelve of twelve controls]** **A method that passes the gate.** What failed is sensitivity among distant members. Candidates, none tried: a null that keeps column and pair composition and not the composition of sequences, read beside this one; the count restricted to slowly changing columns; the agreement of the tree from one half of the columns with the tree from the other; and the full alignments in place of the curated seeds. Each is to be tried on the four controls first, and on constructed alignments before that.
- **[done in version 5.163: Section 15.3 is corrected where it stood and the conjecture's standing no longer says strengthened]** **Line 12 and conjecture W7** lean on likeness without shared sequence as a sign of repeated arrival. This result says that such an absence is also what known descent looks like at a distance. The sections are not edited in this pass, which found the gap.
- **[done in version 5.165: under the second method RF00008 is not told at the level read, p 0.0133, and nested at 90 percent]** **Seen and not read:** the hammerhead family of clue 12.7 crosses the threshold at the level read (1.52, 14 sequences).


## Q-042 after the second search (version 5.175)

- **[done in version 5.176 for Sections 15.2 and 15.3; 16.5 left, and why, in Q-042]** **Section 15.2 says only that the hammerhead core, a few tens of nucleotides, is recoverable.** An abstract now gives a ligase of 93 nucleotides recovered from random sequence (`ekland1995`). Whether the section should say so, and what the 93 does to the unmeasured interval it names, is the step of Q-042 that asks for the consequence in Sections 15.2, 15.3 and 16.5, and is a pass of its own. The full text of that paper, closed, would give the pool size and whether the families were independent.

## Q-038 after the second method (version 5.165)

Eight of ten readable self-cleaving ribozyme families are nested at the level read, none is flat, two cannot be told. What it leaves:

- **[work] The pair of clue 12.2 read together:** the hammerheads of obelisks and of viroids aligned and read by the second method, with the obelisk sequences from `zheludev2024`. Needs a design written first, and the sequences. **Version 5.168:** checked, and not doable here as things stand: no covariance-model aligner is installed and no obelisk hammerhead sequence is held. **Version 5.169:** the sequences are now held (198, CC BY 4.0, `analysis/obelisk-hammerheads/`); what is lacking is a covariance-model aligner, and the position of the hammerhead in each obelisk.
- **[done in version 5.166: by their accessions it holds none that can be told to be an obelisk; 82 of 85 members are old deposits and 3 are of unread origin]** **Whether the type III hammerhead family of Rfam holds the sequences of obelisks and of viroids,** which decides whether the test says anything of clue 12.2's pair. The seed alignment names its members; the question is which of them are which. Not done: it was found while writing the consequence for the clues.
- **[done in version 5.170: it does not; no tree of the circular RNAs, one tree of the delta antigen protein only]** **Whether `lee2023` reports a test of nestedness inside a cluster,** the last step of Q-038.
- **[done in version 5.167: it does not; the ender is met for eight families and not shown for the objects the clues rest on: of four hammerhead families one is nested, one not told, two unreadable, and the HDV ribozyme is unreadable at the level read]** **Whether thread T-12 ends for the families that are nested,** by the second half of its ender, or whether the limits stated in Q-038 keep it open. A decision of its own, in its own pass, as D-0042 was for thread T-08. Q-039's record still names Q-038 as a blocker.
- **[work] The 70 percent level,** where the groups lose their nesting faster than the controls. It was counted and not read. A design for reading it would be written before it is run.

## Q-001 after the third test (version 5.97)

Four predictions held and one failed: a sample of donor 3034 counted as a zero holds two fragments, three months after a sample counted and found empty.

- **[work] What the December fragments are.** One mate shares variants with the donor's own August sample and with no other sample counted. Two things would say more: the reads of the August run that hold a diverged stretch and were not kept by the exact match, and which libraries shared a sequencing run with the December one. The archive's read names do not carry the run and the lane; the submitted files or the depositors would.
- **[work] The same pattern before the appearance.** Two empty samples and then a detection is what the one appearance rests on, and the same donor now shows that pattern without a beginning. Whether Section 4.2 should still call it an appearance is a change of wording for its own pass.
- **[work] The exact match in a diverged copy.** Most stretches of donor 3034's reads are not the reference's. A count that allows a mismatch, beside this one, would say how much the floor loses in such a donor.


## What the list of gaps shows could be checked from here and never was (version 5.98)

`EVIDENCE_GAPS.md` is generated from the records (D-0036); its ninth section is `manuscript/PRECISION.json`. The pass that made the list made none of the checks. In the order of what each costs:

- **[work] Corrections and retractions.** Each of the 125 cited sources asked, at Crossref and at Europe PMC, for a correction or a retraction notice. It needs no access and has never been done; one source the paper once leaned on was retracted.
- **[work] The zeros that held reads in Q-001, and reads from a neighbour.** Which samples of the cohort shared a sequencing run, and whether the few fragments counted in a sample the table gives as zero could have been assigned from a library that held many. The archive's read names do not carry the run and the lane (version 5.97), so this needs the submitted files or the depositors.
- **[work] Was it ever repeated.** For the source of each of the eight clues that discriminate: a search for an independent repetition, with the queries kept.
- **[work] How many independent cases.** A count, for each clue, of the donors, sites or laboratories behind it.
- **[work] Controls reported.** For each laboratory record of the register, which controls its source reports; this needs the full texts, and 51 of 125 are open.
- **[work] The numbers of the other sections.** `manuscript/NUMBERS.json` covers three sections.
- **[work] A falsifier for each clue and each thread** (Q-030): the file now prints at every build that none has one.
- **[work] The list itself.** A case met in a later pass is added with the phrase that records it. The list is one reader's; a second reader would add to it.
- **[decide, the author's] Whether the list is rendered into the paper**, as a supplement beside Supplement J, or stays a file of the repository.


## After the two sources of the measured rows were read through (version 5.99)

- **[done in version 5.113, D-0039: a candidate as a population, never a candidate for a beginning]** Is a population in a vessel an object for the entry rule? D-0035 asks for a strong form measured in an object. Both measured rows of the table are populations: wells of vesicles, and a vial of droplets imaged in fresh portions. Either the rule says that a population counts and what then tells a population that maintains itself from a vessel that is fed, or the droplets stop being a candidate. Until it is decided the table says *a candidate as a population*.
- **[work] The supplements of both papers were not read.** The vesicle paper's Figures S1 to S11 and Table S1 hold the series this repository analysed from the deposit; the droplet paper's supplement holds the fits behind the constants, of which one table was read.
- **[work] The fitted solubility.** The figure of 2 to 3.5 replacements moves in proportion to it. The supplement may give the spread of the fit; nothing here does.
- **[work] One operator.** The vesicle paper says that handling moves the reading and that one person made every transfer. Whether sister wells were pipetted one after the other, which would make part of their resemblance the hand, is not in the main text.


## The article exists (version 5.100)

`build/companion.md` is the article of D-0035, assembled from `manuscript/companion/`. What it still wants, in the order of what each costs:

- **[done in version 5.107]** ~~Its length. The assembled article is about 11,300 words with its tables, on 2 December 2026, where six to eight thousand were aimed at. Sections 5 to 7 are the old companion kept whole, about 3,600 words, and are where it could be shortened; nothing was cut in the pass that wrote it.~~ The old companion's statement is Appendix A of the article; the body is within the length aimed at, and nothing was cut.
- **[done in part on 2 December 2026]** ~~A print that has been looked at. `python build.py --pdf`, then the pages as images; its main table has seven columns and has not been seen on paper. The printed files in `build/` are from 1 December 2026 and are of the old companion.~~ Printed at version 5.106: 21 pages, 8 tables, none wider than the page. Pages 1, 4, 5 and 6 were looked at as images: the title and contents, and the seven-column table, which runs over three pages with its head repeated and reads. ~~**The other seventeen pages were not looked at.**~~ **Looked at in full on 2 December 2026, after the article was shortened (version 5.108.1):** all 23 pages, as images six to a sheet, for layout and not for wording. One fault was found: the last line of the list of contents stood alone on a second page. The title page was tightened by two sentences and the appendix's title shortened, and the print is now 22 pages with the contents whole on the first, which was looked at again. No table is cut or squeezed.
- **[done for four of six in version 5.109]** ~~The six rows that rest on the author's second manuscript, each compared with its own source: the figures of two were found in the full text of their source, one was not, and three were not looked for.~~ Four were compared with passages of their sources. ~~**[work]** Those four read through.~~ **[done in version 5.120, supplements excepted]** ~~**[blocked]** The other two: Uwins and others 1998 and Reche and others 2025 have no record at Europe PMC and no text is held.~~ **[done in version 5.116]** Both were reached by a second route and read through, and four cells of their two rows changed.
- **[work] The supplements of the two papers** (the item of version 5.99).
- **[work] Sources for the three examples that justify the rule:** the bottle, the dye and the flame are this document's own.
- **[decide, the author's] Who reads it.** The first specialist who is sent it is to be asked to fill the blind sheet (`python life.py grader`), as decided in version 5.93. Sending it to anyone is the author's.
- **[decide, the author's] Its title,** *Steps towards life: where each candidate stops*, was given in this pass and is easy to change: it is the first line of `manuscript/companion/00-front.md`.


## After the hits of steps 1 and 2 were restated (version 5.101)

- **[done in version 5.102]** ~~The record of the precursor search is behind its results. Q-046 still says *Not run* under *Where it stands*, though both halves were run in versions 5.44 and 5.52; Section 23.1 has not been extended by them, which Q-046 lists as a step; and the paragraph after the table of Section 18.1 still says the comparison has not been run for this paper. One pass, the next.~~ What is left of Q-046 is the cultivar of the experiment, which no assembly named there covers.
- **[work] A rate for the obelisks** (step 3 of the programme). Until one is held, the time in which a negative of step 2 would count cannot be computed for them, and D-0037 says so.


## Q-017, is it the element or its host: designed and predicted, not yet computed (version 5.103)

- **[done in version 5.104: no organism goes with the element, at a power that says little; one test was badly made; see Q-017]** `python analysis/obelisk_cooccurrence.py` on the cohort's table of organisms. The design, the rule and predictions R1 to R4 are in Q-017 under version 5.103. **The result goes beside them, whichever way each comes out; a result of no candidate is not written without its power.**


## Q-017 after its first step (version 5.104)

- **[work] A test with the power the prediction asked for.** Presence in a table of organisms finds a host only if it is seen in nearly every sample. Two things would do better and neither is tried: the organisms counted in the metatranscriptome reads themselves, which are 36 GB and were not kept; and the element's abundance set against each organism's abundance, not presence, across the 32 samples that hold it.
- **[work] The organism the badly made test named,** *Clostridiaceae bacterium JC118*: commoner among the carriers, 5 of 7 against 4 of 30 with one sample each, and not going with the element inside any donor. A thing seen on seven donors. The other cohorts in which the element was reported would say whether it is more.
- **[work] The other elements of the cohort were not asked.**


## Q-049, which measurements can tell the two pictures apart: designed, not yet run (version 5.105)

- **[done in version 5.106: no measurement in hand can tell the pictures apart; the cohort design turns on a calibration that has not been made; see Q-049]** `python analysis/two_pictures.py`. The model, the rule and expectations E1 to E4 are in Q-049 under version 5.105. **The tables go beside them, whichever way each comes out.**


## After the simulation of the two pictures (version 5.106)

Every item of the order of work fixed in version 5.93 has now been taken once: the central measurement, the nested-or-flat test, the article, the hits of steps 1 and 2, whether the element or its host appeared, and this simulation. What they leave, in the order of what each costs:

- **[work] The calibration that the cohort design needs** (Q-049, its third step): for a class of circular RNA with many known lineages, hide each of a hundred or more from the database in turn and ask whether a relative of it is still found at thresholds fixed beforehand. It is work on public sequences. Until it exists, counting orphans in any cohort cannot tell the pictures apart, and a count taken against an estimate used as exact would find beginnings where there are none.
- **[done in version 5.108]** ~~The verdict of Q-049 entered where the programme lists its steps, in Section 18.1, in a pass of its own: which steps cannot tell the pictures apart, and what the two that might would need.~~
- **[done in version 5.112, D-0038]** ~~The hit of step 11. *Any non-zero appearance rate* is met by arrivals under both pictures (found in version 5.108). A restated hit would have to be an excess of orphans over what a calibration allows, which is the test of Q-049.~~
- **[work] The catalogue at every visit** (Q-001), only after the calibration.


## The calibration of Q-049, taken once for the viroids: designed, not yet run (version 5.110)

- **[done in version 5.111: nine in ten in one family, none of five in the other; names are not lineages; see Q-049]** `python analysis/relatedness_calibration.py`. The design, the thresholds and expectations C1 to C5 are in Q-049 under version 5.110. **The result goes beside them, whichever way each comes out.**


## After the first calibration (version 5.111)

- **[work] The calibration on the class a cohort would catalogue.** The viroids show that the share differs between two families of one class from nine in ten to none in five. For the circular RNAs of a human cohort, the lineages are those of the survey that named them; the deposit is large and was not fetched.
- **[work] Lineages by sequence from the start.** Joining names by single links makes one lineage of eight names and 1,729 records, which is more than one species. A clustering at a stated identity, made before anything is hidden, is the design a second calibration should have.
- **[work] The eight lineages with no relative.** Whether an alignment that needs no exact word of 16 nucleotides finds one.


## The calibration on the obelisks: designed, not yet run (version 5.114)

- **[done in version 5.115: 1,441 of 1,744 clusters keep a relative, where fewer than half was expected; see Q-049]** `python analysis/relatedness_calibration.py --obelisks`. The design and expectations O1 to O4 are in Q-049 under version 5.114. **The result goes beside them, whichever way each comes out.**


## After the calibration on the obelisks (version 5.115)

- **[a first form run in version 5.118, from the survey's own assemblies: it cannot serve, since neither first assembly that can be checked is an appearance; the catalogue has to be made by counting reads]** The catalogue, which is the other half of the restated hit of step 11. Every cluster of obelisks looked for in every sample of a cohort, with the samples counted and found empty, so that an appearance is a first detection after an empty sample (the rule of Q-001). The survey's table has a column `experiment_ID` that was not read here. A design and a prediction come first, in a pass of their own.
- **[done in version 5.121: at most one decoy of 50 meets the loosest threshold, so the figure of 0.94 is above chance]** The control on the viroids. The calibration of version 5.111 never asked how often a decoy meets its thresholds; at the loosest one, in the obelisks, 5 to 12 in 100 do.
- **[work] What the shared stretches are.** A stretch of 40 columns shared by two clusters may be a ribozyme, a gene or an element that moves; nothing was looked at but the count.
- **[work] Whether the share differs between groups of obelisks,** as it did between two families of viroids.


## After the last two rows were read in their sources (version 5.116)

- **[done in version 5.130: seven of eight groups of the paper's table reproduced; with iron a rise the paper's test does not tell from the control; a reading is one vial at one setting]** The spreadsheets of Reche and others 2025, where its data are: fetched in version 5.126 and not opened, being in the old binary format of Excel, ~~for which this repository has no reader.~~ Its supplementary table was read: the sizes the paper quotes are means of readings whose medians are far lower. ~~not fetched, so the sizes quoted are the paper's and were not recomputed.~~
- **[for the author; narrowed in version 5.130: the paper's data show a rise with iron at one dose of two, which its own test does not tell from the control, so the line is nearer the data than this note allowed]** One statement of the second manuscript differs from its source. Its line 19, at commit `ebf1484`, has reassembly in lake water depending on calcium and iron; the source found it with calcium and, against the control, not with iron (Q-036, version 5.116). Nothing was written to that repository.
- **[work] Sources marked blocked after one route.** Two were found open by a second. The other items marked blocked in this file were not gone through again in this pass.


## After the catalogue by assembly (version 5.118)

- **[done in version 5.122: in the first sample of one donor; an appearance and a loss in the other; all five expectations held]** The reads of the second cluster, delta, counted in the ten metatranscriptomes of donors 4016 and 4022, by the rule of version 5.79, with a prediction first. Its two first assemblies fall on one date in two donors of one site, and nothing held says whether the samples before them were empty.
- **[decided on the author's delegation in version 5.131.1: not read; the ground and what it leaves undone are in Q-001, and the author's word reverses it]** The catalogue by counted reads for the class, which is what step 11 needs: every cluster in every sample. Three choices. **Nothing more:** the cohort holds two clusters of the class by assembly, and versions 5.115 and 5.118 put the 300 appearances the test needs some two orders of magnitude beyond it, so no count of this cohort can decide step 11. **One sample each of thirty more donors** for the second element: about 25 GB and two hours of fetching; it would bound how many donors carry it, as was done for the first element, and give no rate. **All 762 metatranscriptomes:** about 500 GB and a day and a half of fetching at the speed of 2 December 2026, with a matcher for many thousand seeds still to be written; it would give the rate of each of the two elements a denominator. This project's recommendation is the first, because neither of the others can change what Section 18 says of step 11; the fetches are the author's to order, since the earlier one was stopped on the author's word. In this cohort the class is two clusters by assembly; what counting reads of all 1,744 would find is not known, and it means reading all 762 metatranscriptomes.

## After the four sources were read through (version 5.120)

- **[done in version 5.126 for the five that have one, less the cells of fifteen tables, five films and three spreadsheets]** The supplements of the six sources of the rows taken from the second manuscript. ~~None was read.~~ Three hold the figures and videos their texts point to, and one the data of its paper.
- **[for the author] The second manuscript's two days for the longer RNA are in its source.** Version 5.109 recorded them as differing; that was this record's error and is withdrawn (Q-036, version 5.120).

## After the reads of the second element (version 5.122)

- **[work] The second element in the other 97 donors** (102 when this was written; five were counted once each in version 5.125 and hold none). It was counted in the two donors it was assembled in. The first element is in seven donors by its reads and was assembled in four, so donors that hold the second below what assembly sees are to be expected and were not looked for. Without them there is no denominator and no rate.
- ~~**[access] Whether the two samples of 23 December 2014 were prepared together.** The batch of a sample is not in the archive's table held here; the cohort's own metadata may have it.~~ **[work, designed in version 5.123]** It has the order and the date of receipt. ~~Expected and not yet run: `python analysis/obelisk_delta_count.py --batch`, then the neighbours fetched and counted.~~ Read in version 5.124: different orders, no neighbour by order and date. ~~Expected and not yet fetched: the five samples of other donors received on that date, named in `analysis/obelisk-appearance/reads-delta/neighbours.tsv`.~~ **Done in version 5.125:** none of the five holds a fragment, and the appearance stands by the criterion; the stool sample is the donor's own by its organisms. Not ruled out: a contamination of that one RNA preparation alone.

## The sweep of thresholds: designed, not yet run (version 5.132)

- **[done in version 5.133: by the threshold; no stretch of the sweep on which the count of groups holds still, and 22 of 50 names with a gap]** `python analysis/species_thresholds.py`. The design and expectations T1 to T4 are in Q-013 under version 5.132. **The result goes beside them, whichever way each comes out.**

## After the clues were given what would end them (version 5.136)

- **[work] The section *What would end it* of the clues is rendered by nothing.** It is in the 81 records and is counted by `EVIDENCE_GAPS.md`; the clue tables of the paper do not show it. Setting it there changes every clue table and its comparison in `tools/test_generators.py`.
- ~~**[work] The grades against the enders.** Where a clue's section says it ends on its own standard explanation, or has no weight to lose, its grade still says what it said. Each such case is a regrading, three edits, in its own pass.~~ **Done in version 5.137** for the 24 clues whose sections say so: five regraded from 1 to 0, three left with the reason, 16 at 0 already.
- **[work] The threads' section is rendered by nothing either,** as all of a thread's text has been.

## After the grades were set against the enders (version 5.137)

- ~~**[work] The other clues graded 1, against the grade's own condition.** Section 1.5 gives the grade of 1 to a clue whose two readings predict different further consequences *named in the clue*. Version 5.137 applied that to eight clues and moved five. The other 36 at grade 1, and the eight at grade 2, have not been read against it.~~ **Marked in version 5.142,** in Q-030: of the 39 at grade 1, 11 name no such consequence; of the 8 at grade 2, 2 do not meet the grade's condition. No grade was moved by that pass.
- ~~**[work] Nine sections that say their clue bears on something other than a beginning:** 6.5, 8.2, 8.6, 8.9, 9.2, 11.2, 11.5, 11.6 and 12.3. Their grades were not touched in version 5.137, because the step it closed named two kinds of section and these are a third. Clue 6.5 is one of the eight at the highest grade.~~ **Done in version 5.143:** seven of them moved, 6.5 from 2 to 1 and six from 1 to 0; clues 9.2 and 11.2 name a further consequence and stay.
- **[work] The certainty of clue 7.5.** Its figure rests on one study, which calls its analysis preliminary and says the accuracy of its method has not been assessed. The clue stands at certainty A.
- ~~**[work] Line 8 after two of its clues fell.** Six of its nine stand at 0 and three at 1 (8.2, 8.6, 8.9). Whether the line's own ender is met is a decision of its own (D-0040).~~ **Decided in version 5.143 (D-0042):** all nine stand at 0 and the line is kept as an analogy.

## After the count of positions two ribozymes share (version 5.139)

- **[work] What a count of letters cannot see.** Paired positions that changed together between the HDV ribozyme and the CPEB3 ribozyme are not the same letter and were not counted. A comparison by a model of the fold would count them; it needs a tool that is not on this machine.
- ~~**[work] The front page of the repository** says of seven historical candidates that none survived an examination to a conclusion. Version 5.60 corrected the paper to six concluded and one reopened, and version 5.139 adds that one of the six was closed on a likeness that does not tell descent from a second finding. `README.md` has followed neither.~~ **Done in version 5.139.1.**

## After the proposals behind the virus catalogue were read (version 5.140)

- **[work] ~~Eleven~~ Fourteen of the seventeen proposals** (the count corrected in version 5.147) the lists name for a movement out of a placement were not fetched, and ~~three of the six fetched were searched and not read through (the abolition of Caudovirales, the promotion of Autographiviridae, the realm of the deltaviruses).~~ ~~one of the six fetched is still searched and not read through, the promotion of Autographiviridae; the other two were read in version 5.144.~~ all six fetched have been read in their bodies, the last in version 5.147.
- ~~**[work] The documents that made the other realms,** from 2017 to 2020, were not read. Clue 4.1 names a consequence, where a realm's founding genes came from, that has been looked at only for the two realms divided since.~~ **Searched in version 5.141, and not read through:** a source outside viruses is named for two realms, and for Duplodnaviria and Adnaviria nothing was found. ~~Reading the five through is still owed.~~ Two were read in version 5.144, and for Adnaviria the search had missed what matters; ~~the documents for Riboviria, Varidnaviria and Monodnaviria are still searched and not read through.~~ ~~those three were read in version 5.145 as far as a paragraph view allows, which is not the whole; a reading of them from the files themselves is still owed.~~ those three were read whole in version 5.147, from the text runs of the files.
- **[work] One new realm with no source named.** Of Volvereviria the document says its hallmark proteins are not close to those of other known viruses, "suggesting an independent origin of this virus group". What is known of where that group came from was not looked for.

## After seven grades were moved on the marks (version 5.143)

- ~~**[work] Six clues that do not meet the condition of their grade and were left:** 3.2, 5.4, 12.1, 12.4 and 12.5 at grade 1, and 6.1 at grade 2 (marked in version 5.142). Each is owed a rewording that names the consequence it has in mind, or a lower grade.~~ **Regraded in version 5.146.** A clue is not reworded here, so the grade paid.
- ~~**[work] Clue 9.2 names the wrong line.** Its reading says that resemblance "is what Line 11 shows to be unreliable". Line 11 is about why the simplest replicators stay simple; the line that argues from resemblance is Line 8, which is Section 11 of the paper. Found in version 5.143 and not corrected.~~ **Corrected in version 5.145.1.**
- **[work] The second, blind grading** that Section 1.5 recommends has not been done. ~~Twelve~~ Eighteen grades have now been moved by the party that wrote them, in versions 5.137, 5.143 and 5.146.
