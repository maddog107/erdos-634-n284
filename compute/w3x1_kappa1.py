#!/usr/bin/env python3
"""w3x1_kappa1.py -- the edge-direction invariant kappa_1 for a tile with 3 alpha + 2 beta = pi,
computed from the refereed theorems of F-161 (Theorem 1 additivity, Theorem 2 structure,
Theorem 3 parity), confirmed in F-342.  Own code, standard library only (Wave 3, agent X1).

    python3 -I w3x1_kappa1.py a b c A B C            one instance, verbose
    python3 -I w3x1_kappa1.py --census FILE.tsv      every Group 1 instance of the census instance file

Tile (a, b, c) = (mk, k^2 - m^2, k^2), gcd(m, k) = 1, 0 < m < k; alpha, beta, gamma = 2 alpha + beta
opposite a, b, c.  delta = alpha + beta, rho = e^{i delta}, 2 cos delta = m/k; e^{i alpha} = -rho^-2,
e^{i beta} = -rho^3; P(t) = k t^2 - m t + k.  A direction +-rho^j is the monomial +-t^j of
A = Z[t, 1/t], J(T) = sum over the sides of T (counterclockwise) of length * [direction].
F-161 Thm 1: a tiling gives J(T) = n+ r + n- rbar (after a rotation by an element of D).
F-161 Thm 2: J(T) = P h for a closed polygon, and the class of J(T) in A/(r, rbar) is h(x) [P] with
x = -m/k in Z/b; so a tiling forces kappa_1 = h(x) = 0 in Z/b.
F-161 Thm 3: a tiling forces N = J(1)/(a + b + c) (mod 2).
The side monomials are derived from the angle type of T (exact search) and re-verified by placing
T exactly in Q(sqrt(-(4k^2 - m^2))).
"""
import csv, math, sys
from fractions import Fraction as F


class Fld:
    """Q(sqrt(-d)) as pairs (x, y) = x + y sqrt(-d)"""

    def __init__(self, d):
        self.d = d

    def mul(self, p, q):
        return (p[0] * q[0] - self.d * p[1] * q[1], p[0] * q[1] + p[1] * q[0])

    def norm(self, p):
        return p[0] * p[0] + self.d * p[1] * p[1]

    def inv(self, p):
        n = self.norm(p)
        return (p[0] / n, -p[1] / n)

    def power(self, p, k):
        r = (F(1), F(0))
        base = p if k >= 0 else self.inv(p)
        for _ in range(abs(k)):
            r = self.mul(r, base)
        return r


def mk_of(a, b, c):
    k = math.isqrt(c)
    if k < 2 or k * k != c or a % k:
        return None
    m = a // k
    if not (0 < m < k) or math.gcd(m, k) != 1 or b != k * k - m * m:
        return None
    return m, k


