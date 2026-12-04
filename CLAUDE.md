# Working rhythm

Conventions for this repository. They were not designed in advance; each one is here because something went wrong without it. The version that introduced each is in the revision history, `manuscript/supplements/H-revision-history.md`.

**Read `build/BRIEF.md` first.** It is generated, it holds the current state in computed numbers, and it leads with what has already been overturned. Nothing in this file repeats a number, because a number typed twice drifts.

## The rule that matters most

**When a new thread opens while something is unresolved, write the unresolved thing down before going further.**

This repository has lost work twice by not doing that: a plan specified down to its dataset accessions was abandoned without a note when the next idea arrived, and two analyses sat unperformed for three revisions while new records were added to the register. Both were recovered only because an outside review asked why the cheapest tests were the ones not run.

So, in order:

1. Before starting something new, record what is being left: a task, `python life.py new task T-NNNN "TITLE" --sort work|decide|blocked --needs data`, with the item written in its file. `TODO.md` is the list generated from the tasks; the revision history is the permanent record with the version that raised it.
2. Record it even when it looks trivially resumable. The hop-viroid plan looked trivially resumable.
3. If what is being left is a *question* rather than a task, it belongs in the open-questions graph, with what would close it.
4. Never let a new record, clue or section enter while a comparison already named in the programme stands undone. This rule is in the paper itself, at the end of Section 23.

## The negative record, which is the weakest part of this repository

A measured gap, recorded as Q-030, and the reason this section exists rather than an instruction.

**What was never done is not a kind of record here.** Experiments never performed, experiments performed whose data are incomplete, data that exist and were never analysed, retrieval that failed — all of it lives in prose, scattered across the manuscript, the questions, `TODO.md` and commit messages, in several formats. It cannot be counted, checked or queried, and it drifts. The two losses described above are exactly this failure, and nothing in the structure prevents a third.

From version 5.200 one part of it is a kind: a thing owed is a task with a status (D-0045), so what is left undone can be counted and listed. The attempts never made, the data never analysed and the retrieval that failed are still prose. For those, three obligations stand in the place of a kind, and they are the minimum:

- **An attempt that was not made is recorded where the thing it would have established is claimed**, with what it would measure and what its absence costs. Section 4.2 does this for rates; most of the rest does not.
- **An attempt that failed to complete records how it failed and what would complete it.** A full text that could not be fetched records the routes tried, as Q-021 does. Data that returned an error record the error.
- **A prediction is written down before it is looked at, with its date.** This project's own history includes criteria that moved after the result was seen, which is what Section 2.3 and Section 4.3 contradicting each other for three revisions was.

From version 5.98 the scattered negative record is gathered in one generated view, `EVIDENCE_GAPS.md` (D-0036). It is a view and not a kind: nothing cites it, it carries no status, and the three obligations stand.

Two further gaps measured at the same time, both inside existing kinds:

- **The 81 clues carried no falsifier until version 5.136.** Each now has a section *What would end it* (D-0041) beside what was observed, how it reads under the hypothesis, the standard explanation and a grade. It was written by this project from the clue's own text; the grades were set against it in version 5.137, where five clues went from 1 to 0 and three were left with the reason, every clue graded above 0 was read against its grade's own condition in version 5.142, and thirteen grades were moved on those marks, seven in version 5.143, where Line 8 became an analogy (D-0042), and six in version 5.146. **A clue is not reworded to earn a grade:** version 5.143 left six clues for a rewording, and that was against the rule above that a claim changes grade and not statement.
- **The 14 threads recorded what they argue and not what would end one, until version 5.135.** Each now carries a section *What would end it* (D-0040), written by this project as a proposal, with where the records stand against it. A result that bears on a thread is set there, and an ender is never reworded after such a result without that being said.

## How claims are handled

**Evidence is append-only. Claims change status. The hypothesis gets reformulated.** These are three different kinds of object and they must not be edited as if they were one.

- An observation, once recorded with its provenance, is not rewritten. If it was misread, the correction is a new entry that supersedes it, and both stay visible.
- A claim carries a status and a grade. Changing them is ordinary work and needs no ceremony beyond saying which version changed it.
- A reformulation of the hypothesis — or of a criterion, a falsifier, a definition — is a decision, and decisions are dated, numbered and never deleted. The ones that were overwritten silently are why Section 2.3 and Section 4.3 contradicted each other for three revisions.
- **An evidentiary level is not a claim about origination.** Every register record also states which of the four meanings of *new* it reaches (`novelty`), because a record can reach the top level at the second meaning and say nothing about the fourth. Section 1.4 named those four and was wired to nothing for most of this project's life.

