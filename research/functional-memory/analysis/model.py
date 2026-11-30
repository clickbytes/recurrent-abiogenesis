#!/usr/bin/env python3
"""Dimensionless illustrative model, not a fit to chemical or biological data."""
from fractions import Fraction
from math import exp, isclose, log

B = Fraction(1, 14)
G = Fraction(250, 63)
ROOTS = (Fraction(1, 10), Fraction(3, 10), Fraction(3, 5))


def production(x, g=G):
    return (B + g*x*x)*(1-x)


def rhs(x, g=G):
    return production(x, g)-x


def slope(x):
    return 2*G*x*(1-x) - (B+G*x*x) - 1


def rk4(x, t, g=G, steps_per_unit=100):
    n = max(1, round(t*steps_per_unit))
    dt = t/n
    for _ in range(n):
        a = rhs(x, g)
        b = rhs(x+dt*a/2, g)
        c = rhs(x+dt*b/2, g)
        d = rhs(x+dt*c, g)
        x += dt*(a+2*b+2*c+d)/6
    return x


def check():
    assert all(rhs(x) == 0 for x in ROOTS)
    assert slope(ROOTS[0]) < 0 < slope(ROOTS[1])
    assert slope(ROOTS[2]) < 0
    assert rhs(0) > 0 and rhs(1) < 0
    assert isclose(rk4(0.0, 40), float(ROOTS[0]), abs_tol=1e-6)
    assert isclose(rk4(0.9, 40), float(ROOTS[2]), abs_tol=1e-6)
    x, y = map(float, (ROOTS[0], ROOTS[2]))
    for t in (1, 5, log(100)):
        exact = (y-x)*exp(-float(1+B)*t)
        assert isclose(rk4(y, t, 0)-rk4(x, t, 0), exact, abs_tol=1e-9)
    # The feedback-off intervention drives both histories below the separatrix.
    assert rk4(y, 5, 0) < ROOTS[1]
    assert rk4(x, 5, 0) < ROOTS[1]


def main():
    check()
    print('Toy model; dimensionless; no empirical parameters.')
    print(f'b = {B}; g = {G}')
    for x in ROOTS:
        status = 'stable' if slope(x) < 0 else 'unstable'
        print(f'x* = {x}; derivative = {float(slope(x)):.6f}; {status}; flux J = {production(x)}')
    lo, _, hi = ROOTS
    print(f'High/low flux ratio = {production(hi)/production(lo)}')
    print('Turnover time | original material (%) | active-fraction gap (feedback on) | gap (feedback off)')
    for t in (0, 1, 3, 5, log(100), log(1000)):
        print(f'{t:9.6f} | {100*exp(-t):11.6f} | {float(hi-lo):.6f} | {float(hi-lo)*exp(-float(1+B)*t):.6f}')
    print(f'Feedback-off equilibrium = {B/(1+B)}')
    print(f'After 5 units with feedback off: low history {rk4(float(lo), 5, 0):.6f}; high history {rk4(float(hi), 5, 0):.6f}')
    print('Checks passed: exact roots, stability, bounded dynamics, integration, passive-relaxation law.')


if __name__ == '__main__':
    main()
