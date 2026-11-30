# Recurrent Abiogenesis on Earth

**Is life still arising on Earth, and did it ever stop?** The question is posed as a bound on an origination rate rather than as a verdict. **Unpublished, not peer reviewed.**

This is a research compendium, not a document. The manuscript is assembled from its parts, every number it asserts is computed from the record that produces it, and a validator fails the build when the prose and the record disagree.

```sh
python build.py            # validate, then build everything into build/
python build.py --check    # validate only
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

## Structure

The split is by **how durable a thing is**, because that is what went wrong before: a criterion was changed in one place and left standing in another for three revisions.

| Directory | What it holds | How it changes |
| --- | --- | --- |
| `evidence/`, `references.bib` | sources and what was read of them | **append-only** — a misreading is corrected by a new entry, both stay |
| `claims/` | 81 graded clues, one file each | status and grade change; the statement does not |
| `threads/` | the fourteen lines of argument | each has its own status and can die without taking the hypothesis with it |
| `questions/` | open questions with dependencies | steps get checked; `OPEN_QUESTIONS.md` is generated from them |
| `decisions/` | the twelve decisions that reformulated the hypothesis | **dated, numbered, never deleted**; a new one supersedes an old one |
| `manuscript/` | the narrative, one file per section | clue tables are **markers**, rendered from `claims/` at build time |
| `analysis/` | code and inputs for every computed number | runs on the standard library; says which input it lacks |
| `figures/` | generated SVG | computed from `claims/`, so a regrading moves the chart |
| `sources/` | the author's dossiers and the external audit | kept whole, as received |
| `tools/`, `build.py` | validate, assemble, generate | no dependencies |
| `build/` | the assembled document | **tracked**, and the validator fails if it is stale |

## The nine checks

`python build.py --check` verifies: frontmatter completeness; that the grade distribution computed from the atoms is the one the prose states; that every thread, question, claim and decision reference resolves; that no decision is active alongside one it supersedes; that each question's steps match its status; that every claim names a source; that every repository path cited in the text exists; and that the committed build is what the sources produce now.

Two inconsistencies were found this way that four read-throughs had missed, and the schema itself was corrected once because the validator refused a question marked closed while it still carried unfinished work.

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

[`CITATION.cff`](CITATION.cff). Cite the tag you read: `v2.6` is the manuscript as audited, `v3.0` is this structure. Nothing here is peer reviewed and the paper says so in its first line.