def analyse(a, b, c, A, B, C, verbose=False):
    mk = mk_of(a, b, c)
    assert mk, "tile is not (mk, k^2-m^2, k^2)"
    m, k = mk
    d = 4 * k * k - m * m
    K = Fld(d)
    rho = (F(m, 2 * k), F(1, 2 * k))                  # (m + sqrt(-d)) / 2k
    assert K.norm(rho) == 1
    ea = K.mul((F(-1), F(0)), K.power(rho, -2))      # e^{i alpha}
    eb = K.mul((F(-1), F(0)), K.power(rho, 3))       # e^{i beta}
    # check against the law of cosines of the tile: cos alpha = (b^2 + c^2 - a^2) / (2bc)
    assert ea[0] == F(b * b + c * c - a * a, 2 * b * c) and ea[1] > 0
    assert eb[0] == F(a * a + c * c - b * b, 2 * a * c) and eb[1] > 0
    alpha = math.atan2(float(ea[1]) * math.sqrt(d), float(ea[0]))
    beta = math.atan2(float(eb[1]) * math.sqrt(d), float(eb[0]))
    assert abs(3 * alpha + 2 * beta - math.pi) < 1e-12
    sides = (A, B, C)
    ang = []
    for i in range(3):
        o, p, q = sides[i], sides[(i + 1) % 3], sides[(i + 2) % 3]
        h = (o + p + q) * (-o + p + q) * (o - p + q) * (o + p - q)
        # sin = sqrt(h) / (2pq); need sqrt(h) = s sqrt(d)
        if h % d:
            return dict(error="T not in the field of the tile")
        s = math.isqrt(h // d)
        if s * s * d != h:
            return dict(error="T not in the field of the tile")
        z = (F(p * p + q * q - o * o, 2 * p * q), F(s, 2 * p * q))
        th = math.atan2(s * math.sqrt(d), p * p + q * q - o * o)
        found = None
        for tot in range(1, 41):
            for pa in range(tot + 1):
                qb = tot - pa
                if abs(pa * alpha + qb * beta - th) < 1e-9 and K.mul(K.power(ea, pa), K.power(eb, qb)) == z:
                    found = (pa, qb)
                    break
            if found:
                break
        if not found:
            return dict(error="angle of T is not p alpha + q beta")
        ang.append(found)
    # monomials (sign, j): e^{-i alpha} = -t^2, e^{-i beta} = -t^-3
    def turn(sg_j, pq):
        sg, j = sg_j
        sg = -sg
        for _ in range(pq[0]):
            sg, j = -sg, j + 2
        for _ in range(pq[1]):
            sg, j = -sg, j - 3
        return (sg, j)
    u = (1, 0)
    J = [(C, u)]
    u = turn(u, ang[1]); J.append((A, u))
    u = turn(u, ang[2]); J.append((B, u))
    assert turn(u, ang[0]) == (1, 0)
    P = (F(0), F(0))
    for L, (sg, j) in J:
        v = K.power(rho, j)
        P = (P[0] + L * sg * v[0], P[1] + L * sg * v[1])
    assert P == (F(0), F(0)), "T does not close"
    # J as a Laurent polynomial; divide by P(t) = k t^2 - m t + k
    lo = min(j for _, (_, j) in J)
    hi = max(j for _, (_, j) in J)
    coef = [0] * (hi - lo + 1)                       # coef[i] = coefficient of t^(lo + i)
    for L, (sg, j) in J:
        coef[j - lo] += sg * L
    Pc = [k, -m, k]                                  # ascending powers
    rem = coef[:]
    q = [0] * max(len(coef) - 2, 1)
    for i in range(len(coef) - 1, 1, -1):            # long division from the top
        if rem[i] % k:
            raise AssertionError("non-integral quotient")
        cq = rem[i] // k
        q[i - 2] = cq
        for t_, pc in enumerate(Pc):
            rem[i - 2 + t_] -= cq * pc
    assert all(x == 0 for x in rem), "J(T) not divisible by P"
    # h = sum q[i] t^(lo + i)
    x = (-m * pow(k, -1, b)) % b
    assert x * x % b == 1
    kappa = sum(qi * pow(x, lo + i, b) for i, qi in enumerate(q)) % b
    J1 = sum(sg * L for L, (sg, j) in J)
    pi_ = F(J1, a + b + c)
    hT = (A + B + C) * (-A + B + C) * (A - B + C) * (A + B - C)
    ht = (a + b + c) * (-a + b + c) * (a - b + c) * (a + b - c)
    N2 = F(hT, ht)
    N = math.isqrt(N2.numerator) if N2.denominator == 1 and math.isqrt(N2.numerator) ** 2 == N2.numerator else None
    parity_ok = pi_.denominator == 1 and N is not None and (pi_ - N) % 2 == 0
    res = dict(tile=(a, b, c), mk=(m, k), T=(A, B, C), N=N, angles=ang,
               J=" + ".join("%d*(%st^%d)" % (L, "+" if sg > 0 else "-", j) for L, (sg, j) in J),
               h=" + ".join("%d t^%d" % (qi, lo + i) for i, qi in enumerate(q) if qi), b=b, x=x, kappa1=kappa,
               J1_over_perimeter=str(pi_), parity_ok=parity_ok)
    if verbose:
        for k_, v in res.items():
            print("%-18s %s" % (k_, v))
        if kappa:
            print("VERDICT FAILS kappa_1: no tiling (F-161 Thm 1 + Thm 2, refereed in F-342)")
        elif not parity_ok:
            print("VERDICT FAILS parity: no tiling (F-161 Thm 3, refereed in F-342)")
        else:
            print("VERDICT passes (no conclusion)")
    return res


def main():
    if sys.argv[1] == "--census":
        rows = list(csv.DictReader(open(sys.argv[2]), delimiter="\t"))
        print("N\tcase\ttile\tT\tstatus\t(m,k)\tkappa1 mod b\tb\tJ(1)/(a+b+c)\tparity\ttest")
        bad = 0
        for r in rows:
            tile = tuple(int(x) for x in r["tile"].split(","))
            if mk_of(*tile) is None:
                continue
            T = tuple(int(x) for x in r["T"].split(","))
            res = analyse(*tile, *T)
            if "error" in res:
                print("%s\t%s\t%s\t%s\t%s\tERROR %s" % (r["N"], r["case"], r["tile"], r["T"], r["status"], res["error"]))
                continue
            ok = res["kappa1"] == 0 and res["parity_ok"]
            verdict = "pass" if ok else ("FAIL kappa1" if res["kappa1"] else "FAIL parity")
            if not ok and r["status"] == "TILING":
                verdict += " CONTRADICTION"
                bad += 1
            print("%s\t%s\t%s\t%s\t%s\t%s\t%d\t%d\t%s\t%s\t%s" % (r["N"], r["case"], r["tile"], r["T"], r["status"], res["mk"],
                                                                 res["kappa1"], res["b"], res["J1_over_perimeter"],
                                                                 res["parity_ok"], verdict))
        print("# contradictions with verified tilings:", bad)
        return
    a, b, c, A, B, C = (int(x) for x in sys.argv[1:7])
    analyse(a, b, c, A, B, C, verbose=True)


if __name__ == "__main__":
    main()
