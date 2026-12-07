#!/usr/bin/env python3
"""a9_driver.py -- build exact instances for the C search core a9_tile.c, run it,
and save tilings.  Agent A9, Erdos 634 workspace.  Python standard library only.

Coordinate ring (see findings/F-190).  For an integer-sided tile (a,b,c) let
16*Area^2 = s^2 * D with D squarefree.  Then for every tile angle theta,
    e^{i theta} = x + y*sqrt(-D),  x, y rational,
because cos(theta) is rational by the law of cosines and sin(theta) = 2*Area/(product
of the two adjacent sides) is a rational multiple of sqrt(D).  Unit vectors and points
are therefore pairs (x, y) of rationals standing for (x, y*sqrt(D)).  With a scale S
every vertex of every placement the search can represent is (px/S, py*sqrt(D)/S) with
integers px, py.

Usage examples:
    python3 a9_driver.py --tile 3 5 7 --tri 6 10 14 --angles "1,0,0;0,1,0;0,0,1"
    python3 a9_driver.py --tile 3 5 7 --tri 39 55 49 --angles "2,0,0;0,2,0;1,1,0" --save out.json
The --angles argument gives, for the three vertices of T, the nonnegative integers
(p,q,r) with angle = p*alpha + q*beta + r*gamma; the side lengths --tri are listed
opposite to those angles in the same order.
"""
import argparse, json, math, os, subprocess, sys, time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
BIN = {"memo": os.path.join(HERE, "a9_tile"), "cbj": os.path.join(HERE, "a9_cbj")}


