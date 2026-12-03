# Working in this repository

The working conventions are [CLAUDE.md](CLAUDE.md), whatever agent or person you are: read it first, and [build/BRIEF.md](build/BRIEF.md) for the state. This file adds only what concerns branches and several checkouts at once. The decision behind it is [D-0044](decisions/D-0044.md).

## Branches

| Branch | What it is | What may be done to it |
| --- | --- | --- |
| `main` (named `master` until version 5.200) | the last closed version, nothing newer | **only the author's merge of `next`**, by a pull request. Its merge is the release: the pipeline builds, sets the tag and publishes |
| `next` | the one branch on which a version is closed | merges of research branches and direct work; a push builds a draft that is released nowhere and kept with the run; the repository is public, so the files and logs of a run can be fetched by anyone signed in to GitHub |
| `research/<name>`, `integration/unify-research` | one auxiliary track each, permanent | continue a track on its own branch; keep its remote branch after it has been brought into `next` |

- **Push no version tag, ever.** The pipeline sets it when `next` is merged.
- **Bring a research branch into `next`, never into `main`.** After the merge run `python build.py` and commit what it regenerates; never join `README.md`, `TODO.md`, `OPEN_QUESTIONS.md`, `EVIDENCE_GAPS.md` or anything under `build/` by hand. Where those files conflict, take either side, resolve the conflicts in the sources (records, manuscript, code), then build; if the build fails, the sources are not yet right, and the validator names the file.
- **A research branch carries no version number.** The version line of the paper and the rows of Supplement H are written on `next`, by one agent at a time, by the skill `version-bump`. `python tools/release.py --decide` says whether a change needs a version: one that leaves the paper, its supplements and the lead article as they were needs none. **Every record shows in the supplements, so a branch that changes a question, a clue, a register record or the manuscript needs a version when it enters `next`**: say what changed and which way it cut, so that whoever closes the version can write the rows; a branch that adds only scripts, data and results beside them needs none.
- **Before a commit** `python build.py --check`; **before a version** `python build.py --test`.
- Push every completed change to its branch and verify that the remote branch points to the local commit. Run the repository identity check, `repo-check.ps1`, before a commit that will be pushed; `git rev-parse HEAD` and `git ls-remote origin <branch>` give the two commits to compare.

## Several checkouts

- `git worktree list` shows which checkout holds which branch. The checkouts under `external/` each belong to whoever made them.
- **Do not move, reset or delete a branch another checkout has open, and do not write in another checkout.** Say what is needed and let its owner do it.
- What you leave undone is a task before you stop: `python life.py new task`. [TODO.md](TODO.md) is generated from the tasks.

## Research tracks

- Keep each simulation in `simulations/<model>/` on the branch that develops it. A model README registers that branch's version in the [simulation catalogue](simulations/README.md).
- Commit useful working files alongside the analysis they support. Include scripts, input data suitable for redistribution, checksums, source notes and results needed to reproduce the work. For externally hosted originals, record a durable source and its version or checksum.
- The [archive index](https://github.com/clickbytes/recurrent-abiogenesis/tree/research/source-audits/analysis/archive) lists supporting materials and related research branches.
