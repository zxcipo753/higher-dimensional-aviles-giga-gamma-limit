#!/usr/bin/env python3
"""Finite exact checks for the scalar Aviles-Giga limit in dimensions d >= 3."""
import os
import resource
import signal
import sys
import time
from fractions import Fraction as F
from itertools import product
from math import prod

os.environ["OMP_NUM_THREADS"] = "1"


def check(value, message):
    if not value:
        raise ArithmeticError(message)


def dot(x, y):
    return sum((v * w for v, w in zip(x, y)), F(0))


def dist2(x, y):
    return sum(((v - w) ** 2 for v, w in zip(x, y)), F(0))


def cross(x, y):
    return tuple(x[i-2] * y[i-1] - x[i-1] * y[i-2] for i in range(3))


def check_defects():
    # Hessian of distance in a transverse m-dimensional space at radius 1.
    for m in range(2, 7):
        p = [F(3, 5), F(4, 5)] + [F(0)] * (m - 2)
        H = [[int(i == j) - p[i] * p[j] for j in range(m)] for i in range(m)]
        check(all(dot(row, p) == 0 for row in H), "Hessian radial kernel")
        check(sum(dot(row, row) for row in H) == m - 1, "Hessian norm")
        exponent = (m - 1) - 2
        check((exponent > -1) == (m >= 3), "cone threshold")
        if m == 3:
            check(F(m - 1, 2 * (exponent + 1)) * 4 == 4, "point, units pi eps")

    # Core expressed in s=rho/epsilon. Exact integrals of s^j ds on [0,1].
    def integral(coefficients):
        return sum(F(c, j+1) for j, c in enumerate(coefficients))

    check(F(1 + 1, 2) == 1 and 2 * F(1, 2) == 1, "matching core jet at 1")
    bending = integral([0, 2])
    well = integral([0, 1, 0, -2, 0, 1])
    check(bending == 1 and well == F(1, 6), "line core, units pi eps")
    # Ring of radius one. Check the meridional Hessian and angular bound.
    for r, u in product([F(1, 3), F(1, 10), F(1, 20)], range(-3, 4)):
        c, s = F(1-u*u, 1+u*u), F(2*u, 1+u*u)
        radius = 1 + r*c
        check(abs(c/radius) <= 2 and radius >= F(1, 2), "ring azimuth")
        check((1-c*c)**2 + 2*(c*s)**2 + (1-s*s)**2 == 1, "meridional block")
        check(radius * r > 0 and radius * r <= F(3, 2)*r, "ring Jacobian")
    print("PASS  cone threshold, point 4*pi*eps, line core 7/6, ring tube")


# Basis modulo p_3^2 = 1 - p_1^2 - p_2^2, component-major ordering.
EXP = tuple(e for e in product(range(4), range(4), range(2)) if sum(e) <= 3)


def jet(p, h):
    """Row of the linear equation h . D Phi(p) h = 0."""
    check(dot(p, p) == 1 and dot(p, h) == 0, "invalid tangent test")
    grad = []
    for e in EXP:
        derivative = F(0)
        for j in range(3):
            if e[j]:
                power = prod(p[l] ** (e[l] - int(l == j)) for l in range(3))
                derivative += e[j] * h[j] * power
        grad.append(derivative)
    return [v * w for v in h for w in grad]


def refine(row, pivots):
    """Keep a constraint exactly when the current space admits a violation."""
    for i in range(len(row)):
        v = row[i]
        if not v:
            continue
        if i not in pivots:
            pivots[i] = [x / F(v) for x in row]
            return
        row = [x - v*y for x, y in zip(row, pivots[i])]


def check_entropy():
    n = 3 * len(EXP)
    check(n == 48, "cubic basis size")
    p, h = (F(3, 5), 0, F(4, 5)), (F(4, 5), 0, F(-3, 5))
    # Extending (p_1^3,-p_2^3) by zero violates (25).
    row = jet(p, h)
    residual = row[EXP.index((3, 0, 0))] - row[len(EXP)+EXP.index((0, 3, 0))]
    check(residual == F(432, 625), "missed transverse jet")
    pivots = {}
    for planar in (True, False):
        for a, b in product(range(-3, 4), repeat=2):
            if (b == 0) != planar:
                continue
            r = a*a + b*b
            p = (F(2*a, 1+r), F(1-r, 1+r), F(2*b, 1+r))
            axis = (1, 0, 0) if abs(p[0]) < 1 else (0, 1, 0)
            h = cross(p, axis)
            g = cross(p, h)
            tests = [(p[1], -p[0], 0)] if planar else [
                h, g, tuple(x+y for x, y in zip(h, g))]
            for v in tests:
                refine(jet(p, v), pivots)
            if len(pivots) == 42:
                break
        if planar:
            check(len(pivots) == 7, "planar seed rank")
    check(len(pivots) == 42, "expected 42 independent constraints")
    unit = [tuple(int(i == j) for j in range(3)) for i in range(3)]
    for row in pivots.values():
        for i in range(3):
            check(row[i*len(EXP) + EXP.index((0, 0, 0))] == 0, "constant basis")
            for j in range(i):
                check(row[i*len(EXP) + EXP.index(unit[j])] ==
                      row[j*len(EXP) + EXP.index(unit[i])], "skew basis")
    print("PASS  cubic jets on S^2, ranks 7 -> 42 of 48, six rigid fields")
    print("PASS  extended planar cubic has residual 432/625")


