#!/usr/bin/env python3
"""w3x4_cases.py -- the case split of findings/F-520 for B_j in the thin range jm < k <= 2jm
(agent block 520-529, prefix w3x4).  Every rule used here is a numbered step of the proof in
F-520 (comments "[Sn]").  Exact arithmetic only.

A CONFIGURATION is (word, iL, h, opt):
  word  the sequence of edge types (a/b/c) on the base, west (P0) to east (P1);
  iL,h  the position and length of the doubly stopped c-run L (word[iL:iL+h] = 'c'*h);
  opt   the option for L:  h == k   : 'RW' T(k,k) rooted at X_0 running east, 'RE' rooted at X_h
                                       running west                                     [S6]
                           h == k+1 : 'A0','A1' T(k,k) at X_0 / X_h; 'B0a','B0g','B1a','B1g' the
                                       b-ceiling at X_0 / X_h with the b-tile showing alpha /
                                       gamma at x(0,1); 'C0' T(k,k) at X_1 east with T_1 showing
                                       beta at X_0; 'C1' mirror                          [S7]
                           h >= k+2 : 'free'
The CASE of a configuration: fixed tiles F = the two corner tiles [S1], every a- and b-tile of
the base with its gamma towards L [S4], the tiles of the option; and the base partition W.

    python3 w3x4_cases.py M K J [--list]      prints the counts (and the list)
"""
import sys, os, itertools
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w3x4_lib as X

MIRROR_OPT = {'RW': 'RE', 'RE': 'RW', 'A0': 'A1', 'A1': 'A0', 'B0a': 'B1a', 'B1a': 'B0a', 'B0g': 'B1g',
              'B1g': 'B0g', 'C0': 'C1', 'C1': 'C0', 'free': 'free'}


def thin_configs(m, k, j):
    """all configurations allowed by steps S1-S7 (no mirror reduction)"""
    assert j * m < k <= 2 * j * m, "not in the thin range"
    out = []
    xi = 0
    while xi * m <= 2 * j * m - k:                       # [S2] 0 <= xi <= 2j - k/m
        p, q, r = xi * k, j * m, (2 * j - xi) * m
        assert r >= k
        n_ab = p + q
        for apos in itertools.combinations(range(n_ab), p):  # skeleton of a/b letters
            skel = ['a' if i in apos else 'b' for i in range(n_ab)]
            # c-run lengths in the n_ab+1 gaps; exactly one gap with >= k c's (L) [S3]
            for gl in range(n_ab + 1):
                for h in range(k, r + 1):
                    rest = r - h                          # < k automatically
                    others = [g for g in range(n_ab + 1) if g != gl]
                    for comp in compositions(rest, len(others)):
                        runs = [0] * (n_ab + 1)
                        runs[gl] = h
                        for g, x in zip(others, comp):
                            runs[g] = x
                        word = []
                        iL = None
                        for g in range(n_ab + 1):
                            if g == gl:
                                iL = len(word)
                            word.extend('c' * runs[g])
                            if g < n_ab:
                                word.append(skel[g])
                        # [S1] a corner tile lays its a- or c-edge on the base: no b at either end
                        if word[0] == 'b' or word[-1] == 'b':
                            continue
                        for opt in l_options(word, iL, h, k):
                            out.append((''.join(word), iL, h, opt))
        xi += 1
    return out


def compositions(n, parts):
    """weak compositions of n into `parts` parts"""
    if parts == 0:
        if n == 0:
            yield ()
        return
    if parts == 1:
        yield (n,)
        return
    for x in range(n + 1):
        for rest in compositions(n - x, parts - 1):
            yield (x,) + rest


def l_options(word, iL, h, k):
    at_w = (iL == 0)                 # X_0 is the west corner of T
    at_e = (iL + h == len(word))     # X_h is the east corner
    if h == k:                       # [S6]
        o = []
        if not at_w:
            o.append('RW')           # T_1 shows alpha at X_0; impossible at a corner [S1]
        if not at_e:
            o.append('RE')
        return o
    if h == k + 1:                   # [S7]
        o = []
        if not at_w:
            o += ['A0', 'B0a', 'B0g']
        if not at_e:
            o += ['A1', 'B1a', 'B1g']
        o += ['C0', 'C1']
        return o
    return ['free']


