"""Shared simulation core, implemented to simulations/lib/SPEC.md.

Standard library only. No function prints; errors are exceptions whose message
names the quantity, the file or the case, and the cause.
"""
import csv
import hashlib
import os
import random
import subprocess
from pathlib import Path


class BalanceError(ValueError):
    """A conserved quantity changed, appeared or vanished."""


class _BelowLimit:
    """Marker for a value below the detection limit: not None, not 0.0."""

    def __repr__(self):
        return "BELOW_LIMIT"

    __str__ = __repr__


BELOW_LIMIT = _BelowLimit()

_STREAM_NAMES = ("params", "dynamics", "observer")


def _rng(seed, run_id, name):
    digest = hashlib.sha256(f"{seed}|{run_id}|{name}".encode()).digest()
    return random.Random(int.from_bytes(digest[:8], "big"))


def streams(seed, run_id):
    """Three independent generators keyed only by (seed, run_id, name)."""
    return {name: _rng(seed, run_id, name) for name in _STREAM_NAMES}


def check_balance(before, after, tol=1e-9):
    """Every quantity in `before` is conserved in `after`; none may appear."""
    for key, b in before.items():
        if key not in after:
            raise BalanceError(f"balance of {key}: missing from after (before {b})")
        a = after[key]
        diff = abs(a - b)
        if not (diff <= tol * max(1.0, abs(b))):  # also rejects NaN
            raise BalanceError(
                f"balance of {key}: before {b}, after {a}, difference {diff}")
    for key in after:
        if key not in before:
            raise BalanceError(
                f"balance of {key}: appeared in after ({after[key]}), absent before")


def sieve(objects, size_key, edges):
    """Fraction i holds edges[i] <= size < edges[i+1]; the rest is dropped."""
    if len(edges) < 2 or any(edges[i] >= edges[i + 1] for i in range(len(edges) - 1)):
        raise ValueError(f"sieve edges must be at least two and strictly increasing: {edges}")
    fractions = [[] for _ in range(len(edges) - 1)]
    for obj in objects:
        if size_key not in obj:
            raise KeyError(f"sieve: object has no size key {size_key!r}: {obj}")
        size = obj[size_key]
        if size < edges[0] or size >= edges[-1]:
            continue
        for i in range(len(edges) - 1):
            if edges[i] <= size < edges[i + 1]:
                fractions[i].append(obj)
                break
    return fractions


def pool(fraction, keys):
    """Sum of each key over the fraction; None (a missing sample) if empty."""
    if not fraction:
        return None
    out = {}
    for k in keys:
        try:
            out[k] = sum(o[k] for o in fraction)
        except KeyError:
            raise KeyError(f"pool: key {k!r} missing from an object of the fraction")
    return out


def detect(value, limit):
    """None stays None; a value below the limit becomes BELOW_LIMIT."""
    if value is None:
        return None
    if value < limit:
        return BELOW_LIMIT
    return value


def drop(samples, p, rng):
    """Replace each sample by None with probability p; the length is kept."""
    return [None if rng.random() < p else s for s in samples]


def mislabel(labels, vocabulary, p, rng):
    """Replace each label with probability p by a different one from vocabulary."""
    out = []
    for label in labels:
        if rng.random() < p:
            others = [v for v in vocabulary if v != label]
            if not others:
                raise ValueError(
                    f"mislabel: no label in the vocabulary differs from {label!r}")
            out.append(rng.choice(others))
        else:
            out.append(label)
    return out


def blind_test(worlds, simulate, observe, classify, n, seed):
    """Draw the true world, simulate, observe, classify without the truth."""
    matrix = {}
    correct = wrong = unresolved = 0
    for i in range(n):
        run_id = f"blind-{i}"
        # The truth has a stream of its own: drawn from "params", its first draw
        # would be shared with the model's first parameter and correlate with it.
        true = _rng(seed, run_id, "truth").choice(list(worlds))
        state = simulate(true, streams(seed, run_id))
        obs = observe(state, streams(seed, run_id)["observer"])
        answer = classify(obs)
        row = matrix.setdefault(true, {})
        row[answer] = row.get(answer, 0) + 1
        if answer == "unresolved":
            unresolved += 1
        elif answer == true:
            correct += 1
        else:
            wrong += 1
    return {"matrix": matrix, "n": n, "correct": correct,
            "wrong": wrong, "unresolved": unresolved}


def scenario_sha256(path):
    """SHA-256 hex digest of the scenario file's bytes."""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def git_commit():
    """Current commit hash, or "unknown" when git cannot be reached."""
    try:
        r = subprocess.run(
            ["git", "-c", "safe.directory=*", "rev-parse", "HEAD"],
            cwd=str(Path(__file__).resolve().parent), capture_output=True,
            text=True, timeout=10)
        h = r.stdout.strip()
        return h if r.returncode == 0 and h else "unknown"
    except Exception:
        return "unknown"


_REQUIRED_META = ("seed", "scenario_sha256", "commit")


def write_csv(path, rows, meta):
    """Header comment block of `# key: value` lines, then the CSV; atomic."""
    missing = [k for k in _REQUIRED_META if k not in meta]
    if missing:
        raise KeyError(f"write_csv {path}: meta lacks required key(s) {missing}")
    path = str(path)
    tmp = path + ".tmp"
    try:
        with open(tmp, "w", newline="", encoding="utf-8") as f:
            for k, v in meta.items():
                f.write(f"# {k}: {str(v).replace(chr(10), ' ')}\n")
            if rows:
                cols = list(rows[0].keys())
                w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
                w.writeheader()
                for r in rows:
                    if set(r.keys()) != set(cols):
                        raise ValueError(
                            f"write_csv {path}: row keys {sorted(r)} differ from "
                            f"columns {sorted(cols)}")
                    w.writerow(r)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.remove(tmp)
        except OSError:
            pass
        raise
