#!/usr/bin/env python3
"""w3x1_character.py -- the additive edge-direction test for a gamma = 2pi/3 tile, computed from the
refereed theorems of F-160 (Theorem 1 additivity, Theorem 2 part 4 the character chi), confirmed in
F-340.  Own code, standard library only, no import from the workspace (Wave 3, agent X1).

    python3 -I w3x1_character.py a b c A B C          one instance, verbose
    python3 -I w3x1_character.py --census FILE.tsv    every 2pi/3 instance of the census instance file

Tile R = (a, b, c), c^2 = a^2 + ab + b^2, angles alpha, beta, gamma = 2pi/3 opposite a, b, c.
A = Z[w, t, 1/t]/(w^3 - 1); a direction +-omega^j tau^k (tau = e^{i beta}) is the monomial +-w^j t^k.
J(T) = sum over the sides of T, counterclockwise, of length * [direction].
F-160 Theorem 1: if T is tiled by R then, after a rotation by an element of D, J(T) lies in the
ideal I = (r, rbar).  F-160 Theorem 2(4): chi: A -> Z/(3ab), w -> 1, t -> x = (a - b)/c, kills I.
Hence a tiling forces chi(J(T)) = 0 in Z/(3ab).  (Rotating by g in D multiplies chi(J) by the unit
chi(g); reflecting T replaces J by -conj(J), chi(conj y) = chi(y) because x^2 = 1.)
Also printed: phi1 (t -> 1), phi2 (t -> -1), M_beta = phi1/(c+b-a), M_alpha = phi2/(c+a-b) and the
parity test N = pi(J) (mod 2) of F-160 Theorem 3 / Corollary 4.

Everything is exact.  The direction monomials of the sides of T are derived from the angle type of
T (found by exact search, double-checked in floating point) and then re-verified by placing T in
Q(sqrt(-3)) exactly: the vertices computed from the monomials evaluated at w = omega, t = tau must
reproduce the three side lengths and close up.
"""
import csv, math, sys
from fractions import Fraction as F


# ---- exact arithmetic in Q(sqrt(-3)): pairs (x, y) = x + y*sqrt(-3) ----
def mul(p, q):
    return (p[0] * q[0] - 3 * p[1] * q[1], p[0] * q[1] + p[1] * q[0])


def conj(p):
    return (p[0], -p[1])


def add(p, q):
    return (p[0] + q[0], p[1] + q[1])


def scal(s, p):
    return (s * p[0], s * p[1])


def norm(p):
    return p[0] * p[0] + 3 * p[1] * p[1]


def inv(p):
    n = norm(p)
    return (p[0] / n, -p[1] / n)


def power(p, k):
    r = (F(1), F(0))
    base = p if k >= 0 else inv(p)
    for _ in range(abs(k)):
        r = mul(r, base)
    return r


OMEGA = (F(-1, 2), F(1, 2))          # e^{2 pi i/3}
ZETA = (F(1, 2), F(1, 2))            # e^{i pi/3} = -omega^2


def tile_data(a, b, c):
    assert a > 0 and b > 0 and c * c == a * a + a * b + b * b, "not a 2pi/3 tile with gamma opposite c"
    tau = scal(F(1, c), add((F(a), F(0)), scal(b, ZETA)))     # e^{i beta}
    assert norm(tau) == 1
    ea = mul(ZETA, inv(tau))                                   # e^{i alpha}
    alpha = math.atan2(float(ea[1]) * math.sqrt(3), float(ea[0]))
    beta = math.atan2(float(tau[1]) * math.sqrt(3), float(tau[0]))
    assert abs(alpha + beta - math.pi / 3) < 1e-12
    return tau, ea, alpha, beta


