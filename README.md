# Recurrent Abiogenesis on Earth

**Is life still arising on Earth, and did it ever stop?** The question is posed as a bound on an origination rate rather than as a verdict. **Unpublished, not peer reviewed.**

This is a research compendium, not a document. The manuscript is assembled from its parts, every number it asserts is computed from the record that produces it, and a validator fails the build when the prose and the record disagree.

```sh
python build.py            # validate, then build everything into build/
python build.py --check    # validate everything, including that the build is current
python life.py stat        # what is here and what state it is in
```

Python 3 and the standard library. There is no pandoc, LaTeX, quarto or make here and none is needed.

## Read

| | |
| --- | --- |
| [`build/paper.html`](build/paper.html) | the whole thing, assembled, one page |
| [`build/paper.md`](build/paper.md) | the manuscript |
| [`OPEN_QUESTIONS.md`](OPEN_QUESTIONS.md) | where the thinking forks, and what closing each fork unblocks |
| [`TODO.md`](TODO.md) | outstanding work, marked for whether it needs work, a decision, or an answer from outside |

Start with the abstract. It states the claim, then the six results that run against it.

## Research branches

The main manuscript and validated record remain on `master`. Separate research branches develop and test auxiliary hypotheses without changing the central claim or its standards of evidence. They are primarily theoretical where appropriate; laboratory work is proposed as validation, not reported as completed.

| Branch | Scope | Status |
| --- | --- | --- |
| [Functional memory before template replication](https://github.com/clickbytes/recurrent-abiogenesis/tree/research/functional-memory-before-template-replication/research/functional-memory) | Precursors to hereditary systems: history-dependent chemical organisation, renewal, and acquisition of new transmission competence. | FM-001 — theoretical counterexample and next questions; no natural origin established. |

Each track preserves its assumptions, negative results, provenance and unresolved questions. Results return to the main record only after review against the original hypothesis and its evidentiary criteria. Opening a track does not close any outstanding main-programme work.

## Asking the repository about itself

188 atoms across six kinds, and `git diff` shows text where the question is usually about meaning. `python life.py` answers that:

| | |
| --- | --- |
| `life stat` | records by kind, grade distribution, question statuses, bibliography coverage |
| `life show 3.3` | one record with its references resolved in both directions |
| `life thread T-11` | a thread's claims, questions and the conjectures resting on it |
| `life orphans` | claims no conjecture rests on, threads with no question, questions that unblock nothing |
| `life blocked` | the questions in work order, after everything that blocks them |
| `life levels` | each register record's evidentiary level against how far its sources were actually read |
| `life unsourced` | records citing nothing, with candidates to verify drawn from claims naming the same entity |
| `life provenance` | how far the sources under each clue were read, with the nine discriminating clues in full |
| `life cites <key>` · `life uncited` | which records cite a source; which sources nothing cites |
| `life grep <pattern>` | search the records rather than the assembled text |
| `life diff v3.2` | **what changed in meaning** since a tag: records added, fields changed, counts moved |

`life diff` exists because the revision history was being written from memory. Its output is the row.

Two of this repository's more uncomfortable facts came from `life orphans`: 28 of 81 claims underpin no conjecture, and 19 of 28 questions unblock nothing. A third came from `life levels`, added in v3.7: **the paper's only remaining record at evidentiary level 4 rests on a source we have read only the abstract of.** ~~16 of 21 records name no source in their frontmatter, but the papers are in their prose.~~ **Corrected in v3.8: for the natural records the papers were in no field, no prose and no rendered column — the register held unsourced records.** Seven have been assigned from bibliography entries whose titles name the entity, nine remain, and `life unsourced` lists those with candidates to verify rather than citations to adopt.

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
| `conjectures/` | the 23 what-ifs, each naming the clues it rests on | standing changes; the clue references are checked |
| `register/` | 19 entities whose descent is undemonstrated | signatures and level change as searches are run |
| `decisions/` | the twelve decisions that reformulated the hypothesis | **dated, numbered, never deleted**; a new one supersedes an old one |
| `manuscript/` | the narrative, one file per section | four tables are **markers**, rendered from the records at build time; `EXPECT.json` holds what the prose asserts about them |
| `analysis/` | code and inputs for every computed number | runs on the standard library; says which input it lacks |
| `figures/` | generated SVG | computed from `claims/`, so a regrading moves the chart |
| `sources/` | the author's dossiers and the external audit | kept whole, as received |
| `tools/`, `build.py` | validate, assemble, generate | no dependencies |
| `build/` | the assembled document | **tracked**, and the validator fails if it is stale |

## The checks

`python build.py --check` verifies that every record has the fields its kind requires; that the grade distribution, the number of conjectures and the register's counts — computed from the records — are the ones the prose states, and that each sentence quoting them is still present; that every reference between records resolves, including each conjecture's clues; that every citation key exists in `references.bib` and every claim either cites or says why not; that no decision is active alongside one it supersedes; that each question's steps match its status; that every repository path cited in the text exists and no retired file name appears anywhere; and that the committed build is what the sources produce now.

Each check was seen to fail on a deliberately broken input before it was trusted. Between them they have caught, in this repository's own records: two counts in prose that disagreed with their tables, a decision recorded as superseding the one that superseded it, a conjecture citing a section as if it were a clue, a register record still carrying a signature the text beside it had withdrawn, and eight notes parsed into the bibliography as publications.

## What this paper is careful about

**No clue is evidence.** Every observation has a standard explanation that has not been excluded. By the paper's own grading, 29 of 81 discriminate nothing between the hypothesis and the standard view, and only 9 discriminate fully — of which seven are undisputed, one rests on a single study and one on a single specimen found once.

**It records what goes against it.** Of seven historical candidates for an independent origin examined to a conclusion, none survived. Both analyses the authors performed moved their own best material towards ordinary descent. An external audit of six of its questions overturned four of its claims, corrected one of its calculations, and supplied a measurement it had said did not exist. Supplement H lists every change with the direction it cut: ten against the hypothesis, two for it.

**Its corrections are the record.** A wrong claim is struck through and dated, never deleted. The reason to believe what the paper currently says is the visible history of what it got wrong.

## What would move the question

One measurement, and it needs no laboratory: the rate at which replicon lineages appear and disappear in dated sample series. The procedure is specified, the datasets are named with accessions — including the cohort in which the paper's best candidate class was found, where persistence was measured and acquisition was not — and the limit is known in advance, since presence-only data cannot separate arrival from origination and so yields an upper bound rather than a measurement.

See [`questions/Q-001.md`](questions/Q-001.md).

## Conventions

[`CLAUDE.md`](CLAUDE.md) states the working rhythm, each rule present because something went wrong without it. The first: when a new thread opens while something is unresolved, the unresolved thing is written down before going further.

## Citing

[`CITATION.cff`](CITATION.cff). Cite the tag you read: `v2.6` is the manuscript as audited, `v3.0` the restructure, `v3.1` the restructure made consistent with itself. Nothing here is peer reviewed and the paper says so in its first line.
