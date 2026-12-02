# Recurrent Abiogenesis on Earth

**Is life still arising on Earth, and did it ever stop?** The question is posed as a bound on an origination rate rather than as a verdict. **Unpublished, not peer reviewed.**

This research compendium assembles the manuscript from its source files. The build checks the counts quoted from the records against the expectations in [manuscript/EXPECT.json](manuscript/EXPECT.json). For scientific calculations, the [analysis guide](analysis/README.md) lists the commands, inputs and results that can be reproduced from this checkout.

The [simulation catalogue](simulations/README.md) explains how to find and reproduce models across research branches. Each branch can publish its own models and variants.

```sh
python build.py            # validate, then build everything into build/
python build.py --check    # validate the records and check the assembled Markdown
python life.py stat        # what is here and what state it is in
python tools/compile.py    # the whole state as one brief, for a reader or an agent
```

Python 3 and the standard library. There is no pandoc, LaTeX, quarto or make here and none is needed. `python build.py --pdf` prints the whole paper, its three parts (main text, supplements, revision history), a reading edition without the struck passages (`build/paper-reading.*`, never to be cited) and the companion, with a Chromium-based browser already installed (Edge, Chrome, Brave); the PDFs are not tracked.

## Research completed on 2 December 2026

Start here for a summary of the work integrated from `integration/unify-research` through commit `9953311`. The table identifies the result to report and the evidence to cite for each part.

| Work | What the evidence supports | Sources for a summary |
| --- | --- | --- |
| Q-001 cohort analysis | All 762 runs from 104 donors were verified. Independent replay matched 768 file hashes and all 3,048 per-run fragment counts. The assay recovered 27 of 28 alpha-positive controls. After an earlier negative run, alpha was first detected in 15 donors and delta in 21. Combining runs from the same donor and day changed no classifications. Import and earlier presence below detection remain possible, so Q-001 stays open. | [Registered predictions and outcomes](analysis/obelisk-appearance/reads-cohort/results.txt) · [Manifest, per-run counts and reproduction instructions](analysis/obelisk-appearance/reads-cohort/README.md) |
| *Steps towards life* | The audit covers 16 selected cases. Five of eight natural cases meet the formation criterion. None of the eight shows a property persisting through measured replacement of the same object's material. The article and blind worksheet are ready. The author selected Kepa Ruiz-Mirazo and Peter Godfrey-Smith. Contact and independent assessments are pending. | [Article](build/companion.md) · [Case-by-case evidence](questions/Q-036.md) · [Review packet and status](review/README.md) |
| Natural marine microgels | The source audit identified the missing observation on one field gel. The proposed study pairs repeated adhesion measurements with independent measurements of adhesive-polymer replacement. It defines outcomes for persistence, decay and inconclusive evidence, plus a separate test after division. The experiment remains to be performed. | [Source audit](research/functional-memory/reports/k02-single-gel-renewal.md) · [Study design](research/functional-memory/reports/k02-adhesion-study.md) |
| Contemporary abiogenesis | The reassessment withdraws frequent and uninterrupted origination as empirical conclusions. Contemporary independent origination and its rate remain unresolved. Reproduced simulations show how different mechanisms can yield similar observations under the models' assumptions. | [Claim-level verdicts, alternatives and simulation results](analysis/contemporary-origins.md) |

## Read

| | |
| --- | --- |
| [`build/paper.html`](build/paper.html) | the whole thing, assembled, one page |
| [`build/paper.md`](build/paper.md) | the manuscript |
| [`build/companion.md`](build/companion.md) | **the article: steps towards life, and where each candidate stops** — a classification of candidates by what has been measured in each, assembled from the same records (D-0035). The narrower claim the records support (D-0023) is its Section 5, and in full its Appendix A |
| [`OPEN_QUESTIONS.md`](OPEN_QUESTIONS.md) | where the thinking forks, and what closing each fork unblocks |
| [`TODO.md`](TODO.md) | outstanding work, marked for whether it needs work, a decision, or an answer from outside |
| [`build/BRIEF.md`](build/BRIEF.md) | **the whole state of the project as one pasteable brief, generated** — what it holds, what it has already killed, and what it needs. Start here if you are auditing it |
| [`EVIDENCE_GAPS.md`](EVIDENCE_GAPS.md) | **what is lacking, generated**: what the case does not show, the work never performed, the sources not read in full, and every way a result here may be inexact, with whether it was ever looked for (D-0036) |

Start with [*Steps towards life*](build/companion.md), the lead article (D-0043). It classifies sixteen cases by the step observed, the unit actually measured and the observation missing for the next step. A vessel-level result is not a trace of an individual object. The [blind worksheet](review/steps/worksheet.md) is prepared for independent review, but has not been sent.