def check_walls():
    joins = 0
    for k in range(1, 12):
        u = F(k, 13)
        b, a = 2*u/(1+u*u), (1-u*u)/(1+u*u)
        check(a*a + b*b == 1 and 0 < a <= 1, "tilt")

        def transform(p):
            denom = 1 + b*p[0]
            check(denom > 0, "graph Jacobian")
            out = ((p[0]+b)/denom, a*p[1]/denom, a*p[2]/denom)
            check(1-dot(out, out) == (a/denom)**2 * (1-dot(p, p)), "well defect")
            return out

        transform((F(-1, 2), F(1, 3), F(-1, 5)))
        for j in range(1, 15):
            s, q = F(1, 25), F(j, 25)
            t = (q*q-s*s)/(2*s)
            L = (q*q+s*s)/(2*s)
            check(t >= 0 and L*L == q*q+t*t and L == s+t, "join level")
            p, p0 = (-q/L, F(0), t/L), (0, 0, 1)
            check(dot(p, p) == 1, "radial state")
            chord = dist2(p, p0)
            jac = (q*q+s*s)/(2*s*s)
            check(chord == 4*s*s/(q*q+s*s), "jump square")
            check(chord**2 * (1+(q/s)**2) == 4*chord, "squared graph density")
            check(chord**3 * jac**2 == 16*s*s/(q*q+s*s), "squared coarea density")
            P, P0 = transform(p), transform(p0)
            check(P0 == (b, 0, a), "tilted fold")
            check(dist2(P, P0) == chord*a*a/((1+b*p[0])*(1+b*p0[0])), "chord")
            y1 = 1-q
            X1 = (y1+b*L)/a
            H = (L+b*y1)/a
            check(H-b*X1-a*t == a*s, "comparison gap")
            for i in range(3):
                # Pull back the transformed gradient by the derivative of T.
                lhs = P[0]*(int(i == 0)+b*p[i])/a + (P[i] if i else 0)
                check(lhs == (p[i]+b*int(i == 0))/a, "graph chain rule")
            joins += 1
        price = 2*(a*a*a - a**3/3)
        check(price == (2*a)**3 / 6, "half-normalization")
    check(joins == 154, "join count")
    print("PASS  154 join tests (including rims), graph derivatives, coarea factors, wall price")


def check_simplex_and_scales():
    for d in range(3, 9):
        # Choose a strict slope P with rational normal intersection.
        for k in range(-4, 5):
            t = F(k, 5)
            b, a = 2*t/(1+t*t), (1-t*t)/(1+t*t)
            for x in (-a/2, F(0), a/2):
                P = [x, b] + [F(0)]*(d-2)
                check(dot(P, P) < 1 and x*x + 1 - dot(P, P) == a*a, "root")
                for sign in (1, -1):
                    c = a-sign*x
                    Z = P[:]
                    Z[0] += sign*c
                    check(0 < c <= 2 and dot(Z, Z) == 1, "simplex slope")
    for k in range(2, 33):
        # Critical cross-face power for the trace on a cube.
        d = k + 1
        check(d-2-d == -2, "edge kernel")
        # Exponents. r^k times the local variance, with the H^1/2 kernel.
        check(k-2*k+(k+1) == 1, "gain in (18)")
        height = F(2, k+2)
        normal = height/2
        beta = normal/2
        check((k+2)*height == 2 and beta == F(1, 2*(k+2)), "oscillation exponent")
        check(beta > 0, "summability")
        # Transition squared errors of orders o(eps) and o(eps^3).
        for derivative_order, cutoff_order in ((1, 1), (0, 2)):
            power = 3-2*derivative_order
            check(1-2*cutoff_order+power == 0, "Hessian scaling")
        check(-1-2+3 == 0, "well scaling")
    print("PASS  simplex slopes and collar powers")


def main():
    signal.alarm(60)
    start = time.monotonic()
    check_defects()
    check_entropy()
    check_walls()
    check_simplex_and_scales()
    usage = resource.getrusage(resource.RUSAGE_SELF)
    rss = usage.ru_maxrss * (1 if sys.platform == "darwin" else 1024)
    check(rss < 320_000_000, "unexpected peak RSS")
    signal.alarm(0)
    print(f"PASS  {time.monotonic()-start:.3f} s, {rss/1e6:.2f} MB peak RSS")
    print("Finite exact checks only. The limiting and BV arguments are analytic.")


if __name__ == "__main__":
    main()

