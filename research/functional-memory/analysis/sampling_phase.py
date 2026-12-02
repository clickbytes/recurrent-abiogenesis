"""Conditional signal remaining at the next sample, using Endo et al. Table 1.

The fixed-age column reproduces the calculation in manuscript v5.22.
The uniform-age column averages the same decay over a sampling interval.
Neither column models a detection threshold or identifies an origin event.
"""

from math import exp, expm1, log


def remaining(half_life, interval):
    elapsed = log(2) * interval / half_life
    return exp(-elapsed), -expm1(-elapsed) / elapsed


if __name__ == "__main__":
    print("half-life (h), interval (h), fixed age, uniform age")
    for half_life in (5.72, 18.71, 30.70, 8.66, 47.46, 62.07):
        for interval in (24, 168):
            fixed, average = remaining(half_life, interval)
            print(f"{half_life:.2f} {interval:3d} {fixed:.7g} {average:.7g}")
