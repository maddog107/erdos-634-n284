#!/usr/bin/env python3
"""w3x4_cover.py -- exact cover check for the F-520 case split (agent block 520-529).

    python3 -I w3x4_cover.py M K J LOG.jsonl [LOG.jsonl ...] [--list]

1. Regenerates the case list of B_j with compute/w3x4_cases.py (the implementation of the proof
   of F-520) and the text of every case file (compute/w3x4_lib.Case.case_text).  Checks mirror
   equivariance: for EVERY configuration (canonical or not) the reflection of its case (fixed
   tiles and base breakpoints) is exactly the case of the mirrored configuration.  Re-enumerates
   the configurations by brute force over ALL words with the letter counts of step 2 (no
   skeleton/composition construction) and compares with the generator's list.
2. Reads checker results from the JSON logs (lines with fields "check" and "accepted", written by
   w3x4_run.py or by w3x4_sweep.py certify): only lines whose "check" text is a VALID line of
   compute/w3x4_certcheck.py for THIS instance (tile and T as printed) are used.  For each such line
   the case file named in the line (field "case_file", or the case directory + case name) is read,
   its SHA-256 recomputed and compared with the "case sha256" printed in the VALID line.
3. A case C is COVERED if
     (a) a VALID line was printed for C's own case text (same SHA-256), or
     (b) a VALID line was printed for a NOGOOD case file N (no prescribed side) with the same
         TILE, TRI, D, S, T0 as C and every fixed tile of N among the fixed tiles of C
         (exact comparison of the six integer coordinates, vertex order ignored).
     (c) [vacuous] the fixed tiles of C cannot lie in one tiling of T0 at all: one of them has a
         vertex strictly outside T0, or two of them have intersecting interiors (exact test here).
   (b) is sound: the VALID line for N says that no tiling of T0 contains the tiles of N; a tiling
   in case C contains the tiles of C, hence those of N.  (c) is elementary.
Prints the number of cases, the number covered by (a) and by (b), and every case NOT covered.
Exit status 0 iff every case is covered.
"""
import sys, os, json, hashlib, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)


def parse_case(text):
    L = [l.split() for l in text.split("\n") if l.strip()]
    assert L[0] == ["CASE", "w3x4-case-v1"]
    frame = tuple(tuple(x) for x in L[2:7])          # TILE TRI D S T0 lines
    nf = int(L[7][1])
    fixed = frozenset(tuple(sorted(((int(v[0]), int(v[1])), (int(v[2]), int(v[3])), (int(v[4]), int(v[5])))))
                      for v in L[8:8 + nf])
    nw = int(L[8 + nf][1])
    return frame, fixed, nw, L[1][1]


def vacuous(frame, fixed):
    """True iff the fixed tiles cannot all lie in one tiling of T0: some tile has a vertex strictly
    outside T0, or two tiles have intersecting interiors (separating-axis test).  Exact integer
    arithmetic on the case-file coordinates: a point (x, y) is (x + y*sqrt(-D))/S, so the sign of
    a real cross product is the sign of x1*y2 - x2*y1 (sqrt(D) > 0, S > 0)."""
    t0 = [int(v) for v in frame[4][1:]]
    T = [(t0[0], t0[1]), (t0[2], t0[3]), (t0[4], t0[5])]
    def orient(o, p, q):
        return (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0])
    if orient(*T) < 0:
        T = [T[0], T[2], T[1]]
    tiles = []
    for V in fixed:
        V = list(V)
        if orient(*V) < 0:
            V = [V[0], V[2], V[1]]
        tiles.append(V)
        for q in V:
            if any(orient(T[i], T[(i + 1) % 3], q) < 0 for i in range(3)):
                return "a fixed tile has a vertex outside T0"
    def meet(X, Y):
        for P, Q in ((X, Y), (Y, X)):
            for i in range(3):
                if all(orient(P[i], P[(i + 1) % 3], Q[t]) <= 0 for t in range(3)):
                    return False
        return True
    for i in range(len(tiles)):
        for j in range(i + 1, len(tiles)):
            if meet(tiles[i], tiles[j]):
                return "two fixed tiles overlap"
    return None


def multiset_words(cnt):
    """all words with the given letter counts (dict letter -> count), as strings"""
    letters = sorted(l for l in cnt if cnt[l] > 0)
    n = sum(cnt.values())
    out = []
    w = []
    def rec():
        if len(w) == n:
            out.append("".join(w))
            return
        for l in letters:
            if cnt[l]:
                cnt[l] -= 1
                w.append(l)
                rec()
                w.pop()
                cnt[l] += 1
    rec()
    return out


VALID = re.compile(r"^VALID: tile \((\d+), (\d+), (\d+)\), T \((\d+), (\d+), (\d+)\), N = \d+: case (\S+): .* case sha256 ([0-9a-f]{64})\.")


