#!/usr/bin/env python3
"""w3x4_lib.py -- search side (UNTRUSTED) of the seeded search for row-B triangles
(agent block 520-529, prefix w3x4).  Exact geometry with Fractions, case objects
(fixed tiles F + prescribed side partitions W), instance builder for compute/w3x4_cbj.c,
case files for compute/w3x4_certcheck.py, and a runner that pipes the certificate into the
checker.

Coordinates: a point is a pair (u, v) of Fractions standing for the complex number
u + v*sqrt(-D) (D = squarefree part of 16*area(tile)^2); the engine and the checker use the
integer pair (u*S, v*S).  T is placed as in w3e4_lib: P0 = (0,0), P1 = (base, 0), P2 = apex,
counterclockwise; side 0 = P0->P1 (the base, "west" = P0), side 1 = P1->P2 (east leg),
side 2 = P2->P0 (west leg).
Row B: tile (a,b,c) = (mk, k^2-m^2, k^2), angles alpha, beta, gamma opposite a, b, c;
T = B_j has base angles beta at P0, P1 and apex 3*alpha.
"""
import os, sys, json, subprocess, time, shlex, hashlib
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import a9_driver as drv
import w3e4_lib as L4

ENG64 = os.environ.get("W3X4_ENG64", os.path.join(HERE, "w3x4_cbj"))
ENG128 = os.environ.get("W3X4_ENG128", os.path.join(HERE, "w3x4_cbj128"))
CHECKER = os.path.join(HERE, "w3x4_certcheck.py")
TYPES = "abc"


