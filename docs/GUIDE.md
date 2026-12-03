# Guide to working in this repository

Moved from the README, which is now generated (`python tools/readme.py`). Instructions only; the state of the evidence is in the README and in [`build/BRIEF.md`](../build/BRIEF.md), both generated.

For scientific calculations, the [analysis guide](../analysis/README.md) lists the commands, inputs and results that can be reproduced from this checkout. The build checks the counts quoted from the records against the expectations in [manuscript/EXPECT.json](../manuscript/EXPECT.json). The [simulation catalogue](../simulations/README.md) explains how to find and reproduce models across research branches.

## Commands

```sh
python build.py            # validate, then build everything into build/
python build.py --check    # validate the records and check the assembled Markdown
python life.py stat        # what is here and what state it is in
python tools/compile.py    # the whole state as one brief, for a reader or an agent
```

Python 3 and the standard library. There is no pandoc, LaTeX, quarto or make here and none is needed. `python build.py --pdf` prints the whole paper, its three parts (main text, supplements, revision history), a reading edition without the struck passages (`build/paper-reading.*`, never to be cited) and the companion, with a Chromium-based browser already installed (Edge, Chrome, Brave); the PDFs are not tracked.

## Research completed on 2 December 2026

*This section was typed by hand on 2 December 2026, when the README was hand-written; its numbers are those of `analysis/obelisk-appearance/reads-cohort/results.txt` and `questions/Q-036.md` at version 5.198, and it is not regenerated.*

Start here for a summary of the work integrated from `integration/unify-research` through commit `9953311`. The table identifies the result to report and the evidence to cite for each part.

| Work | What the evidence supports | Sources for a summary |
| --- | --- | --- |
| Q-001 cohort analysis | All 762 runs from 104 donors were verified. Independent replay matched 768 file hashes and all 3,048 per-run fragment counts. The assay recovered 27 of 28 alpha-positive controls. After an earlier negative run, alpha was first detected in 15 donors and delta in 21. Combining runs from the same donor and day changed no classifications. Import and earlier presence below detection remain possible, so Q-001 stays open. | [Registered predictions and outcomes](../analysis/obelisk-appearance/reads-cohort/results.txt) · [Manifest, per-run counts and reproduction instructions](../analysis/obelisk-appearance/reads-cohort/README.md) |
| *Steps towards life* | The audit covers 16 selected cases. Five of eight natural cases meet the formation criterion. None of the eight shows a property persisting through measured replacement of the same object's material. The article and blind worksheet are ready. The author selected Kepa Ruiz-Mirazo and Peter Godfrey-Smith. Contact and independent assessments are pending. | [Article](../build/companion.md) · [Case-by-case evidence](../questions/Q-036.md) · [Review packet and status](../review/README.md) |
| Natural marine microgels | The source audit identified the missing observation on one field gel. The proposed study pairs repeated adhesion measurements with independent measurements of adhesive-polymer replacement. It defines outcomes for persistence, decay and inconclusive evidence, plus a separate test after division. The experiment remains to be performed. | [Source audit](../research/functional-memory/reports/k02-single-gel-renewal.md) · [Study design](../research/functional-memory/reports/k02-adhesion-study.md) |
| Contemporary abiogenesis | The reassessment withdraws frequent and uninterrupted origination as empirical conclusions. Contemporary independent origination and its rate remain unresolved. Reproduced simulations show how different mechanisms can yield similar observations under the models' assumptions. | [Claim-level verdicts, alternatives and simulation results](../analysis/contemporary-origins.md) |

## Research tracks and what to read, as the README put it

Each track preserves its assumptions, negative results, provenance and unresolved questions. Results return to the main record only after review against the original hypothesis and its evidentiary criteria. Opening a track does not close any outstanding main-programme work.

The assembled one-page edition is not tracked: `python build.py` writes it locally as `build/paper.html`, and the release pipeline publishes it as a site. `python build.py --test` runs every test suite, each as its own process, and stops at the first failure. The [blind worksheet](../review/steps/worksheet.md) for *Steps towards life* was prepared for independent review and, when the README was last written by hand, had not been sent.

## Outstanding work: tasks

What is left to do is a kind of record, `tasks/T-NNNN.md`, and `TODO.md` is generated from them by `tools/tasks.py` (`python build.py`); it is never edited by hand. The list as it was written by hand until version 5.200 is kept whole in `tasks/archive/TODO-through-5.200.md`, and `tasks/archive/MIGRATION.md` says how its open items became records and what was not migrated. `python tools/migrate_todo.py --verify` is the test that nothing was lost.

