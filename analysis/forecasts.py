#!/usr/bin/env python3
"""Forecasts for every live question: what each could come out as, how likely, and what it would do.

The author asked on 1 December 2026 for the probability of every standing question and its branches,
before the decisions that had been waiting were taken. This reads the forecasts written that day
(analysis/forecasts/forecasts-2026-12-01.tsv, one row per branch) and computes what follows from them.

**What a number here is.** A probability in that file is a judgement made on one day by the party
that keeps this repository, with its ground written beside it. It is not a measurement and not a
frequency. It is written down, with its date, so that it can be scored when a question closes: this
is the rule of this project that a prediction is recorded before it is looked at, applied to all the
questions at once. Where the ground says *judgement*, there is no more to it than that.

What is computed, and from what:
  * for each question, the uncertainty of its outcome in bits (the entropy of its branches);
  * an index for the order of work: uncertainty, times the weight of the question (1 a detail, 2 a
    line of the argument, 3 the central quantity or the classification), over what it costs to reach
    (1 public data or the repository, 2 access to a closed text, 4 a laboratory, 5 the field), the
    cost taken from the question's own `needs` field. It is a way of ordering, not a quantity;
  * the expected number of questions that come out for the hypothesis, against it, or neither;
  * the probability that at least one comes out for it, on the assumption that the questions are
    independent, WHICH THEY ARE NOT: they hang on one hypothesis, so the true figure is lower;
  * when a row carries an outcome, the Brier score of the forecasts that have been settled.

Checks, each of which stops the run: every question is a live question of the graph and every live
question has a forecast; the probabilities of a question sum to one; a cut is one of three words.

    python analysis/forecasts.py                the report
    python analysis/forecasts.py --self-test    constructed cases, labelled as such
"""
import io
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
FILE = os.path.join(HERE, "forecasts", "forecasts-2026-12-01.tsv")
COST = {"data": 1, "author": 1, "access": 2, "person": 3, "laboratory": 4, "field": 5}
CUTS = ("for", "against", "neutral")


def entropy(ps):
    return -sum(p * math.log2(p) for p in ps if p > 0)


def files():
    """Every file of forecasts, in the order of the days they are named for. FILE is the first, of the day
    on which every question then live was given one; a question raised later has its own in a later file."""
    folder = os.path.join(HERE, "forecasts")
    return sorted(os.path.join(folder, n) for n in os.listdir(folder) if n.startswith("forecasts-") and n.endswith(".tsv"))


def load(path=None):
    """{question: (weight, [(branch, probability, cut, ground, outcome)])}, from one file or from all of them."""
    out = {}
    for one in ([path] if path else files()):
        held = load_one(one)
        both = sorted(set(held) & set(out))
        if both:
            raise SystemExit("%s has forecasts in two files" % ", ".join(both))
        out.update(held)
    return out


def load_one(path):
    with io.open(path, encoding="utf-8") as fh:
        lines = [l.rstrip("\n").split("\t") for l in fh if l.strip()]
    head, out = lines[0], {}
    for row in lines[1:]:
        r = dict(zip(head, row))
        if r["cut"] not in CUTS:
            raise SystemExit("%s: the cut %r is not one of %s" % (r["question"], r["cut"], ", ".join(CUTS)))
        out.setdefault(r["question"], (int(r["weight"]), []))[1].append(
            (r["branch"], float(r["probability"]), r["cut"], r["ground"], r.get("outcome", "")))
    for q, (w, branches) in out.items():
        total = sum(b[1] for b in branches)
        if abs(total - 1.0) > 1e-6:
            raise SystemExit("%s: its probabilities sum to %.3f" % (q, total))
        if w not in (1, 2, 3):
            raise SystemExit("%s: weight %r" % (q, w))
    return out


def live_questions():
    import atoms
    out = {}
    for path, fm, body in atoms.load("questions"):
        if fm and fm.get("status") not in ("closed", "answered"):
            out[fm["id"]] = fm
    return out


def cost_of(fm):
    import atoms
    return max([COST[n] for n in atoms.aslist(fm, "needs")] or [1])


def at_least_one(ps):
    prod = 1.0
    for p in ps:
        prod *= (1.0 - p)
    return 1.0 - prod


