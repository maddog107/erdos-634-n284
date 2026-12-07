#!/usr/bin/env python3
"""w3e7_verify.py -- independent exact verifier for a9-tiling-v1 files (referee, block 460-469).

Written from scratch for the referee reports F-460/F-461; shares no code with a9_verify.py,
w2c3_run.verify2 or w3e3_verify.py (none of them was read before this file was written).
Standard library only, integers and Fractions only, no floating point anywhere.

A point (px, py) of the file stands for the real point (px/S, py*sqrt(D)/S).  Since sqrt(D) > 0,
orientation tests are integer cross products of the (px, py); squared real distances are
(dx^2 + D*dy^2)/S^2.

Checks (each is exact):
  H  header: integers only, N == len(tiles), target polygon strictly convex.
  T  target: if --T a,b,c is given the target must be a triangle with exactly these side lengths.
  C  every tile has side lengths --tile (default 3,5,7), i.e. squared lengths L^2*S^2.
  I  every tile corner lies in the closed target polygon (target convex => tile inside).
  A  METHOD 1, slab decomposition (proves disjoint interiors AND covering):
     cut the plane by the vertical lines through all corners.  Inside an open slab no tile and
     not the target has a corner, so the section of each tile meeting the slab is an interval
     [lo(x), hi(x)] with lo, hi affine in x.  Sort the tiles of the slab by lo at the two slab
     ends; require  lo_1 == lo_T,  hi_i == lo_{i+1},  hi_last == hi_T  as affine functions
     (equality at both slab ends).  Then the tiles partition the slab of T.
  B  METHOD 2, planar subdivision: cut every tile edge at every corner lying on it; each
     elementary directed segment (tile on its left) must occur at most once; it must either have
     its reverse present exactly once (two tiles, opposite sides) or lie on the boundary of the
     target with the target on its left; every elementary boundary segment of the target must
     occur exactly once.  (Equality of 1-chains  d(sum tiles) = d(target), hence sum of
     indicator functions = indicator of target a.e.)
  E  Euler: V - E + N == 1 for the subdivision.
  S  vertex stars: around every vertex the angular sectors of the incident tiles (corner sectors
     and half-planes of tiles having the vertex inside an edge) chain up, ray to ray, exactly
     once around (interior vertex), from boundary ray to boundary ray (boundary vertex).
  R  area: sum of tile areas == area of target (redundant given A or B; reported).
Exit status 0 iff every file passes every check.
"""
import json
import sys
from fractions import Fraction
from collections import defaultdict
from math import gcd, isqrt


class Bad(Exception):
    pass


def isint(v):
    return type(v) is int


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def d2(p, q, D):
    return (p[0] - q[0]) ** 2 + D * (p[1] - q[1]) ** 2


def on_open_segment(p, a, b):
    if cross(a, b, p) != 0:
        return False
    # for collinear points the integer parameter test below decides betweenness without D
    if a[0] != b[0]:
        t_num, t_den = p[0] - a[0], b[0] - a[0]
    else:
        t_num, t_den = p[1] - a[1], b[1] - a[1]
    if t_den < 0:
        t_num, t_den = -t_num, -t_den
    return 0 < t_num < t_den


def load(path):
    with open(path) as f:
        doc = json.load(f)
    if doc.get("format") != "a9-tiling-v1":
        raise Bad("format is not a9-tiling-v1")
    D, S, N = doc["D"], doc["S"], doc["N"]
    if not (isint(D) and isint(S) and isint(N) and D > 0 and S > 0):
        raise Bad("D, S, N must be positive integers")
    P = [tuple(v) for v in doc["T_vertices"]]
    if len(P) < 3 or any(len(v) != 2 or not all(isint(c) for c in v) for v in P):
        raise Bad("bad T_vertices")
    tiles = []
    for t in doc["tiles"]:
        if len(t) != 6 or not all(isint(c) for c in t):
            raise Bad("bad tile entry %r" % (t,))
        tiles.append(((t[0], t[1]), (t[2], t[3]), (t[4], t[5])))
    if len(tiles) != N:
        raise Bad("N=%d but %d tiles" % (N, len(tiles)))
    return doc, D, S, P, tiles