[*Recurrent Abiogenesis on Earth*](build/paper.md) remains the separate record of the research programme. Its abstract states the stronger question and the results that run against it. **No independent origin has been observed, no rate of origin measured and no bound set.** Both texts use the same register and evidence standard.

## First set-up of a clone

`python init.py` checks the machine, installs the commit gate, fetches the inputs that are not committed (a few tens of megabytes by default, each checked against its size and checksum, into `external/`) and validates. `python init.py --check` says what is present, `--large` adds the large inputs and `--only NAME` fetches one; `python init.py --aligner` builds Infernal in the Linux environment and `--sra` installs the SRA toolkit there. The inputs, their addresses, licences and the command that reads each are in [`tools/inputs.tsv`](tools/inputs.tsv).

## Research branches

The main manuscript and validated record remain on `master`. Separate research branches develop and test auxiliary hypotheses without changing the central claim or its standards of evidence. They are primarily theoretical where appropriate; laboratory work is proposed as validation, not reported as completed.

| Branch | Scope | Status |
| --- | --- | --- |
| [Functional memory before template replication](research/functional-memory/README.md) | History-dependent chemical organisation, material renewal and transmission. | Integrated in v5.1 as a method directory (D-0024). The remote branch `research/functional-memory-before-template-replication` remains and is where the track continues. |
| [Source audits](analysis/archive/README.md) | Inputs, working files and provenance for the source checks. | Integrated in v5.1. The remote branch `research/source-audits` remains. |
| [English functional-memory synthesis](research/functional-memory/FM-002-SYNTHESIS.md) | English reports, comparison with living systems and the FM-006 reanalysis. | Integrated in v5.1 through the functional-memory branch, which already contained it. The remote branch `research/fm-english-synthesis` remains. |
| [Marine microgels](research/functional-memory/reports/k02-single-gel-renewal.md) | Single-gel function and material renewal, with a sinking-particle analysis. | Integrated in v5.1 through the functional-memory branch, which already contained it. The remote branch `research/marine-microgels` remains. |

Each track preserves its assumptions, negative results, provenance and unresolved questions. Results return to the main record only after review against the original hypothesis and its evidentiary criteria. Opening a track does not close any outstanding main-programme work.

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
| `life work` | the live questions partitioned by what each needs first: data, access, a bench, a season, a decision, or a second person |
| `life work --fm`, `life diff <ref> --fm` | the corresponding work partition and field history for questions on this research branch |
| `life cites <key>` · `life uncited` | which records cite a source; which sources nothing cites |
| `life grep <pattern>` | search the records rather than the assembled text |
| `life diff v3.2` | **what changed in meaning** since a tag: records added, fields changed, counts moved |

`life diff` exists because the revision history was being written from memory. Its output is the row. `tools/compile.py` exists for the same reason one step out: a briefing for an outside reader had been written by hand three times, each time from memory, and one of those told an auditor that three laboratory systems record a watched origin — a version after the register had stopped supporting any. The brief is generated, and its own first run found three defects in the repository it describes.

Its more uncomfortable facts came from these commands rather than from reading. `life orphans`, when first run: 28 of 81 claims underpinned no conjecture, and 19 of 28 questions unblocked nothing. `life levels`: three register records carried the paper's highest evidentiary level on sources read only as abstracts, for four versions, because records named no source in any field a tool could read — and once they did, **no record was left at that level**. `life provenance`, at version 3.8: not one of the 81 clues rested on a source the repository could show was read in full, which stayed true until version 5.6. Run the commands for today's figures. `life stat`: a question reported as answered in a commit message whose own record still said open.

## Guarding the build

`build/` is tracked, so a stale build can be committed silently — which happened twice. `tools/hooks/pre_commit_check.py` refuses a commit when the checks fail, and also when the checks pass but a regenerated file is not staged, since the checker repairs a stale build as it compares it. It runs automatically under Claude Code via `.claude/settings.json`. For work outside it, install the git hook once:

```sh
cp tools/hooks/pre-commit .git/hooks/pre-commit
```

Both paths and all eight of their outcomes are tested: `python tools/hooks/test_gate_end_to_end.py` and `test_pre_commit_check.py`.

## Structure

The split is by **how durable a thing is**, because that is what went wrong before: a criterion was changed in one place and left standing in another for three revisions.

