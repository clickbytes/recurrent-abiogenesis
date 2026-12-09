<!-- Generated from tools/readme-template.md by tools/readme.py (python build.py). Do not edit by hand. -->
# Recurrent Abiogenesis on Earth

**Is life still arising on Earth, and did it ever stop?** The question is posed as a bound on an origination rate rather than as a verdict. **Unpublished, not peer reviewed.**

This is a research compendium: the manuscript is assembled from graded records of clues, questions, decisions and sources, and every figure quoted from those records is checked by the build. Evidence is append-only; claims change grade and are never reworded to earn one; a wrong claim is struck through and dated, not deleted.

## Version and downloads

Version **5.208**, as on the front page of the paper. The files of the latest release:

- [Latest release page](https://github.com/clickbytes/recurrent-abiogenesis/releases/latest)
- [`paper.pdf`](https://github.com/clickbytes/recurrent-abiogenesis/releases/latest/download/paper.pdf), the edition to cite
- [`paper-reading.pdf`](https://github.com/clickbytes/recurrent-abiogenesis/releases/latest/download/paper-reading.pdf), for reading only, never to be cited
- [`companion.pdf`](https://github.com/clickbytes/recurrent-abiogenesis/releases/latest/download/companion.pdf), the lead article
- [`tldr.pdf`](https://github.com/clickbytes/recurrent-abiogenesis/releases/latest/download/tldr.pdf), a popular summary written by a language model and read by nobody before release

## State of the evidence

Computed from the records of version 5.208 when this file is generated; nothing here is typed.

| | |
| --- | --- |
| Records in the register | 21, of which 0 at the top evidentiary level (an established origin) |
| Graded clues | 81: 5 discriminate fully, 31 partly, 45 not at all |
| Open or proposed questions | 32 of 52 |
| Decisions | 44 in force, 1 superseded |
| Changes in the revision history, by the direction each cut | 284 against, 30 for, 481 neutral, 3 mixed, of 798 |

## What to read

Start with [*Steps towards life*](build/companion.md), the lead article. It classifies the cases by the step observed, the unit actually measured and the observation missing for the next step. A vessel-level result is not a trace of an individual object.

[*Recurrent Abiogenesis on Earth*](build/paper.md) remains the separate record of the research programme. Its abstract states the stronger question and the results that run against it. **No independent origin has been observed, no rate of origin measured and no bound set.** Both texts use the same register and evidence standard.

| File | What it is |
| --- | --- |
| [`build/paper.md`](build/paper.md) | the manuscript: the research programme, with the revision history in its supplements |
| [`build/companion.md`](build/companion.md) | the lead article, *Steps towards life*: a classification of candidates by what has been measured in each, assembled from the same records |
| [`build/BRIEF.md`](build/BRIEF.md) | the whole state of the project as one pasteable brief, generated: what it holds, what it has already killed, and what it needs. Start here if you are auditing it |
| [`OPEN_QUESTIONS.md`](OPEN_QUESTIONS.md) | where the thinking forks, and what closing each fork unblocks |
| [`EVIDENCE_GAPS.md`](EVIDENCE_GAPS.md) | what is lacking, generated: what the case does not show, the work never performed, the sources not read in full |
| [`TODO.md`](TODO.md) | outstanding work, generated from the task records in `tasks/`: what needs work, a decision, or an answer from outside |

## Research branches

The last closed version of the manuscript and the validated record are on `main`; work towards the following version is on `next`. Separate research branches develop and test auxiliary hypotheses without changing the central claim or its standards of evidence. They are primarily theoretical where appropriate; laboratory work is proposed as validation, not reported as completed. Results return to the main record only after review against the original hypothesis and its evidentiary criteria. The [simulation catalogue](simulations/README.md) explains how to find and reproduce models across branches.

| Branch | Scope | Status |
| --- | --- | --- |
| [Functional memory before template replication](research/functional-memory/README.md)<br>`research/functional-memory-before-template-replication` | History-dependent chemical organisation, material renewal and transmission. | Integrated in v5.1 as a method directory (D-0024). The remote branch remains and is where the track continues. |
| [Source audits](analysis/archive/README.md)<br>`research/source-audits` | Inputs, working files and provenance for the source checks. | Integrated in v5.1. The remote branch remains. |
| [English functional-memory synthesis](research/functional-memory/FM-002-SYNTHESIS.md)<br>`research/fm-english-synthesis` | English reports, comparison with living systems and the FM-006 reanalysis. | Integrated in v5.1 through the functional-memory branch, which already contained it. The remote branch remains. |
| [Marine microgels](research/functional-memory/reports/k02-single-gel-renewal.md)<br>`research/marine-microgels` | Single-gel function and material renewal, with a sinking-particle analysis. | Integrated in v5.1 through the functional-memory branch, which already contained it. The remote branch remains. |
| [Cryoconite simulations](simulations/README.md)<br>`research/cryoconite-simulations` | Cryoconite granules on glaciers and the simulations for them, such as whether large granules hold more carbon by growth or by sorting (Q-050). | See TODO.md. |
| [Sampling phase and object records](https://github.com/clickbytes/recurrent-abiogenesis/tree/research/sampling-phase-and-object-records/simulations/sampling-cadence)<br>`research/sampling-phase-and-object-records` | Sampling cadence against a recurring signal of unknown phase, and object records. | Merged in v5.195; see TODO.md. |
| [Integration of the research branches](TODO.md)<br>`integration/unify-research` | Integration of the research branches, including the Q-001 cohort analysis. | See TODO.md. |
| [Working branch for versions](TODO.md)<br>`next` | The one working branch on which versions are closed, before they reach the main branch. | See TODO.md. |

## Working in the repository

Set-up, commands, the structure of the repository, the checks and the conventions are in [`docs/GUIDE.md`](docs/GUIDE.md); any calculation is reproduced from the [analysis guide](analysis/README.md). Anyone, human or agent, who changes anything here reads [`AGENTS.md`](AGENTS.md) and [`CLAUDE.md`](CLAUDE.md) first.

This file is generated by `python build.py` from [`tools/readme-template.md`](tools/readme-template.md) and the records; do not edit it by hand.

## Citing

[`CITATION.cff`](CITATION.cff). Cite the tag you read, and take the edition to cite from the release of that tag. Nothing here is peer reviewed and the paper says so in its first line.

## Licence

Public domain. Everything written for this project (text, data and code) is dedicated to the public domain under [CC0 1.0](LICENSE): no rights are claimed, and anyone may copy, change and use it for any purpose without asking. Third-party material keeps its own licence; it is listed in [`CREDITS.md`](CREDITS.md) and marked file by file in [`REUSE.toml`](REUSE.toml).

If you think I deserve a contribution, please put my name somewhere in credits list. That should warm my heart <3
