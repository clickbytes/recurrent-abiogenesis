# Simulations

Each research branch can develop a model or a variant in `simulations/<model>/`. The same path on two branches can hold different assumptions or code. Cite the Git commit and the model path together to identify the version you ran.

## Find a model

From the repository root, list the models in your working copy, including models you have just added:

```sh
python simulations/catalog.py
```

To see published versions across branches, refresh your view of the remote and list its models:

```sh
git fetch --prune origin
python simulations/catalog.py --branches
```

Each row gives a branch, a commit and the path to its instructions. The command reads the fetched Git trees and can run offline. It lists each branch's version even when another branch uses the same model name. A clone configured to fetch only one branch can fetch the full set with `git fetch origin "+refs/heads/*:refs/remotes/origin/*"`. To reproduce a row in a separate directory, run `git worktree add --detach ../simulation-run <commit>` and follow the model README in that directory.

The [sampling-cadence example on the sampling research branch](https://github.com/clickbytes/recurrent-abiogenesis/tree/research/sampling-phase-and-object-records/simulations/sampling-cadence) compares seven observation times against a recurring signal of unknown phase.

## Publish a model or variant

1. On the branch developing the model, create `simulations/<model>/README.md`. This file registers the model automatically. For a variant of the same model, keep its directory name and describe which assumption changed.
2. Put the executable and its default inputs beside the README. Give a command to run from the repository root, the units and origin of each input, and any dependencies. For a random simulation, record the seed and number of trials.
3. In the README, state the question, what the model assumes, one expected result that checks the implementation, and which observation would be needed to apply the model to nature. Label synthetic inputs and outputs explicitly.
4. Commit and push on that branch. Anyone fetching the branch can discover the model from `master`. A manuscript that uses a result can link directly to the model directory at the exact commit.
