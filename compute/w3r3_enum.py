#!/usr/bin/env python3
"""w3r3_enum.py -- referee (block 530-539, prefix w3r3): independent enumeration of the
configurations of the thin-range case split of F-520, and coverage test against the cases
built by compute/w3x4_cases.py.

Own code.  Shares nothing with compute/w3x4_*.py except in --compare, where w3x4_cases is
imported as a black box (thin_configs, canonical_list, case_of) to obtain the cases to compare
against.  Standard library only, exact arithmetic (Fractions).

Geometry.  Row B: tile (a,b,c) = (mk, k^2-m^2, k^2), angles alpha, beta, gamma opposite a, b, c,
3 alpha + 2 beta = pi, gamma = 2 alpha + beta, sin(alpha/2) = m/(2k).  4k^2 - m^2 = q^2 D with D
squarefree.  A point is a pair (u, v) of Fractions meaning u + v*sqrt(-D).  Then
  e^{i alpha} = ((2k^2-m^2)/(2k^2), m q/(2k^2)),
  e^{i beta}  = (3s - 4s^3, q (k^2-m^2)/(2k^3)),  s = m/(2k),
  e^{i gamma} = e^{i alpha}^2 e^{i beta}.
B_j: P0 = (0,0), P1 = (base,0), apex = leg*e^{i beta}; base = jm(b+2c), leg = jkc.

What is enumerated (derived from the lemmas as I re-derived them, see the referee report F-530):
  R1  (F-301 step 2) the tile at a base corner shows beta there; its edge on the base is its
      a- or c-edge.  So first and last letter in {a, c}; an a there has gamma at its inner end.
  R2  every a/b edge of the base has its tile's gamma at exactly one end; no gamma at P0, P1;
      no two gammas at one point (2 gamma > pi).
  R3  (Beeson-Rosu longrun, Cases 1-3, as used in F-481 (B)(ii)) every maximal c-run stopped at
      both ends has length >= k (and at least one exists).  A run end is stopped iff it is P0/P1
      or the adjacent base edge has gamma there.
  For each (word, orientation) passing R1-R3 the doubly stopped run L = X_0..X_h is recorded, and
  the end-tile angles e0 (T_1 at X_0) and e1 (T_h at X_h) in {alpha, beta} (beta at P0 / P1).
  R4  h = k: (alpha, beta) -> T(k,k) rooted at X_0 (east); (beta, alpha) -> rooted at X_h (west);
      (alpha, alpha) impossible (T(k,k) at X_0 contains T_k with beta at X_k);
      (beta, beta) impossible (Case 3 + rootedblock).
  R5  h = k+1: e0 = alpha -> {T(k,k)@X_0} or {T(k+1,1)@X_0 + ceiling tile, alpha or gamma at x(0,1)};
      e1 = alpha -> the mirror at X_h; both alpha -> one choice at each end (union);
      (beta, beta) -> T(k,k)@X_1 east or T(k,k)@X_k west.
  R6  h >= k+2: nothing beyond the end tiles.
  The FORCED set of a configuration: corner tiles, every a/b tile (orientation as enumerated),
  T_1 and T_h with the enumerated end angles, the option tiles.  W = breakpoints of the word.

Usage:
  python3 -I w3r3_enum.py M K J [--compare] [--dump FILE]
--compare: for every configuration of mine, look for a canonical case of w3x4_cases (or its
mirror image) with the same base partition whose fixed tiles are a subset of my forced set.
"""
import sys, os, itertools, json
from fractions import Fraction as Fr
from math import isqrt
from collections import Counter, defaultdict

ALPHA, BETA, GAMMA = 'alpha', 'beta', 'gamma'
OPP = {ALPHA: 'a', BETA: 'b', GAMMA: 'c'}


def squarefree_split(n):
    q, D = 1, 1
    p = 2
    while p * p <= n:
        while n % (p * p) == 0:
            n //= p * p
            q *= p
        if n % p == 0:
            D *= p
            n //= p
        p += 1
    D *= n
    return q, D


