#!/usr/bin/env python3
"""w3x4_certcheck.py -- CASE-BOUND extension of compute/w3e4_certcheck.py (agent block 520-529,
prefix w3x4).  Standard library only; shares no code with any search program.  Without --case it
behaves exactly as w3e4_certcheck.py (same checks, same theorem).  With --case CASEFILE:

    python3 -I w3x4_certcheck.py --tile a b c --tri A B C [--angles ...] --case CASEFILE FILE[.gz] | -

CASE FILE (text, every number an integer, same point convention as the certificate):
    CASE w3x4-case-v1
    NAME <word>
    TILE a b c                      must equal --tile
    TRI A B C                       must equal --tri
    D <D>                           must equal the recomputed D
    S <S>                           must equal the S of the certificate header
    T0 x0 y0 x1 y1 x2 y2            must equal the three header points of the certificate
    F <n>      then n lines  x0 y0 x1 y1 x2 y2        the FIXED tiles (each checked congruent to t)
    W <w>      then w lines  s nb x y x y ...         side s (T0[s] -> T0[s+1]) and its breakpoints
    END
The breakpoints of side s are checked to lie on the closed side, to start at T0[s], to end at
T0[s+1] and to increase strictly along the side.

THEOREM (case-bound soundness; proof in findings/F-523, an extension of F-430).  Let t, T be as in
w3e4_certcheck.py, let T0 be the triangle of the case file (checked congruent to T), F its fixed
tiles and, for each listed side s, P_0, ..., P_nb-1 its breakpoints.  Call a tiling of T0 by t
ADMISSIBLE if for every listed side s the tile edges lying on the closed side s are exactly the
segments P_i P_{i+1}.  If the program exits with status 0, then NO ADMISSIBLE TILING OF T0 BY t
CONTAINS EVERY TILE OF F.
Changes against w3e4_certcheck.py: (1) a new candidate reason "W s": the candidate has an edge
with both ends on the closed side s that is not one of the segments P_i P_{i+1} of side s;
(2) the final record must list a subset of F (instead of the empty set); (3) the reason "S"
(symmetry images) is refused in case mode; (4) the instance check of the header is unchanged.
The output line names the case (NAME, |F|, the words of the listed sides in units of the tile
sides, and the SHA-256 of the case file) so that a VALID line can be matched with the case list.

---- original docstring of w3e4_certcheck.py ----
w3e4_certcheck.py -- instance-bound checker for "no tiling" certificates (Erdos 634 workspace,
Wave 3, agent E4).  Standard library only.  Shares no code with any search program and none with
a9_certcheck.py (it reads the same record format, plus one optional reason type, S).

    python3 -I w3e4_certcheck.py --tile a b c --tri A B C [--angles "p,q,r;p,q,r;p,q,r"] FILE[.gz] | -

THEOREM (soundness; proof in findings/F-430).  Let a, b, c and A, B, C be the integers on the
command line.  If this program exits with status 0, then a, b, c are the sides of a triangle t,
A, B, C are the sides of a triangle T, and T is not a union of finitely many triangles congruent
to t with pairwise disjoint interiors.  (With --angles: moreover the angle of T opposite the
i-th listed side equals p_i*alpha + q_i*beta + r_i*gamma, alpha, beta, gamma opposite a, b, c.)

Everything the proof uses is computed here from the command line: D (squarefree part of
16*area(t)^2), e^{i alpha}, e^{i beta}, e^{i gamma}, N = area(T)/area(t), the set of angle sums
below 2 pi, the six candidates of a corner, the symmetries of T.  The header of the file is only
compared with these values; it is never a source of data, except for the scale S >= 1, the
position of T in the plane (checked to be a triangle with sides A, B, C) and the order in which
the three tile sides are numbered (checked to be a permutation of a, b, c).

Coordinates.  A file point (x, y) is the real point (x + y*sqrt(-D))/S.  A NOGOOD is a finite
set of triangles congruent to t that is contained in no tiling of T0 (T0 = the triangle of the
header).  Each record lists a set and one justification; the checker accepts the file only if
every record is justified and the last line names a justified record with the empty set.

    R id k (label x0 y0 x1 y1 x2 y2)*k P px py ex ey C m (v ch type val)*m
    R id k (label x0 y0 x1 y1 x2 y2)*k A px py ex ey rx ry
    FINAL id

Checks and the lemma each one relies on:
  [H]  instance and header (elementary).
  [L]  every listed triangle is congruent to t (three squared side lengths).
  [P]  corner record: p in T0; (iii) the directions just counterclockwise of e point into T0;
       (i) a listed tile or the outside of T0 has a cone at p with last ray e; (ii) one has a
       cone at p whose first ray r satisfies 0 < angle(e -> r) < pi.  Then by Lemma 1' of F-360
       (= Lemma 1 of F-190 in two-witness form) every tiling containing the listed tiles
       contains one of the six triangles with a vertex at p, an edge from p along e, on the left
       of e.  The six are recomputed here.  Each must be refuted:
         T    : it has a vertex strictly outside T0;
         O d  : it is not the listed tile d and its interior meets the interior of d
                (separating-axis test, Lemma 2 of F-190 / F-360 section 3);
         N g  : record g, verified earlier, lists a subset of (listed tiles + this candidate);
         S 8*g+j : the image of the set of record g under the symmetry number j of T0 is such
                a subset (a symmetry of T0 maps tilings of T0 to tilings of T0; j numbers the
                six permutations of the vertices, and the checker tests that number j preserves
                the three side lengths).
  [A]  angle record: a cone at p ends at e, a cone at p starts at r, e != r, the open wedge from
       e counterclockwise to r avoids the outside of T0, and its angle is not a sum
       i*alpha + j*beta + k*gamma in (0, 2 pi) (angle rule 4a of F-190 as re-derived in F-362
       section 2: the wedge is a union of whole cones of tiles, each a tile angle or pi).
  [F]  record ids strictly increase, references point backwards, FINAL is the last line.
Any malformed line, missing FINAL, trailing text or Python exception is a rejection (status 1).
"""
import sys, hashlib
from fractions import Fraction as Fr


