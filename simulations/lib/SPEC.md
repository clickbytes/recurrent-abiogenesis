# Specification of the shared core, `simulations/lib/`

Written by the coordinating assistant in version 5.190, before the code. The implementation follows it; a change to it is made here first.

This directory has no `README.md` on purpose: `simulations/catalog.py` lists a directory as a model only when it has one, and this is a library, not a model.

## Constraints

- Python 3, **standard library only.** No numpy, no third-party package.
- One module, `simulations/lib/core.py`, of about 200 lines; one test file, `simulations/lib/test_core.py`, run as `python simulations/lib/test_core.py`, exit code 0 when every case passes and 1 otherwise.
- A model imports it with a path insert relative to its own file: `sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))`, then `import core`.
- No function prints. Errors are exceptions whose message names the quantity, the file or the case and the cause.

## Functions

### `streams(seed: int, run_id: str) -> dict[str, random.Random]`
Three independent generators, keys `"params"`, `"dynamics"`, `"observer"`. Each is seeded with the integer of the first 8 bytes of `sha256(f"{seed}|{run_id}|{name}".encode())`. The result depends only on `(seed, run_id, name)`: not on the order in which runs are made, nor on the number of processes. Changing the observer stream must leave the dynamics stream unchanged.

### `check_balance(before: dict[str, float], after: dict[str, float], tol: float = 1e-9) -> None`
For every key in `before`, `abs(after[key] - before[key]) <= tol * max(1.0, abs(before[key]))`. Otherwise `BalanceError(ValueError)` with the message `"balance of <key>: before <x>, after <y>, difference <d>"`. A key missing from `after` is an error naming it. Keys only in `after` are an error too: a quantity cannot appear.

### Observer

- `sieve(objects: list[dict], size_key: str, edges: list[float]) -> list[list[dict]]` — fraction *i* holds the objects with `edges[i] <= size < edges[i+1]`; objects below `edges[0]` or at or above `edges[-1]` are dropped (outside the measured range, as with a real sieve stack). Returns `len(edges) - 1` lists.
- `pool(fraction: list[dict], keys: list[str]) -> dict[str, float] | None` — the sum of each key over the fraction, which is what a bulk measurement of a pooled sample sees; `None` when the fraction is empty. **An empty fraction is a missing sample, never zero.**
- `detect(value: float | None, limit: float) -> float | None` — `None` stays `None`; a value below `limit` becomes the string-free marker `BELOW_LIMIT` (a module constant, a unique object), distinct from both `None` and `0.0`.
- `drop(samples: list, p: float, rng: random.Random) -> list` — each sample replaced by `None` with probability `p`; length is kept, so a lost sample stays visible as lost.
- `mislabel(labels: list[str], vocabulary: list[str], p: float, rng: random.Random) -> list[str]` — each label replaced with probability `p` by another, different label drawn uniformly from `vocabulary`.

### `blind_test(worlds, simulate, observe, classify, n: int, seed: int) -> dict`
- `worlds`: list of world names. For `i` in `range(n)`, the true world is chosen by a fourth generator, seeded like the others with the name `"truth"`. ~~chosen by `streams(seed, f"blind-{i}")["params"]`~~ — corrected in version 5.190 at review, before any model ran: drawn from the params stream, the choice used the same first draw as the model's first parameter, so the parameter depended on the true world; `test_core.py` holds a case that fails on that copy. Then `state = simulate(world, streams(seed, f"blind-{i}"))`, `obs = observe(state, streams(seed, f"blind-{i}")["observer"])` and `answer = classify(obs)`. `classify` returns a world name or the string `"unresolved"`. It never receives the true world.
- Returns `{"matrix": {true: {answer: count}}, "n": n, "correct": c, "wrong": w, "unresolved": u}`. `wrong` counts confident wrong answers, reported separately from `unresolved`, because a false certainty is the costlier error.

### `write_csv(path, rows: list[dict], meta: dict) -> None`
Writes a header comment block of `# key: value` lines from `meta`, then a CSV of `rows` with columns in the order of the first row's keys. Written to `path + ".tmp"` and moved into place with `os.replace`, so an interrupted write never leaves a partial file under the final name. `meta` must contain `seed`, `scenario_sha256` and `commit`; a missing key is an error. Helper `scenario_sha256(path) -> str` and `git_commit() -> str` (`"unknown"` if git is not reachable; never raises).

## Tests, `test_core.py`

Every case runs twice: on the real function, where it must pass, and on a deliberately broken copy, where it must fail. A case not seen to fail is not a test (the rule of this repository, `CLAUDE.md`). Cases at least:

1. `streams` reproducible for the same `(seed, run_id)`, different across `run_id`, the three streams different from each other. Broken copy: seeds every stream from `seed` alone.
2. `check_balance` passes on equal totals and raises with the key name on a difference of 1e-6 relative; raises on a key that appears. Broken copy: compares only the first key.
3. `sieve` puts an object at an edge in the upper fraction and drops one outside the range. Broken copy: uses `<=` on the upper edge.
4. `pool` returns `None` for an empty fraction. Broken copy: returns zeros.
5. `detect` returns `BELOW_LIMIT`, not `0.0` and not `None`, below the limit. Broken copy: returns `0.0`.
6. `drop` keeps the length. Broken copy: removes the dropped items.
7. `blind_test` on a classifier that always answers the true world (passed in through a closure that cheats, inside the test only) gives `correct == n`; on one that always answers `"unresolved"`, `unresolved == n` and `wrong == 0`. Broken copy: counts `unresolved` as wrong.
8. `write_csv` leaves no `.tmp` and the final file starts with `# seed:`; with `commit` missing it raises. Broken copy: writes directly to the final path (detected by a write that raises halfway, after which the final path must not exist).
