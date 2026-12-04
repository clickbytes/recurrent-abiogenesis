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

## Dividing work among models

Any piece of work here may be coordinated and split into parts small enough that each part goes to the agent whose capabilities fit it. This is about which LLM does what. The aim is a matched split, not the most agents: a cheap model on a task it can do reliably, a stronger model where judgement is needed, and an independent review over both.

**Roles.**

| Role | Typical model | Gets | Never does |
| --- | --- | --- | --- |
| **Orchestrator** | the strongest model in the session | the whole task; splits it; reserves identifiers; creates branches and records; runs validators and tests; commits and pushes; merges reports | delegates a decision that belongs to the author |
| **Executor** | small, fast model (e.g. Haiku) | one precise packet: named files, named sections, the exact change, the facts it may use | git, builds, record creation, editing outside its packet, inventing numbers |
| **Writer and reader** | mid-tier model (e.g. Sonnet) | reading sources into a facts file; drafting one coherent document from facts | review of its own output |
| **Reviewer** | strongest model (e.g. Opus), not the one that wrote | read-only check of a wave against the facts, the rules and the intent | edits; it reports defects by severity (critical / should-fix / nit) with exact corrections |
| **Red team** | strongest model | asks whether the result itself presumes an answer, or claims more than its evidence | edits |

**Rules for a split.**

1. **Facts first.** Before executors write, one file of verified facts (sources with reading level, DOIs checked, quotes exact) is made and reviewed. Executors cite only from it; what is not in it is written as house wording or not at all.
2. **One file, one owner per wave.** No two agents edit the same file at the same time. Records that take identifiers are created by the orchestrator, never by parallel agents.
3. **Precise packets.** Each executor prompt names the file, the section, the exact text or its required content, the marker convention of the repository, and the report it must return (file, section, one sentence per change). A packet that needs judgement goes to a stronger model, not to an executor with a vague brief.
4. **Read-only means read-only.** Executors may use read-only commands to find things; they never run git, builds or record tools.
5. **Few at once.** At most about five agents run in parallel; work proceeds in waves, each followed by validation.
6. **Every wave is reviewed by a model that did not write it.** An audit by executors is sample-checked (about 10% of rows); above about 15% errors, that part is redone.
7. **Known failure modes of small models**, to check for in review:
   - editing generated files,
   - writing into the wrong file (a summary instead of the record),
   - forcing a single answer where the honest answer is "ambiguous",
   - inserting notes inside tables, headings or front matter,
   - inventing content where the brief had a gap,
   - writing version numbers on research branches.
8. **Record the split.** A split that outlives the session is a task (or a plan file) naming the packets, their owners and their reviews, so that another session can resume it.
9. **The author's part stays the author's.** A change of formulation, a release, or anything listed as the author's is decided by the author, or explicitly delegated, and the delegation is recorded.