## How numbers are handled

- **Start with the [analysis guide](analysis/README.md).** It maps manuscript sections to scripts, inputs, commands and the results each run can verify. For a new or revised calculation, update its entry and cite the script from the section that uses the result. Record the input source or version, assumptions, units and denominator. Identify any missing input and label examples and self-tests explicitly.
- **Verify record counts by parsing.** `python life.py stat` for an overview, `python tools/compile.py` for the whole state. The build checks the counts and phrases in `manuscript/EXPECT.json`.
- A figure is quoted with its **denominator and its date**. "About 31 percent of clusters" became wrong when the archive grew; "4 percent of entries" and "41.6 percent of clusters" are two true statements about the same fact.
- A citation carries its **reading level**: full text, abstract, search extract, or secondary. A number from a secondary source says so. `python life.py provenance` prints how many clues rest on a source this repository can show was read in full and how many on an abstract, so that the distribution cannot close quietly, and Section 19.2a renders it; **the level is raised in the pass that reads the source**, because the levels of thirty-six sources stood below what the clues said had been read until the review of 3 December 2026 (T-0357). The Europe PMC open API (`sources/abstracts/README.md`) reaches abstracts and open full texts where page fetches fail, and is the first route to try.
- **A statement carries a mark saying whether it was found in what was read of its source** (D-0032, on the author's instruction of 1 December 2026: mark all such things, and keep marking them). Every clue, every register record and every entry of the index of objects has a `statement` field, one of `found`, `found in part`, `differs`, `not found`, `not compared`, and says under `## Against the source` what it was compared with and what was missing; the tables show the mark beside the source, the level and the step, and `python life.py statements [clue|record|entity]` prints the list. The numbers the paper states in its own sentences are listed, for three sections, in `manuscript/NUMBERS.json` with the same five words; a number added to the prose and left out of that file is not caught, and Section 19.2c says so. A reading level is a fact about the source and was taken for a check of the clue: clue 11.6 carried an interval its source's abstract does not hold. Three things follow for every pass:
  - **Mark at the moment of recording.** A figure not seen in the text read, a wording that is this paper's own, a number taken from someone else's report: each is said where it stands, in the record, and not left for an annotation nothing reads.
  - **A quotation is the source's own words**, and a script that writes one checks it against the text held.
  - **The pass that marks does not correct.** `differs` and `not found` are corrections owed, each in its own pass, when the source has been read far enough to write the right statement. `not found` is not *false* and `found` is not *true*.
- An **absence carries the queries used to look for it.** "Not found" without them is an assertion; with them it is checkable.
- **A number with a time in it names what the time was.** A rate was computed here by dividing a yield by a preincubation, from a figure legend quoted in the same pass. Campaign length is not observation time either.
- Figures that display data are **generated from the data**, not drawn. Figure 8 carried a discrepancy for four revisions because it was drawn by hand; it now cannot.

## How corrections are handled

- A wrong claim is **struck through and dated, never deleted.** The record of what this paper got wrong is the main reason to believe what it currently says.
- Every change records **which direction it cut**: for the hypothesis, against it, or neutral. A reader is told to weigh the authors' judgement by the ratio, which `life stat` counts.
- When a prediction of the paper is tested and fails, that is a result and it goes in the main text, not a footnote.
- **The pass that finds a gap does not fill it.** A repair is a reformulation and goes in its own pass with its own decision. Writing a conclusion and its refutation in one action is how the worst error in this project's history was made, and twice since then the restraint was right.

## Division of labour with the author

- **The author's part**: a decision about scope, a judgement about which variant of the hypothesis to keep, contact with depositors or other people, and anything that puts material in front of others.
- **My part**: analysis, verification, drafting, and keeping the record consistent. **Inventing a criterion is my part, not the author's** — asking the author to invent one was a misfiling, and the criterion turned out to be already written in Section 1.4.
- **Every question carries a `needs` field**: `data`, `access`, `laboratory`, `field`, `author` or `person`. `data` is the only value that means this project can do it unaided, and the field exists because the division of labour was stated in these conventions and recorded nowhere, so every question read alike. `python life.py work` prints the partition; Supplement J renders the handover for everything that needs hands.
- Where something needs the author rather than more work, it is a task of sort `decide` and is not quietly resolved by guessing. It is put as a choice between stated options with their costs, never as an open problem.

## Where things live

The repository was restructured in `v3.0` into a research compendium. The split is by **durability**, which is the distinction the paper violated for three revisions.

- A source, once recorded, is not rewritten: `references.bib` and `sources/`. How far it was read is `readinglevel`; what was taken from it, and any later correction, is `annotation` — **which nothing yet reads**, and which until version 5.28 the parser in `tools/refs.py` dropped outright, with the last field of every entry. From version 5.24 the part of that layer the argument rests on is a field and not prose: every clue says whether its statement was found in what was read (D-0032). Register records (version 5.33), the index of objects (5.34) and the numbers in the manuscript's own sentences for three sections (5.35) carry it; the rest of the manuscript's numbers do not, and `TODO.md` says which. Audits arrive in `sources/audit/`, and its `README.md` is the authority on whether each was acted on.
- A claim changes status and grade, not statement: `claims/`, one file per clue.
- A reformulation of the hypothesis, a criterion or a falsifier is a **decision**: `decisions/`, dated, numbered, never deleted, superseding by reference.
- A line of argument is a **thread**: `threads/`, with its own status, able to die without taking the hypothesis with it.
- A conjecture and the clues it rests on: `conjectures/`. An entity whose descent is undemonstrated: `register/`.
- The index of objects: `entities/`, one entry per object named in the register, the atlas (`sources/atlas/`) or the track, with namespaced aliases (D-0028). It makes no claim about origin. `stage` places an object on the four-step axis of D-0030 (formation, maintenance, heredity, lineage) only on a statement of its source written in the entry; a register-only entry stays `unassessed`.
- A fork in the thinking is a **question**: `questions/`, with `blocks` and `blocked_by`; `OPEN_QUESTIONS.md` is generated.
- A thing owed is a **task**: `tasks/`, one file each, with a `status` (open, done, dropped, superseded), a `sort` (work, decide, blocked), a `needs` as for questions, and `checked`, which says whether anyone has confirmed it since it was written (D-0045). `TODO.md` is generated from them and `python life.py tasks` lists them. A task is closed with `python life.py set T-NNNN status done` and a line in its file saying by what; it is never deleted. Tasks are in no part of the paper. The list as it was written by hand until version 5.200 is kept whole in `tasks/archive/`, and the 316 tasks made from it say what it said and are unchecked until someone looks (`python life.py tasks unchecked`).
- What is lacking is `EVIDENCE_GAPS.md`, generated (D-0036): what the case does not show, the work never performed, the sources not read in full, the statements not found in their sources, and every way a result may be inexact with whether it was ever looked for. One list in it is kept by hand because no record holds it, `manuscript/PRECISION.json`. Every case it says was met here quotes words from the file it names, and the `precision` check compares them. **A way of being inexact that a pass meets is added there, with the phrase that records it;** the file names gaps and corrects none.
- The narrative is `manuscript/`, one file per section, in the order given by `ORDER.txt`. A second document, `manuscript/companion/`, states the claim the records actually support, from the same records and the same checks (D-0023), and since version 5.100 is the article on the classification of candidates (D-0035); its tables are taken from Q-036 by the marker `table:` and never typed into it: **the output is split and the record is not.** A branch is for a method, never for a claim — every finding of the last ten versions came from both claims sharing one register.
- Code is `analysis/` and `tools/`; output is `build/`. All of it runs on the standard library.

`python build.py` validates and then builds. Validate before building: a build from invalid sources produces a document that looks finished and is not.

**Never hand-edit a generated file.** `README.md`, `TODO.md`, `OPEN_QUESTIONS.md`, `EVIDENCE_GAPS.md`, `build/` and `figures/*.svg` are output. Editing them is work the next build discards.

**A regrading is three edits, all in data.** The atom, `manuscript/EXPECT.json` (its counts and its phrases), and the sentence that quotes the count. The validator says which of the three disagrees; none of them is code.

**Never add a claim to the manuscript prose.** Add the atom; the table follows.

**A marker is a line, never a string.** Naming one in prose, inside backticks, once made the assembler render a table into the middle of a supplement.

## Rules each of which cost a wrong claim in a tagged version

- **A check that has not been seen to fail is not a check.** Break an input on purpose, watch it fail with a message naming the file and the cause, then restore. `python tools/test_check.py` does this for every check; run it after touching `tools/check.py`. A case that depends on a fact about the data rather than on the rule stops testing when the data move, which has happened twice.
- **One experiment, not two.** A conclusion needing two facts needs them from the same experiment. The last record at the highest evidentiary level fell because its copying and its precursor were in different reactions of one publication.
- **An abstract supports its own words and nothing more.** A record written from an abstract says so and does not state a conclusion the abstract does not. Read the sentence you are quoting: one record held its own refutation for two versions.
- **Parts 1 to 3 of the origin test are satisfiable by an event in which nothing began.** The fourth part — which meaning of *new* — is what excludes the permitting of a capacity that already existed.
- **An acquisition is not an origin, and a result is credited to one hypothesis.** V10 and V12 are separate claims (D-0021).
- **The record and the report of it are one step.** A question was announced as answered in a commit message while its own file still said open. After any status change, read `life stat` and `life diff <last tag>` before writing the message.
- **Two parsers of one fact is the defect, not a convenience.** Two commands counted the same rows and disagreed.
- **Naming a file is not acting on it.** Nor is naming a marker rendering it.
- **Nothing describing this project to an outside reader is written by hand.** Three hand-written briefings each asserted something the records had withdrawn; `tools/compile.py` replaces them. `README.md` is generated too, by `tools/readme.py` from `tools/readme-template.md` and the records (`--self-test` after touching it): the template holds no number, and what a person needs to work here is in `docs/GUIDE.md`, written by hand; where it gives a count of the records it says of which version, and sends the reader to `python life.py stat` for today's.
- **Scripts that edit this repository use neither heredocs nor format strings over prose.** This shell halves backslashes in heredocs, and a format string left a raw token in the manuscript for three versions. Write the script to a file; substitute by replacement.

## The conventions have a procedural form

Written as skills under `.claude/skills/`, so they are followed rather than remembered. They live in the repository rather than in a user configuration, because they are part of this work and should travel with a clone.

| Skill | For |
| --- | --- |
| `audit-integrate` | a pasted audit or outside review — **corrections first, additions second** |
| `record` | adding a claim, question, conjecture, register record or decision |
| `regrade` | a grade change, which is three edits, all in data |
| `close-question` | answering, closing or reopening a question |
| `version-bump` | closing a pass on `next`: whether a version is owed, `life diff`, the history row, the draft, the pull request |

## Practical

- **The repository is in English** (D-0026); working conversation is in **Polish**. The Polish originals of the functional-memory track and everything under `sources/` stay Polish on purpose, each track original with an English version beside it. Before translating a Polish file, list its directory. A translation of the whole repository into Polish was started in versions 5.1.2 to 5.3.1 and reverted in 5.4; those tags keep it.
- **An identifier is never reused** (D-0027), including one whose record was withdrawn; `D-0025` is retired. A term is defined once, where it is introduced, and there is no glossary.
- **`python tools/test_assemble.py` is run after touching `tools/assemble.py`:** cases on the helpers every output passes through, with broken copies of the functions that are required to fail.
- **`python tools/test_life_set.py` is run after touching `life set` or `life new`:** checks that edit real records and restore them. `python life.py set ID FIELD VALUE` is the way to change one existing field and `python life.py new question|decision|task ID "TITLE" --threads T-03` the way to make a question, a decision or a task; both are undone if the validator fails, and a regrade, which is three edits, is refused as one.
- **`python tools/test_grader.py` is run after touching `tools/grader.py`,** which writes the blind sheet for a second reader of the register (`python life.py grader`; `--key` prints the authors' own grading, to be read only after the sheet is back). One of its cases is run on a leaking copy and required to fail.
- **One command runs every test suite, before a version is closed: `python build.py --test`.** It runs each suite on its own, stops at the first that fails and names it: every check seen to fail (`tools/test_check.py`), every rendered table compared with the records, cell by cell (`tools/test_generators.py`), the commit gate end to end and the question it asks, the assembler, `life set`, the grader, the self-tests of the tools (the release, the README, the task list, the popular summary, the site, the deposit, `init.py`), the test that the task migration lost nothing, the simulation library, and the self-test of every script of `analysis/` that has one. The list is `SUITES` in `build.py`; the analysis self-tests are found by their text, and a tool that carries a self-test and is not in the list stops the run. Until version 5.199 three of them were named here and the others were remembered or not, and until 3 December 2026 thirty-nine tests were run by nothing (T-0357). After cloning, `python init.py` does the first set-up in one command: it checks the machine, installs the commit gate as a git hook, fetches the inputs that are not committed to `external/` (listed with their sizes and checksums in `tools/inputs.tsv`) and validates; `python init.py --self-test` is its own test, run after touching it or the manifest. `python tools/hooks/install.py` alone installs the gate; without it the gate runs only inside Claude Code.
- **A test that gates a commit is never piped through a filter.** A pipe returns the filter's exit code. Version 5.13 was pushed with the gate's own test failing because its output went through `tail`.
- **Commit and push are joined by a condition, never by a semicolon.** Version 5.1.1 was tagged and pushed on an incomplete commit because the step before them failed and the commands after it ran anyway.
- **A version is closed on `next` and released by its merge into the main branch; nobody pushes a version tag** (D-0044; `.github/workflows/release.yml`, `.github/workflows/ci.yml`, `tools/release.py`). Research branches enter `next`, never the main branch, and after a merge the generated files are rebuilt, never joined by hand. A push to `next` or a pull request builds a draft that is released nowhere: the PDFs, the popular summary and images of the pages are kept with the run. The repository is public, so anyone signed in to GitHub can fetch them and read the logs of the run. A push to the main branch is asked `python tools/release.py --decide`: a version with no tag yet is checked, built and printed on a Windows runner, tagged by the pipeline and published with notes taken from the version's rows in Supplement H; a push that leaves the paper, the supplements and the lead article as at the last tag releases nothing; a push that changes them under a number already tagged is refused. **A version number means a change to what a reader is given**, so tooling and rules take none. `python tools/release.py --self-test` is run after touching it. Until version 5.199 a tag pushed by hand made the release, and on 2 December 2026 that put out three versions of tooling as versions of the paper and one release that lacked what the main branch held. Each release also carries `tldr.pdf`, a popular summary written by an outside agent and checked by `tools/tldr.py` for its numbers, three sentences and its length (`--self-test` after touching it); **nobody reads it before it is public unless the draft is looked at, so the material it is given, `build/BRIEF.md` and the two abstracts, is what must be right.** The instructions to the agent are `tools/tldr-prompt.md`, and a change there is a change to what is published.
- One substantive change per commit. The message says what was overturned, not only what was added.
- A version line with its rows in Supplement H marks a closed pass; the tag follows from the release and `git tag` lists them. Before a commit, `python build.py --check`.
- `python life.py` answers questions about the records; reach for it before writing a script. Eleven throwaway scripts in one session is what it was built to replace. `life levels`, `life provenance` and `life unsourced` each surfaced a defect nobody had seen, and `life statements` lists the clues whose own words were not found in their source.
- Git on this machine needs `-c safe.directory=D:/Git/life`, and the author's identity check is `repo-check.ps1`, run before a commit that will be pushed.
- No tool is installed to solve a problem a short script can solve. There is no pandoc, LaTeX or make here and the build does not need them. A PDF is printed from the built page by a browser already on the machine: `python build.py --pdf` (`tools/pdf.py`). The PDFs are neither tracked nor checked, because a PDF carries the moment it was made, and from version 5.200 neither are the two HTML pages they are printed from (`build/paper.html`, `build/paper-reading.html`): they are built here by `python build.py`, were rewritten whole at every version, and are published as a site by the release (`tools/site.py`) when the repository variable `PUBLISH_SITE` is `true`; the tool refuses to print a page on which a table would be cut off at the edge of the paper, which is what the first print did. It prints the whole, three parts (main text, supplements, revision history) and a **reading edition**: `build/paper-reading.*` is the paper and the supplements with the struck passages left out and Supplement H not included, generated and checked like the other outputs. It is for reading and is never what to cite; the binding edition keeps every wrong claim visible, and nothing is ever struck in a source in order to look better in the reading edition. A passage that is mostly about its own correction reads as a fragment there, so write a correction as the old claim, struck, followed by what is now the case, and not as prose whose sentences hang on the struck words. **A print is not good until its pages have been looked at.** Version 5.18.1 measured that nothing overflowed and shipped a table set one letter to a line. Poppler's `pdftoppm` renders pages to images for that; it was installed for the user with `winget install oschwartz10612.Poppler`, and the build does not use it.
- Work may be split among models of different capability; the roles and rules are in [AGENTS.md](AGENTS.md#dividing-work-among-models).