class RowB:
    """B_j for (m, k, j); exact geometry"""

    def __init__(self, m, k, j, K=None):
        self.m, self.k, self.j = m, k, j
        a, b, c = m * k, k * k - m * m, k * k
        self.len = {"a": a, "b": b, "c": c}
        self.tile = drv.Tile(a, b, c)
        self.D = self.tile.D
        self.N = j * j * (3 * k * k - m * m)
        leg, base = j * k * c, j * m * (b + 2 * c)
        self.tri = (leg, leg, base)
        self.angles = [(0, 1, 0), (0, 1, 0), (3, 0, 0)]
        if K is None:
            K, S, wide = L4.pick_K(self.tile, self.tri, kmax=12)
        else:
            S = self.tile.default_scale(K)
            wide = max(self.tri) * S >= 2 ** 60
        self.K, self.S, self.wide = K, S, wide
        self.dirs, self.idx = self.tile.direction_table(S)
        u = self.tile.unit
        self.e = {"alpha": u[0], "beta": u[1], "gamma": u[2]}
        eb = self.e["beta"]
        self.P = [(F(0), F(0)), (F(base), F(0)), (leg * eb[0], leg * eb[1])]
        self.base_len, self.leg_len = base, leg

    # complex arithmetic on pairs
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
    def smul(t, x):
        return (t * x[0], t * x[1])

    def norm2(self, x):
        return x[0] * x[0] + self.D * x[1] * x[1]

    def cross(self, x, y):
        return x[0] * y[1] - x[1] * y[0]

    def ccw(self, V):
        V = list(V)
        if self.cross(self.sub(V[1], V[0]), self.sub(V[2], V[0])) < 0:
            V[1], V[2] = V[2], V[1]
        return tuple(V)

    def key(self, V):
        return tuple(sorted(V))

    def side_unit(self, s):
        A, B = self.P[s], self.P[(s + 1) % 3]
        L = self.base_len if s == 0 else self.leg_len
        return self.smul(F(1, L), self.sub(B, A))

    def point_on_side(self, s, t):
        """point at distance t from the start vertex of side s"""
        return self.add(self.P[s], self.smul(t, self.side_unit(s)))

    def edge_tile(self, s, t0, etype, angle_at_start):
        """tile with an edge of type etype on side s from distance t0 to t0+len, lying inside T
        (left of the side direction), with angle angle_at_start ('alpha'|'beta'|'gamma') at the
        start point (the end nearer the start vertex of the side)"""
        Lt = self.len[etype]
        A = self.point_on_side(s, t0)
        u = self.side_unit(s)
        opp = {"alpha": "a", "beta": "b", "gamma": "c"}[angle_at_start]
        assert opp != etype, "the edge cannot be opposite the angle at its own endpoint"
        other = [x for x in TYPES if x != etype and x != opp][0]
        V = self.add(A, self.smul(self.len[other], self.mul(u, self.e[angle_at_start])))
        B = self.add(A, self.smul(Lt, u))
        T = self.ccw((A, B, V))
        self.check_tile(T)
        return T

    def check_tile(self, V):
        d = sorted(self.norm2(self.sub(V[i], V[(i + 1) % 3])) for i in range(3))
        assert d == sorted(x * x for x in self.len.values()), "not congruent to the tile"

    def block(self, U, I, interior_left, s, r):
        """T(s, r) of Beeson-Rosu rooted at U, run direction I (unit), J = I*e^{+-i alpha}"""
        ea = self.e["alpha"]
        J = self.mul(I, ea if interior_left else self.conj(ea))
        b, c = self.len["b"], self.len["c"]

        def x(u, v):
            return self.add(U, self.add(self.smul(u * c, I), self.smul(v * b, J)))
        out = []
        for jj in range(r):
            for ii in range(s):
                if ii + jj <= s - 1:
                    out.append(self.ccw((x(ii, jj), x(ii + 1, jj), x(ii, jj + 1))))
                if ii + jj <= s - 2:
                    out.append(self.ccw((x(ii + 1, jj), x(ii, jj + 1), x(ii + 1, jj + 1))))
        for T in out:
            self.check_tile(T)
        return out

    def x_point(self, U, I, interior_left, u, v):
        ea = self.e["alpha"]
        J = self.mul(I, ea if interior_left else self.conj(ea))
        return self.add(U, self.add(self.smul(u * self.len["c"], I), self.smul(v * self.len["b"], J)))

    def apex_middle(self, c_edge_west):
        """the middle apex tile Y: alpha at the apex P2; its c-edge on the ray rho1 (between the
        west tile X and Y) if c_edge_west, else on rho2"""
        P2 = self.P[2]
        w0 = self.smul(F(1, self.leg_len), self.sub(self.P[0], P2))      # down the west leg
        ea = self.e["alpha"]
        r1 = self.mul(w0, ea)
        r2 = self.mul(r1, ea)
        b, c = self.len["b"], self.len["c"]
        if c_edge_west:
            V = (P2, self.add(P2, self.smul(c, r1)), self.add(P2, self.smul(b, r2)))
        else:
            V = (P2, self.add(P2, self.smul(b, r1)), self.add(P2, self.smul(c, r2)))
        V = self.ccw(V)
        self.check_tile(V)
        return V

    # engine coordinates
    def sc(self, P):
        x, y = P[0] * self.S, P[1] * self.S
        assert x.denominator == 1 and y.denominator == 1, "point off the grid of scale S"
        return int(x), int(y)

    def dir_index(self, A, B):
        d = self.sub(B, A)
        n2 = self.norm2(d)
        for t in TYPES:
            if n2 == self.len[t] ** 2:
                u = self.smul(F(1, self.len[t]), d)
                return self.idx[u]
        raise ValueError("edge length not a tile side")

    # ---------------------------------------------------------------------------------------
    def word_tiles(self, s, word):
        """word = list of (etype, angle at the start end); returns (tiles, breakpoints)"""
        t, tiles, br = F(0), [], [F(0)]
        for (et, ang) in word:
            tiles.append(self.edge_tile(s, t, et, ang))
            t += self.len[et]
            br.append(t)
        Ls = self.base_len if s == 0 else self.leg_len
        assert br[-1] == Ls, "word does not have the length of the side"
        return tiles, br