class Geo:
    def __init__(self, m, k, j):
        self.m, self.k, self.j = m, k, j
        self.a, self.b, self.c = m * k, k * k - m * m, k * k
        self.len = {'a': self.a, 'b': self.b, 'c': self.c}
        q, D = squarefree_split(4 * k * k - m * m)
        assert q * q * D == 4 * k * k - m * m
        self.q, self.D = q, D
        s = Fr(m, 2 * k)
        self.ea = (Fr(2 * k * k - m * m, 2 * k * k), Fr(m * q, 2 * k * k))
        self.eb = (3 * s - 4 * s ** 3, Fr(q * (k * k - m * m), 2 * k ** 3))
        self.eg = self.mul(self.mul(self.ea, self.ea), self.eb)
        self.e = {ALPHA: self.ea, BETA: self.eb, GAMMA: self.eg}
        for name, z in self.e.items():
            assert self.n2(z) == 1, name
        self.base = j * m * (self.b + 2 * self.c)
        self.leg = j * k * self.c
        self.P0 = (Fr(0), Fr(0))
        self.P1 = (Fr(self.base), Fr(0))
        self.P2 = self.smul(self.leg, self.eb)
        assert self.n2(self.sub(self.P2, self.P1)) == self.leg ** 2
        assert self.P2[1] > 0
        self.N = j * j * (3 * k * k - m * m)
        self.sq = sorted([self.a ** 2, self.b ** 2, self.c ** 2])

    # complex arithmetic on (u, v) = u + v sqrt(-D)
    def mul(self, x, y):
        return (x[0] * y[0] - self.D * x[1] * y[1], x[0] * y[1] + x[1] * y[0])

    def conj(self, x):
        return (x[0], -x[1])

    @staticmethod
    def add(x, y):
        return (x[0] + y[0], x[1] + y[1])

    @staticmethod
    def sub(x, y):
        return (x[0] - y[0], x[1] - y[1])

    @staticmethod
    def smul(t, x):
        return (t * x[0], t * x[1])

    def n2(self, x):
        return x[0] ** 2 + self.D * x[1] ** 2

    def tile(self, P, Q, R):
        """check congruence to the tile and return a canonical key (frozenset of points)"""
        s = sorted([self.n2(self.sub(P, Q)), self.n2(self.sub(Q, R)), self.n2(self.sub(R, P))])
        assert s == self.sq, (P, Q, R, s)
        cr = (Q[0] - P[0]) * (R[1] - P[1]) - (Q[1] - P[1]) * (R[0] - P[0])
        assert cr != 0
        return frozenset([P, Q, R])

    def rot_up(self, I, theta):
        """unit vector I (= +-1) rotated by angle theta towards the north (upper half plane)"""
        e = self.e[theta]
        if I == 1:
            return e
        return self.smul(-1, self.conj(e))

    def on_base(self, x0, et, west_angle):
        """tile above the base lying on [x0, x0 + len(et)] with angle west_angle at x0"""
        assert et != OPP[west_angle], (et, west_angle)
        other = ({'a', 'b', 'c'} - {et, OPP[west_angle]}).pop()
        X0 = (Fr(x0), Fr(0))
        X1 = (Fr(x0 + self.len[et]), Fr(0))
        R = self.add(X0, self.smul(self.len[other], self.e[west_angle]))
        assert R[1] > 0
        return self.tile(X0, X1, R)

    def xpt(self, X, I, u, v):
        J = self.rot_up(I, ALPHA)
        return self.add(self.add(X, (Fr(u * self.c * I), Fr(0))), self.smul(v * self.b, J))

    def block(self, X, I, s, r):
        """T(s, r) of Beeson-Rosu rooted at X, I = +1 (east) or -1 (west)"""
        out = set()
        for jj in range(r):
            for ii in range(s):
                if ii + jj <= s - 1:
                    out.add(self.tile(self.xpt(X, I, ii, jj), self.xpt(X, I, ii + 1, jj),
                                      self.xpt(X, I, ii, jj + 1)))
                if ii + jj <= s - 2:
                    out.add(self.tile(self.xpt(X, I, ii + 1, jj), self.xpt(X, I, ii, jj + 1),
                                      self.xpt(X, I, ii + 1, jj + 1)))
        assert len(out) == sum(s - jj for jj in range(r)) + sum(max(0, s - 1 - jj) for jj in range(r))
        return out

    def ceiling(self, X, I, theta):
        """tile north of l_1 with its b-edge on l_1 from x(0,1) in direction I, angle theta there"""
        x01 = self.xpt(X, I, 0, 1)
        y = self.add(x01, (Fr(self.b * I), Fr(0)))
        other = 'c' if theta == ALPHA else 'a'
        R = self.add(x01, self.smul(self.len[other], self.rot_up(I, theta)))
        assert R[1] > x01[1]
        return self.tile(x01, y, R)

    def mirror_pt(self, P):
        return (self.base - P[0], P[1])

    def mirror_tile(self, T):
        return frozenset(self.mirror_pt(P) for P in T)