def orient_polygon(P):
    n = len(P)
    signs = [cross(P[i], P[(i + 1) % n], P[(i + 2) % n]) for i in range(n)]
    if all(s > 0 for s in signs):
        return P
    if all(s < 0 for s in signs):
        return P[::-1]
    raise Bad("target polygon is not strictly convex")


def section(poly, x0, x1):
    """poly: convex polygon (ccw list), with no corner strictly between x0 and x1 and
    min x <= x0 < x1 <= max x.  Returns (lo0, lo1, hi0, hi1): the section [lo, hi] at x0 and x1
    (limits from inside the slab), as Fractions in the file's y unit."""
    n = len(poly)
    vals = []
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        if a[0] == b[0]:
            continue
        l, r = (a, b) if a[0] < b[0] else (b, a)
        if l[0] <= x0 and r[0] >= x1:
            y0 = l[1] + Fraction((r[1] - l[1]) * (x0 - l[0]), r[0] - l[0])
            y1 = l[1] + Fraction((r[1] - l[1]) * (x1 - l[0]), r[0] - l[0])
            vals.append((y0 + y1, y0, y1))
    if len(vals) != 2:
        raise Bad("slab section: expected 2 crossing edges, got %d" % len(vals))
    vals.sort()
    if vals[0][0] == vals[1][0]:
        raise Bad("degenerate section")
    return vals[0][1], vals[0][2], vals[1][1], vals[1][2]


def method_slab(P, tiles):
    xs = sorted({p[0] for t in tiles for p in t} | {p[0] for p in P})
    pxmin, pxmax = min(p[0] for p in P), max(p[0] for p in P)
    if xs[0] != pxmin or xs[-1] != pxmax:
        raise Bad("slab: a tile corner lies outside the x-range of the target")
    spans = sorted(((min(p[0] for p in t), max(p[0] for p in t), i) for i, t in enumerate(tiles)))
    nslab = 0
    pieces = 0
    for k in range(len(xs) - 1):
        x0, x1 = xs[k], xs[k + 1]
        tl0, tl1, th0, th1 = section(P, x0, x1)
        row = []
        for (mn, mx, i) in spans:
            if mn >= x1:
                break
            if mx <= x0:
                continue
            if not (mn <= x0 and mx >= x1):
                raise Bad("slab: tile %d has a corner inside an open slab (impossible)" % i)
            l0, l1, h0, h1 = section(tiles[i], x0, x1)
            row.append((l0 + l1, l0, l1, h0, h1, i))
        row.sort()
        if not row:
            raise Bad("slab [%d,%d]: no tile" % (x0, x1))
        c0, c1 = tl0, tl1
        for (_, l0, l1, h0, h1, i) in row:
            if (l0, l1) != (c0, c1):
                raise Bad("slab [%d,%d]: gap or overlap below tile %d" % (x0, x1, i))
            c0, c1 = h0, h1
        if (c0, c1) != (th0, th1):
            raise Bad("slab [%d,%d]: top of the last tile is not the top of the target" % (x0, x1))
        nslab += 1
        pieces += len(row)
    return nslab, pieces