def tiles_consistent(G, tiles):
    """pairwise disjoint interiors (separating axis), all inside T; exact; True/False"""
    T = [G.P[0], G.P[1], G.P[2]]

    def orient(o, p, q):
        return G.cross(G.sub(p, o), G.sub(q, o))

    for V in tiles:
        for q in V:
            for i in range(3):
                if orient(T[i], T[(i + 1) % 3], q) < 0:
                    return False
    keys = set()
    for V in tiles:
        k = G.key(V)
        if k in keys:
            return False
        keys.add(k)

    def meet(X, Y):
        for P, Q in ((X, Y), (Y, X)):
            for i in range(3):
                o, q = P[i], P[(i + 1) % 3]
                if all(orient(o, q, Q[t]) <= 0 for t in range(3)):
                    return False
        return True
    L = list(tiles)
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            if meet(L[i], L[j]):
                return False
    return True


class Case:
    def __init__(self, G, name, fixed, sides, note=""):
        self.G, self.name, self.note = G, name, note
        seen, F_ = set(), []
        for V in fixed:
            k = G.key(V)
            if k not in seen:
                seen.add(k)
                F_.append(G.ccw(V))
        self.fixed = F_
        self.sides = sides            # dict side -> list of breakpoints (distances from the start vertex)

    def case_text(self):
        G = self.G
        L = ["CASE w3x4-case-v1", "NAME %s" % self.name, "TILE %d %d %d" % tuple(G.tile.sides),
             "TRI %d %d %d" % G.tri, "D %d" % G.D, "S %d" % G.S,
             "T0 %d %d %d %d %d %d" % (G.sc(G.P[0]) + G.sc(G.P[1]) + G.sc(G.P[2])),
             "F %d" % len(self.fixed)]
        for V in self.fixed:
            L.append("%d %d %d %d %d %d" % (G.sc(V[0]) + G.sc(V[1]) + G.sc(V[2])))
        L.append("W %d" % len(self.sides))
        for s in sorted(self.sides):
            pts = []
            for t in self.sides[s]:
                pts.extend(G.sc(G.point_on_side(s, t)))
            L.append("%d %d %s" % (s, len(self.sides[s]), " ".join(str(x) for x in pts)))
        L.append("END")
        return "\n".join(L) + "\n"

    def engine_block(self):
        G = self.G
        L = ["%d" % len(self.fixed)]
        for V in self.fixed:
            ed = [G.dir_index(V[e], V[(e + 1) % 3]) for e in range(3)]
            L.append("%d %d %d %d %d %d %d %d %d" % (G.sc(V[0]) + G.sc(V[1]) + G.sc(V[2]) + tuple(ed)))
        L.append("%d" % len(self.sides))
        for s in sorted(self.sides):
            pts = []
            for t in self.sides[s]:
                pts.extend(G.sc(G.point_on_side(s, t)))
            L.append("%d %d %s" % (s, len(self.sides[s]), " ".join(str(x) for x in pts)))
        return "\n".join(L) + "\n"


def instance_text(G, case, rule=1, sweep="long_rev", time_limit=60, node_limit=0, ngmax=10):
    tile, tri = G.tile, G.tri
    text, meta = L4.build(tile, tri, G.angles, G.K, G.S, rule=rule, sweep=sweep, time_limit=time_limit,
                          node_limit=node_limit, ngmax=ngmax)
    # replace the symmetry block (last part) by "0" and append the case block
    lines = text.rstrip("\n").split("\n")
    nsym = int(lines[-1 - int(meta["nsym"])])
    assert nsym == meta["nsym"]
    lines = lines[:len(lines) - 1 - nsym]
    return "\n".join(lines) + "\n0\n" + case.engine_block()


def parse_stats(txt):
    r, tiles = {}, []
    for line in txt.split("\n"):
        p = line.split()
        if not p:
            continue
        if p[0] == "TILE":
            tiles.append([int(x) for x in p[1:7]])
        elif len(p) == 2:
            try:
                r[p[0]] = p[1] if p[0] == "status" else (float(p[1]) if p[0] == "seconds" else int(p[1]))
            except ValueError:
                r[p[0]] = p[1]
    return r, tiles