def multiset_words(counts):
    """all words with the given letter counts (dict letter -> count)"""
    letters = sorted(counts)
    n = sum(counts.values())
    cur = []
    cnt = dict(counts)

    def rec():
        if len(cur) == n:
            yield ''.join(cur)
            return
        for L in letters:
            if cnt[L]:
                cnt[L] -= 1
                cur.append(L)
                yield from rec()
                cur.pop()
                cnt[L] += 1
    yield from rec()


def orientations(word):
    """all gamma-orientations of the a/b edges ('E' gamma at east end, 'W' at west end) with no
    gamma at P0/P1 and no two gammas at one point; c positions get None"""
    n = len(word)
    out = []
    cur = []

    def rec(i):
        if i == n:
            out.append(tuple(cur))
            return
        if word[i] == 'c':
            cur.append(None)
            rec(i + 1)
            cur.pop()
            return
        for o in ('E', 'W'):
            if o == 'W' and i == 0:
                continue                      # gamma at P0
            if o == 'E' and i == n - 1:
                continue                      # gamma at P1
            if o == 'W' and i > 0 and cur[i - 1] == 'E':
                continue                      # two gammas at the point between i-1 and i
            cur.append(o)
            rec(i + 1)
            cur.pop()
    rec(0)
    return out


def runs_of(word):
    out, i, n = [], 0, len(word)
    while i < n:
        if word[i] == 'c':
            s = i
            while i < n and word[i] == 'c':
                i += 1
            out.append((s, i - s))
        else:
            i += 1
    return out


def stopped(word, ori, s, h):
    n = len(word)
    w = (s == 0) or (ori[s - 1] == 'E')
    e = (s + h == n) or (ori[s + h] == 'W')
    return w, e


