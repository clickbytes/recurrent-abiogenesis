"""Tests for core.py. Every case runs on the real function (must pass) and on
a deliberately broken copy (the same assertion must fail)."""
import os
import random
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import core  # noqa: E402

REAL = SimpleNamespace(**{k: v for k, v in vars(core).items() if not k.startswith("__")})


def broken(**overrides):
    ns = SimpleNamespace(**vars(REAL))
    for k, v in overrides.items():
        setattr(ns, k, v)
    return ns


# ---- broken copies, each with the bug SPEC names ----

def streams_seed_only(seed, run_id):
    return {n: random.Random(int.from_bytes(
        core.hashlib.sha256(f"{seed}|{n}".encode()).digest()[:8], "big"))
        for n in ("params", "dynamics", "observer")}


def streams_all_from_seed(seed, run_id):
    r = lambda: random.Random(seed)
    return {"params": r(), "dynamics": r(), "observer": r()}


def check_balance_first_key(before, after, tol=1e-9):
    for key in list(before)[:1]:
        core.check_balance({key: before[key]}, {key: after[key]}, tol)


def sieve_inclusive_upper(objects, size_key, edges):
    fr = [[] for _ in range(len(edges) - 1)]
    for o in objects:
        s = o[size_key]
        if s < edges[0] or s > edges[-1]:
            continue
        for i in range(len(edges) - 1):
            if edges[i] < s <= edges[i + 1] or (i == 0 and s == edges[0]):
                fr[i].append(o)
                break
    return fr


def pool_zeros(fraction, keys):
    return {k: sum(o[k] for o in fraction) for k in keys}


def detect_zero(value, limit):
    if value is None:
        return None
    return 0.0 if value < limit else value


def drop_removes(samples, p, rng):
    return [s for s in samples if not rng.random() < p]


def blind_test_unresolved_wrong(worlds, simulate, observe, classify, n, seed):
    res = core.blind_test(worlds, simulate, observe, classify, n, seed)
    res["wrong"] += res["unresolved"]
    res["unresolved"] = 0
    return res


def write_csv_direct(path, rows, meta):
    missing = [k for k in ("seed", "scenario_sha256", "commit") if k not in meta]
    if missing:
        raise KeyError(f"meta lacks {missing}")
    with open(str(path), "w", newline="", encoding="utf-8") as f:
        for k, v in meta.items():
            f.write(f"# {k}: {v}\n")
        cols = list(rows[0].keys())
        f.write(",".join(cols) + "\n")
        for r in rows:
            f.write(",".join(str(r[c]) for c in cols) + "\n")


# ---- cases: each takes an implementation namespace and asserts ----

def case_streams(m):
    a, b = m.streams(7, "run-1"), m.streams(7, "run-1")
    for name in ("params", "dynamics", "observer"):
        assert [a[name].random() for _ in range(5)] == [b[name].random() for _ in range(5)], "not reproducible"
    c, d = m.streams(7, "run-1"), m.streams(7, "run-2")
    assert c["dynamics"].random() != d["dynamics"].random(), "run_id does not matter"
    e = m.streams(7, "run-1")
    firsts = {n: e[n].random() for n in e}
    assert len(set(firsts.values())) == 3, "streams not different from each other"
    # observer consumption leaves dynamics unchanged
    x, y = m.streams(3, "r"), m.streams(3, "r")
    for _ in range(100):
        x["observer"].random()
    assert x["dynamics"].random() == y["dynamics"].random(), "observer affects dynamics"


def raises(fn, text=None):
    try:
        fn()
    except Exception as e:
        return text is None or text in str(e)
    return False


def case_check_balance(m):
    m.check_balance({"a": 1.0, "b": 2.0}, {"a": 1.0, "b": 2.0})
    assert raises(lambda: m.check_balance({"a": 1.0, "b": 100.0}, {"a": 1.0, "b": 100.0 * (1 + 1e-6)}), "b"), \
        "1e-6 relative difference in a later key not raised with key name"
    assert raises(lambda: m.check_balance({"a": 1.0}, {"a": 1.0, "c": 5.0}), "c"), "appearing key not raised"
    assert raises(lambda: m.check_balance({"a": 1.0, "b": 2.0}, {"a": 1.0}), "b"), "missing key not raised"


def case_sieve(m):
    objs = [{"d": 1.0}, {"d": 2.0}, {"d": 3.0}, {"d": 0.5}, {"d": 4.0}, {"d": 9.0}]
    f = m.sieve(objs, "d", [1.0, 2.0, 4.0])
    assert len(f) == 2
    assert [o["d"] for o in f[0]] == [1.0], "object at lower edge or edge placement wrong"
    assert [o["d"] for o in f[1]] == [2.0, 3.0], "object at an edge not in the upper fraction"
    # top edge itself is dropped (outside range), as are 0.5 and 9.0


def case_pool(m):
    assert m.pool([], ["x"]) is None, "empty fraction is not None"
    assert m.pool([{"x": 1.0}, {"x": 2.5}], ["x"]) == {"x": 3.5}


def case_detect(m):
    r = m.detect(0.1, 1.0)
    assert r is m.BELOW_LIMIT and r is not None and r != 0.0, "below limit not BELOW_LIMIT"
    assert m.detect(None, 1.0) is None
    assert m.detect(2.0, 1.0) == 2.0