def save_tiling(G, tiles, path):
    d = {"format": "a9-tiling-v1",
         "comment": "point (px,py) stands for the real point (px/S, py*sqrt(D)/S); each tile is [x0,y0,x1,y1,x2,y2]",
         "tile_sides": list(G.tile.sides), "D": G.D, "S": G.S, "N": G.N, "T_sides": list(G.tri),
         "T_angles_pqr": [list(a) for a in G.angles],
         "T_vertices": [list(G.sc(p)) for p in G.P], "tiles": tiles}
    with open(path, "w") as f:
        json.dump(d, f)


def run_case(G, case, workdir, tag, time_limit=60, rule=1, sweep="long_rev", check=True, keep=None,
             check_timeout=7200, cpus=None, ngmax=10, mem_kb=1500000, sol_path=None):
    """engine (+ checker through a fifo).  Returns a dict."""
    os.makedirs(workdir, exist_ok=True)
    inst = os.path.join(workdir, "inst_%s.txt" % tag)
    casef = os.path.join(workdir, "case_%s.txt" % tag)
    stats = os.path.join(workdir, "stats_%s.txt" % tag)
    chk = os.path.join(workdir, "check_%s.txt" % tag)
    with open(inst, "w") as f:
        f.write(instance_text(G, case, rule=rule, sweep=sweep, time_limit=time_limit, ngmax=ngmax))
    ctext = case.case_text()
    with open(casef, "w") as f:
        f.write(ctext)
    eng = ENG128 if G.wide else ENG64
    pre = ("taskset -c %s " % cpus) if cpus else ""
    lim = "ulimit -v %d; " % mem_kb
    t = time.time()
    res = dict(case=case.name, nfix=len(case.fixed), case_sha256=hashlib.sha256(ctext.encode()).hexdigest(),
               K=G.K, S=G.S, wide=G.wide, rule=rule, sweep=sweep, time_limit=time_limit)
    if not check:
        cout = keep[:-3] if (keep and keep.endswith(".gz")) else (keep or "/dev/null")
        cmd = "%s%stimeout %d %s %s < %s > %s 2>&1" % (lim, pre, int(time_limit * 2 + 60), eng, shlex.quote(cout),
                                                         shlex.quote(inst), shlex.quote(stats))
        subprocess.run(["bash", "-c", cmd])
        if keep and keep.endswith(".gz") and os.path.exists(cout):
            subprocess.run(["gzip", "-f", cout])
    else:
        fifo = os.path.join(workdir, "fifo_%s" % tag)
        if os.path.exists(fifo):
            os.unlink(fifo)
        os.mkfifo(fifo)
        e = "%s%stimeout %d %s %s < %s > %s 2>&1" % (lim, pre, int(time_limit * 2 + 60) + check_timeout, eng,
                                                       shlex.quote(fifo), shlex.quote(inst), shlex.quote(stats))
        ang = ";".join(",".join(str(x) for x in a) for a in G.angles)
        ck = "%stimeout %d python3 -I %s --tile %d %d %d --tri %d %d %d --angles '%s' --case %s -" % (
            (pre, check_timeout, shlex.quote(CHECKER)) + tuple(G.tile.sides) + tuple(G.tri) + (ang, shlex.quote(casef)))
        if keep:
            pipe = "tee >(gzip -c > %s) < %s | %s > %s 2>&1" % (shlex.quote(keep), shlex.quote(fifo), ck, shlex.quote(chk))
        else:
            pipe = "%s < %s > %s 2>&1" % (ck, shlex.quote(fifo), shlex.quote(chk))
        p = subprocess.run(["bash", "-c", "(%s) & %s; rc=$?; wait; exit $rc" % (e, pipe)])
        res["check_rc"] = p.returncode
        res["check"] = open(chk).read().strip()[-600:]
        res["accepted"] = (p.returncode == 0 and res["check"].startswith("VALID"))
        os.unlink(fifo)
    res["wall"] = round(time.time() - t, 2)
    st, tiles = parse_stats(open(stats).read())
    res.update(st)
    if "status" not in res:
        res["status"] = "ERROR"
        res["error"] = open(stats).read()[-400:]
    if tiles and sol_path:
        save_tiling(G, tiles, sol_path)
        res["tiling_file"] = sol_path
    for p_ in (inst, stats):
        if os.path.exists(p_):
            os.unlink(p_)
    return res