A task has these fields: `title` (one line, at most 120 characters), `status` (`open`, `done`, `dropped` or `superseded`), `sort` (`work`: can be done now; `decide`: needs the author's judgement; `blocked`: waits on something from outside), `needs` (the same values as for a question), `raised` (the version or date it was raised, or `unknown`), `section` (the heading of the old list it came from, or `none`), `checked` (`yes` once someone has confirmed since the migration that it is still as its status says; every migrated task is `no`) and, optionally, `questions`. The item itself is under `## The item`; a migrated task holds the old text unchanged.

```sh
python life.py new task T-0317 "A one-line title" --sort work --needs data   # make one
python life.py set T-0317 status done                                       # close one (dropped, superseded)
python life.py tasks decide                                                 # list the open ones of a sort
```

When something is left unresolved, a task is how it is written down before the next thread opens. A question about what is true goes in `questions/` instead.

## First set-up of a clone

`python init.py` checks the machine, installs the commit gate, fetches the inputs that are not committed (a few tens of megabytes by default, each checked against its size and checksum, into `external/`) and validates. `python init.py --check` says what is present, `--large` adds the large inputs and `--only NAME` fetches one; `python init.py --aligner` builds Infernal in the Linux environment and `--sra` installs the SRA toolkit there. The inputs, their addresses, licences and the command that reads each are in [`tools/inputs.tsv`](../tools/inputs.tsv).

## Asking the repository about itself

The records come in several kinds, and `git diff` shows text where the question is usually about meaning. `python life.py` answers that:

| | |
| --- | --- |
| `life stat` | records by kind, grade distribution, question statuses, bibliography coverage, and the direction of every change in the history |
| `life show 3.3` | one record with its references resolved in both directions |
| `life thread T-11` | a thread's claims, questions and the conjectures resting on it |
| `life orphans` | claims no conjecture rests on, threads with no question, questions that unblock nothing |
| `life blocked` | the questions in work order, after everything that blocks them |
| `life levels` | each register record's evidentiary level against how far its sources were actually read |
| `life unsourced` | records citing nothing, with candidates to verify drawn from claims naming the same entity |
| `life provenance` | how far the sources under each clue were read, with the clues of the highest grade in full |
| `life statements` | whether each clue's own statement was found in what was read of its source, with every clue that differs from its source or is not in it |
| `life tasks [decide]` | the task records: what is outstanding, by status or by sort (`open`, `done`, `decide`, `blocked`, `work`, `unchecked`) |
| `life work` | the live questions partitioned by what each needs first: data, access, a bench, a season, a decision, or a second person |
| `life work --fm`, `life diff <ref> --fm` | the corresponding work partition and field history for questions on this research branch |
| `life cites <key>` · `life uncited` | which records cite a source; which sources nothing cites |
| `life grep <pattern>` | search the records rather than the assembled text |
| `life diff v3.2` | **what changed in meaning** since a tag: records added, fields changed, counts moved |

`life diff` exists because the revision history was being written from memory. Its output is the row. `tools/compile.py` exists for the same reason one step out: a briefing for an outside reader had been written by hand three times, each time from memory, and one of those told an auditor that three laboratory systems record a watched origin — a version after the register had stopped supporting any. The brief is generated, and its own first run found three defects in the repository it describes.

Its more uncomfortable facts came from these commands rather than from reading. `life orphans`, when first run: 28 of 81 claims underpinned no conjecture, and 19 of 28 questions unblocked nothing. `life levels`: three register records carried the paper's highest evidentiary level on sources read only as abstracts, for four versions, because records named no source in any field a tool could read — and once they did, **no record was left at that level**. `life provenance`, at version 3.8: not one of the 81 clues rested on a source the repository could show was read in full, which stayed true until version 5.6. Run the commands for today's figures. `life stat`: a question reported as answered in a commit message whose own record still said open.

## Guarding the build

`build/` is tracked, so a stale build can be committed silently — which happened twice. `tools/hooks/pre_commit_check.py` refuses a commit when the checks fail, and also when the checks pass but a regenerated file is not staged, since the checker repairs a stale build as it compares it. It runs automatically under Claude Code via `.claude/settings.json`. For work outside it, install the git hook once (`python init.py` does it as part of the first set-up):

```sh
python tools/hooks/install.py
```

Both paths are tested, end to end and by the question the gate asks: `python tools/hooks/test_gate_end_to_end.py` and `python tools/hooks/test_pre_commit_check.py`, both run by `python build.py --test`.

## Structure

The split is by **how durable a thing is**, because that is what went wrong before: a criterion was changed in one place and left standing in another for three revisions.

| Directory | What it holds | How it changes |
| --- | --- | --- |
| `references.bib`, `sources/` | every source, with how far it was read and what was taken from it | **append-only** — a misreading is corrected by annotation, never by rewriting |
| `claims/` | the graded clues, one file each | status and grade change; the statement does not |
| `threads/` | the lines of argument | each has its own status and can die without taking the hypothesis with it |
| `questions/` | open questions with dependencies | steps get checked; `OPEN_QUESTIONS.md` and Section 22 are both rendered from them |
| `conjectures/` | the what-ifs, each naming the clues it rests on | standing changes; the clue references are checked |
| `register/` | entities whose descent is undemonstrated, each naming its source where one is known | signatures and level change as searches are run |
| `entities/` | the index of objects: one entry per object named in the register, the atlas or the functional-memory track | names, aliases and a step on the axis where a source states one; no claim about origin (D-0028, D-0030) |
| `tasks/` | outstanding work, one file each, with a status; `TODO.md` is generated from them | status, `checked` and the item change; closed tasks stay |
| `decisions/` | the decisions that reformulated the hypothesis | **dated, numbered, never deleted**; a new one supersedes an old one |
| `manuscript/companion/` | the article (D-0035), same records; its tables are taken from Q-036 by a marker; the companion's own claim is its Section 5 | assembled to `build/companion.md`; shares every check |
| `manuscript/` | the narrative, one file per section | four tables are **markers**, rendered from the records at build time; `EXPECT.json` holds what the prose asserts about them |
| [`analysis/`](../analysis/README.md) | research scripts, available inputs and reproduction status | runs on the Python standard library |
| `figures/` | generated SVG | Figure 1 is a schematic. Figure 8 reads the grade counts from `claims/` |
| `sources/` | the author's dossiers and every external audit | kept whole, as received |
| `tools/`, `build.py` | validate, assemble, generate | no dependencies |
| `build/` | the assembled document | **tracked**, and the validator fails if it is stale |

## The checks

`python build.py --check` validates record fields, grades and counts, the phrases listed in `manuscript/EXPECT.json`, references between records, citations, decision and question statuses, and the evidentiary levels in the register. It also checks manuscript formatting, cited repository paths and local file links in this README, `CLAUDE.md` and the analysis guide. Each runnable script at the top level of `analysis/` must have a link in the guide. The check regenerates the assembled Markdown and the open-question graph to detect stale copies. To check the numerical result of an analysis, run its command in the [analysis guide](../analysis/README.md).

Each check has been seen to fail on a deliberately broken input, and `python tools/test_check.py` repeats that for every one of them: it breaks one real file per check, asserts the right check fires with a message naming the file, and restores the file byte for byte. Between them they have caught, in this repository's own records: two counts in prose that disagreed with their tables, a decision recorded as superseding the one that superseded it, a conjecture citing a section as if it were a clue, a register record still carrying a signature the text beside it had withdrawn, and eight notes parsed into the bibliography as publications.

## What this paper is careful about

**No clue is evidence.** Every observation has a standard explanation that has not been excluded. By the paper's own grading most of the clues discriminate nothing between the hypothesis and the standard view and only a few discriminate fully; `python life.py stat` prints today's counts, and Section 19.2 gives them with every earlier count struck and dated.

**It records what goes against it.** Of seven historical candidates for an independent origin, none resolved in favour of one. How many of them count as closed has moved as their sources were read: Supplement D.5 gives the count, and each case that was reopened with the version that reopened it. One was closed on a likeness that does not tell descent from a second finding (version 5.139). Both analyses the authors performed moved their own best material towards ordinary descent. An external audit of six of its questions overturned four of its claims, corrected one of its calculations, and supplied a measurement it had said did not exist. Supplement H lists every change with the direction it cut: as of v4.1, 54 against the hypothesis, 11 for it and 45 neutral, which `python life.py stat` recounts.

**Its corrections are the record.** A wrong claim is struck through and dated, never deleted. The reason to believe what the paper currently says is the visible history of what it got wrong.

## What would move the question

**One dated history.** In one contemporary setting: a recognised precursor that does not replicate, a first distinct copy of it, and a further copy descended from that one — with the chance that a competent lineage was already present, or arrived, estimated. That would establish one natural case. Nothing weaker reaches the claim in the title, and the paper has nothing of the kind.

Two things are in reach without a laboratory and are worth less than that. The rate at which replicon lineages appear and disappear in dated sample series ([`questions/Q-001.md`](../questions/Q-001.md)) bounds appearance from above and cannot separate arrival from origination. And one laboratory dataset is public in which the chain above might be traced for a single product ([`questions/Q-028.md`](../questions/Q-028.md), remaining steps).

## Conventions

[`CLAUDE.md`](../CLAUDE.md) states the working rhythm, each rule present because something went wrong without it. The first: when a new thread opens while something is unresolved, the unresolved thing is written down before going further.

## Citing

[`CITATION.cff`](../CITATION.cff). Cite the tag you read: `v2.6` is the manuscript as first audited, `v3.0` the restructure, `v4.0` the version in which the paper's own audits left it with no observed origin and no measured rate, and `v4.1` that state made consistent across every section. Nothing here is peer reviewed and the paper says so in its first line.