def case_drop(m):
    s = list(range(200))
    out = m.drop(s, 0.5, random.Random(1))
    assert len(out) == len(s), "length not kept"
    assert 0 < sum(x is None for x in out) < 200
    assert m.drop(s, 0.0, random.Random(1)) == s


def case_blind_test(m):
    worlds = ["A", "B", "C"]
    n = 30
    sim = lambda w, st: {"w": w}
    obs = lambda s, rng: s["w"]
    cheat = lambda o: o  # cheats through the observation, inside the test only
    r = m.blind_test(worlds, sim, obs, cheat, n, 11)
    assert r["correct"] == n and r["wrong"] == 0 and r["unresolved"] == 0, f"cheat: {r}"
    assert r == m.blind_test(worlds, sim, obs, cheat, n, 11), "not reproducible"
    r = m.blind_test(worlds, sim, obs, lambda o: "unresolved", n, 11)
    assert r["unresolved"] == n and r["wrong"] == 0 and r["correct"] == 0, f"unresolved: {r}"
    r = m.blind_test(worlds, sim, obs, lambda o: "A", n, 11)
    assert r["correct"] + r["wrong"] == n and r["wrong"] > 0 and r["unresolved"] == 0


def blind_test_truth_from_params(worlds, simulate, observe, classify, n, seed):
    """The bug of SPEC as first written: the truth drawn from the params stream."""
    matrix, c, w, u = {}, 0, 0, 0
    for i in range(n):
        st = core.streams(seed, f"blind-{i}")
        true = st["params"].choice(list(worlds))
        ans = classify(observe(simulate(true, core.streams(seed, f"blind-{i}")),
                               core.streams(seed, f"blind-{i}")["observer"]))
        row = matrix.setdefault(true, {})
        row[ans] = row.get(ans, 0) + 1
        if ans == "unresolved":
            u += 1
        elif ans == true:
            c += 1
        else:
            w += 1
    return {"matrix": matrix, "n": n, "correct": c, "wrong": w, "unresolved": u}


def case_blind_truth_independent(m):
    worlds = ["A", "B", "C"]
    draws = {w: [] for w in worlds}
    def sim(w, st):
        draws[w].append(st["params"].random())
        return w
    m.blind_test(worlds, sim, lambda s, rng: s, lambda o: "unresolved", 600, 5)
    means = [sum(v) / len(v) for v in draws.values() if v]
    assert max(means) - min(means) < 0.15, f"first parameter depends on the true world: {means}"


class _Boom:
    def __str__(self):
        raise RuntimeError("write interrupted")


def case_write_csv(m):
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "out.csv")
        meta = {"seed": 1, "scenario_sha256": "ab", "commit": "cd"}
        m.write_csv(p, [{"a": 1, "b": 2}, {"a": 3, "b": 4}], meta)
        assert not os.path.exists(p + ".tmp"), ".tmp left behind"
        text = Path(p).read_text()
        assert text.startswith("# seed:"), "does not start with # seed:"
        assert "a,b" in text
        assert raises(lambda: m.write_csv(os.path.join(d, "x.csv"), [{"a": 1}],
                                          {"seed": 1, "scenario_sha256": "ab"}), "commit"), "missing commit not raised"
        q = os.path.join(d, "half.csv")
        assert raises(lambda: m.write_csv(q, [{"a": 1}, {"a": _Boom()}], meta)), "interrupted write did not raise"
        assert not os.path.exists(q), "partial file under the final name"


CASES = [
    ("streams", case_streams, "streams", streams_seed_only),
    ("check_balance", case_check_balance, "check_balance", check_balance_first_key),
    ("sieve", case_sieve, "sieve", sieve_inclusive_upper),
    ("pool", case_pool, "pool", pool_zeros),
    ("detect", case_detect, "detect", detect_zero),
    ("drop", case_drop, "drop", drop_removes),
    ("blind_test", case_blind_test, "blind_test", blind_test_unresolved_wrong),
    ("write_csv", case_write_csv, "write_csv", write_csv_direct),
    ("blind_test truth independent of params", case_blind_truth_independent,
     "blind_test", blind_test_truth_from_params),
]


def attempt(fn, impl):
    try:
        fn(impl)
        return None
    except Exception as e:
        return f"{type(e).__name__}: {e}"


def main():
    ok = True
    for name, fn, target, bad in CASES:
        real_err = attempt(fn, REAL)
        bad_err = attempt(fn, broken(**{target: bad}))
        if real_err is None and bad_err is not None:
            print(f"{name}: pass on real, fails on broken")
        elif real_err is not None:
            ok = False
            print(f"{name}: FAILS ON REAL ({real_err})")
        else:
            ok = False
            print(f"{name}: BROKEN COPY PASSED (case does not test the bug)")
    # second broken copy for streams: seeds every stream from seed alone
    e1 = attempt(case_streams, broken(streams=streams_all_from_seed))
    print("streams (all from seed alone): " + ("fails on broken" if e1 else "BROKEN COPY PASSED"))
    ok = ok and e1 is not None
    print("ALL CASES OK" if ok else "SOME CASES MISBEHAVED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