def squarefree_split(h):
    """h = s^2 * D with D squarefree."""
    D, s, p = 1, 1, 2
    n = h
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        s *= p ** (e // 2)
        if e % 2:
            D *= p
        p += 1
    D *= n
    return s, D


class Tile:
    def __init__(self, a, b, c):
        self.sides = (a, b, c)
        h = (a + b + c) * (-a + b + c) * (a - b + c) * (a + b - c)
        if h <= 0:
            raise ValueError("not a triangle")
        self.h16 = h                      # 16 * Area^2
        self.s, self.D = squarefree_split(h)
        D = self.D
        # unit[i] = e^{i * angle opposite side i} as (x, y) meaning x + y sqrt(-D)
        self.unit = []
        for i in range(3):
            o = self.sides[i]
            p, q = self.sides[(i + 1) % 3], self.sides[(i + 2) % 3]
            self.unit.append((F(p * p + q * q - o * o, 2 * p * q), F(self.s, 2 * p * q)))
        for (x, y) in self.unit:
            assert x * x + D * y * y == 1
        # alpha+beta+gamma = pi
        z = (F(1), F(0))
        for u in self.unit:
            z = self.mul(z, u)
        assert z == (F(-1), F(0))

    def mul(self, u, v):
        return (u[0] * v[0] - self.D * u[1] * v[1], u[0] * v[1] + u[1] * v[0])

    @staticmethod
    def conj(u):
        return (u[0], -u[1])

    def power(self, pqr):
        z = (F(1), F(0))
        for i in range(3):
            for _ in range(pqr[i]):
                z = self.mul(z, self.unit[i])
        return z

    def default_scale(self, K):
        """Least S such that every product of at most K factors e^{+-i angle} has
        coordinates with denominator dividing S.  For a 2pi/3 tile this is 2*c^K
        (levels |k| <= K in the notation of F-190)."""
        gens = []
        for u in self.unit:
            gens.append(u)
            gens.append(self.conj(u))
        one = (F(1), F(0))
        seen = {one}
        frontier = [one]
        S = 1
        for _ in range(K):
            nxt = []
            for u in frontier:
                for g in gens:
                    v = self.mul(u, g)
                    if v not in seen:
                        seen.add(v)
                        nxt.append(v)
                        for t in v:
                            S = S * t.denominator // math.gcd(S, t.denominator)
            frontier = nxt
        return S

    def direction_table(self, S):
        """All group elements reachable from 1 by multiplying with e^{+-i angle} and -1
        whose coordinates have denominator dividing S."""
        def ok(u):
            return (u[0] * S).denominator == 1 and (u[1] * S).denominator == 1
        gens = []
        for u in self.unit:
            gens.append(u)
            gens.append(self.conj(u))
        one = (F(1), F(0))
        idx = {one: 0}
        lst = [one]
        i = 0
        while i < len(lst):
            u = lst[i]
            i += 1
            for g in gens + [(F(-1), F(0))]:
                v = self.mul(u, g)
                if v not in idx and ok(v):
                    idx[v] = len(lst)
                    lst.append(v)
        return lst, idx

    def representable_angles(self):
        """Set of unit vectors z = e^{i phi}, phi in (0, 2 pi), such that phi is a nonnegative
        integer combination (at least one term) of the tile angles.  Exact: phi is tracked as
        (z, h) with h = 0 for phi in (0,pi), h = 1 for phi in [pi, 2 pi)."""
        seen = set()
        stack = []
        for u in self.unit:
            st = (u, 0)          # each tile angle is in (0, pi)
            if st not in seen:
                seen.add(st)
                stack.append(st)
        while stack:
            z, h = stack.pop()
            for u in self.unit:
                w = self.mul(z, u)
                if h == 0:
                    nh = 0 if w[1] > 0 else 1
                else:
                    if not (w[1] < 0):
                        continue     # reached or passed 2 pi
                    nh = 1
                st = (w, nh)
                if st not in seen:
                    seen.add(st)
                    stack.append(st)
        return set(z for (z, h) in seen)


def build_instance(tile, tri_sides, tri_angles, K=None, S=None, sweep="long", rule=0, prune=2,
                   memo=1, count=0, memo_bits=24, time_limit=60, node_limit=0, wvec=None):
    """tri_angles: three (p,q,r); tri_sides: lengths opposite to those angles.
    T is placed with vertex 0 at the origin, vertex 1 at (s2, 0), vertex 2 = s1*e^{i A0}.
    Returns (text for the C program, meta dict)."""
    D = tile.D
    if S is None:
        S = tile.default_scale(6 if K is None else K)
    dirs, idx = tile.direction_table(S)
    nd = len(dirs)
    A = [tile.power(t) for t in tri_angles]
    for z in A:
        assert z[1] > 0, "angles of T must be in (0, pi)"
    tot = (F(1), F(0))
    for z in A:
        tot = tile.mul(tot, z)
    assert tot == (F(-1), F(0)), "angles of T do not sum to pi (mod 2 pi)"
    s0, s1, s2 = tri_sides
    P0 = (F(0), F(0))
    P1 = (F(s2), F(0))
    P2 = (s1 * A[0][0], s1 * A[0][1])
    d01 = (F(1), F(0))
    d12 = tile.mul((F(-1), F(0)), tile.conj(A[1]))       # direction pi - A1
    d20 = tile.mul((F(-1), F(0)), A[0])                  # direction A0 + pi
    # exact closure check: P1 + s0 * d12 == P2
    assert (P1[0] + s0 * d12[0], P1[1] + s0 * d12[1]) == P2, "sides inconsistent with angles"
    for d in (d01, d12, d20):
        if d not in idx:
            raise ValueError("scale too small for the sides of T")
    if max(tri_sides) * S >= 2 ** 60:
        raise ValueError("scale too large for 64-bit coordinates; lower K")
    # area check: area(T)/area(tile) = N
    # area(T) = (1/2) s1 s2 sin A0 = (1/2) s1 s2 * A0.y * sqrt(D); area(tile) = s sqrt(D)/4
    N = F(1, 2) * s1 * s2 * A[0][1] / F(tile.s, 4)
    if N.denominator != 1:
        raise ValueError("area ratio %s is not an integer" % N)
    N = int(N)

    def sc(P):
        x, y = P[0] * S, P[1] * S
        assert x.denominator == 1 and y.denominator == 1
        return int(x), int(y)

    rep = tile.representable_angles()
    lines = []
    lines.append("%d %d %d" % (D, S, nd))
    for u in dirs:
        ng = idx[(-u[0], -u[1])]
        rp = [idx.get(tile.mul(u, g), -1) for g in tile.unit]
        rm = [idx.get(tile.mul(u, tile.conj(g)), -1) for g in tile.unit]
        x, y = sc(u)
        lines.append("%d %d %d %d %d %d %d %d %d" % (x, y, ng, rp[0], rp[1], rp[2], rm[0], rm[1], rm[2]))
    cdirs = [tile.conj(u) for u in dirs]
    for i in range(nd):
        row = []
        for j in range(nd):
            z = tile.mul(dirs[j], cdirs[i])
            row.append("1" if z in rep else "0")
        lines.append(" ".join(row))
    lines.append("%d %d %d" % tile.sides)
    lines.append("%d" % N)
    segs = [(P0, P1, d01), (P1, P2, d12), (P2, P0, d20)]
    lines.append("%d" % len(segs))
    for (P, Q, d) in segs:
        lines.append("%d %d %d %d %d" % (sc(P) + sc(Q) + (idx[d],)))
    # sweep functional: a real vector (wx, wy*sqrt(D)); f(P) = wx*px + D*wy*py
    edges = {"0": d01, "1": d12, "2": d20}
    if wvec is not None:
        w = wvec
    elif sweep == "x":
        w = sc(d01)
    elif sweep == "x_rev":
        w = sc((-d01[0], -d01[1]))
    elif sweep == "y":
        w = (0, 1)
    elif sweep.startswith("side"):            # side<i> or side<i>_rev: along side i of T
        dd = edges[sweep[4]]
        w = sc(dd) if not sweep.endswith("_rev") else sc((-dd[0], -dd[1]))
    elif sweep.startswith("norm"):            # norm<i>: inward normal of side i of T
        dd = sc(edges[sweep[4]])
        w = (-D * dd[1], dd[0])
    else:
        # "long": along the longest side, starting from its end with the smaller angle;
        # "long_rev": starting from the other end
        cand = [(s2, P0, P1, d01, 0, 1), (s0, P1, P2, d12, 1, 2), (s1, P2, P0, d20, 2, 0)]
        cand.sort(key=lambda t: -t[0])
        L, Pa, Pb, dd, ia, ib = cand[0]
        # compare angles ia and ib exactly through cosines (angles in (0,pi), cos decreasing)
        small_first = A[ia][0] >= A[ib][0]
        if sweep == "long_rev":
            small_first = not small_first
        w = sc(dd) if small_first else sc((-dd[0], -dd[1]))
    lines.append("%d %d" % (w[0], w[1]))
    lines.append("%d %d %d %d %d %d %d" % (rule, prune, memo, count, memo_bits, time_limit, node_limit))
    meta = dict(tile=list(tile.sides), D=D, S=S, N=N, tri_sides=list(tri_sides),
                tri_angles=[list(t) for t in tri_angles], ndirs=nd,
                T=[list(sc(P0)), list(sc(P1)), list(sc(P2))], sweep=sweep, rule=rule, prune=prune)
    return "\n".join(lines) + "\n", meta


def run(tile, tri_sides, tri_angles, engine="cbj", learn=1, ngmax=10, cert=None, **kw):
    """engine "cbj": a9_cbj (conflict-directed backjumping; rule = corner rule + 10*tie + 100*order);
    engine "memo": a9_tile (plain backtracking with memo of failed regions; supports count=1)."""
    if engine == "cbj":
        # for a9_cbj the "memo" field switches nogood learning and "memo_bits" is the
        # maximal size of a stored nogood
        kw = dict(kw, memo=learn, memo_bits=ngmax)
    text, meta = build_instance(tile, tri_sides, tri_angles, **kw)
    meta["engine"] = engine
    if engine == "cbj":
        meta["learn"] = learn
        meta["ngmax"] = ngmax
    t = time.time()
    tl = kw.get("time_limit", 60)
    env = dict(os.environ)
    env.pop("A9_CERT", None)
    if cert:
        # a9_cbj then writes a refutation certificate (checked by a9_certcheck.py) and uses
        # corner arguments only (pruning rules off)
        assert engine == "cbj"
        env["A9_CERT"] = cert
    p = subprocess.run([BIN[engine]], input=text, capture_output=True, text=True,
                       timeout=tl * 3 + 120, env=env)
    if p.returncode != 0:
        raise RuntimeError("search core failed: " + p.stderr[:500])
    res = dict(meta)
    out = p.stdout.split("\n")
    i = 0
    while i < len(out):
        parts = out[i].split()
        i += 1
        if not parts:
            continue
        if parts[0] == "status":
            res["status"] = parts[1]
        elif parts[0] == "tiles":
            n = int(parts[1])
            res["tiles"] = [[int(v) for v in out[i + k].split()] for k in range(n)]
            i += n
        elif parts[0] == "seconds":
            res["seconds"] = float(parts[1])
        else:
            res[parts[0]] = int(parts[1])
    res["wall"] = round(time.time() - t, 3)
    return res


def save_tiling(res, path):
    """Save a found tiling in a self-describing exact format (see a9_verify.py)."""
    doc = {
        "format": "a9-tiling-v1",
        "comment": "point (px,py) stands for the real point (px/S, py*sqrt(D)/S); "
                   "each tile is [x0,y0,x1,y1,x2,y2]",
        "tile_sides": res["tile"], "D": res["D"], "S": res["S"], "N": res["N"],
        "T_sides": res["tri_sides"], "T_angles_pqr": res["tri_angles"], "T_vertices": res["T"],
        "tiles": res["tiles"],
    }
    with open(path, "w") as f:
        json.dump(doc, f)
        f.write("\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tile", nargs=3, type=int, required=True)
    ap.add_argument("--tri", nargs=3, type=int, required=True)
    ap.add_argument("--angles", required=True, help='e.g. "2,0,0;0,2,0;1,1,0"')
    ap.add_argument("--K", type=int, default=6)
    ap.add_argument("--sweep", default="long")
    ap.add_argument("--rule", type=int, default=0)
    ap.add_argument("--prune", type=int, default=2)
    ap.add_argument("--memo", type=int, default=1)
    ap.add_argument("--count", type=int, default=0)
    ap.add_argument("--memo-bits", type=int, default=24)
    ap.add_argument("--time", type=int, default=60)
    ap.add_argument("--nodes", type=int, default=0)
    ap.add_argument("--engine", default="cbj", choices=["cbj", "memo"])
    ap.add_argument("--learn", type=int, default=1)
    ap.add_argument("--ngmax", type=int, default=10)
    ap.add_argument("--save")
    ap.add_argument("--cert", help="write a refutation certificate to this file (a9_cbj only)")
    a = ap.parse_args()
    tile = Tile(*a.tile)
    angles = [tuple(int(v) for v in t.split(",")) for t in a.angles.split(";")]
    res = run(tile, tuple(a.tri), angles, engine=a.engine, learn=a.learn, ngmax=a.ngmax, cert=a.cert, K=a.K, sweep=a.sweep, rule=a.rule, prune=a.prune,
              memo=a.memo, count=a.count, memo_bits=a.memo_bits, time_limit=a.time,
              node_limit=a.nodes)
    show = {k: v for k, v in res.items() if k != "tiles"}
    print(json.dumps(show))
    if a.save and "tiles" in res:
        save_tiling(res, a.save)
        print("saved", a.save)


if __name__ == "__main__":
    main()