class Reject(Exception):
    pass


def need(cond, msg):
    if not cond:
        raise Reject(msg)


def heron16(x, y, z):
    need(min(x, y, z) > 0 and x < y + z and y < x + z and z < x + y, "not the sides of a triangle: %s" % ((x, y, z),))
    return (x + y + z) * (-x + y + z) * (x - y + z) * (x + y - z)


def sq_split(h):
    """h = s*s*D with D squarefree"""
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


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def orient(o, p, q):
    return (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0])


def read_case(path):
    """parse a case file; returns (dict, sha256 of its bytes).  Pure parsing, no geometry."""
    raw = open(path, "rb").read()
    toks = raw.split(b"\n")
    lines = [l.split() for l in toks if l.strip()]
    need(lines[0] == [b"CASE", b"w3x4-case-v1"], "case: format line")
    need(lines[1][0] == b"NAME" and len(lines[1]) == 2, "case: NAME")
    need(lines[2][0] == b"TILE" and len(lines[2]) == 4, "case: TILE")
    need(lines[3][0] == b"TRI" and len(lines[3]) == 4, "case: TRI")
    need(lines[4][0] == b"D" and len(lines[4]) == 2, "case: D")
    need(lines[5][0] == b"S" and len(lines[5]) == 2, "case: S")
    need(lines[6][0] == b"T0" and len(lines[6]) == 7, "case: T0")
    need(lines[7][0] == b"F" and len(lines[7]) == 2, "case: F")
    nf = int(lines[7][1])
    need(nf >= 0, "case: F count")
    fixed = []
    for i in range(nf):
        l = lines[8 + i]
        need(len(l) == 6, "case: fixed tile line")
        fixed.append(tuple(int(x) for x in l))
    pos = 8 + nf
    need(lines[pos][0] == b"W" and len(lines[pos]) == 2, "case: W")
    nw = int(lines[pos][1])
    need(0 <= nw <= 3, "case: W count")
    sides = {}
    for i in range(nw):
        l = lines[pos + 1 + i]
        s, nb = int(l[0]), int(l[1])
        need(s in (0, 1, 2) and s not in sides, "case: side index")
        need(nb >= 2 and len(l) == 2 + 2 * nb, "case: breakpoints")
        sides[s] = [(int(l[2 + 2 * t]), int(l[3 + 2 * t])) for t in range(nb)]
    need(lines[pos + 1 + nw] == [b"END"] and len(lines) == pos + 2 + nw, "case: END")
    c = dict(name=lines[1][1].decode(), tile=tuple(int(x) for x in lines[2][1:]), tri=tuple(int(x) for x in lines[3][1:]),
             D=int(lines[4][1]), S=int(lines[5][1]), T0=tuple(int(x) for x in lines[6][1:]), fixed=fixed, sides=sides)
    return c, hashlib.sha256(raw).hexdigest()