def letter_counts(G):
    sols = []
    for p in range(G.base // G.a + 1):
        for q in range((G.base - p * G.a) // G.b + 1):
            rest = G.base - p * G.a - q * G.b
            if rest % G.c == 0:
                sols.append((p, q, rest // G.c))
    return sols


def enumerate_configs(G, stats):
    """yield (key, W, forced) for every configuration; key describes it"""
    k = G.k
    for (p, q, r) in letter_counts(G):
        stats['letter-count classes'] += 1
        if r < k:
            # a doubly stopped run exists (pigeonhole) and has length >= k by R3: impossible
            stats['classes with r < k (no word)'] += 1
            continue
        stats['classes with r >= k'] += 1
        stats['class (%d,%d,%d)' % (p, q, r)] += 1
        for word in multiset_words({'a': p, 'b': q, 'c': r}):
            stats['words'] += 1
            if word[0] == 'b' or word[-1] == 'b':
                continue                                            # R1
            rs = runs_of(word)
            for ori in orientations(word):
                dbl = [(s, h) for (s, h) in rs if stopped(word, ori, s, h) == (True, True)]
                assert dbl, "pigeonhole"
                if any(h < k for (s, h) in dbl):
                    continue                                        # R3
                stats['valid (word, orientation)'] += 1
                if len(dbl) != 1:
                    stats['MORE THAN ONE doubly stopped run'] += 1
                    continue
                sL, h = dbl[0]
                # check (A): gamma pointing to L
                okA = all((ori[i] == 'E') if i < sL else (ori[i] == 'W')
                          for i in range(len(word)) if word[i] != 'c')
                if not okA:
                    stats['ORIENTATION NOT POINTING TO L (contradicts F-481 (A))'] += 1
                yield from configs_for(G, word, ori, sL, h, stats)


def configs_for(G, word, ori, sL, h, stats):
    k = G.k
    br = [0]
    for L in word:
        br.append(br[-1] + G.len[L])
    W = tuple(Fr(x) for x in br)
    n = len(word)
    base_tiles = set()
    # corners (R1)
    if word[0] == 'a':
        base_tiles.add(G.on_base(0, 'a', BETA))
    else:
        base_tiles.add(G.on_base(0, 'c', BETA))
    if word[-1] == 'a':
        base_tiles.add(G.on_base(br[-2], 'a', GAMMA))
    else:
        base_tiles.add(G.on_base(br[-2], 'c', ALPHA))
    # a/b tiles
    for i, L in enumerate(word):
        if L == 'c':
            continue
        if ori[i] == 'E':
            west = BETA if L == 'a' else ALPHA
        else:
            west = GAMMA
        base_tiles.add(G.on_base(br[i], L, west))
    X0, Xh = br[sL], br[sL + h]
    X0p, Xhp = (Fr(X0), Fr(0)), (Fr(Xh), Fr(0))
    e0s = [BETA] if sL == 0 else [ALPHA, BETA]
    e1s = [BETA] if sL + h == n else [ALPHA, BETA]
    for e0 in e0s:
        for e1 in e1s:
            T1 = G.on_base(X0, 'c', e0)
            Th = G.on_base(Xh - G.c, 'c', BETA if e1 == ALPHA else ALPHA)
            ends = {T1, Th}
            opts = []
            if h == k:
                if e0 == ALPHA and e1 == BETA:
                    opts.append(('RW', G.block(X0p, 1, k, k)))
                elif e0 == BETA and e1 == ALPHA:
                    opts.append(('RE', G.block(Xhp, -1, k, k)))
                elif e0 == ALPHA and e1 == ALPHA:
                    blk = G.block(X0p, 1, k, k)
                    assert G.on_base(Xh - G.c, 'c', ALPHA) in blk   # T_k shows beta at X_k
                    stats['h=k (alpha,alpha): excluded'] += 1
                    continue
                else:
                    stats['h=k (beta,beta): excluded'] += 1
                    continue
            elif h == k + 1:
                if e0 == BETA and e1 == BETA:
                    opts.append(('C0', G.block((Fr(X0 + G.c), Fr(0)), 1, k, k)))
                    opts.append(('C1', G.block((Fr(Xh - G.c), Fr(0)), -1, k, k)))
                else:
                    side0 = [None]
                    side1 = [None]
                    if e0 == ALPHA:
                        side0 = [('A0', G.block(X0p, 1, k, k)),
                                 ('B0a', G.block(X0p, 1, k + 1, 1) | {G.ceiling(X0p, 1, ALPHA)}),
                                 ('B0g', G.block(X0p, 1, k + 1, 1) | {G.ceiling(X0p, 1, GAMMA)})]
                    if e1 == ALPHA:
                        side1 = [('A1', G.block(Xhp, -1, k, k)),
                                 ('B1a', G.block(Xhp, -1, k + 1, 1) | {G.ceiling(Xhp, -1, ALPHA)}),
                                 ('B1g', G.block(Xhp, -1, k + 1, 1) | {G.ceiling(Xhp, -1, GAMMA)})]
                    for s0 in side0:
                        for s1 in side1:
                            name = '+'.join(x[0] for x in (s0, s1) if x)
                            tl = set()
                            for x in (s0, s1):
                                if x:
                                    tl |= x[1]
                            opts.append((name, tl))
            else:
                opts.append(('free', set()))
            for (oname, otiles) in opts:
                forced = frozenset(base_tiles | ends | otiles)
                key = (word, ''.join(o or '.' for o in ori), sL, h, e0[0] + e1[0], oname)
                stats['configurations'] += 1
                stats['configs h-k=%d option %s' % (h - k, oname)] += 1
                yield key, W, forced


def their_cases(m, k, j):
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, here)
    import w3x4_cases as C
    import w3x4_lib as XL
    G2 = XL.RowB(m, k, j)
    allc = C.thin_configs(m, k, j)
    keep = C.canonical_list(allc)
    out = []
    for cfg in keep:
        cs = C.case_of(G2, cfg)
        assert set(cs.sides) == {0}, ("W on a side other than the base", cfg, cs.sides)
        Wc = tuple(Fr(x) for x in cs.sides[0])
        Fc = frozenset(frozenset((Fr(P[0]), Fr(P[1])) for P in V) for V in cs.fixed)
        out.append((cfg, Wc, Fc))
    return G2, allc, keep, out


def main():
    m, k, j = (int(x) for x in sys.argv[1:4])
    G = Geo(m, k, j)
    stats = Counter()
    print("(m,k,j) = (%d,%d,%d)  tile (%d,%d,%d)  B_j = (%d,%d,%d)  N = %d  D = %d" %
          (m, k, j, G.a, G.b, G.c, G.leg, G.leg, G.base, G.N, G.D))
    print("thin range jm < k <= 2jm: %s;  F-481 title range jm < k <= 2jm - m: %s" %
          (j * m < k <= 2 * j * m, j * m < k <= 2 * j * m - m))
    mine = list(enumerate_configs(G, stats))
    for key in sorted(stats):
        print("  %-60s %d" % (key, stats[key]))
    # canonical count of my (word, L) skeleta for comparison with F-520's table
    skel = set((key[0], key[2], key[3]) for key, W, F in mine)
    print("  distinct (word, L) of mine: %d" % len(skel))
    if '--compare' in sys.argv:
        G2, allc, keep, cases = their_cases(m, k, j)
        assert G2.D == G.D and tuple(G2.P[0]) == G.P0 and tuple(G2.P[1]) == G.P1 and \
            (Fr(G2.P[2][0]), Fr(G2.P[2][1])) == G.P2, "placement differs"
        print("w3x4_cases: %d configurations, %d canonical" % (len(allc), len(keep)))
        # word/L skeleta of theirs vs mine
        their_skel = set((c[0], c[1], c[2]) for c in allc)
        print("  (word, L) skeleta: theirs %d, mine %d, equal: %s" %
              (len(their_skel), len(skel), their_skel == skel))
        if their_skel != skel:
            print("  in mine not theirs:", sorted(skel - their_skel)[:20])
            print("  in theirs not mine:", sorted(their_skel - skel)[:20])
        byW = defaultdict(list)
        for cfg, Wc, Fc in cases:
            byW[Wc].append((cfg, Fc))
        uncovered = []
        used = Counter()
        how = Counter()
        for key, W, forced in mine:
            hit = None
            for cfg, Fc in byW.get(W, []):
                if Fc <= forced:
                    hit = (cfg, 'direct')
                    break
            if hit is None:
                Wm = tuple(sorted(G.base - x for x in W))
                fm = frozenset(G.mirror_tile(T) for T in forced)
                for cfg, Fc in byW.get(Wm, []):
                    if Fc <= fm:
                        hit = (cfg, 'mirror')
                        break
            if hit is None:
                uncovered.append(key)
            else:
                used[hit[0]] += 1
                how[hit[1]] += 1
        print("coverage: %d configurations of mine, covered %d (direct %d, mirror %d), UNCOVERED %d" %
              (len(mine), len(mine) - len(uncovered), how['direct'], how['mirror'], len(uncovered)))
        for u in uncovered[:50]:
            print("  UNCOVERED", u)
        print("  canonical cases of w3x4_cases used as a cover: %d of %d" % (len(used), len(keep)))
        # reverse: every case's F is contained in the forced set of some configuration of mine
        # (if not, the case asserts a tile no lemma forces -- not a soundness issue for the
        # coverage, but worth knowing)
        allF = defaultdict(list)
        for key, W, forced in mine:
            allF[W].append(forced)
        notmine = 0
        for cfg, Wc, Fc in cases:
            if not any(Fc <= f for f in allF.get(Wc, [])):
                notmine += 1
                if notmine <= 10:
                    print("  case not contained in any forced set of mine:", cfg)
        print("  cases whose F is contained in some forced set of mine: %d of %d" %
              (len(cases) - notmine, len(cases)))
    if '--dump' in sys.argv:
        path = sys.argv[sys.argv.index('--dump') + 1]
        with open(path, 'w') as f:
            for key, W, forced in mine:
                f.write(json.dumps({"key": list(key), "W": [str(x) for x in W],
                                    "F": sorted([sorted([[str(P[0]), str(P[1])] for P in T])
                                                 for T in forced])}) + "\n")


if __name__ == '__main__':
    main()
