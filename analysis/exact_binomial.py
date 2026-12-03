#!/usr/bin/env python3
"""Exact binomial interval and Fisher's exact test for two counts, standard library only (T-0314).

The whole-cohort follow-up says a run given after a first detection of alpha is positive in 2 of 48, and a run of a donor
not yet detected in 15 of 561. Two events cannot carry the sentence that the two do not differ; this prints what they can:
the exact (Clopper-Pearson) 95 percent interval of each proportion and the two-sided Fisher exact test between them.

    python analysis/exact_binomial.py K1 N1 K2 N2     e.g. 2 48 15 561
    python analysis/exact_binomial.py --self-test

Input: the four counts, typed; they come from analysis/obelisk-appearance/reads-cohort/followup.txt (F3 of alpha and
the later-run comparison). Assumptions: runs are independent, which they are not (one donor gives several), so the
intervals are narrower than they should be. The test was chosen after the result was seen. Denominator: runs.
"""
import sys
from math import comb


def cdf(k, n, p):
    return sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))


def interval(k, n, alpha=0.05):
    """Clopper-Pearson interval by bisection on the binomial tails."""
    lo = 0.0
    if k > 0:
        a, b = 0.0, 1.0
        for _ in range(200):
            m = (a + b) / 2
            if 1 - cdf(k - 1, n, m) < alpha / 2:
                a = m
            else:
                b = m
        lo = (a + b) / 2
    hi = 1.0
    if k < n:
        a, b = 0.0, 1.0
        for _ in range(200):
            m = (a + b) / 2
            if cdf(k, n, m) > alpha / 2:
                a = m
            else:
                b = m
        hi = (a + b) / 2
    return lo, hi


def fisher(k1, n1, k2, n2):
    """Two-sided Fisher exact p for k1 of n1 against k2 of n2 (tables as or less probable than the observed)."""
    total, positives, row = n1 + n2, k1 + k2, n1

    def prob(x):
        return comb(positives, x) * comb(total - positives, row - x) / comb(total, row)

    p0 = prob(k1)
    lo, hi = max(0, row - (total - positives)), min(row, positives)
    return sum(prob(x) for x in range(lo, hi + 1) if prob(x) <= p0 * (1 + 1e-9))


def self_test():
    lo, hi = interval(0, 10)
    assert lo == 0.0 and abs(hi - 0.3084) < 1e-3, (lo, hi)      # known: 0 of 10, upper 30.8 percent
    lo, hi = interval(5, 10)
    assert abs(lo - 0.1871) < 1e-3 and abs(hi - 0.8129) < 1e-3, (lo, hi)
    assert abs(fisher(3, 3, 0, 3) - 0.1) < 1e-9                  # 3/3 against 0/3: two-sided p = 0.1
    assert abs(fisher(1, 2, 1, 2) - 1.0) < 1e-9
    print("self-test passed: three known intervals and tests reproduced")


def main(argv):
    if argv[:1] == ["--self-test"]:
        return self_test()
    k1, n1, k2, n2 = (int(x) for x in argv)
    for name, k, n in (("first", k1, n1), ("second", k2, n2)):
        lo, hi = interval(k, n)
        print("%s: %d of %d = %.1f percent, exact 95 percent interval %.1f to %.1f" % (name, k, n, 100.0 * k / n, 100 * lo, 100 * hi))
    print("Fisher exact, two-sided: p = %.2f; ratio of proportions %.2f" % (fisher(k1, n1, k2, n2), (k1 / n1) / (k2 / n2)))


if __name__ == "__main__":
    main(sys.argv[1:])