def report():
    f, live = load(), live_questions()
    # a question that has closed keeps its forecast, with an outcome on every branch, and is scored below
    closed = sorted(q for q in f if q not in live and all(b[4] in ("yes", "no") for b in f[q][1]))
    missing, extra = sorted(set(live) - set(f)), sorted(set(f) - set(live) - set(closed))
    if missing or extra:
        raise SystemExit("forecasts and live questions disagree: no forecast for %s; forecast for a question not live: %s" % (missing, extra))
    open_ones = sorted(q for q in f if q in live)
    print("Forecasts for the %d live questions of the graph, %d branches: written on 1 December 2026, and for a" % (len(open_ones), sum(len(f[q][1]) for q in open_ones)))
    print("question raised since, on the day its file is named for (%s)." % ", ".join(os.path.basename(p) for p in files()))
    print("A probability is a dated judgement with its ground, not a measurement.")
    print()
    rows = []
    for q in open_ones:
        w, branches = f[q]
        h = entropy([b[1] for b in branches])
        c = cost_of(live[q])
        rows.append((q, w, c, h, h * w / c, branches))
    print("Every question: its branches, most likely first")
    for q, w, c, h, idx, branches in rows:
        print("  %s  weight %d  cost %d  uncertainty %.2f bits  index %.2f   %s" % (q, w, c, h, idx, live[q]["title"][:86]))
        for b, p, cut, ground, outcome in sorted(branches, key=lambda x: -x[1]):
            print("      %.2f  %-7s  %s" % (p, cut, b))
    print()
    exp = {c: sum(b[1] for _, _, _, _, _, bs in rows for b in bs if b[2] == c) for c in CUTS}
    print("Expected number of the %d questions that come out: for %.1f, against %.1f, neither %.1f" % (len(rows), exp["for"], exp["against"], exp["neutral"]))
    heavy = [r for r in rows if r[1] == 3]
    exph = {c: sum(b[1] for r in heavy for b in r[5] if b[2] == c) for c in CUTS}
    print("Of the %d questions of weight 3: for %.1f, against %.1f, neither %.1f" % (len(heavy), exph["for"], exph["against"], exph["neutral"]))
    p_for = [sum(b[1] for b in r[5] if b[2] == "for") for r in rows]
    p_for_heavy = [sum(b[1] for b in r[5] if b[2] == "for") for r in heavy]
    print("Probability that at least one comes out for the hypothesis, IF the questions were independent (they are not, so this is too high):")
    print("  among all: %.3f; among those of weight 3: %.2f" % (at_least_one(p_for), at_least_one(p_for_heavy)))
    print("Probability that every question of weight 3 comes out against or neither, on the same assumption: %.2f" % (1 - at_least_one(p_for_heavy)))
    print()
    print("The order of work the index gives, questions this project can reach with public data or the repository alone (cost 1):")
    for q, w, c, h, idx, branches in sorted([r for r in rows if r[2] == 1], key=lambda r: -r[4])[:12]:
        top = max(branches, key=lambda x: x[1])
        print("  %.2f  %s  weight %d  most likely (%.2f, %s): %s" % (idx, q, w, top[1], top[2], top[0][:80]))
    print()
    print("The questions that need more than data, by the same index:")
    for q, w, c, h, idx, branches in sorted([r for r in rows if r[2] > 1], key=lambda r: -r[4])[:8]:
        print("  %.2f  %s  weight %d  cost %d  %s" % (idx, q, w, c, live[q]["title"][:80]))
    settled = [(b[1], 1.0 if b[4] == "yes" else 0.0) for q in sorted(f) for b in f[q][1] if b[4] in ("yes", "no")]
    if closed:
        print()
        print("Questions that have closed, with the branch that came: %s" % "; ".join(
            "%s (%.2f was given to it)" % (q, next(b[1] for b in f[q][1] if b[4] == "yes")) for q in closed if any(b[4] == "yes" for b in f[q][1])))
    print()
    if settled:
        print("Settled branches: %d; Brier score %.3f (0 is perfect, 0.25 is a coin)" % (len(settled), sum((p - o) ** 2 for p, o in settled) / len(settled)))
    else:
        print("No branch has been settled yet, so there is no score. A column `outcome` (yes or no) is added to a row when its question closes.")
    return 0


def self_test():
    checks = [("a coin has one bit", abs(entropy([0.5, 0.5]) - 1.0) < 1e-12),
              ("a certainty has none", entropy([1.0, 0.0]) == 0.0),
              ("three equal branches have log2(3) bits", abs(entropy([1 / 3.0] * 3) - math.log2(3)) < 1e-12),
              ("at least one of two halves is three quarters", abs(at_least_one([0.5, 0.5]) - 0.75) < 1e-12),
              ("at least one of nothing is zero", at_least_one([]) == 0.0)]
    bad = 0
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "f.tsv")
        io.open(p, "w", encoding="utf-8", newline="\n").write("question\tweight\tbranch\tprobability\tcut\tground\nQ-1\t2\ta\t0.60\tfor\tx\nQ-1\t2\tb\t0.30\tagainst\tx\n")
        try:
            load(p)
            caught = False
        except SystemExit:
            caught = True
        checks.append(("a question whose branches sum to 0.9 is refused", caught))
        io.open(p, "w", encoding="utf-8", newline="\n").write("question\tweight\tbranch\tprobability\tcut\tground\nQ-1\t2\ta\t1.00\tmaybe\tx\n")
        try:
            load(p)
            caught = False
        except SystemExit:
            caught = True
        checks.append(("a cut that is not one of the three words is refused", caught))
    for name, good in checks:
        print("  %s %s" % ("ok  " if good else "FAIL", name))
        bad += not good
    print("Self-test: %d of %d constructed cases as expected." % (len(checks) - bad, len(checks)))
    return 1 if bad else 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    sys.exit(self_test() if "--self-test" in sys.argv else report())
