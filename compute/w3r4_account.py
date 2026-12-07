#!/usr/bin/env python3
"""w3r4_account.py -- INDEPENDENT accounting of the F-520/F-521 refutation of 284 (referee block
540-549).  Imports nothing from the workspace.

1. Builds every configuration of F-520 (all of them, canonical or not) by its own enumeration
   (positions of the a's, then of the b's; no skeleton/composition construction, no mirror
   reduction) and, from the TEXT of F-520 (statement + steps 1, 4, 6, 7), the case of each
   configuration: fixed tiles F (exact, in Q(sqrt(-D)), converted to the integer file convention
   (x + y sqrt(-D))/S) and the base breakpoints W.
2. Sanity of every case: all fixed tiles congruent to t, inside T0, pairwise interior-disjoint, and
   every fixed tile edge lying on the base is a segment of W (so the case is not vacuous and is
   self-consistent).
3. Compares with the case files on disk (compute/out/w3x4_cases/<inst>/<name>.txt): same T0, same
   F as a set of vertex sets, same W.
4. Reads checker results from TSV files written by compute/w3r4_rerun.py (provided checker) and/or
   compute/w3r4_icheck_run.py (independent checker).  A certificate counts only if the line is an
   acceptance AND the case-file SHA-256 printed in the line equals the SHA-256 of the file on disk
   (recomputed here).  Nogood certificates: case files with no prescribed side.  Direct
   certificates: case files with the base prescribed.
5. A configuration C (with fixed set F_C and partition W_C) is REFUTED if
     (b) some certified nogood S has S <= F_C or sigma(S) <= F_C (sigma = reflection of T0 in its
         axis; sigma maps tilings of T0 to tilings of T0, so sigma(S) is a nogood), or
     (a) some certified direct case (F', W') has W' = W_C and F' <= F_C, or sigma(W') = W_C and
         sigma(F') <= F_C.
   Every configuration not refuted is printed.

    python3 -I compute/w3r4_account.py M K J --tsv FILE [--tsv FILE ...] [--out FILE]
"""
import sys, os, re, hashlib, itertools, argparse
from fractions import Fraction as Fr
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def sqf(n):
    q, d, f = 1, 1, 2
    while f * f <= n:
        e = 0
        while n % f == 0:
            n //= f
            e += 1
        q *= f ** (e // 2)
        if e % 2:
            d *= f
        f += 1
    return q, d * n


class Geo:
    def __init__(self, m, k, j):
        self.m, self.k, self.j = m, k, j
        a, b, c = m * k, k * k - m * m, k * k
        self.L = {"a": a, "b": b, "c": c}
        h16 = (a + b + c) * (a + b - c) * (a - b + c) * (-a + b + c)
        self.q, self.D = sqf(h16)
        D, q = self.D, self.q
        # e^{i angle opposite x}: (cos, sin/sqrt(D)) with sin = q sqrt(D) / (2 * product of the adjacent sides)
        def unit(o, p, r):
            return (Fr(p * p + r * r - o * o, 2 * p * r), Fr(q, 2 * p * r))
        self.al = unit(a, b, c)
        self.be = unit(b, a, c)
        self.ga = unit(c, a, b)
        # 3 alpha + 2 beta = pi and gamma = 2 alpha + beta (row B), checked exactly
        z = self.mul(self.mul(self.mul(self.al, self.al), self.al), self.mul(self.be, self.be))
        assert z == (Fr(-1), Fr(0)), "3alpha+2beta != pi"
        assert self.mul(self.mul(self.al, self.al), self.be) == self.ga, "gamma != 2alpha+beta"
        self.base = j * m * (b + 2 * c)
        self.leg = j * k * c
        self.P0 = (Fr(0), Fr(0))
        self.P1 = (Fr(self.base), Fr(0))
        self.P2 = self.sm(self.leg, self.be)            # base angle beta at P0
        assert self.n2(self.sub(self.P2, self.P1)) == self.leg ** 2
        self.d2 = sorted(x * x for x in (a, b, c))

    def mul(self, x, y):
        return (x[0] * y[0] - self.D * x[1] * y[1], x[0] * y[1] + x[1] * y[0])

    @staticmethod
    def conj(x):
        return (x[0], -x[1])

    @staticmethod
    def add(x, y):
        return (x[0] + y[0], x[1] + y[1])

    @staticmethod
    def sub(x, y):
        return (x[0] - y[0], x[1] - y[1])

    @staticmethod
    def sm(t, x):
        return (t * x[0], t * x[1])

    def n2(self, x):
        return x[0] * x[0] + self.D * x[1] * x[1]

    @staticmethod
    def cr(x, y):
        return x[0] * y[1] - x[1] * y[0]

    def ori(self, o, p, r):
        return self.cr(self.sub(p, o), self.sub(r, o))

    def congruent(self, V):
        return sorted(self.n2(self.sub(V[i], V[(i + 1) % 3])) for i in range(3)) == self.d2

    def rot(self, name):
        return {"alpha": self.al, "beta": self.be, "gamma": self.ga}[name]

    # a tile lying above the base on segment [x0, x0 + L(e)] with angle `west` at its west end
    def base_tile(self, x0, etype, west):
        opp = {"alpha": "a", "beta": "b", "gamma": "c"}[west]
        assert opp != etype
        other = [t for t in "abc" if t != etype and t != opp][0]
        A = (Fr(x0), Fr(0))
        B = (Fr(x0 + self.L[etype]), Fr(0))
        V = self.add(A, self.sm(self.L[other], self.rot(west)))
        T = (A, B, V)
        assert self.congruent(T)
        return T

    def block(self, X, east, s, r):
        """T(s, r) rooted at X; I = +1 (east) or -1 (west); J = I e^{+i alpha} resp. I e^{-i alpha}"""
        I = (Fr(1), Fr(0)) if east else (Fr(-1), Fr(0))
        J = self.mul(I, self.al if east else self.conj(self.al))
        b, c = self.L["b"], self.L["c"]
        x = lambda u, v: self.add(X, self.add(self.sm(u * c, I), self.sm(v * b, J)))
        out = []
        for jj in range(r):
            for ii in range(s):
                if ii + jj <= s - 1:
                    out.append((x(ii, jj), x(ii + 1, jj), x(ii, jj + 1)))
                if ii + jj <= s - 2:
                    out.append((x(ii + 1, jj), x(ii, jj + 1), x(ii + 1, jj + 1)))
        for T in out:
            assert self.congruent(T)
        return out

    def bceil(self, X, east, which):
        """tile north of l_1 with a corner at x(0,1) = X + b J, its b-edge on l_1 from x(0,1) in the run
        direction I, angle alpha ('a') or gamma ('g') at x(0,1)"""
        I = (Fr(1), Fr(0)) if east else (Fr(-1), Fr(0))
        J = self.mul(I, self.al if east else self.conj(self.al))
        P = self.add(X, self.sm(self.L["b"], J))
        Qp = self.add(P, self.sm(self.L["b"], I))
        th = self.al if which == "a" else self.ga
        other = self.L["c"] if which == "a" else self.L["a"]        # sides at alpha: b, c; at gamma: a, b
        V = self.add(P, self.sm(other, self.mul(I, th if east else self.conj(th))))
        T = (P, Qp, V)
        assert self.congruent(T) and V[1] > P[1] and P[1] == Qp[1] > 0
        return T


def configurations(G):
    """all (word, iL, h, opt) of the statement of F-520, by direct enumeration"""
    m, k, j = G.m, G.k, G.j
    out = []
    xi = 0
    while xi * m <= 2 * j * m - k:                       # 0 <= xi <= 2j - k/m
        na, nb, nc = xi * k, j * m, (2 * j - xi) * m
        n = na + nb + nc
        for apos in itertools.combinations(range(n), na):
            rest = [i for i in range(n) if i not in set(apos)]
            for bsel in itertools.combinations(range(len(rest)), nb):
                w = ["c"] * n
                for i in apos:
                    w[i] = "a"
                for i in bsel:
                    w[rest[i]] = "b"
                if w[0] == "b" or w[-1] == "b":
                    continue
                # maximal c-blocks
                blocks = []
                i = 0
                while i < n:
                    if w[i] == "c":
                        i0 = i
                        while i < n and w[i] == "c":
                            i += 1
                        blocks.append((i0, i - i0))
                    else:
                        i += 1
                big = [bl for bl in blocks if bl[1] >= k]
                if len(big) != 1:
                    continue
                iL, h = big[0]
                at0, at1 = iL == 0, iL + h == n
                if h == k:
                    opts = [o for o, bad in (("RW", at0), ("RE", at1)) if not bad]
                elif h == k + 1:
                    opts = [o for o, bad in (("A0", at0), ("B0a", at0), ("B0g", at0), ("C0", False),
                                             ("A1", at1), ("B1a", at1), ("B1g", at1), ("C1", False)) if not bad]
                else:
                    opts = ["free"]
                for o in opts:
                    out.append(("".join(w), iL, h, o))
        xi += 1
    return out


MIR = {"RW": "RE", "RE": "RW", "A0": "A1", "A1": "A0", "B0a": "B1a", "B1a": "B0a", "B0g": "B1g", "B1g": "B0g",
       "C0": "C1", "C1": "C0", "free": "free"}


def mirror_cfg(cfg):
    w, iL, h, o = cfg
    return (w[::-1], len(w) - iL - h, h, MIR[o])


def case_of(G, cfg):
    """fixed tiles (as exact triples) and breakpoints, from the text of F-520"""
    w, iL, h, o = cfg
    n = len(w)
    br = [0]
    for ch in w:
        br.append(br[-1] + G.L[ch])
    assert br[-1] == G.base
    F = []
    for i, ch in enumerate(w):
        x0 = br[i]
        if i == 0 and ch in "ac":
            F.append(G.base_tile(x0, ch, "beta"))                       # step 1: beta at P0
        elif i == n - 1 and ch in "ac":
            # beta at P1: the west end shows the other angle at the ends of this edge
            F.append(G.base_tile(x0, ch, "gamma" if ch == "a" else "alpha"))
        elif ch in "ab":
            if i < iL:                                                 # step 4: gamma at the east end
                F.append(G.base_tile(x0, ch, "beta" if ch == "a" else "alpha"))
            else:                                                      # east of L: gamma at the west end
                assert i >= iL + h
                F.append(G.base_tile(x0, ch, "gamma"))
    k = G.k
    X = lambda t: (Fr(br[t]), Fr(0))
    if o in ("RW", "A0"):
        F += G.block(X(iL), True, k, k)
    elif o in ("RE", "A1"):
        F += G.block(X(iL + h), False, k, k)
    elif o in ("B0a", "B0g"):
        F += G.block(X(iL), True, k + 1, 1) + [G.bceil(X(iL), True, o[-1])]
    elif o in ("B1a", "B1g"):
        F += G.block(X(iL + h), False, k + 1, 1) + [G.bceil(X(iL + h), False, o[-1])]
    elif o == "C0":
        F += [G.base_tile(br[iL], "c", "beta")] + G.block(X(iL + 1), True, k, k)
    elif o == "C1":
        F += [G.base_tile(br[iL + h - 1], "c", "alpha")] + G.block(X(iL + h - 1), False, k, k)
    else:
        assert o == "free"
    return F, br


def to_int(G, S, V):
    out = []
    for p in V:
        x, y = p[0] * S, p[1] * S
        assert x.denominator == 1 and y.denominator == 1, "off the grid"
        out.append((int(x), int(y)))
    return frozenset(out)


def sigma_pt(G, S, p):
    return (G.base * S - p[0], p[1])


def consistent(G, S, Fint, br):
    """inside T0, pairwise interior-disjoint, base edges are W segments; exact integers"""
    T = [(0, 0), (G.base * S, 0), (int(G.P2[0] * S), int(G.P2[1] * S))]
    assert G.P2[0] * S == T[2][0] and G.P2[1] * S == T[2][1]
    def ori(o, p, r):
        return (p[0] - o[0]) * (r[1] - o[1]) - (p[1] - o[1]) * (r[0] - o[0])
    tris = []
    for V in Fint:
        V = list(V)
        if ori(*V) < 0:
            V = [V[0], V[2], V[1]]
        for q in V:
            if any(ori(T[i], T[(i + 1) % 3], q) < 0 for i in range(3)):
                return "outside T0"
        tris.append(V)
    for i in range(len(tris)):
        for jj in range(i + 1, len(tris)):
            X, Y = tris[i], tris[jj]
            sep = False
            for P, R in ((X, Y), (Y, X)):
                for t in range(3):
                    if all(ori(P[t], P[(t + 1) % 3], R[u]) <= 0 for u in range(3)):
                        sep = True
            if not sep:
                return "overlap"
    segs = set(frozenset(((br[i] * S, 0), (br[i + 1] * S, 0))) for i in range(len(br) - 1))
    for V in tris:
        for t in range(3):
            p, q = V[t], V[(t + 1) % 3]
            if p[1] == 0 and q[1] == 0 and frozenset((p, q)) not in segs:
                return "base edge not a W segment"
    return None


def read_case(path):
    raw = open(path, "rb").read()
    L = [l.split() for l in raw.decode().split("\n") if l.strip()]
    assert L[0] == ["CASE", "w3x4-case-v1"]
    nf = int(L[7][1])
    F = frozenset(frozenset([(int(r[0]), int(r[1])), (int(r[2]), int(r[3])), (int(r[4]), int(r[5]))]) for r in L[8:8 + nf])
    assert len(F) == nf
    nw = int(L[8 + nf][1])
    W = {}
    for r in L[9 + nf:9 + nf + nw]:
        nb = int(r[1])
        W[int(r[0])] = tuple((int(r[2 + 2 * t]), int(r[3 + 2 * t])) for t in range(nb))
    frame = dict(name=L[1][1], tile=tuple(map(int, L[2][1:])), tri=tuple(map(int, L[3][1:])), D=int(L[4][1]), S=int(L[5][1]),
                 T0=tuple(map(int, L[6][1:])))
    return frame, F, W, hashlib.sha256(raw).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("m", type=int)
    ap.add_argument("k", type=int)
    ap.add_argument("j", type=int)
    ap.add_argument("--tsv", action="append", default=[])
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    G = Geo(a.m, a.k, a.j)
    inst = "B_%d_%d_%d" % (a.m, a.k, a.j)
    lines = []
    def say(*x):
        s = " ".join(str(y) for y in x)
        print(s, flush=True)
        lines.append(s)
    tile = (G.L["a"], G.L["b"], G.L["c"])
    tri = (G.leg, G.leg, G.base)
    say("instance %s: tile %s, T %s, D %d" % (inst, tile, tri, G.D))
    # ---- certified results
    certified_ng, certified_direct, used_lines = [], [], 0
    seen_files = set()
    S = None
    rej = Counter()
    for tp in a.tsv:
        for l in open(tp):
            c = l.rstrip("\n").split("\t")
            cert, casef, rc, out = c[0], c[1], c[3], c[5]
            acc = rc == "0" and (out.startswith("VALID: tile (%d, %d, %d), T (%d, %d, %d)" % (tile + tri)) or
                                 out.startswith("IVALID: tile %s T %s" % (tile, tri)))
            if not acc:
                rej[os.path.basename(tp)] += 1
                continue
            m_ = re.search(r"case[_ ]sha256 ([0-9a-f]{64})", out)
            frame, F, W, sha = read_case(os.path.join(ROOT, casef))
            if not m_ or m_.group(1) != sha:
                rej["sha mismatch"] += 1
                continue
            if frame["tile"] != tile or frame["tri"] != tri or frame["D"] != G.D:
                rej["frame mismatch"] += 1
                continue
            if S is None:
                S = frame["S"]
            assert frame["S"] == S
            T0 = (0, 0, G.base * S, 0, G.P2[0] * S, G.P2[1] * S)
            if frame["T0"] != T0:
                rej["T0 is not the F-520 placement"] += 1
                continue
            used_lines += 1
            key = (casef, tp)
            if not W:
                certified_ng.append((F, casef))
            else:
                assert list(W) == [0]
                certified_direct.append((F, W[0], casef))
    say("accepted lines used: %d (nogood %d, direct %d); not used: %s" % (used_lines, len(certified_ng), len(certified_direct), dict(rej)))
    ng_sets = {}
    for F, cf in certified_ng:
        ng_sets.setdefault(F, cf)
    say("distinct certified nogood sets: %d (sizes %s)" % (len(ng_sets), dict(Counter(len(x) for x in ng_sets))))
    sig = lambda P: (G.base * S - P[0], P[1])
    sigset = lambda F: frozenset(frozenset(sig(p) for p in V) for V in F)
    ng_list = [(F, cf) for F, cf in ng_sets.items()] + [(sigset(F), "sigma(" + cf + ")") for F, cf in ng_sets.items()]
    direct = {}
    for F, W, cf in certified_direct:
        direct.setdefault(W, []).append((F, cf))
        Wm = tuple(sorted(sig(p) for p in W))
        direct.setdefault(Wm, []).append((sigset(F), "sigma(" + cf + ")"))
    # ---- configurations
    cfgs = configurations(G)
    cset = set(cfgs)
    assert len(cset) == len(cfgs)
    assert all(mirror_cfg(c) in cset for c in cfgs)
    canon = [c for c in cfgs if c <= mirror_cfg(c)]
    say("configurations: %d (canonical under the mirror: %d)" % (len(cfgs), len(canon)))
    say("by (a-count, h, option): %s" % sorted(Counter((c[0].count("a"), c[2], c[3]) for c in canon).items()))
    cdir = os.path.join(HERE, "out", "w3x4_cases", inst)
    ondisk = {f[:-4] for f in os.listdir(cdir)} if os.path.isdir(cdir) else set()
    stats = Counter()
    notcov, inconsistent, diskdiff = [], [], []
    for cfg in cfgs:
        Fex, br = case_of(G, cfg)
        Fint = frozenset(to_int(G, S, V) for V in Fex)
        Wint = tuple((x * S, 0) for x in br)
        why = consistent(G, S, Fint, br)
        if why:
            inconsistent.append((cfg, why))
        name = "%s_L%d-%d_%s" % cfg
        # mirror equivariance of the construction (own construction)
        Fm, brm = case_of(G, mirror_cfg(cfg))
        if frozenset(to_int(G, S, V) for V in Fm) != sigset(Fint) or tuple(sorted((x * S, 0) for x in brm)) != tuple(sorted(sig(p) for p in Wint)):
            stats["mirror equivariance FAILS"] += 1
        if name in ondisk:
            frame, Fd, Wd, _ = read_case(os.path.join(cdir, name + ".txt"))
            stats["compared with a case file on disk"] += 1
            if Fd != Fint or Wd.get(0) != Wint or len(Wd) != 1:
                diskdiff.append(name)
        hit = None
        for (F, cf) in direct.get(Wint, ()):
            if F <= Fint:
                hit = ("direct", cf)
                break
        if hit is None:
            for (F, cf) in ng_list:
                if F <= Fint:
                    hit = ("nogood", cf)
                    break
        if hit is None:
            notcov.append(name)
        else:
            stats["refuted: " + hit[0] + (" (mirror)" if hit[1].startswith("sigma") else "")] += 1
            if cfg in canon:
                stats["canonical refuted: " + hit[0]] += 1
    for k_, v_ in sorted(stats.items()):
        say("  %s: %d" % (k_, v_))
    say("inconsistent (vacuous or self-contradictory) cases: %d %s" % (len(inconsistent), inconsistent[:5]))
    say("case files on disk that differ from this construction: %d %s" % (len(diskdiff), diskdiff[:10]))
    say("configurations NOT refuted: %d" % len(notcov))
    for nm in notcov[:100]:
        say("  NOT REFUTED:", nm)
    if a.out:
        with open(a.out, "w") as f:
            f.write("\n".join(lines) + "\n")
    return 0 if not notcov else 1


if __name__ == "__main__":
    sys.exit(main())
