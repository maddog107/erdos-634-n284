#!/usr/bin/env python3
"""a9_verify.py -- independent exact verifier for tilings saved by a9_driver.py
(format "a9-tiling-v1").  Agent A9, Erdos 634 workspace.  Standard library only.

It shares no code with the search.  A point (px, py) stands for the real point
(px/S, py*sqrt(D)/S), px, py integers.  All tests are signs of integers:

  squared distance  |P-Q|^2 = ((dx)^2 + D*(dy)^2) / S^2
  orientation       sign of dx1*dy2 - dy1*dx2   (the common factor sqrt(D)/S^2 is positive)

Checks performed:
  1. T has the stated side lengths (exact squared distances) and is nondegenerate.
  2. every tile is congruent to the stated tile: its three squared side lengths are
     a^2, b^2, c^2 as a multiset (SSS), and it is nondegenerate.
  3. every tile vertex lies in the closed triangle T.
  4. the open tiles are pairwise disjoint (separating-axis test for convex polygons;
     candidate axes are the six edge lines; exact).
  5. number of tiles * area(tile) = area(T)  (doubled signed areas, exact integers).
Checks 3, 4, 5 together imply that the union of the closed tiles is exactly T: the tiles
are inside T, have disjoint interiors, and their areas add up to the area of T, so
T minus the union is an open subset of T of measure zero, hence empty.

Usage: python3 a9_verify.py file.json [file2.json ...]
Exit status 0 iff every file verifies.
"""
import json, sys


def cross(o, p, q):
    return (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0])


def d2(p, q, D):
    return (p[0] - q[0]) ** 2 + D * (p[1] - q[1]) ** 2


def ccw(tri):
    return tri if cross(tri[0], tri[1], tri[2]) > 0 else [tri[0], tri[2], tri[1]]


def open_disjoint(t1, t2):
    """t1, t2 ccw triangles.  True iff their interiors are disjoint."""
    for (A, B) in ((t1, t2), (t2, t1)):
        for i in range(3):
            o, p = A[i], A[(i + 1) % 3]
            # is B entirely on the closed outer (right) side of directed edge o->p of A ?
            if all(cross(o, p, q) <= 0 for q in B):
                return True
    return False


def verify(doc):
    assert doc.get("format") == "a9-tiling-v1", "unknown format"
    D, S, N = doc["D"], doc["S"], doc["N"]
    a, b, c = doc["tile_sides"]
    T = [tuple(v) for v in doc["T_vertices"]]
    tiles = [[(t[0], t[1]), (t[2], t[3]), (t[4], t[5])] for t in doc["tiles"]]
    errs = []
    if len(tiles) != N:
        errs.append("number of tiles %d != N %d" % (len(tiles), N))
    # 1. T
    T = ccw(T)
    if cross(*T) == 0:
        errs.append("T degenerate")
    tside = sorted(d2(T[i], T[(i + 1) % 3], D) for i in range(3))
    if tside != sorted((s * S) ** 2 for s in doc["T_sides"]):
        errs.append("T does not have the stated side lengths")
    # 2. congruence
    want = sorted(((a * S) ** 2, (b * S) ** 2, (c * S) ** 2))
    ct = []
    for k, t in enumerate(tiles):
        if cross(*t) == 0:
            errs.append("tile %d degenerate" % k)
        if sorted(d2(t[i], t[(i + 1) % 3], D) for i in range(3)) != want:
            errs.append("tile %d is not congruent to the tile" % k)
        ct.append(ccw(t))
    # 3. containment
    for k, t in enumerate(ct):
        for v in t:
            if any(cross(T[i], T[(i + 1) % 3], v) < 0 for i in range(3)):
                errs.append("tile %d has a vertex outside T" % k)
                break
    # 4. disjoint interiors (bounding boxes first)
    boxes = [(min(v[0] for v in t), max(v[0] for v in t), min(v[1] for v in t), max(v[1] for v in t))
             for t in ct]
    order = sorted(range(len(ct)), key=lambda k: boxes[k][0])
    for ii, i in enumerate(order):
        bi = boxes[i]
        for j in order[ii + 1:]:
            bj = boxes[j]
            if bj[0] >= bi[1]:
                break
            if bj[2] >= bi[3] or bi[2] >= bj[3]:
                continue
            if not open_disjoint(ct[i], ct[j]):
                errs.append("tiles %d and %d overlap" % (i, j))
    # 5. area
    area_sum = sum(cross(*t) for t in ct)
    if area_sum != cross(*T):
        errs.append("areas do not add up: %d vs %d" % (area_sum, cross(*T)))
    # also: every tile has the same doubled area (follows from 2, checked anyway)
    if len(set(cross(*t) for t in ct)) > 1:
        errs.append("tiles have different areas")
    return errs


def main():
    ok = True
    for path in sys.argv[1:]:
        with open(path) as f:
            doc = json.load(f)
        errs = verify(doc)
        if errs:
            ok = False
            print("FAIL %s: %s" % (path, "; ".join(errs[:5])))
        else:
            print("OK   %s: N=%d tile=%s T=%s" % (path, doc["N"], doc["tile_sides"], doc["T_sides"]))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
