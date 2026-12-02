# Working in this repository

**While the repository is being rebuilt (from 2 December 2026; the stages and their state are at the top of [TODO.md](TODO.md)), three things hold for every agent and every checkout:**

- **Push no version tag.** Versions are closed on the branch `next`, by one agent at a time, and released by the merge of `next` into `master`, which the author approves; the pipeline sets the tag (D-0044, and the skill `version-bump`).
- **Merge nothing into `master` that changes the paper without a version line and a row in the revision history.** Bring a research branch into `next` instead, rebuild after the merge (`python build.py`), and never join the files under `build/` by hand.
- **Say before moving a branch another checkout has open.** The checkouts under `external/` each hold a branch; `git worktree list` shows which.

This paragraph is removed when the rebuild is through, and the rules it stands in for are then below.

- Keep each auxiliary research track on a permanent, named `research/` branch. Continue on its existing branch for subsequent iterations. Keep its remote branch after integration.
- Keep each simulation in `simulations/<model>/` on the branch that develops it. A model README registers that branch's version in the [simulation catalogue](simulations/README.md).
- Commit useful working files alongside the analysis they support. Include scripts, input data suitable for redistribution, checksums, source notes and results needed to reproduce the work. For externally hosted originals, record a durable source and its version or checksum.
- Push every completed change to its corresponding branch and verify that the remote branch points to the local commit. Follow the repository identity check before committing and pushing.
- The [archive index](https://github.com/clickbytes/recurrent-abiogenesis/tree/research/source-audits/analysis/archive) lists supporting materials and related research branches.