def angle_of_T(A, B, C):
    """e^{i theta} for the angle opposite A, exactly, and theta as a float"""
    h = (A + B + C) * (-A + B + C) * (A - B + C) * (A + B - C)   # 16 area^2
    assert h > 0
    # 16 area^2 = 3 s^2 required (T in the field of a 2pi/3 tile)
    assert h % 3 == 0
    s = math.isqrt(h // 3)
    assert 3 * s * s == h, "T is not in Q(sqrt(-3))"
    z = (F(B * B + C * C - A * A, 2 * B * C), F(s, 2 * B * C))   # cos + i sin, sin = s sqrt3/(2BC)
    assert norm(z) == 1
    return z, math.atan2(s * math.sqrt(3), B * B + C * C - A * A)


def decompose(z, theta, tau, ea, alpha, beta, pmax=40):
    """(p, q) >= 0 with theta = p alpha + q beta (as real numbers), exactly via e^{i theta}"""
    for tot in range(1, pmax + 1):
        for p in range(tot + 1):
            q = tot - p
            if abs(p * alpha + q * beta - theta) < 1e-9 and mul(power(ea, p), power(tau, q)) == z:
                return p, q
    return None


def mono_value(m, tau):
    """value of sign*w^j*t^k at w = omega, t = tau"""
    sg, j, k = m
    return scal(sg, mul(power(OMEGA, j % 3), power(tau, k)))


def mono_mul(m1, m2):
    return (m1[0] * m2[0], (m1[1] + m2[1]) % 3, m1[2] + m2[2])


def analyse(a, b, c, A, B, C, verbose=False):
    tau, ea, alpha, beta = tile_data(a, b, c)
    sides = (A, B, C)
    # vertex V_i is opposite side i; traverse V0 -> V1 (side C), V1 -> V2 (side A), V2 -> V0 (side B)
    ang = []
    for i in range(3):
        o, p, q = sides[i], sides[(i + 1) % 3], sides[(i + 2) % 3]
        z, th = angle_of_T(o, p, q)
        pq = decompose(z, th, tau, ea, alpha, beta)
        if pq is None:
            return dict(error="angle of T opposite side %d is not p alpha + q beta" % o)
        ang.append(pq)
    # monomials: e^{i alpha} = zeta/tau = -w^2 t^-1, e^{-i alpha} = -w t; e^{-i beta} = t^-1; -1 = (-1, 0, 0)
    E_MINUS_ALPHA = (-1, 1, 1)
    E_MINUS_BETA = (1, 0, -1)
    u = (1, 0, 0)
    order = [(C, None), (A, 1), (B, 2)]     # (length, vertex at the start of this side, i.e. turn made there)
    J = []
    for idx, (L, vtx) in enumerate(order):
        if vtx is not None:
            p, q = ang[vtx]
            # turn left by pi - theta: u <- -u * e^{-i theta}
            m = (-1, 0, 0)
            for _ in range(p):
                m = mono_mul(m, E_MINUS_ALPHA)
            for _ in range(q):
                m = mono_mul(m, E_MINUS_BETA)
            u = mono_mul(u, m)
        J.append((L, u))
    # exact geometric re-verification: walk the polygon with the evaluated monomials
    P = (F(0), F(0))
    for L, m in J:
        v = mono_value(m, tau)
        assert norm(v) == 1
        P = add(P, scal(L, v))
    assert P == (F(0), F(0)), "the side directions do not close T"
    # the turn at V0 must also be consistent: u_first = -u_last * e^{-i theta_0}
    p, q = ang[0]
    m = (-1, 0, 0)
    for _ in range(p):
        m = mono_mul(m, E_MINUS_ALPHA)
    for _ in range(q):
        m = mono_mul(m, E_MINUS_BETA)
    assert mono_value(mono_mul(J[-1][1], m), tau) == mono_value(J[0][1], tau)
    # the character chi mod 3ab
    mod = 3 * a * b
    cinv = pow(c, -1, mod)
    x = (a - b) * cinv % mod
    assert x * x % mod == 1
    chi = sum(L * sg * pow(x, k, mod) for L, (sg, j, k) in J) % mod
    phi1 = sum(L * sg for L, (sg, j, k) in J)
    phi2 = sum(L * sg * (-1) ** (k % 2) for L, (sg, j, k) in J)
    u_, v_ = c + a - b, c + b - a
    # N from areas: 16 area^2 ratio
    hT = (A + B + C) * (-A + B + C) * (A - B + C) * (A + B - C)
    ht = (a + b + c) * (-a + b + c) * (a - b + c) * (a + b - c)
    N2 = F(hT, ht)
    N = math.isqrt(N2.numerator) if N2.denominator == 1 and math.isqrt(N2.numerator) ** 2 == N2.numerator else None
    Ma = F(phi2, u_)
    Mb = F(phi1, v_)
    cor5 = Ma.denominator == 1 and Mb.denominator == 1 and (Ma - Mb) % 2 == 0
    parity_ok = None
    if Ma.denominator == 1 and N is not None:
        parity_ok = (Ma - N) % 2 == 0
    res = dict(tile=(a, b, c), T=(A, B, C), N=N, angles=ang,
               J=" + ".join("%d*(%s w^%d t^%d)" % (L, "+" if sg > 0 else "-", j, k) for L, (sg, j, k) in J),
               mod=mod, x=x, chi=chi, kappa_zero=(chi == 0), phi1=phi1, phi2=phi2, M_alpha=str(Ma), M_beta=str(Mb),
               cor5_kappa_zero=cor5, parity_ok=parity_ok)
    assert res["kappa_zero"] == cor5, "chi test and Corollary 5 disagree"
    if verbose:
        for k_, v in res.items():
            print("%-16s %s" % (k_, v))
        if chi != 0:
            print("VERDICT FAILS chi: no tiling of T by the tile (F-160 Thm 1 + Thm 2(4), refereed in F-340)")
        elif not parity_ok:
            print("VERDICT FAILS parity only: no tiling (F-160 Thm 3 / Cor 4, refereed in F-340)")
        else:
            print("VERDICT passes (no conclusion)")
    return res


def main():
    if sys.argv[1] == "--census":
        rows = list(csv.DictReader(open(sys.argv[2]), delimiter="\t"))
        print("N\tcase\ttile\tT\tstatus\tchi mod 3ab\tM_alpha\tM_beta\tparity N = pi\ttest")
        bad = 0
        for r in rows:
            tile = tuple(int(x) for x in r["tile"].split(","))
            # 2pi/3 tiles only, listed as (a, b, c) with c the side opposite 2pi/3 (the largest)
            a, b, c = tile
            if c != max(tile) or c * c != a * a + a * b + b * b:
                continue
            T = tuple(int(x) for x in r["T"].split(","))
            res = analyse(a, b, c, *T)
            if "error" in res:
                print("%s\t%s\t%s\t%s\t%s\tERROR %s" % (r["N"], r["case"], r["tile"], r["T"], r["status"], res["error"]))
                continue
            ok = res["kappa_zero"] and res["parity_ok"]
            verdict = "pass" if ok else ("FAIL kappa" if not res["kappa_zero"] else "FAIL parity")
            if not ok and r["status"] == "TILING":
                verdict += " CONTRADICTION"
                bad += 1
            print("%s\t%s\t%s\t%s\t%s\t%d\t%s\t%s\t%s\t%s" % (r["N"], r["case"], r["tile"], r["T"], r["status"], res["chi"],
                                                              res["M_alpha"], res["M_beta"], res["parity_ok"], verdict))
        print("# contradictions with verified tilings:", bad)
        return
    a, b, c, A, B, C = (int(x) for x in sys.argv[1:7])
    analyse(a, b, c, A, B, C, verbose=True)


if __name__ == "__main__":
    main()