def main():
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    m, k, j = (int(x) for x in args[:3])
    logs = args[3:]
    import w3x4_lib as X
    import w3x4_cases as C
    G = X.RowB(m, k, j)
    inst = "B_%d_%d_%d" % (m, k, j)
    cases = {}
    allc = C.thin_configs(m, k, j)
    canon = C.canonical_list(allc)
    # mirror equivariance: the case of mirror(cfg) is the reflection of the case of cfg, so a tiling
    # in the case of a non-canonical cfg has its reflection in the case of the canonical mirror(cfg)
    Bx = G.sc(G.P[1])[0]
    assert G.sc(G.P[0]) == (0, 0) and G.sc(G.P[1])[1] == 0 and 2 * G.sc(G.P[2])[0] == Bx
    refl = lambda q: (Bx - q[0], q[1])
    nbad = 0
    for cfg in allc:
        c1, c2 = C.case_of(G, cfg), C.case_of(G, C.mirror(cfg))
        f1 = set(tuple(sorted(refl(G.sc(p)) for p in V)) for V in c1.fixed)
        f2 = set(tuple(sorted(G.sc(p) for p in V)) for V in c2.fixed)
        b1 = sorted(refl(G.sc(G.point_on_side(0, x))) for x in c1.sides[0])
        b2 = sorted(G.sc(G.point_on_side(0, x)) for x in c2.sides[0])
        if f1 != f2 or b1 != b2 or len(f1) != len(c1.fixed) or len(f2) != len(c2.fixed):
            nbad += 1
    print("mirror equivariance: %d configurations (%d canonical), failures %d" % (len(allc), len(canon), nbad))
    assert nbad == 0
    # independent enumeration of the configurations (brute force over all words of the right counts)
    brute = set()
    xi = 0
    while xi * m <= 2 * j * m - k:
        cnt = {'a': xi * k, 'b': j * m, 'c': (2 * j - xi) * m}
        for w in multiset_words(cnt):
            if w[0] == 'b' or w[-1] == 'b':
                continue                                            # step 1 (corners)
            runs, i = [], 0
            while i < len(w):
                if w[i] == 'c':
                    i2 = i
                    while i2 < len(w) and w[i2] == 'c':
                        i2 += 1
                    runs.append((i, i2 - i))
                    i = i2
                else:
                    i += 1
            long_ = [(i, h) for (i, h) in runs if h >= k]
            if len(long_) != 1:
                continue                                            # step 3
            iL, h = long_[0]
            west, east = iL == 0, iL + h == len(w)
            if h == k:
                opts = ([] if west else ['RW']) + ([] if east else ['RE'])
            elif h == k + 1:
                opts = ([] if west else ['A0', 'B0a', 'B0g']) + ([] if east else ['A1', 'B1a', 'B1g']) + ['C0', 'C1']
            else:
                opts = ['free']
            for o in opts:
                brute.add((w, iL, h, o))
        xi += 1
    print("independent enumeration: %d configurations; equal to the generator's list: %s" % (len(brute), brute == set(allc)))
    assert brute == set(allc) and len(allc) == len(set(allc))
    for cfg in canon:
        txt = C.case_of(G, cfg).case_text()
        cases[C.cfg_name(cfg)] = (hashlib.sha256(txt.encode()).hexdigest(), parse_case(txt))
    tile = tuple(G.tile.sides)
    tri = tuple(G.tri)
    direct, nogoods = set(), []
    nlines = 0
    for lp in logs:
        if not os.path.exists(lp):
            print("log file missing (ignored): %s" % lp)
            continue
        for line in open(lp):
            d = json.loads(line)
            chk = d.get("check") or ""
            mm = VALID.match(chk)
            if not mm or not d.get("accepted"):
                continue
            if tuple(int(x) for x in mm.group(1, 2, 3)) != tile or tuple(int(x) for x in mm.group(4, 5, 6)) != tri:
                continue
            name, sha = mm.group(7), mm.group(8)
            cpath = d.get("case_file")
            cpath = os.path.join(ROOT, cpath) if cpath else os.path.join(HERE, "out", "w3x4_cases", inst, name + ".txt")
            if not os.path.exists(cpath):
                continue
            raw = open(cpath, "rb").read()
            if hashlib.sha256(raw).hexdigest() != sha:
                continue                                   # the file on disk is not the one checked
            nlines += 1
            frame, fixed, nw, nm = parse_case(raw.decode())
            direct.add(sha)
            if nw == 0:
                nogoods.append((frame, fixed, nm))
    cov_a = cov_b = cov_v = 0
    missing = []
    from collections import Counter
    vac = Counter()
    for name, (sha, (frame, fixed, nw, nm)) in sorted(cases.items()):
        if sha in direct:
            cov_a += 1
            continue
        hit = next((ng for ng in nogoods if ng[0] == frame and ng[1] <= fixed), None)
        if hit:
            cov_b += 1
            if "--list" in sys.argv:
                print("  %s covered by %s" % (name, hit[2]))
            continue
        why = vacuous(frame, fixed)
        if why:
            cov_v += 1
            vac[why] += 1
        else:
            missing.append(name)
    print("instance %s: %d cases; VALID lines used %d (nogood files %d); covered by own certificate %d, by a nogood %d, "
          "vacuous %d %s; NOT covered %d" % (inst, len(cases), nlines, len(nogoods), cov_a, cov_b, cov_v, dict(vac) if vac else "",
                                             len(missing)))
    for nm in missing[:50]:
        print("  not covered:", nm)
    return 0 if not missing else 1


if __name__ == "__main__":
    sys.exit(main())
