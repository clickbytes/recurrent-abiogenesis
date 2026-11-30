# Working rhythm

Conventions for this repository. They were not designed in advance; each one is here because something went wrong without it. The version that introduced each is in the revision history, `manuscript/supplements/H-revision-history.md`.

## The rule that matters most

**When a new thread opens while something is unresolved, write the unresolved thing down before going further.**

This repository has lost work twice by not doing that: a plan specified down to its dataset accessions was abandoned without a note when the next idea arrived, and two analyses sat unperformed for three revisions while new records were added to the register. Both were recovered only because an outside review asked why the cheapest tests were the ones not run.

So, in order:

1. Before starting something new, record what is being left. `TODO.md` is the working list; section H.6 of the revision history is the permanent record with the version that raised it.
2. Record it even when it looks trivially resumable. The hop-viroid plan looked trivially resumable.
3. If what is being left is a *question* rather than a task, it belongs in the open-questions graph, with what would close it.
4. Never let a new record, clue or section enter while a comparison already named in the programme stands undone. This rule is in the paper itself, at the end of Section 23.

## How claims are handled

**Evidence is append-only. Claims change status. The hypothesis gets reformulated.** These are three different kinds of object and they must not be edited as if they were one.

- An observation, once recorded with its provenance, is not rewritten. If it was misread, the correction is a new entry that supersedes it, and both stay visible.
- A claim carries a status and a grade. Changing them is ordinary work and needs no ceremony beyond saying which version changed it.
- A reformulation of the hypothesis — or of a criterion, a falsifier, a definition — is a decision, and decisions are dated, numbered and never deleted. The ones that were overwritten silently are why Section 2.3 and Section 4.3 contradicted each other for three revisions.

## How numbers are handled

- **Start with the [analysis guide](analysis/README.md).** It maps manuscript sections to Python scripts, inputs, commands and the results each run can verify. For a new or revised calculation, update its entry and cite the script from the section that uses the result. Record the input source or version, assumptions, units and denominator. Identify any missing input and label examples and self-tests explicitly.
- **Verify record counts by parsing.** Use `python life.py stat` for an overview. The build checks the counts and phrases listed in [manuscript/EXPECT.json](manuscript/EXPECT.json). For a numerical analysis, also run its documented command and compare the output with the reported result at the stated precision.
- A figure is quoted with its **denominator and its date**. "About 31 percent of clusters" became wrong when the archive grew; "4 percent of entries" and "41.6 percent of clusters" are two true statements about the same fact.
- A citation carries its **reading level**: full text, abstract, search extract, or secondary. A number from a secondary source says so.
- An **absence carries the queries used to look for it.** "Not found" without them is an assertion; with them it is checkable.
- Figures that display data are **generated from the data**, not drawn. Figure 8 carried a discrepancy for four revisions because it was drawn by hand; it now cannot.

## How corrections are handled

- A wrong claim is **struck through and dated, never deleted.** The record of what this paper got wrong is the main reason to believe what it currently says.
- Every change records **which direction it cut**: for the hypothesis, against it, or neutral. The ratio is in H.0 and H.1 and a reader is told to weigh the authors' judgement by it.
- When a prediction of the paper is tested and fails, that is a result and it goes in the main text, not a footnote.

## Division of labour with the author

- **The author's part**: anything requiring a decision about scope, a judgement about which variant of the hypothesis to keep, contact with depositors or other people, and anything that puts material in front of others.
- **My part**: analysis, verification, drafting, and keeping the record consistent.
- Where a question needs the author rather than more work, it is marked `[decide]` in `TODO.md` and is not quietly resolved by guessing.

## Where things live now

The repository was restructured in `v3.0` into a research compendium. The split is by **durability**, which is the distinction the paper violated for three revisions.

- A source, once recorded, is not rewritten: `references.bib` and `sources/`. How far it was read is the `readinglevel` field; what was taken from it, and any later correction, is `annotation`. There is no separate evidence layer: at this size it would duplicate the bibliography.
- A claim changes status and grade, not statement: `claims/`, one file per clue.
- A reformulation of the hypothesis, a criterion or a falsifier is a **decision**: `decisions/`, dated, numbered, never deleted, superseding by reference.
- A line of argument is a **thread**: `threads/`, with its own status, able to die without taking the hypothesis with it.
- A conjecture and the clues it rests on: `conjectures/`. An entity whose descent is undemonstrated: `register/`. Both render their tables in the manuscript, and what the prose says about their counts is in `manuscript/EXPECT.json`.
- A fork in the thinking is a **question**: `questions/`, with `blocks` and `blocked_by`; `OPEN_QUESTIONS.md` is generated and must not be hand-edited.
- The narrative is `manuscript/`, one file per section, assembled in the order given by `ORDER.txt`. A second document, `manuscript/companion/`, states the claim the records actually support, from the same records and the same checks (D-0023); the output is split and the record is not. **Clue tables are markers**, rendered from `claims/` at build time, so a regrading changes the manuscript and the figures together.

