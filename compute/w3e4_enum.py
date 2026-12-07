#!/usr/bin/env python3
"""w3e4_enum.py -- independent enumeration of the candidate instances (tile, T) for N <= NMAX and
comparison with the list of compute/a2_candidates.py (F-120).  Wave 3, agent E4.  Standard
library only; written without using a2_candidates.py (its output file is read for comparison).

Method (geometry first, formulas second):
  1. Tiles.  The four families of integer tiles of the case list F-110 are generated from their
     defining side relation by brute force over two sides:
        120: c^2 = a^2 + ab + b^2      60: c^2 = x^2 - xy + y^2 (x != y)
        G1 : 3 alpha + 2 beta = pi     G2a: gamma = 2 alpha
     For 120, 60 and G2a the relation is quadratic in the sides and is tested directly; for G1 the
     parametrisation (ef, f^2 - e^2, f^2) is used and every tile is then tested exactly
     (e^{i(3 alpha + 2 beta)} = -1 in Q(sqrt(-D))); `--selftest` compares it with a brute-force
     search over all integer triangles with sides <= 130.
  2. Targets.  For every tile and every row (a triple of angles p*alpha + q*beta + r*gamma, the
     thirteen rows B1-E4 of F-110), the triangle T0 with these angles and coprime integer sides
     is computed from the sines; the instances are T = lam*T0 with lam a positive integer and
     N = area(T)/area(tile) an integer <= NMAX.  This is the ELEMENTARY list: it uses only the
     shape of T, integrality of the sides of T, and the area.
  3. Published row forms.  Three rows have infinitely many elementary instances for a given N
     (equilateral T, theta, G2a); there, and in row alpha, the literature restricts lam further.
     Flag `form` says whether the instance has the published form used by F-120:
        E120/E60: side = m*a*b      theta: lam = t*b      alpha: lam = g*b      G2a: any t
     For the infinite rows the tiles are generated only as far as the published form needs.
  4. Filters (necessary conditions beyond the row form), each re-implemented here from its
     statement; column `fail` lists the ones an instance fails.

Output: out/w3e4_enum_instances.tsv (one line per instance with N <= NMAX), and with --compare
out/w3e4_enum_compare.txt (instance-by-instance comparison with out/a2_instances_B2000.json).
"""
import argparse, json, os, sys
from math import gcd, isqrt
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))


def heron(t):
    x, y, z = t
    return (x + y + z) * (-x + y + z) * (x - y + z) * (x + y - z)


def sqsplit(h):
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


class Tile:
    def __init__(self, a, b, c):
        self.sides = (a, b, c)
        self.s, self.D = sqsplit(heron((a, b, c)))
        self.u = []
        for i in range(3):
            o, p, q = self.sides[i], self.sides[(i + 1) % 3], self.sides[(i + 2) % 3]
            self.u.append((Fr(p * p + q * q - o * o, 2 * p * q), Fr(self.s, 2 * p * q)))

    def mul(self, z, w):
        return (z[0] * w[0] - self.D * z[1] * w[1], z[0] * w[1] + z[1] * w[0])

    def angle(self, pqr):
        """(e^{i phi}, number of half turns) for phi = p alpha + q beta + r gamma, exactly"""
        z, half = (Fr(1), Fr(0)), 0
        for j in range(3):
            for _ in range(pqr[j]):
                z = self.mul(z, self.u[j])
                if z[1] < 0 or (z[1] == 0 and z[0] < 0):
                    half += 1
                    z = (-z[0], -z[1])
        return z, half


