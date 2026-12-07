#!/usr/bin/env python3
"""w3r2_enum.py -- referee's own enumeration of the candidate instances (tile, T), N <= NMAX
(Wave 3 referee R2, F-511).  Standard library only; imports nothing from the workspace.

Written from the row list of findings/F-110 and the assumptions A1-A4 of findings/F-431 only:

  rows (angles of T as combinations p*alpha + q*beta + r*gamma, alpha/beta/gamma opposite a/b/c):
    Group 1, tile (ef, f^2-e^2, f^2), gcd(e,f)=1, 0<e<f (3 alpha + 2 beta = pi):
      W (2a, b, a+b)   P (2a, a, 2b)   Tbeta (b, b, 3a)   alpha (a, a, a+2b)   theta (a+b, a+b, a)
    Group 2, c^2 = a^2+ab+b^2 (gamma = 2pi/3), both orders of (a, b):
      E120 (a+b)x3   ISO120 (a, a, a+3b)   F3 (a, 2a, 3b)   F4 (a, 2b, 2a+b)   F1 (a, a+b, a+2b)
      F2 (2a, 2b, a+b)
    gamma = pi/3, c^2 = a^2-ab+b^2, a != b:  E60 (g)x3
    gamma = 2 alpha, tile (k^2, m^2-k^2, km), m/2<k<m, gcd=1:  G2a (a, a, a+b)
  A2 (G2a): T = t*(k,k,m) with t = p*k + q*b + r*m, p>=0, q>=1, r>=1
  A3 (E60, E120): the side X of T is a multiple of ab
  A4 (theta): T = lam*(f,f,e) with (f+e) | lam
  elementary (theta only, as in F-431): if b does not divide lam, every side of T must be a
    non-negative integer combination of the tile sides (a side of T is a union of tile edges).

Every instance is computed exactly: e^{i angle} in Q(sqrt(-D)), the primitive T0 from the sines,
N^2 = H(T)/H(tile) (H = 16 area^2) checked to be a perfect square, the angles of T checked to lie
in (0, pi) and to add up to pi.  Tile bounds are justified in F-511 and asserted where they are
used (N >= f^2 for Group 1 rows other than theta; N >= a+b for Group 2 rows).

    python3 -I w3r2_enum.py [NMAX] > out/w3r2_enum_instances.tsv
"""
import sys
from fractions import Fraction as Fr
from math import gcd, isqrt

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 300


def H(x, y, z):
    return (x + y + z) * (-x + y + z) * (x - y + z) * (x + y - z)


def sqfree(h):
    s, D, p = 1, 1, 2
    while p * p <= h:
        while h % (p * p) == 0:
            h //= p * p
            s *= p
        if h % p == 0:
            h //= p
            D *= p
        p += 1
    return s, D * h