def line_key(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    g = gcd(abs(dx), abs(dy))
    dx, dy = dx // g, dy // g
    if dx < 0 or (dx == 0 and dy < 0):
        dx, dy = -dx, -dy
    return (dx, dy, dx * a[1] - dy * a[0])


def method_subdivision(P, tiles):
    verts = sorted({p for t in tiles for p in t} | set(P))
    # bucket vertices by the lines carrying tile edges or target edges
    lines = {}
    edges = []          # directed, interior of the tile on the left
    for i, t in enumerate(tiles):
        a, b, c = t
        if cross(a, b, c) < 0:
            b, c = c, b
        for (p, q) in ((a, b), (b, c), (c, a)):
            edges.append((p, q, i))
            lines.setdefault(line_key(p, q), None)
    n = len(P)
    pedges = [(P[i], P[(i + 1) % n]) for i in range(n)]
    for (p, q) in pedges:
        lines.setdefault(line_key(p, q), None)
    for key in lines:
        dx, dy, c = key
        pts = [v for v in verts if dx * v[1] - dy * v[0] == c]
        pts.sort(key=lambda v: v[0] * dx + v[1] * dy)   # dx,dy primitive: strictly monotone along the line
        lines[key] = (pts, {v: j for j, v in enumerate(pts)})

    def split(p, q):
        pts, idx = lines[line_key(p, q)]
        i, j = idx[p], idx[q]
        if i < j:
            return [(pts[k], pts[k + 1]) for k in range(i, j)]
        return [(pts[k], pts[k - 1]) for k in range(i, j, -1)]

    seg = {}
    onedge = defaultdict(list)       # vertex -> tiles having it strictly inside an edge (p, q)
    for (p, q, i) in edges:
        parts = split(p, q)
        for s in parts:
            if s in seg:
                raise Bad("subdivision: two tiles (%d, %d) on the same side of segment %r" % (seg[s], i, s))
            seg[s] = i
        for s in parts[1:]:
            onedge[s[0]].append((p, q, i))
    bnd = set()
    for (p, q) in pedges:
        for s in split(p, q):
            bnd.add(s)
    for s in bnd:
        if s not in seg:
            raise Bad("subdivision: boundary segment %r of the target is covered by no tile" % (s,))
        if (s[1], s[0]) in seg:
            raise Bad("subdivision: a tile lies outside the target across %r" % (s,))
    for s in seg:
        if s in bnd:
            continue
        r = (s[1], s[0])
        if r not in seg:
            raise Bad("subdivision: segment %r of tile %d is faced by no tile" % (s, seg[s]))
    nV = len(verts)
    nE = (len(seg) - len(bnd)) // 2 + len(bnd)
    if (len(seg) - len(bnd)) % 2:
        raise Bad("subdivision: odd number of interior directed segments")
    euler = nV - nE + len(tiles)
    if euler != 1:
        raise Bad("Euler: V - E + F = %d - %d + %d = %d, expected 1" % (nV, nE, len(tiles), euler))
    # vertex stars
    corner = defaultdict(list)
    for i, t in enumerate(tiles):
        a, b, c = t
        if cross(a, b, c) < 0:
            b, c = c, b
        for (v, nxt, prv) in ((a, b, c), (b, c, a), (c, a, b)):
            corner[v].append(((nxt[0] - v[0], nxt[1] - v[1]), (prv[0] - v[0], prv[1] - v[1]), i))
    pidx = {p: i for i, p in enumerate(P)}

    def ray(d):
        g = gcd(abs(d[0]), abs(d[1]))
        return (d[0] // g, d[1] // g)

    def boundary_rays(v):
        """(start ray, end ray) of the target's angle at v, ccw, or None if v is interior."""
        if v in pidx:
            i = pidx[v]
            nx, pv = P[(i + 1) % n], P[i - 1]
            return ray((nx[0] - v[0], nx[1] - v[1])), ray((pv[0] - v[0], pv[1] - v[1]))
        for (p, q) in pedges:
            if on_open_segment(v, p, q):
                return ray((q[0] - v[0], q[1] - v[1])), ray((p[0] - v[0], p[1] - v[1]))
        return None

    kinds = defaultdict(int)
    for v in verts:
        sectors = {}
        for (d1, d2, i) in corner.get(v, []):
            r1 = ray(d1)
            if r1 in sectors:
                raise Bad("star of %r: two sectors start on the same ray" % (v,))
            sectors[r1] = (ray(d2), False)
        for (p, q, i) in onedge.get(v, []):
            r1 = ray((q[0] - v[0], q[1] - v[1]))
            if r1 in sectors:
                raise Bad("star of %r: two sectors start on the same ray" % (v,))
            sectors[r1] = (ray((p[0] - v[0], p[1] - v[1])), True)
        if not sectors:
            raise Bad("vertex %r belongs to no tile" % (v,))
        br = boundary_rays(v)
        start = br[0] if br else next(iter(sectors))
        end = br[1] if br else start
        cur, used, turn2 = start, 0, 0     # turn2 = number of half-plane sectors and (-x)-axis crossings
        # exact total-angle bookkeeping: count how many times the chain passes the starting ray
        while True:
            if cur not in sectors:
                raise Bad("star of %r: no sector starts on ray %r" % (v, cur))
            nxt, half = sectors[cur]
            # each sector is convex (corner) or exactly a half-plane; it must turn ccw
            cr = cur[0] * nxt[1] - cur[1] * nxt[0]
            if half:
                if cr != 0 or (cur[0] * nxt[0] + cur[1] * nxt[1]) >= 0:
                    raise Bad("star of %r: bad half-plane sector" % (v,))
            elif cr <= 0:
                raise Bad("star of %r: sector does not turn ccw" % (v,))
            # does the open sector (cur, nxt] contain the ray `end`?  (strictly after cur)
            c1 = cur[0] * end[1] - cur[1] * end[0]
            c2 = end[0] * nxt[1] - end[1] * nxt[0]
            if half:
                inside = (c1 > 0) or end == nxt
            else:
                inside = (c1 > 0 and c2 > 0) or end == nxt
            used += 1
            cur = nxt
            if inside:
                if cur != end:
                    raise Bad("star of %r: sector overshoots the closing ray" % (v,))
                break
            if used > len(sectors):
                raise Bad("star of %r: chain does not close" % (v,))
        if used != len(sectors):
            raise Bad("star of %r: %d sectors but the chain closes after %d" % (v, len(sectors), used))
        kinds["corner" if v in pidx else ("side" if br else "interior")] += 1
    return nV, nE, len(bnd), dict(kinds)


def verify(path, tile_sides, T_sides):
    doc, D, S, P, tiles = load(path)
    P = orient_polygon(P)
    n = len(P)
    plen2 = [d2(P[i], P[(i + 1) % n], D) for i in range(n)]
    if T_sides is not None:
        if n != 3:
            raise Bad("--T given but target is not a triangle")
        if sorted(plen2) != sorted(L * L * S * S for L in T_sides):
            raise Bad("target sides are not %r (squared lengths*S^2: %r)" % (T_sides, plen2))
    hdr = doc.get("T_sides") or []
    if hdr and n == 3 and sorted(plen2) != sorted(L * L * S * S for L in hdr):
        raise Bad("header T_sides %r do not match T_vertices" % (hdr,))
    if sorted(doc.get("tile_sides", tile_sides)) != sorted(tile_sides):
        raise Bad("header tile_sides %r != expected %r" % (doc.get("tile_sides"), tile_sides))
    want = sorted(L * L * S * S for L in tile_sides)
    area2 = 0
    for i, t in enumerate(tiles):
        got = sorted((d2(t[0], t[1], D), d2(t[1], t[2], D), d2(t[2], t[0], D)))
        if got != want:
            raise Bad("tile %d is not congruent to %r" % (i, tile_sides))
        cr = abs(cross(*t))
        if cr == 0:
            raise Bad("tile %d degenerate" % i)
        area2 += cr
        for p in t:
            for j in range(n):
                if cross(P[j], P[(j + 1) % n], p) < 0:
                    raise Bad("tile %d has a corner outside the target" % i)
    parea2 = sum(P[i][0] * P[(i + 1) % n][1] - P[i][1] * P[(i + 1) % n][0] for i in range(n))
    if area2 != parea2:
        raise Bad("area: tiles %d != target %d (units sqrt(D)/(2 S^2))" % (area2, parea2))
    nslab, pieces = method_slab(P, tiles)
    nV, nE, nB, kinds = method_subdivision(P, tiles)
    sides = []
    for l in plen2:                      # print a side as an integer when it is one
        r = isqrt(l)
        sides.append(str(r // S) if r * r == l and r % S == 0 else "sqrt(%d)/%d" % (l, S))
    return ("N=%d target=%d-gon sides=%s slabs=%d tile-sections=%d V=%d E=%d bndsegs=%d stars=%s"
            % (len(tiles), n, sides, nslab, pieces, nV, nE, nB, kinds))


def main(argv):
    tile_sides, T_sides, files = [3, 5, 7], None, []
    it = iter(argv)
    for a in it:
        if a == "--tile":
            tile_sides = [int(x) for x in next(it).split(",")]
        elif a == "--T":
            T_sides = [int(x) for x in next(it).split(",")]
        else:
            files.append(a)
    ok = True
    for f in files:
        try:
            print("OK   %s: %s" % (f, verify(f, tile_sides, T_sides)))
        except Bad as e:
            ok = False
            print("FAIL %s: %s" % (f, e))
    return 0 if ok and files else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