def target0(tile, shape):
    """coprime integer sides of the triangle with angles shape[i] (side i opposite angle i);
    None if the angles are not in (0, pi) or do not add up to pi"""
    zs, tot = [], (Fr(1), Fr(0))
    for pqr in shape:
        z, half = tile.angle(pqr)
        if half != 0 or z[1] <= 0:
            return None
        zs.append(z)
        tot = tile.mul(tot, z)
    if tot != (Fr(-1), Fr(0)):
        return None
    ys = [z[1] for z in zs]                       # sines / sqrt(D)
    den = 1
    for y in ys:
        den = den * y.denominator // gcd(den, y.denominator)
    v = [int(y * den) for y in ys]
    g = gcd(gcd(v[0], v[1]), v[2])
    return tuple(x // g for x in v)


def in_semigroup(x, gens, cache={}):
    key = (x, gens)
    if key in cache:
        return cache[key]
    a, b, c = gens
    ok = False
    r = 0
    while r * c <= x and not ok:
        y, q = x - r * c, 0
        while q * b <= y:
            if (y - q * b) % a == 0:
                ok = True
                break
            q += 1
        r += 1
    cache[key] = ok
    return ok


def twoc(L, t):
    """Beeson-Rosu 'two c edges': L is a tile side, or L - 2c is in the semigroup of the sides"""
    return L in t or (L >= 2 * t[2] and in_semigroup(L - 2 * t[2], t))


# ---------------------------------------------------------------- tiles -------------------------
def tiles_120(maxsum):
    out = []
    for a in range(1, maxsum):
        for b in range(a + 1, maxsum - a + 1):
            if gcd(a, b) == 1:
                c2 = a * a + a * b + b * b
                c = isqrt(c2)
                if c * c == c2:
                    out.append((a, b, c))
    return out


def tiles_60(maxprod):
    out = []
    for x in range(1, isqrt(maxprod) + 2):
        y = x + 1
        while x * y <= maxprod:
            if gcd(x, y) == 1:
                c2 = x * x - x * y + y * y
                c = isqrt(c2)
                if c * c == c2:
                    out.append((x, y, c))
            y += 1
    return out


def tiles_g1(fmax, bmax):
    out = []
    for f in range(2, fmax + 1):
        for e in range(1, f):
            if gcd(e, f) == 1 and f * f - e * e <= bmax:
                t = (e * f, f * f - e * e, f * f)
                T = Tile(*t)
                z = (Fr(1), Fr(0))
                for j in (0, 0, 0, 1, 1):
                    z = T.mul(z, T.u[j])
                assert z == (Fr(-1), Fr(0)), t           # 3 alpha + 2 beta = pi (mod 2 pi); it is < 3 pi
                out.append(t + (e, f))
    return out


def tiles_g2a(bmax):
    """gamma = 2 alpha  <=>  c^2 = a (a + b); primitive; found from a = k^2 g... by brute force
    over (a, b) would be too slow for large a, so: c^2 = a(a+b) with gcd(a,b,c) = 1 forces
    a = k^2, a + b = m^2, c = km (a and a+b are coprime: a common prime would divide c and b).
    The brute-force comparison for small sides is in --selftest."""
    out = []
    m = 2
    while 2 * m - 1 <= bmax:
        for k in range(m - 1, 0, -1):
            b = m * m - k * k
            if b > bmax:
                break
            if gcd(k, m) == 1 and m < 2 * k:
                out.append((k * k, b, k * m, k, m))
        m += 1
    return out


def selftest(L=130):
    found = {"g1": set(), "g2a": set(), "120": set(), "60": set()}
    import math
    for a in range(1, L + 1):
        for b in range(1, L + 1):
            for c in range(max(a, b), L + 1):
                if c >= a + b or gcd(gcd(a, b), c) != 1:
                    continue
                A = math.acos((b * b + c * c - a * a) / (2 * b * c))
                B = math.acos((a * a + c * c - b * b) / (2 * a * c))
                G = math.pi - A - B
                if abs(3 * A + 2 * B - math.pi) < 1e-9:
                    T = Tile(a, b, c)
                    z = (Fr(1), Fr(0))
                    for j in (0, 0, 0, 1, 1):
                        z = T.mul(z, T.u[j])
                    if z == (Fr(-1), Fr(0)):
                        found["g1"].add((a, b, c))
                if c * c == a * (a + b):
                    found["g2a"].add((a, b, c))
                if a < b and c * c == a * a + a * b + b * b:
                    found["120"].add((a, b, c))
                if a < b and c * c == a * a - a * b + b * b:
                    found["60"].add((a, b, c))
    # the largest side of a G1 tile is c = f^2 or a = ef > c is impossible (e < f); of a G2a tile it is km
    mine = {
        "g1": set(t[:3] for t in tiles_g1(isqrt(L), 10 ** 9) if max(t[:3]) <= L),
        "g2a": set(t[:3] for t in tiles_g2a(L * L) if max(t[:3]) <= L),
        "120": set(t for t in tiles_120(2 * L) if t[2] <= L),
        "60": set(t for t in tiles_60(L * L) if max(t) <= L),
    }
    # a G1 tile has c the longest side; a 60-degree tile has c in the middle, so sort for comparison
    f60 = set()
    for a in range(1, L + 1):
        for b in range(a + 1, L + 1):
            c2 = a * a - a * b + b * b
            c = isqrt(c2)
            if c * c == c2 and gcd(a, b) == 1:
                f60.add((a, b, c))
    found["60"] = f60
    # the brute force above only finds G2a and G1 tiles whose third listed side is the longest
    g2 = set()
    for a in range(1, L + 1):
        for b in range(1, L + 1):
            c2 = a * (a + b)
            c = isqrt(c2)
            if c * c == c2 and c <= L and gcd(gcd(a, b), c) == 1 and c < a + b and a < b + c and b < a + c:
                g2.add((a, b, c))
    found["g2a"] = g2
    okf = True
    for (a, b, c, e, f) in tiles_g1(24, 10 ** 9):
        T = Tile(a, b, c)
        for case, want in (("W", 2 * f * f - e * e), ("Tbeta", 3 * f * f - e * e), ("P", (2 * f * f - e * e) * (3 * f * f - e * e)),
                           ("theta", Fr(1, b)), ("alpha", Fr(2 * f * f - e * e, b))):
            t0 = target0(T, ROWS_G1[case])
            s0, D0 = sqsplit(heron(t0))
            okf = okf and D0 == T.D and Fr(s0, T.s) == want
    print("selftest closed forms area(T0)/area(tile) = Q, P, QP, 1/b, Q/b for rows W, Tbeta, P, theta, alpha, all tiles with f <= 24: %s" % okf)
    for k in found:
        print("selftest %-4s brute force %4d tiles, generator %4d, equal: %s" % (k, len(found[k]), len(mine[k]), found[k] == mine[k]))
    return okf and all(found[k] == mine[k] for k in found)


# ---------------------------------------------------------------- rows --------------------------
A_, B_, G_ = (1, 0, 0), (0, 1, 0), (0, 0, 1)


def add(*v):
    return tuple(sum(x) for x in zip(*v))


def mulv(n, v):
    return tuple(n * x for x in v)


ROWS_120 = {       # for the ordered pair (a, b); the swapped pair is generated separately
    "ISO120": (A_, A_, add(A_, mulv(3, B_))),
    "F1": (A_, add(A_, B_), add(A_, mulv(2, B_))),
    "F3": (A_, mulv(2, A_), mulv(3, B_)),
    "F4": (A_, mulv(2, B_), add(mulv(2, A_), B_)),
}
ROWS_G1 = {
    "W": (mulv(2, A_), B_, add(A_, B_)),
    "Tbeta": (B_, B_, mulv(3, A_)),
    "P": (mulv(2, A_), A_, mulv(2, B_)),
    "theta": (add(A_, B_), add(A_, B_), A_),
    "alpha": (A_, A_, add(A_, mulv(2, B_))),
}


G2A_BMAX = 1999      # as in the a2 run that is compared (B = 2000); only b < N can pass the filters


def gen(NMAX):
    """list of dicts: N, case, tile (as F-120 lists it), T (sorted), lam, form, fail"""
    out = []

    def emit(case, tile, shape, lam_ok=None, extra=None, lam_max=None):
        """all instances lam*T0 with integer N <= NMAX"""
        T = Tile(*tile)
        t0 = target0(T, shape)
        if t0 is None:
            raise AssertionError(("shape not realised", case, tile, shape))
        s0, D0 = sqsplit(heron(t0))
        assert D0 == T.D
        rho = Fr(s0, T.s)                          # area(T0)/area(tile)
        lam = 1
        while lam * lam * rho <= NMAX:
            N = lam * lam * rho
            if N.denominator == 1:
                N = int(N)
                Ts = tuple(lam * x for x in t0)
                assert heron(Ts) == N * N * heron(tile)
                d = dict(N=N, case=case, tile=tile, T=Ts, lam=lam, t0=t0, shape=shape,
                         semi=all(in_semigroup(x, tuple(tile)) for x in Ts))
                if extra:
                    extra(d)
                out.append(d)
            lam += 1

    # ---- 120-degree tiles ----
    for (a0, b0, c) in tiles_120(NMAX):
        # equilateral: side X, N = X^2/(ab); published form X = m*a*b (so only tiles with ab <= NMAX)
        def ex(d, a=a0, b=b0):
            d["form"] = d["T"][0] % (a * b) == 0
            d["m"] = d["T"][0] // (a * b) if d["form"] else None
        emit("E120", (a0, b0, c), (add(A_, B_),) * 3, extra=ex)
        emit("F2", (a0, b0, c), (mulv(2, A_), mulv(2, B_), add(A_, B_)))
        for (a, b) in ((a0, b0), (b0, a0)):
            for case, shape in ROWS_120.items():
                emit(case, (a, b, c), shape)
    # ---- 60-degree tiles (gamma = pi/3 between the sides x, y) ----
    for (x, y, c) in tiles_60(NMAX * NMAX // 4):
        def ex(d, x=x, y=y):
            d["form"] = d["T"][0] % (x * y) == 0
            d["m"] = d["T"][0] // (x * y) if d["form"] else None
        emit("E60", (x, y, c), (G_, G_, G_), extra=ex)
    # ---- Group 1 ----
    for (a, b, c, e, f) in tiles_g1(NMAX, NMAX):
        for case, shape in ROWS_G1.items():
            if case == "theta":
                # elementary: T = lam (f, f, e), N = lam^2 / b: infinitely many tiles per N.
                # published form (Bonfioli, quoted in Beeson 1206.2229v6): lam = t*b, N = t^2 b
                def ex(d, b=b, sg=e + f):
                    d["form"] = d["lam"] % b == 0
                    d["t"] = d["lam"] // b if d["form"] else None
                    d["col"] = d["lam"] % sg == 0        # Beeson's coloring equation, see below
                emit(case, (a, b, c), shape, extra=ex)
            elif case == "alpha":
                def ex(d, b=b):
                    d["form"] = d["lam"] % b == 0
                    d["g"] = d["lam"] // b if d["form"] else None
                emit(case, (a, b, c), shape, extra=ex)
            else:
                if 2 * f * f - e * e > NMAX and case in ("W", "P"):
                    continue
                if 3 * f * f - e * e > NMAX and case == "Tbeta":
                    continue
                emit(case, (a, b, c), shape)
    # ---- theta, tiles with b > NMAX or f > NMAX ----
    # Beeson 1206.2229v6, theorem "Necessary condition" for base angles alpha+beta (label
    # theorem:isosceles1): N / M^2 = (1+s)/(1-s), s = e/f, M the (integer) coloring number, and the
    # scale is M(1+s).  With T = lam (f, f, e) and N = lam^2 / b this says lam = M (f+e), i.e.
    # N (f-e) = M^2 (f+e).  As gcd(f-e, f+e) <= 2 this forces (f+e) | 2N: finitely many tiles.
    # The instances are written down directly from T = M (f+e) (f, f, e) and verified exactly
    # (area by Heron, apex angle by its cosine); they are never of Bonfioli's form lam = t b.
    for sg in range(3, 2 * NMAX + 1):
        for e in range(1, (sg + 1) // 2):
            f = sg - e
            if f <= e or gcd(e, f) != 1:
                continue
            dd = f - e
            b = dd * sg
            if b <= NMAX and f <= NMAX:
                continue                              # already in the list above
            tile = (e * f, b, f * f)
            M = 1
            while M * M * sg <= NMAX * dd:
                if (M * M * sg) % dd == 0:
                    N = M * M * sg // dd
                    lam = M * sg
                    Ts = (lam * f, lam * f, lam * e)
                    assert heron(Ts) == N * N * heron(tile)
                    # apex angle of T (opposite lam e) = alpha (opposite a = ef); base angles then (pi-alpha)/2 = alpha+beta
                    assert Fr(2 * f * f - e * e, 2 * f * f) == Fr(b * b + f ** 4 - (e * f) ** 2, 2 * b * f * f)
                    assert lam % b != 0
                    out.append(dict(N=N, case="theta", tile=tile, T=Ts, lam=lam, t0=(f, f, e), shape=ROWS_G1["theta"],
                                    semi=None, form=False, col=True, t=None))
                M += 1
    # ---- gamma = 2 alpha ----
    for (a, b, c, k, m) in tiles_g2a(G2A_BMAX):
        emit("G2a", (a, b, c), (A_, A_, add(A_, B_)))
    for d in out:
        d.setdefault("form", True)
        d.setdefault("col", "")
    return out


# ---------------------------------------------------------------- filters -----------------------
def filters(d):
    """names of the necessary conditions (beyond the row form) that the instance fails"""
    fail = []
    case, tile, T, N, lam = d["case"], d["tile"], d["T"], d["N"], d["lam"]
    a, b, c = tile
    if not d["form"]:
        fail.append("row-form")
    if case in ("E120", "ISO120", "F1", "F2", "F3", "F4", "W", "Tbeta", "theta", "alpha") and d["semi"] is not None:
        if not all(twoc(x, tile) for x in set(T)):
            fail.append("two-c")
    if case == "E60" and N == 24:
        fail.append("no24")
    if case == "ISO120":
        # Bonfioli admissibility as quoted by Beeson-Rosu: with b = d e^2, lam = d e w:
        # e | w (c - a - b) and w (c - a - b)/e = N (mod 2)
        s, dd = 1, b
        p = 2
        while p * p <= dd:
            while dd % (p * p) == 0:
                dd //= p * p
                s *= p
            p += 1
        w = Fr(lam, dd * s)
        q = w * (c - a - b) / s
        if w.denominator != 1 or q.denominator != 1 or (q - N) % 2 != 0:
            fail.append("bonfioli-admissible")
    if case == "F1":
        Ma, Mb = Fr(lam * (2 * a + b - c), c + a - b), Fr(lam * (2 * a + b + c), c + b - a)
        if Ma.denominator != 1 or Mb.denominator != 1 or (Ma - N) % 2 or (Mb - N) % 2:
            fail.append("bonfioli-M")
    if case in ("W", "Tbeta"):
        if lam < 2:
            fail.append("M>=2")
    if case == "theta" and d["form"]:
        f = isqrt(c)
        e = a // f
        t = lam // b
        if not (t * e >= 2 * f and (e != 1 or t >= 2 * f) and (e != f - 1 or t >= f + 2)):
            fail.append("theta-bonfioli-inequalities")
    if case == "G2a":
        k = isqrt(a)
        m = c // k
        t = T[0] // k
        if N < 45:
            fail.append("N>=45")
        if not (t - b - m >= 0 and in_semigroup(t - b - m, tuple(sorted((k, m, b))))):
            fail.append("beeson-t=pk+qb+rm")
    return fail


# published exclusions of single instances that F-120 hard-codes into necA (search results quoted
# in the arXiv papers): (case, e, f, M or g) for Group 1
HARD = {("W", (6, 5, 9), 2): "TT3 table (56)", ("W", (3, 8, 9), 2): "TT3 table (68)", ("W", (12, 7, 16), 2): "TT3 table (92)",
        ("Tbeta", (3, 8, 9), 2): "TT3 table (104)", ("Tbeta", (6, 5, 9), 2): "TT3 table (92)",
        ("Tbeta", (4, 15, 16), 2): "TT3 table (188)", ("Tbeta", (12, 7, 16), 2): "TT3 table (156)",
        ("alpha", (2, 3, 4), 3): "TT3 (21)", ("alpha", (6, 5, 9), 5): "TT3 (70)", ("alpha", (12, 7, 16), 7): "TT3 (161)"}


def classical(N):
    r = isqrt(N)
    for x in range(0, r + 1):
        y2 = N - x * x
        y = isqrt(y2)
        if y * y == y2:
            return True
    for k in (3, 6):
        if N % k == 0 and isqrt(N // k) ** 2 == N // k:
            return True
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nmax", type=int, default=300)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--compare", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        ok = selftest()
        print("selftest", "passed" if ok else "FAILED")
    inst = gen(a.nmax)
    for d in inst:
        d["fail"] = filters(d)
        h = HARD.get((d["case"], d["tile"], d["lam"]))
        if h:
            d["fail"].append("published-search:" + h)
    out = os.path.join(HERE, "out", "w3e4_enum_instances.tsv")
    with open(out, "w") as f:
        f.write("N\tclassical\tcase\ttile\tT\tlam\tT0\trow form\tsides of T in semigroup of tile sides\tfails\ttheta: coloring equation\n")
        for d in sorted(inst, key=lambda d: (d["N"], d["case"], d["tile"], d["T"])):
            f.write("%d\t%d\t%s\t%s\t%s\t%d\t%s\t%d\t%s\t%s\t%s\n" % (
                d["N"], classical(d["N"]), d["case"], ",".join(map(str, d["tile"])), ",".join(map(str, d["T"])),
                d["lam"], ",".join(map(str, d["t0"])), d["form"], "" if d["semi"] is None else int(d["semi"]), ";".join(d["fail"]),
                "" if d["col"] == "" else int(d["col"])))
    print("instances with N <= %d: %d (non-classical N: %d)" % (a.nmax, len(inst), sum(1 for d in inst if not classical(d["N"]))))
    if not a.compare:
        return
    a2 = [i for i in json.load(open(os.path.join(HERE, "out", "a2_instances_B2000.json"))) if i["N"] <= a.nmax]
    key = lambda case, tile, T: (case, tuple(tile), tuple(sorted(T)))
    mine = {}
    for d in inst:
        mine.setdefault(key(d["case"], d["tile"], d["T"]), d)
    theirs = {key(i["case"], i["tile"], i["T"]): i for i in a2}
    L = []
    L.append("my elementary list: %d instances; in the published row form: %d; a2 list (N <= %d): %d" % (
        len(mine), sum(1 for d in mine.values() if d["form"]), a.nmax, len(theirs)))
    only_a2 = sorted(k for k in theirs if k not in mine)
    only_me_form = sorted(k for k in mine if k not in theirs and mine[k]["form"])
    only_me_noform = sorted(k for k in mine if k not in theirs and not mine[k]["form"])
    L.append("in a2, not in mine: %d" % len(only_a2))
    for k in only_a2:
        L.append("   a2 only: N=%d %s" % (theirs[k]["N"], k))
    L.append("in mine (published row form), not in a2: %d" % len(only_me_form))
    for k in only_me_form:
        L.append("   mine only: N=%d %s fails=%s" % (mine[k]["N"], k, mine[k]["fail"]))
    L.append("in mine, not of the published row form (elementary only), not in a2: %d" % len(only_me_noform))
    by = {}
    for k in only_me_noform:
        by.setdefault(k[0], []).append(mine[k])
    for c in sorted(by):
        L.append("   %s: %d instances, %d with non-classical N; N values: %s" % (
            c, len(by[c]), sum(1 for d in by[c] if not classical(d["N"])),
            sorted(set(d["N"] for d in by[c] if not classical(d["N"])))))
    # flags
    dis = []
    cnt = {}
    for k in sorted(theirs):
        if k not in mine:
            continue
        d, i = mine[k], theirs[k]
        myA = not d["fail"]
        if myA != i["necA"]:
            dis.append((k, d["fail"], i["necA"], i.get("note", "")))
        if not i["necA"] and not classical(d["N"]):
            for fl in d["fail"] or ["(none)"]:
                cnt[(k[0], fl.split(":")[0])] = cnt.get((k[0], fl.split(":")[0]), 0) + 1
    L.append("instances where my filters and a2's necA flag disagree: %d" % len(dis))
    for x in dis:
        L.append("   flag differs: %s my fails=%s a2 necA=%s note=%s" % x)
    L.append("non-classical N <= %d, instances with necA = 0, by (row, failed condition) [an instance can fail several]:" % a.nmax)
    for kk in sorted(cnt):
        L.append("   %-7s %-32s %d" % (kk[0], kk[1], cnt[kk]))
    txt = "\n".join(L)
    open(os.path.join(HERE, "out", "w3e4_enum_compare.txt"), "w").write(txt + "\n")
    print(txt)


if __name__ == "__main__":
    main()