def mirror(cfg):
    word, iL, h, opt = cfg
    n = len(word)
    return (word[::-1], n - iL - h, h, MIRROR_OPT[opt])


def canonical_list(cfgs):
    """keep one configuration of every mirror pair; verify completeness"""
    S = set(cfgs)
    for c in cfgs:
        assert mirror(c) in S, "configuration list not closed under the mirror: %r" % (c,)
        assert mirror(mirror(c)) == c
    keep = sorted(c for c in S if c <= mirror(c))
    cover = set(keep) | set(mirror(c) for c in keep)
    assert cover == S, "mirror reduction lost a configuration"
    return keep


def case_of(G, cfg, name=None):
    """the case (fixed tiles + base partition) of a configuration; returns X.Case"""
    word, iL, h, opt = cfg
    k = G.k
    n = len(word)
    wl = []
    for i, e in enumerate(word):
        if e == 'c':
            if i == 0:
                wl.append(('c', 'beta'))          # [S1] beta at the west corner
            elif i == n - 1:
                wl.append(('c', 'alpha'))         # [S1] beta at the east corner
            else:
                wl.append(('c', None))            # free (orientation not fixed)
        else:
            west_of_L = i < iL
            # [S4] gamma towards L: west of L gamma at the east end, east of L at the west end
            if e == 'b':
                wl.append(('b', 'alpha' if west_of_L else 'gamma'))
            else:
                wl.append(('a', 'beta' if west_of_L else 'gamma'))
    # breakpoints
    br = [F(0)]
    for (e, _) in wl:
        br.append(br[-1] + G.len[e])
    assert br[-1] == G.base_len
    fixed = []
    for i, (e, ang) in enumerate(wl):
        if ang is not None:
            fixed.append(G.edge_tile(0, br[i], e, ang))
    fixed += option_tiles(G, br, iL, h, opt)
    nm = name or cfg_name(cfg)
    return X.Case(G, nm, fixed, {0: br}, note=repr(cfg))


def option_tiles(G, br, iL, h, opt):
    """the tiles that option opt of L = [br[iL], br[iL+h]] puts into the case  [S6], [S7]"""
    k = G.k
    X0, Xh = br[iL], br[iL + h]
    E, Wd = (F(1), F(0)), (F(-1), F(0))
    pt = lambda t: G.point_on_side(0, t)
    if opt == 'RW' or opt == 'A0':
        return G.block(pt(X0), E, True, k, k)
    if opt == 'RE' or opt == 'A1':
        return G.block(pt(Xh), Wd, False, k, k)
    if opt in ('B0a', 'B0g'):
        return G.block(pt(X0), E, True, k + 1, 1) + [bceil_tile(G, pt(X0), E, True, opt[-1])]
    if opt in ('B1a', 'B1g'):
        return G.block(pt(Xh), Wd, False, k + 1, 1) + [bceil_tile(G, pt(Xh), Wd, False, opt[-1])]
    if opt == 'C0':
        return [G.edge_tile(0, br[iL], 'c', 'beta')] + G.block(pt(br[iL + 1]), E, True, k, k)
    if opt == 'C1':
        return [G.edge_tile(0, br[iL + h - 1], 'c', 'alpha')] + G.block(pt(br[iL + h - 1]), Wd, False, k, k)
    assert opt == 'free'
    return []


def bceil_tile(G, U, I, left, which):
    """the tile north of l_1 with a corner at x(0,1) and its b-edge on l_1 running from x(0,1)
    in the run direction; 'a': alpha at x(0,1), 'g': gamma at x(0,1)"""
    P = G.x_point(U, I, left, 0, 1)
    Q = G.add(P, G.smul(G.len['b'], I))
    rot = G.e['alpha'] if which == 'a' else G.e['gamma']
    if not left:
        rot = G.conj(rot)
    other = G.len['c'] if which == 'a' else G.len['a']   # edges at alpha: b, c; at gamma: a, b
    V = G.add(P, G.smul(other, G.mul(I, rot)))
    T = G.ccw((P, Q, V))
    G.check_tile(T)
    return T