| Directory | What it holds | How it changes |
| --- | --- | --- |
| `references.bib`, `sources/` | every source, with how far it was read and what was taken from it | **append-only** — a misreading is corrected by annotation, never by rewriting |
| `claims/` | 81 graded clues, one file each | status and grade change; the statement does not |
| `threads/` | the fourteen lines of argument | each has its own status and can die without taking the hypothesis with it |
| `questions/` | open questions with dependencies | steps get checked; `OPEN_QUESTIONS.md` and Section 22 are both rendered from them |
| `conjectures/` | the what-ifs, each naming the clues it rests on | standing changes; the clue references are checked |
| `register/` | entities whose descent is undemonstrated, each naming its source where one is known | signatures and level change as searches are run |
| `entities/` | the index of objects: one entry per object named in the register, the atlas or the functional-memory track | names, aliases and a step on the axis where a source states one; no claim about origin (D-0028, D-0030) |
| `decisions/` | the decisions that reformulated the hypothesis | **dated, numbered, never deleted**; a new one supersedes an old one |
| `manuscript/companion/` | the article (D-0035), same records; its tables are taken from Q-036 by a marker; the companion's own claim is its Section 5 | assembled to `build/companion.md`; shares every check |
| `manuscript/` | the narrative, one file per section | four tables are **markers**, rendered from the records at build time; `EXPECT.json` holds what the prose asserts about them |
| [`analysis/`](analysis/README.md) | research scripts, available inputs and reproduction status | runs on the Python standard library |
| `figures/` | generated SVG | Figure 1 is a schematic. Figure 8 reads the grade counts from `claims/` |
| `sources/` | the author's dossiers and every external audit | kept whole, as received |
| `tools/`, `build.py` | validate, assemble, generate | no dependencies |
| `build/` | the assembled document | **tracked**, and the validator fails if it is stale |

## The checks

`python build.py --check` validates record fields, grades and counts, the phrases listed in `manuscript/EXPECT.json`, references between records, citations, decision and question statuses, and the evidentiary levels in the register. It also checks manuscript formatting, cited repository paths and local file links in this README, `CLAUDE.md` and the analysis guide. Each runnable script at the top level of `analysis/` must have a link in the guide. The check regenerates the assembled Markdown and the open-question graph to detect stale copies. To check the numerical result of an analysis, run its command in the [analysis guide](analysis/README.md).

Each check has been seen to fail on a deliberately broken input, and `python tools/test_check.py` repeats that for every one of them: it breaks one real file per check, asserts the right check fires with a message naming the file, and restores the file byte for byte. Between them they have caught, in this repository's own records: two counts in prose that disagreed with their tables, a decision recorded as superseding the one that superseded it, a conjecture citing a section as if it were a clue, a register record still carrying a signature the text beside it had withdrawn, and eight notes parsed into the bibliography as publications.

## What this paper is careful about

**No clue is evidence.** Every observation has a standard explanation that has not been excluded. By the paper's own grading, 45 of 81 (29 until version 5.137, 34 until version 5.143, 40 until version 5.146) discriminate nothing between the hypothesis and the standard view, and only 6 discriminate fully — of which five are undisputed and one rests on a single specimen found once.

**It records what goes against it.** Of seven historical candidates for an independent origin, none resolved in favour of one. Six were examined to a conclusion; the seventh was reopened in version 5.60, when the only source found for its closure turned out to resolve nothing; and one of the six was closed on a likeness that does not tell descent from a second finding (version 5.139). Both analyses the authors performed moved their own best material towards ordinary descent. An external audit of six of its questions overturned four of its claims, corrected one of its calculations, and supplied a measurement it had said did not exist. Supplement H lists every change with the direction it cut: as of v4.1, 54 against the hypothesis, 11 for it and 45 neutral, which `python life.py stat` recounts.

**Its corrections are the record.** A wrong claim is struck through and dated, never deleted. The reason to believe what the paper currently says is the visible history of what it got wrong.

## What would move the question

**One dated history.** In one contemporary setting: a recognised precursor that does not replicate, a first distinct copy of it, and a further copy descended from that one — with the chance that a competent lineage was already present, or arrived, estimated. That would establish one natural case. Nothing weaker reaches the claim in the title, and the paper has nothing of the kind.

Two things are in reach without a laboratory and are worth less than that. The rate at which replicon lineages appear and disappear in dated sample series ([`questions/Q-001.md`](questions/Q-001.md)) bounds appearance from above and cannot separate arrival from origination. And one laboratory dataset is public in which the chain above might be traced for a single product ([`questions/Q-028.md`](questions/Q-028.md), remaining steps).

## Conventions

[`CLAUDE.md`](CLAUDE.md) states the working rhythm, each rule present because something went wrong without it. The first: when a new thread opens while something is unresolved, the unresolved thing is written down before going further.

## Citing

[`CITATION.cff`](CITATION.cff). Cite the tag you read: `v2.6` is the manuscript as first audited, `v3.0` the restructure, `v4.0` the version in which the paper's own audits left it with no observed origin and no measured rate, and `v4.1` that state made consistent across every section. Nothing here is peer reviewed and the paper says so in its first line.