`python build.py` validates and then builds. Validate before building: a build from invalid sources produces a document that looks finished and is not.

**Never hand-edit a generated file.** `OPEN_QUESTIONS.md`, `build/`, `figures/*.svg` and `build/references.md` are output. Editing them is work that the next build discards.

**A regrading is three edits, all in data.** The atom, `manuscript/EXPECT.json`, and the sentence that quotes the count. The validator says which of the three disagrees; none of them is code.

**A check that has not been seen to fail is not a check.** When adding one, break an input on purpose, watch it fail with a message that names the file and the cause, then restore.

**Never add a claim to the manuscript prose.** Add the atom; the table follows. The prose check exists because a count was changed in a table once without the sentence that quoted it.

## Rules the audits of v3.5 to v4.0 added

Each is here because its absence put a wrong claim into a tagged version.

- **One experiment, not two.** A conclusion that needs two facts needs them from the same experiment. The last record at the paper's highest evidentiary level fell because its copying and its precursor were in different reactions of one publication; Section 4.3 had said so about two publications and nobody applied it to one.
- **An abstract supports its own words and nothing more.** A record written from an abstract says so, takes the level an abstract can carry, and does not state a conclusion the abstract does not state. Read the sentence you are quoting: one record held its own refutation for two versions.
- **A number with a time in it names what the time was.** A rate was computed here by dividing a yield by a preincubation, from a figure legend quoted in the same pass. Campaign length is not observation time either.
- **An acquisition is not an origin, and a result is credited to one hypothesis.** V10 and V12 are separate claims (D-0021).
- **The record and the report of it are one step.** A question was announced as answered in a commit message while its file still said open. After any status change, `python life.py stat` and `python life.py diff <last tag>` are read before the message is written.
- **A marker is a line, never a string.** Naming `<!-- novelty -->` inside backticks in a history row made the assembler render a table into the middle of Supplement H. All five markers are anchored to a line of their own, and so is the check for one left unrendered.
- **Two parsers of one fact is the defect, not a convenience.** `life stat` and the compiler counted the same history rows and got 111 against 138. One implementation, both callers.
- **Naming a file is not acting on it.** Whether an audit was integrated is recorded in `sources/audit/README.md` and read from there; two earlier versions of that test got it wrong in both directions.
- **Scripts that edit this repository use neither heredocs nor format strings over prose.** This shell halves backslashes in heredocs, and a format string left a raw token in the manuscript for three versions. Write the script to a file; substitute by replacement.
- **After touching `tools/check.py`, run `python tools/test_check.py`.** A negative test that depends on a fact about the data rather than on the rule stops testing when the data move.

## The conventions have a procedural form

The rules below are also written as skills under `.claude/skills/`, so they are followed rather than remembered:

| Skill | For |
| --- | --- |
| `audit-integrate` | a pasted audit or outside review — **corrections first, additions second** |
| `record` | adding a claim, question, conjecture, register record or decision |
| `regrade` | a grade change, which is three edits, all in data |
| `close-question` | answering, closing or reopening a question |
| `version-bump` | closing a pass: `life diff`, the history row, the tag |

They are in the repository rather than in a user configuration, because they are part of this work and should travel with a clone.

## Practical

- The paper is written in **English**; working conversation is in **Polish**. Commit messages in English.
- One substantive change per commit. The message says what was overturned, not only what was added.
- A version bump plus a tag marks a closed pass. `git tag` lists them.
- `python build.py` validates the sources and builds. Before a commit, run `python build.py --check` to validate the records and compare the assembled Markdown and open-question graph with their sources.
- The research scripts in `analysis/` use Python 3 and the standard library. The build runs the figure generator. The analysis guide gives the separate commands for reproducing numerical results.
- `python life.py` answers questions about the records; reach for it before writing a script. `python tools/compile.py` writes the whole state as one brief, and **nothing describing this project to an outside reader is written by hand** — three hand-written briefings each asserted something the records had withdrawn. Eleven throwaway scripts in one session is what it was built to replace.
- No tool is installed to solve a problem a short script can solve. There is no pandoc, LaTeX or make on this machine and the build does not need them.