def classical(N):
    for x in range(isqrt(N) + 1):
        y = isqrt(N - x * x)
        if y * y == N - x * x:
            return True
    for k in (3, 6):
        if N % k == 0 and isqrt(N // k) ** 2 == N // k:
            return True
    return False


class Tile:
    """exact unit complex numbers x + y*sqrt(-D) with D = H(tile) (not reduced: any D > 0 gives a
    faithful representation, real part x, imaginary part y*sqrt(D))"""
    def __init__(self, a, b, c):
        self.sides = (a, b, c)
        h = H(a, b, c)
        assert h > 0
        self.h = h
        self.D = h
        self.u = []
        for o, p, q in ((a, b, c), (b, c, a), (c, a, b)):
            self.u.append((Fr(p * p + q * q - o * o, 2 * p * q), Fr(1, 2 * p * q)))
            assert self.u[-1][0] ** 2 + self.D * self.u[-1][1] ** 2 == 1

    def mul(self, z, w):
        return (z[0] * w[0] - self.D * z[1] * w[1], z[0] * w[1] + z[1] * w[0])

    def angle(self, pqr):
        """e^{i(p alpha + q beta + r gamma)} and the number of half turns passed"""
        z, half = (Fr(1), Fr(0)), 0
        for j in range(3):
            for _ in range(pqr[j]):
                w = self.mul(z, self.u[j])
                if w[1] < 0 or (w[1] == 0 and w[0] < 0):
                    half += 1
                    w = (-w[0], -w[1])
                z = w
        return z, half


def T0_of(tile, angles):
    """primitive integer triangle with the given angles (side i opposite angle i)"""
    zs = []
    tot = (Fr(1), Fr(0))
    for pqr in angles:
        z, half = tile.angle(pqr)
        assert half == 0 and z[1] > 0, "angle not in (0, pi)"
        zs.append(z)
        tot = tile.mul(tot, z)
    # three angles in (0, pi) whose sum has e^{i sum} = -1: the sum is pi (3 pi would need each = pi)
    assert tot == (Fr(-1), Fr(0)), "angles do not add up to pi"
    ys = [z[1] for z in zs]          # sin(angle_i) = y_i sqrt(D)
    den = 1
    for y in ys:
        den = den * y.denominator // gcd(den, y.denominator)
    ints = [int(y * den) for y in ys]
    g = gcd(gcd(ints[0], ints[1]), ints[2])
    T0 = tuple(x // g for x in ints)
    assert H(*T0) > 0
    return T0


def frsqrt(q):
    n, d = isqrt(q.numerator), isqrt(q.denominator)
    assert n * n == q.numerator and d * d == q.denominator, "area ratio not rational"
    return Fr(n, d)


def lam_min(q):
    """least lam with q | lam^2"""
    l, p = 1, 2
    while p * p <= q:
        e = 0
        while q % p == 0:
            q //= p
            e += 1
        l *= p ** ((e + 1) // 2)
        p += 1
    return l * q


def in_two(y, g, h):
    """y is a non-negative integer combination of g and h"""
    if y < 0:
        return False
    d = gcd(g, h)
    if y % d:
        return False
    g2, h2, y2 = g // d, h // d, y // d
    i0 = (y2 * pow(h2, -1, g2)) % g2 if g2 > 1 else 0      # least i >= 0 with i*h = y (mod g)
    return y - i0 * h >= 0


def in_semigroup(x, gens):
    """x is a non-negative integer combination of gens (three positive integers).  With g the
    smallest generator, g copies of another generator can be traded for copies of g, so the
    multiplicity j of the largest one may be taken < g."""
    g, h1, h2 = sorted(gens)
    return any(in_two(x - j * h2, g, h1) for j in range(g) if x - j * h2 >= 0)


ROWS1 = {"W": [(2, 0, 0), (0, 1, 0), (1, 1, 0)], "P": [(2, 0, 0), (1, 0, 0), (0, 2, 0)],
         "Tbeta": [(0, 1, 0), (0, 1, 0), (3, 0, 0)], "alpha": [(1, 0, 0), (1, 0, 0), (1, 2, 0)],
         "theta": [(1, 1, 0), (1, 1, 0), (1, 0, 0)]}
ROWS2 = {"E120": [(1, 1, 0)] * 3, "ISO120": [(1, 0, 0), (1, 0, 0), (1, 3, 0)], "F3": [(1, 0, 0), (2, 0, 0), (0, 3, 0)],
         "F4": [(1, 0, 0), (0, 2, 0), (2, 1, 0)], "F1": [(1, 0, 0), (1, 1, 0), (1, 2, 0)],
         "F2": [(2, 0, 0), (0, 2, 0), (1, 1, 0)]}


def instances_of(row, tile, angles, nmax, step=1, lam_ok=lambda lam, T0: True):
    """all T = lam*T0 with N = area(T)/area(tile) an integer <= nmax; lam runs over the multiples of
    lcm(lam_min, step), which is exactly the set of lam with N integral and step | lam"""
    T0 = T0_of(tile, angles)
    rho = frsqrt(Fr(H(*T0), tile.h))
    l0 = lam_min(rho.denominator)
    st = l0 * step // gcd(l0, step)
    res = []
    lam = st
    while lam * lam * rho <= nmax:
        N = lam * lam * rho
        assert N.denominator == 1
        N = int(N)
        T = tuple(lam * x for x in T0)
        assert H(*T) == N * N * tile.h          # Heron: area(T) = N area(tile)
        if lam_ok(lam, T0):
            res.append((N, row, tile.sides, T, lam, T0))
        lam += st
    return T0, rho, l0, res


def main():
    out = []
    # ---- Group 1: tile (ef, f^2-e^2, f^2) ------------------------------------------------------
    # closed forms of rho = area(T0)/area(tile), asserted for every tile with f <= 40 (law of sines;
    # with them the least N of rows W, P, Tbeta, alpha is >= Q = 2f^2 - e^2 > f^2, so f <= 17)
    for f in range(2, 601):
        for e in range(1, f):
            if gcd(e, f) != 1:
                continue
            a, b, c = e * f, f * f - e * e, f * f
            if f > 40 and f + e > 600:
                continue
            t = Tile(a, b, c)
            z, half = t.angle((3, 2, 0))
            assert z == (Fr(1), Fr(0)) and half == 1, (a, b, c)    # 3 alpha + 2 beta = pi exactly (one half turn, remainder 0)
            Q, P = 2 * f * f - e * e, 3 * f * f - e * e
            for row, ang in ROWS1.items():
                if row == "theta":
                    if f + e > 600:
                        continue
                    T0, rho, l0, res = instances_of(row, t, ang, NMAX, step=f + e)       # A4: (f+e) | lam
                    assert T0 == (f, f, e) and rho == Fr(1, b)
                else:
                    if f > 40:
                        continue
                    T0, rho, l0, res = instances_of(row, t, ang, NMAX)
                    want = {"W": Fr(Q), "P": Fr(Q * P), "Tbeta": Fr(P), "alpha": Fr(Q, b)}[row]
                    assert rho == want, (row, a, b, c, rho, want)
                    assert l0 * l0 * rho >= Q
                out.extend(res)
    assert not [r for r in out if r[1] != "theta" and r[2][2] > 17 * 17]
    # ---- Group 2: c^2 = a^2 + ab + b^2, both orders; closed forms asserted; N >= a + b ------
    for a in range(1, 400):
        for b in range(1, 400 - a + 1):
            c2 = a * a + a * b + b * b
            c = isqrt(c2)
            if c * c != c2 or gcd(a, b) != 1:
                continue
            t = Tile(a, b, c)
            for row, ang in ROWS2.items():
                if row == "E120":
                    T0, rho, l0, res = instances_of(row, t, ang, NMAX, step=a * b)       # A3: ab | X
                    assert T0 == (1, 1, 1) and rho == Fr(1, a * b)
                else:
                    T0, rho, l0, res = instances_of(row, t, ang, NMAX)
                    want = {"ISO120": Fr(a + 2 * b, b), "F3": Fr(3 * (a + 2 * b) * (a + b)), "F4": Fr((2 * a + b) * (a + b)),
                            "F1": Fr(a + b, b), "F2": Fr((a + 2 * b) * (2 * a + b))}[row]
                    assert rho == want, (row, a, b, c, rho, want)
                    assert l0 * l0 * rho >= a + b
                out.extend(res)
    # ---- gamma = pi/3: c^2 = a^2 - ab + b^2, a != b; only E60; A3 gives N = (X/ab)^2 ab >= ab --
    for a in range(1, NMAX + 1):
        for b in range(1, NMAX + 1):
            if a == b or a * b > NMAX:
                continue
            c2 = a * a - a * b + b * b
            c = isqrt(c2)
            if c * c != c2 or gcd(a, b) != 1:
                continue
            t = Tile(a, b, c)
            T0, rho, l0, res = instances_of("E60", t, [(0, 0, 1)] * 3, NMAX, step=a * b)        # A3
            assert T0 == (1, 1, 1) and rho == Fr(1, a * b)
            out.extend(res)
    # ---- gamma = 2 alpha: (k^2, m^2-k^2, km), m/2 < k < m; A2 gives t >= b + m, so N > b --------
    for m in range(2, NMAX + 2):
        for k in range(m // 2 + 1, m):
            if gcd(m, k) != 1:
                continue
            a, b, c = k * k, m * m - k * k, k * m
            if b >= NMAX:
                continue
            t = Tile(a, b, c)
            z, half = t.angle((2, 0, 0))
            assert z == t.u[2] and half == 0           # gamma = 2 alpha exactly

            def ok(lam, T0, k=k, m=m, b=b):
                rest = lam - b - m                     # A2: lam = p k + q' b + r m with q', r >= 1
                return rest >= 0 and in_semigroup(rest, (k, b, m))
            T0, rho, l0, res = instances_of("G2a", t, [(1, 0, 0), (1, 0, 0), (1, 1, 0)], NMAX, lam_ok=ok)
            assert T0 == (k, k, m) and rho == Fr(1, b)
            out.extend(res)
    # ---- output (non-classical N only) -----------------------------------------------------------
    print("N\trow\ttile\tT\tlam\tT0\tsides of T in semigroup\ttheta: b | lam")
    seen = set()
    for (N, row, tile, T, lam, T0) in sorted(out, key=lambda r: (r[0], r[1], r[2], r[3])):
        if classical(N):
            continue
        key = (N, row, tuple(sorted(tile)), tuple(sorted(T)))
        if key in seen:
            continue
        seen.add(key)
        sg = int(all(in_semigroup(x, tile) for x in set(T))) if row == "theta" else ""
        thb = ""
        if row == "theta":
            thb = "1" if lam % tile[1] == 0 else "0"
        print("%d\t%s\t%s\t%s\t%d\t%s\t%s\t%s" % (N, row, ",".join(map(str, tile)), ",".join(map(str, T)), lam,
                                                  ",".join(map(str, T0)), sg, thb))


if __name__ == "__main__":
    main()