def selftest(G, cfgs):
    """exact geometric checks of the option tiles that the data test cannot reach (B*, C*): for
    every configuration with such an option, independently of option_tiles' internals:
      C0/C1: the end tile lays c on the end segment of L with beta at the end of L (edges a, c
             there); the T(k,k) part has k^2 tiles, its root tile lays c on the next segment with
             alpha at the root (edges b, c there) and lies on the interior side of the base;
      B*:    the T(k+1,1) part has 2k+1 tiles on the k+1 segments of L; the b-ceiling tile has a
             vertex at x(0,1) = X + b*J, an edge of length b from x(0,1) in the run direction
             (on the line l_1 parallel to the base), its third vertex strictly on the far side of
             l_1 from the base, and at x(0,1) the angle alpha (edges b, c) or gamma (edges a, b)
             as the option says.  Every tile is congruent to t (check_tile).
    Returns the number of configurations checked; raises AssertionError on a failure."""
    n = 0
    L2 = {G.len[e] ** 2: e for e in "abc"}
    def edge_types_at(V, P):
        i = V.index(P)
        return frozenset(L2[G.norm2(G.sub(V[(i + d) % 3], P))] for d in (1, 2))
    for cfg in cfgs:
        word, iL, h, opt = cfg
        if opt[0] not in "BC":
            continue
        br = [F(0)]
        for e in word:
            br.append(br[-1] + G.len[e])
        tl = option_tiles(G, br, iL, h, opt)
        for V in tl:
            G.check_tile(V)
            assert all(q[1] >= 0 for q in V)
        pt = lambda t: G.point_on_side(0, t)
        k = G.k
        if opt[0] == "C":
            east = opt == "C0"
            end_seg = (br[iL], br[iL + 1]) if east else (br[iL + h - 1], br[iL + h])
            Xend = pt(br[iL]) if east else pt(br[iL + h])
            root = pt(br[iL + 1]) if east else pt(br[iL + h - 1])
            nxt = pt(br[iL + 2]) if east else pt(br[iL + h - 2])
            T1 = [V for V in tl if pt(end_seg[0]) in V and pt(end_seg[1]) in V]
            assert len(T1) == 1 and edge_types_at(list(T1[0]), Xend) == frozenset("ac")
            R = [V for V in tl if root in V and nxt in V]
            assert len(R) == 1 and edge_types_at(list(R[0]), root) == frozenset("bc")
            assert len(tl) == 1 + k * k
        else:
            west = opt[1] == "0"
            X0 = pt(br[iL]) if west else pt(br[iL + h])
            I = (F(1), F(0)) if west else (F(-1), F(0))
            assert len(tl) == (2 * k + 1) + 1
            P = G.x_point(X0, I, west, 0, 1)
            Q = G.add(P, G.smul(G.len["b"], I))
            Bc = [V for V in tl if P in V and Q in V]
            assert len(Bc) == 1
            V = list(Bc[0])
            third = [q for q in V if q != P and q != Q][0]
            assert third[1] > P[1] and P[1] == Q[1] > 0
            want = frozenset("bc") if opt[-1] == "a" else frozenset("ab")
            assert edge_types_at(V, P) == want
        n += 1
    return n


def cfg_name(cfg):
    word, iL, h, opt = cfg
    return "%s_L%d-%d_%s" % (word, iL, h, opt)


def main():
    m, k, j = (int(x) for x in sys.argv[1:4])
    allc = thin_configs(m, k, j)
    keep = canonical_list(allc)
    G = X.RowB(m, k, j)
    from collections import Counter
    cnt = Counter((c[0].count('a'), c[2], c[3]) for c in keep)
    print("(m,k,j) = (%d,%d,%d), N = %d: %d configurations, %d up to the mirror" % (m, k, j, G.N, len(allc), len(keep)))
    for key in sorted(cnt):
        print("  a-edges %d  h %d  option %-5s : %d" % (key + (cnt[key],)))
    if "--selftest" in sys.argv:
        print("selftest of the B*/C* option tiles: %d configurations checked, all passed" % selftest(G, allc))
    if "--list" in sys.argv:
        for c in keep:
            cs = case_of(G, c)
            print(cfg_name(c), len(cs.fixed), X.tiles_consistent(G, cs.fixed))


if __name__ == "__main__":
    main()