def check(tile, tri, angles, stream, case=None):
    a, b, c = tile
    s, D = sq_split(heron16(a, b, c))
    sT, DT = sq_split(heron16(*tri))
    need(DT == D, "T does not live in the field of the tile (D differs)")
    need(sT % s == 0, "area(T)/area(tile) is not an integer")
    N = sT // s

    def dot(u, v):
        return u[0] * v[0] + D * u[1] * v[1]

    def samedir(u, v):
        return cross(u, v) == 0 and dot(u, v) > 0

    def sector(ref, u):
        """0: u along ref; 1: ccw angle ref->u in (0,pi); 2: opposite; 3: in (pi,2pi)"""
        cr = cross(ref, u)
        if cr:
            return 1 if cr > 0 else 3
        return 0 if dot(ref, u) > 0 else 2

    def before(ref, u, v):
        """ccw angle ref->u  <  ccw angle ref->v, both taken in [0, 2pi)"""
        su, sv = sector(ref, u), sector(ref, v)
        return su < sv if su != sv else (su in (1, 3) and cross(u, v) > 0)

    def mul(u, v):
        return (u[0] * v[0] - D * u[1] * v[1], u[0] * v[1] + u[1] * v[0])

    # ---- header ------------------------------------------------------------------------------
    sha = hashlib.sha256()
    first = stream.readline()
    sha.update(first)
    h = first.split()
    need(len(h) == 13 and h[0] == b"H", "header format")
    hD, S, s0, s1, s2, hN = (int(x) for x in h[1:7])
    need(hD == D and hN == N and S >= 1, "header D, N or S does not match the instance")
    side = (s0, s1, s2)
    need(sorted(side) == sorted(tile), "header tile is not the tile of the instance")
    M = 2 * a * b * c                     # all work is done in units 1/(S*M)
    U = S * M
    T0 = [(M * int(h[7 + 2 * i]), M * int(h[8 + 2 * i])) for i in range(3)]
    need(orient(*T0) > 0, "T is not counterclockwise")
    d2 = sorted(dot((T0[i][0] - T0[j][0], T0[i][1] - T0[j][1]), (T0[i][0] - T0[j][0], T0[i][1] - T0[j][1]))
                for i, j in ((0, 1), (1, 2), (2, 0)))
    need(d2 == sorted((U * x) ** 2 for x in tri), "header T does not have the sides of the instance")
    need(2 * orient(*T0) == N * s * U * U, "internal: area")
    # e^{i angle opposite side[i]} times M, as an integer pair; and unscaled as fractions num/den
    rot = []
    for i in range(3):
        o, p, q = side[i], side[(i + 1) % 3], side[(i + 2) % 3]
        rot.append(((p * p + q * q - o * o) * o, s * o))            # times M = 2*o*p*q
        need(dot(rot[i], rot[i]) == M * M and rot[i][1] > 0, "internal: unit vector")
    want = sorted((U * x) ** 2 for x in side)
    if case is not None:
        need(tuple(case["tile"]) == tuple(tile) and tuple(case["tri"]) == tuple(tri), "case: TILE/TRI differ from the instance")
        need(case["D"] == D and case["S"] == S, "case: D or S differs from the certificate")
        need(tuple(case["T0"]) == tuple(int(x) for x in h[7:13]), "case: T0 differs from the certificate header")
    # all sums i*alpha + j*beta + k*gamma in (0, 2pi), (i,j,k) != 0, as (e^{i phi}, [phi >= pi]):
    # from phi < pi the next sum is below 2pi, and is >= pi iff its imaginary part is <= 0;
    # from phi in [pi, 2pi) the next sum is below 2pi iff its imaginary part is < 0.
    unit = [(Fr(r[0], M), Fr(r[1], M)) for r in rot]
    sums = set()
    todo = []
    for u in unit:
        todo.append((u, 0))
    sums.update(todo)
    while todo:
        z, big = todo.pop()
        for u in unit:
            w = mul(z, u)
            if big == 0:
                st = (w, 0 if w[1] > 0 else 1)
            elif w[1] < 0:
                st = (w, 1)
            else:
                continue
            if st not in sums:
                sums.add(st)
                todo.append(st)
    # optional: the angle type of T
    if angles is not None:
        need(len(angles) == 3, "angles format")
        base = [None] * 3                 # unit vectors of alpha, beta, gamma in the order a, b, c
        for i in range(3):
            o, p, q = tile[i], tile[(i + 1) % 3], tile[(i + 2) % 3]
            base[i] = (Fr(p * p + q * q - o * o, 2 * p * q), Fr(s, 2 * p * q))
        for i in range(3):
            o, p, q = tri[i], tri[(i + 1) % 3], tri[(i + 2) % 3]
            target = (Fr(p * p + q * q - o * o, 2 * p * q), Fr(sT, 2 * p * q))
            z, half = (Fr(1), Fr(0)), 0
            need(len(angles[i]) == 3 and min(angles[i]) >= 0 and sum(angles[i]) > 0, "angles format")
            for j in range(3):
                for _ in range(angles[i][j]):
                    w = mul(z, base[j])
                    if w[1] < 0 or (w[1] == 0 and w[0] < 0):
                        half += 1
                        w = (-w[0], -w[1])
                    z = w
            need(half == 0 and z == target, "angle %d of T is not the stated combination" % i)
    # symmetries of T0: permutations of its vertices that preserve the side lengths
    AREA2 = orient(*T0)
    syms = []                             # syms[j] = images of the vertices, or None
    for perm in ((0, 1, 2), (1, 2, 0), (2, 0, 1), (0, 2, 1), (2, 1, 0), (1, 0, 2)):
        Q = [T0[perm[i]] for i in range(3)]
        if all(dot((T0[i][0] - T0[j][0], T0[i][1] - T0[j][1]), (T0[i][0] - T0[j][0], T0[i][1] - T0[j][1])) ==
               dot((Q[i][0] - Q[j][0], Q[i][1] - Q[j][1]), (Q[i][0] - Q[j][0], Q[i][1] - Q[j][1]))
               for i, j in ((0, 1), (1, 2), (2, 0))):
            syms.append(Q)
        else:
            syms.append(None)

    def image(Q, pt):
        """image of pt under the affine map T0[i] -> Q[i] (an isometry, because it maps the
        triangle T0 to a triangle with the same three side lengths); None if not on the grid"""
        l0, l1, l2 = orient(pt, T0[1], T0[2]), orient(T0[0], pt, T0[2]), orient(T0[0], T0[1], pt)
        x = l0 * Q[0][0] + l1 * Q[1][0] + l2 * Q[2][0]
        y = l0 * Q[0][1] + l1 * Q[1][1] + l2 * Q[2][1]
        if x % AREA2 or y % AREA2:
            return None
        return (x // AREA2, y // AREA2)

    # ---- tiles are interned: raw six numbers -> id; id -> ccw vertices, sorted vertex key -------
    raw_id, key_id, tccw, tkey = {}, {}, [], []

    def intern(raw):
        i = raw_id.get(raw)
        if i is not None:
            return i
        pts = [(M * raw[0], M * raw[1]), (M * raw[2], M * raw[3]), (M * raw[4], M * raw[5])]
        o = orient(*pts)
        need(o != 0, "degenerate listed tile")
        if o < 0:
            pts[1], pts[2] = pts[2], pts[1]
        need(sorted(dot((pts[i][0] - pts[j][0], pts[i][1] - pts[j][1]), (pts[i][0] - pts[j][0], pts[i][1] - pts[j][1]))
                    for i, j in ((0, 1), (1, 2), (2, 0))) == want, "[L] a listed tile is not congruent to the tile")
        k = tuple(sorted(pts))
        i = key_id.get(k)
        if i is None:
            i = len(tccw)
            key_id[k] = i
            tccw.append(tuple(pts))
            tkey.append(k)
        raw_id[raw] = i
        return i

    def cone(t, p):
        """(first ray, last ray) of the cone at p of the ccw triangle t; None if p is not on its boundary"""
        for i in range(3):
            if t[i] == p:
                j, k = (i + 1) % 3, (i + 2) % 3
                return ((t[j][0] - p[0], t[j][1] - p[1]), (t[k][0] - p[0], t[k][1] - p[1]))
        for i in range(3):
            A, B = t[i], t[(i + 1) % 3]
            if orient(A, B, p) == 0:
                d = (B[0] - A[0], B[1] - A[1])
                if dot((p[0] - A[0], p[1] - A[1]), d) > 0 and dot((p[0] - B[0], p[1] - B[1]), d) < 0:
                    return (d, (-d[0], -d[1]))
        return None

    def interiors_meet(X, Y):
        for P, Q in ((X, Y), (Y, X)):
            for i in range(3):
                o, q = P[i], P[(i + 1) % 3]
                if orient(o, q, Q[0]) <= 0 and orient(o, q, Q[1]) <= 0 and orient(o, q, Q[2]) <= 0:
                    return False
        return True

    F_ids = frozenset()
    W_segs, W_words = {}, {}
    if case is not None:
        F_ids = frozenset(intern(t) for t in case["fixed"])
        need(len(F_ids) == len(case["fixed"]), "case: a fixed tile is listed twice")
        for s_, pts in case["sides"].items():
            A_, B_ = T0[s_], T0[(s_ + 1) % 3]
            d_ = (B_[0] - A_[0], B_[1] - A_[1])
            P = [(M * x, M * y) for (x, y) in pts]
            need(P[0] == A_ and P[-1] == B_, "case: side %d breakpoints do not start/end at its vertices" % s_)
            par = []
            for q in P:
                need(orient(A_, B_, q) == 0, "case: breakpoint off side %d" % s_)
                par.append(dot((q[0] - A_[0], q[1] - A_[1]), d_))
            need(all(par[i] < par[i + 1] for i in range(len(par) - 1)), "case: side %d breakpoints not increasing" % s_)
            W_segs[s_] = set(tuple(sorted((P[i], P[i + 1]))) for i in range(len(P) - 1))
            wd = []
            for i in range(len(P) - 1):
                l2 = dot((P[i + 1][0] - P[i][0], P[i + 1][1] - P[i][1]), (P[i + 1][0] - P[i][0], P[i + 1][1] - P[i][1]))
                nm = [n_ for n_, x_ in zip("abc", tile) if (U * x_) ** 2 == l2]
                wd.append(nm[0] if nm else "?")
            W_words[s_] = "".join(wd)

    def on_closed_side(s_, q):
        A_, B_ = T0[s_], T0[(s_ + 1) % 3]
        if orient(A_, B_, q) != 0:
            return False
        d_ = (B_[0] - A_[0], B_[1] - A_[1])
        return dot((q[0] - A_[0], q[1] - A_[1]), d_) >= 0 and dot((q[0] - B_[0], q[1] - B_[1]), d_) <= 0

    sets = {}                 # record id -> frozenset of tile ids
    last_id = 0
    nrec = 0
    final = None
    for line in stream:
        sha.update(line)
        tok = line.split()
        if not tok:
            continue
        need(final is None, "[F] text after the FINAL line")
        if tok[0] == b"FINAL":
            need(len(tok) == 2, "FINAL format")
            final = int(tok[1])
            continue
        need(tok[0] == b"R", "unknown line")
        rid, k = int(tok[1]), int(tok[2])
        need(rid > last_id and k >= 0, "[F] record ids must increase")
        last_id = rid
        pos = 3
        listed = {}
        for _ in range(k):
            lab = int(tok[pos])
            need(lab not in listed, "record %d: label used twice" % rid)
            need(len(tok) > pos + 6, "record %d: truncated" % rid)
            listed[lab] = intern(tuple(int(x) for x in tok[pos + 1:pos + 7]))
            pos += 7
        S_ids = frozenset(listed.values())
        kind = tok[pos]
        p = (M * int(tok[pos + 1]), M * int(tok[pos + 2]))
        e = (int(tok[pos + 3]), int(tok[pos + 4]))
        need(dot(e, e) == S * S, "record %d: e is not a unit vector" % rid)
        pos += 5
        # position of p in T0 and the cone of the outside of T0
        side_or = [orient(T0[i], T0[(i + 1) % 3], p) for i in range(3)]
        need(min(side_or) >= 0, "record %d: p is outside T" % rid)
        zero = [i for i in range(3) if side_or[i] == 0]
        cones = []
        into_T = True                               # (iii)
        if len(zero) == 2:                          # p is the vertex common to sides zero[0], zero[1]
            v = zero[1] if (zero[0] + 1) % 3 == zero[1] else zero[0]
            need(T0[v] == p, "internal: vertex")
            nxt = (T0[(v + 1) % 3][0] - p[0], T0[(v + 1) % 3][1] - p[1])
            prv = (T0[(v + 2) % 3][0] - p[0], T0[(v + 2) % 3][1] - p[1])
            cones.append((prv, nxt))
            into_T = cross(nxt, e) >= 0 and cross(e, prv) > 0
        elif len(zero) == 1:
            i = zero[0]
            u = (T0[(i + 1) % 3][0] - T0[i][0], T0[(i + 1) % 3][1] - T0[i][1])
            cones.append(((-u[0], -u[1]), u))
            into_T = cross(u, e) > 0 or samedir(u, e)
        outside = cones[0] if cones else None
        for i in S_ids:
            cn = cone(tccw[i], p)
            if cn is not None:
                cones.append(cn)
        need(any(samedir(cn[1], e) for cn in cones), "record %d: no cone ends at e" % rid)
        if kind == b"A":
            need(len(tok) == pos + 2, "record %d: format" % rid)
            r = (int(tok[pos]), int(tok[pos + 1]))
            need(dot(r, r) == S * S, "record %d: r is not a unit vector" % rid)
            need(not samedir(e, r), "record %d: empty wedge" % rid)
            need(any(samedir(cn[0], r) for cn in cones), "record %d: no cone starts at r" % rid)
            if outside is not None:
                f, l = outside
                need(not samedir(f, e) and not before(e, f, r) and not before(f, e, l),
                     "record %d: the wedge meets the outside of T" % rid)
            z = mul(r, (e[0], -e[1]))
            st = ((Fr(z[0], S * S), Fr(z[1], S * S)), 0 if cross(e, r) > 0 else 1)
            need(st not in sums, "record %d: the wedge angle is a sum of tile angles" % rid)
        else:
            need(kind == b"P" and tok[pos] == b"C", "record %d: format" % rid)
            m = int(tok[pos + 1])
            pos += 2
            need(len(tok) == pos + 4 * m, "record %d: format" % rid)
            need(into_T, "record %d: (iii) the left of e at p is outside T" % rid)
            need(any(cross(e, cn[0]) > 0 for cn in cones), "record %d: (ii) no cone starts in (e, e+pi)" % rid)
            cand = {}
            for v in range(3):
                er = mul(e, rot[v])                           # (e rotated by the angle at v) * S * M
                for ch in range(2):
                    x, y = ((v + 2) % 3, (v + 1) % 3) if ch else ((v + 1) % 3, (v + 2) % 3)
                    Z = (p, (p[0] + side[x] * M * e[0], p[1] + side[x] * M * e[1]),
                         (p[0] + side[y] * er[0], p[1] + side[y] * er[1]))
                    cand[(v, ch)] = (Z, key_id.get(tuple(sorted(Z)), -1), tuple(sorted(Z)))
            done = set()
            for j in range(m):
                v, ch, typ, val = int(tok[pos]), int(tok[pos + 1]), tok[pos + 2], int(tok[pos + 3])
                pos += 4
                Z, zid, zkey = cand[(v, ch)]
                if typ == b"T":
                    need(any(orient(T0[i], T0[(i + 1) % 3], q) < 0 for q in Z for i in range(3)),
                         "record %d: candidate (%d,%d) is inside T" % (rid, v, ch))
                elif typ == b"O":
                    need(val in listed and listed[val] != zid and interiors_meet(Z, tccw[listed[val]]),
                         "record %d: candidate (%d,%d) does not overlap tile %d" % (rid, v, ch, val))
                elif typ == b"N":
                    need(val in sets and val < rid, "record %d: [F] reference to record %d" % (rid, val))
                    need(all(i in S_ids or i == zid for i in sets[val]),
                         "record %d: record %d is not inside S + candidate (%d,%d)" % (rid, val, v, ch))
                elif typ == b"W":
                    need(case is not None and val in W_segs, "record %d: W reason without a prescribed side %d" % (rid, val))
                    bad = False
                    for i_ in range(3):
                        q1, q2 = Z[i_], Z[(i_ + 1) % 3]
                        if on_closed_side(val, q1) and on_closed_side(val, q2) and tuple(sorted((q1, q2))) not in W_segs[val]:
                            bad = True
                    need(bad, "record %d: candidate (%d,%d) has no unprescribed edge on side %d" % (rid, v, ch, val))
                elif typ == b"S":
                    need(case is None, "record %d: symmetry reason refused in case mode" % rid)
                    g, j2 = val >> 3, val & 7
                    need(g in sets and g < rid and j2 < 6 and syms[j2] is not None, "record %d: [F] reference %d" % (rid, val))
                    for i in sets[g]:
                        im = [image(syms[j2], q) for q in tccw[i]]
                        need(None not in im, "record %d: image off the grid" % rid)
                        ii = key_id.get(tuple(sorted(im)), -2)
                        need(ii in S_ids or tuple(sorted(im)) == zkey,
                             "record %d: image of record %d is not inside S + candidate (%d,%d)" % (rid, g, v, ch))
                else:
                    raise Reject("record %d: unknown reason" % rid)
                done.add(zkey)
            need(all(c[2] in done for c in cand.values()), "record %d: a candidate is not refuted" % rid)
        sets[rid] = S_ids
        nrec += 1
    need(final is not None, "[F] no FINAL line (truncated file?)")
    if case is None:
        need(final in sets and len(sets[final]) == 0, "[F] the final record is not the empty nogood")
    else:
        need(final in sets and sets[final] <= F_ids, "[F] the final record is not a subset of the fixed tiles")
    return dict(records=nrec, N=N, D=D, S=S, sha256=sha.hexdigest(), tiles=len(tccw),
                final_size=len(sets[final]), words=W_words, nfixed=len(F_ids))


def main(argv):
    try:
        import argparse
        ap = argparse.ArgumentParser()
        ap.add_argument("--tile", nargs=3, type=int, required=True)
        ap.add_argument("--tri", nargs=3, type=int, required=True)
        ap.add_argument("--angles")
        ap.add_argument("--case")
        ap.add_argument("file")
        a = ap.parse_args(argv)
        ang = None
        if a.angles:
            ang = [tuple(int(x) for x in t.split(",")) for t in a.angles.split(";")]
        if a.file == "-":
            f = sys.stdin.buffer
        elif a.file.endswith(".gz"):
            import gzip
            f = gzip.open(a.file, "rb")
        else:
            f = open(a.file, "rb")
        case, case_sha = (None, None)
        if a.case:
            case, case_sha = read_case(a.case)
        res = check(tuple(a.tile), tuple(a.tri), ang, f, case)
    except SystemExit:
        print("INVALID: usage")
        return 1
    except BaseException as ex:          # any failure whatsoever is a rejection
        print("INVALID: %s: %s" % (type(ex).__name__, ex))
        return 1
    if not a.case:
        print("VALID: tile (%d, %d, %d), T (%d, %d, %d), N = %d: no tiling.  %d records, %d distinct tiles, sha256 %s" % (
            tuple(a.tile) + tuple(a.tri) + (res["N"], res["records"], res["tiles"], res["sha256"])))
    else:
        print("VALID: tile (%d, %d, %d), T (%d, %d, %d), N = %d: case %s: no admissible tiling contains the %d fixed tiles "
              "(final nogood uses %d of them); prescribed sides %s; case sha256 %s.  %d records, %d distinct tiles, sha256 %s" % (
                  tuple(a.tile) + tuple(a.tri) + (res["N"], case["name"], res["nfixed"], res["final_size"],
                  " ".join("%d:%s" % kv for kv in sorted(res["words"].items())) or "none", case_sha,
                  res["records"], res["tiles"], res["sha256"])))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
