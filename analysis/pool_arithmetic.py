"""What a pool of random sequences can hold: the arithmetic behind the ceiling of Line 12.

Section: Section 15.2 and question Q-042 (version 5.128). The paper says that a ribosomal RNA of about 1,500
nucleotides cannot be recovered twice from independent random pools, "there are 4^1500 sequences of that
length, which no pool can sample", and question Q-042 asks for that arithmetic written out.

Nothing here is measured. It is counting, on assumptions that are stated and can be changed:

  * every sequence of a pool is drawn at random, each of four letters equally likely at each position;
  * a pool is a number of molecules. The sizes tried run from a million million to ten thousand million
    million, which are this script's own choices and not figures taken from a source held in this
    repository, and one mole, 6.022e23, as a mark no laboratory pool comes near;
  * a structure is taken as a set of k positions that must each hold one given letter, the rest being free.
    That is the simplest thing a structure can be and it overstates how hard a real one is to find, since a
    real motif accepts several letters at many positions and can be built in several ways;
  * a nucleotide in a chain weighs 330 grams a mole, a round figure.

What is computed
  1. the longest sequence of which a pool can hold every variant: the largest L with 4^L not above the pool;
  2. the largest number k of fixed positions for which a pool is expected to hold at least one molecule
     with all k right, when the k positions may sit anywhere along a random tract of n nucleotides as one
     unbroken run (n - k + 1 places);
  3. the same for two pools, which is what "recovered twice" asks: the expectation is the same for each, so
     the k is the same and the two molecules found need share nothing but the k positions;
  4. the weight of a pool that held one copy of every sequence of a length.

    python analysis/pool_arithmetic.py              the tables
    python analysis/pool_arithmetic.py --self-test  constructed cases, labelled as such
"""
import math
import sys

POOLS = ((1e12, "a million million"), (1e13, "ten million million"), (1e14, "a hundred million million"),
         (1e15, "a thousand million million"), (1e16, "ten thousand million million"), (6.022e23, "one mole"))
TRACTS = (30, 50, 100, 200)
LENGTHS = (25, 40, 100, 399, 1000, 1500)
GRAMS_PER_NUCLEOTIDE = 330.0
AVOGADRO = 6.022e23
EARTH_GRAMS = 5.97e27


def every_variant(pool):
    """The largest L such that 4^L is not above the pool."""
    return int(math.floor(math.log(pool, 4) + 1e-12))


def expected(pool, tract, k):
    """Expected number of molecules of the pool that hold k given letters as one run somewhere along a
    random tract. In logarithms, because 4^k is soon too large to divide by."""
    if k > tract:
        return 0.0
    return math.exp(math.log(pool) + math.log(tract - k + 1) - k * math.log(4))


def most_fixed(pool, tract):
    """The largest k for which at least one such molecule is expected."""
    k = 0
    while k + 1 <= tract and expected(pool, tract, k + 1) >= 1.0:
        k += 1
    return k


def log10_sequences(length):
    return length * math.log10(4)


def log10_grams_of_all(length):
    """The weight of one copy of every sequence of a length, as a power of ten in grams."""
    return log10_sequences(length) + math.log10(length * GRAMS_PER_NUCLEOTIDE / AVOGADRO)


def report():
    print("What a pool of random sequences can hold. Counting on stated assumptions, not a measurement.")
    print()
    print("1. The longest sequence of which a pool holds every variant")
    for pool, name in POOLS:
        print("  a pool of %-28s (%.0e molecules): %d nucleotides" % (name, pool, every_variant(pool)))
    print()
    print("2. The largest number of positions that can be fixed, as one run anywhere along a random tract, and")
    print("   still be expected once in the pool. A second pool of the same size has the same expectation.")
    print("   pool            " + "".join("tract of %-6d" % n for n in TRACTS))
    for pool, name in POOLS:
        print("   %-15s " % ("%.0e" % pool) + "".join("%-15d" % most_fixed(pool, n) for n in TRACTS))
    print()
    print("3. The number of sequences of a length, and the weight of one copy of each")
    for length in LENGTHS:
        grams = log10_grams_of_all(length)
        against = grams - math.log10(EARTH_GRAMS)
        print("  %5d nucleotides: 10^%.0f sequences; one copy of each weighs 10^%.0f grams, %s"
              % (length, log10_sequences(length), grams,
                 "10^%.0f times the Earth" % against if against > 0 else "10^%.0f of the Earth" % against))
    print()
    most = max(most_fixed(p, n) for p, _ in POOLS[:-1] for n in TRACTS)
    least = min(most_fixed(p, n) for p, _ in POOLS[:-1] for n in TRACTS)
    print("So, on these assumptions: a laboratory pool is expected to hold a given run of %d to %d fixed positions"
          % (least, most))
    print("and no more, and a mole of molecules %d. What the count turns on is the number of positions that must be"
          % max(most_fixed(POOLS[-1][0], n) for n in TRACTS))
    print("right, and not the length of the molecule: the other positions are free.")
    for length in (399, 1000, 1500):
        print("  a molecule of %d nucleotides is above that if more than %d of its positions must be right together,"
              % (length, most))
        print("    which is %.0f in every hundred of them." % (100.0 * most / length))
    return 0


def self_test():
    """Constructed cases, not data."""
    checks = [("a pool of 4^25 molecules holds every sequence of 25 and not of 26",
               every_variant(4.0 ** 25) == 25 and every_variant(4.0 ** 25 * 3.9) == 25 and every_variant(4.0 ** 26) == 26),
              ("one molecule in 4^10 has ten given letters at ten given places, so a pool of 4^10 expects one",
               abs(expected(4.0 ** 10, 10, 10) - 1.0) < 1e-9),
              ("a longer tract gives more places for the run, and so a longer run",
               most_fixed(1e15, 200) >= most_fixed(1e15, 30) and most_fixed(1e15, 30) >= every_variant(1e15)),
              ("a run longer than the tract cannot sit in it", expected(1e30, 20, 21) == 0.0 and most_fixed(1e30, 20) == 20),
              ("there are 10^903 sequences of 1,500 nucleotides", abs(log10_sequences(1500) - 903.09) < 0.01),
              ("one copy of every sequence of 40 nucleotides weighs about 27 kilograms",
               abs(10 ** log10_grams_of_all(40) - 4.0 ** 40 * 40 * 330.0 / 6.022e23) < 1e-3 and 2.6e4 < 10 ** log10_grams_of_all(40) < 2.7e4)]
    for label, ok in checks:
        print("  %s  %s" % ("ok  " if ok else "FAIL", label))
    good = sum(1 for _, ok in checks if ok)
    print("Self-test: %d of %d constructed cases as expected." % (good, len(checks)))
    return 0 if good == len(checks) else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(self_test() if "--self-test" in sys.argv else report())
