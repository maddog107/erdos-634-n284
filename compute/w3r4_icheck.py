#!/usr/bin/env python3
"""w3r4_icheck.py -- INDEPENDENT re-implementation (referee block 540-549) of the case-bound
certificate semantics of F-523.  Written from the statement of F-430/F-523 and the record format
only; imports nothing from the workspace and shares no code with w3e4/w3x4_certcheck.py.

    python3 -I w3r4_icheck.py --tile a b c --tri A B C --case CASEFILE CERT[.gz]

Claim checked (case mode only): no tiling of T0 by t whose tile edges on each listed side are
exactly the prescribed segments contains every tile of F.

Differences in method from the provided checker (on purpose):
  * the six candidates of a corner record are built from the TILE sides (angle at p, the two
    adjacent sides in both orders); the (v, ch) labels of the file are used only as a hint: a
    reason is first tried on its labelled candidate (documented convention), and if it fails there
    it is tried on every other candidate; what is required is that each of the six candidates has
    at least one valid reason;
  * angle records: the set of tile-angle sums is enumerated as integer triples (i, j, k) with
    i*alpha + j*beta + k*gamma < 2*pi (floating point with a wide margin, exact tie-break), and the
    wedge angle is matched EXACTLY by its direction (rational pair) plus a float comparison that
    only separates multiples of 2*pi;
  * the outside test of an angle record is "the open arc of the outside of T0 does not meet the
    open wedge", derived directly from the proof (it turns out to be the same three comparisons
    as A2 of F-430);
  * the symmetry reason S is not implemented (refused), the final record must be a subset of F;
  * only the sets of records that are referenced later are stored (two passes over the file).
Exit status 0 and a line "IVALID ..." on acceptance; status 1 and "IREJECT: reason" otherwise.
"""
import sys, gzip, hashlib, math
from fractions import Fraction as Fr


class Bad(Exception):
    pass


def req(c, msg):
    if not c:
        raise Bad(msg)


def opn(path):
    return gzip.open(path, "rb") if path.endswith(".gz") else open(path, "rb")


def squarefree_split(n):
    """n = q^2 * d with d squarefree; returns (q, d)"""
    q, d, f = 1, 1, 2
    while f * f <= n:
        e = 0
        while n % f == 0:
            n //= f
            e += 1
        q *= f ** (e // 2)
        if e % 2:
            d *= f
        f += 1 if f == 2 else 2
    return q, d * n


def area16(x, y, z):
    req(x > 0 and y > 0 and z > 0 and x + y > z and y + z > x and z + x > y, "not a triangle %r" % ((x, y, z),))
    return (x + y + z) * (x + y - z) * (x - y + z) * (-x + y + z)


def parse_case(path):
    raw = open(path, "rb").read()
    L = [ln.split() for ln in raw.decode("ascii").split("\n") if ln.strip()]
    req(L[0] == ["CASE", "w3x4-case-v1"], "case header")
    kv = {}
    for i, key in enumerate(["NAME", "TILE", "TRI", "D", "S", "T0", "F"], start=1):
        req(L[i][0] == key, "case line %s" % key)
        kv[key] = L[i][1:]
    nf = int(kv["F"][0])
    req(nf >= 0 and len(kv["NAME"]) == 1, "case F/NAME")
    F = []
    for i in range(nf):
        row = L[8 + i]
        req(len(row) == 6, "case fixed tile")
        F.append(tuple(int(x) for x in row))
    w = L[8 + nf]
    req(w[0] == "W" and len(w) == 2, "case W")
    nw = int(w[1])
    req(0 <= nw <= 3, "case W count")
    sides = {}
    for i in range(nw):
        row = L[9 + nf + i]
        s, nb = int(row[0]), int(row[1])
        req(s in (0, 1, 2) and s not in sides and nb >= 2 and len(row) == 2 + 2 * nb, "case side line")
        sides[s] = [(int(row[2 + 2 * t]), int(row[3 + 2 * t])) for t in range(nb)]
    req(L[9 + nf + nw] == ["END"] and len(L) == 10 + nf + nw, "case END")
    return dict(name=kv["NAME"][0], tile=tuple(int(x) for x in kv["TILE"]), tri=tuple(int(x) for x in kv["TRI"]),
                D=int(kv["D"][0]), S=int(kv["S"][0]), T0=tuple(int(x) for x in kv["T0"]), F=F, sides=sides), \
        hashlib.sha256(raw).hexdigest()


def referenced_records(path):
    """first pass: ids of records referenced by an N reason, and the FINAL id"""
    refs, fin = set(), None
    with opn(path) as f:
        f.readline()
        for line in f:
            t = line.split()
            if not t:
                continue
            if t[0] == b"FINAL":
                fin = int(t[1])
                continue
            k = int(t[2])
            pos = 3 + 7 * k
            if t[pos] == b"P":
                m = int(t[pos + 6])
                q = pos + 7
                for _ in range(m):
                    if t[q + 2] == b"N":
                        refs.add(int(t[q + 3]))
                    q += 4
    if fin is not None:
        refs.add(fin)
    return refs


def run(tile, tri, casepath, certpath):
    a, b, c = tile
    sides_t = {"a": a, "b": b, "c": c}
    q_t, D = squarefree_split(area16(a, b, c))          # 16 area(t)^2 = q_t^2 D
    q_T, D_T = squarefree_split(area16(*tri))
    req(D_T == D and q_T % q_t == 0, "T and t incompatible")
    N = q_T // q_t
    case, case_sha = parse_case(casepath)
    req(case["tile"] == tuple(tile) and case["tri"] == tuple(tri) and case["D"] == D, "case instance mismatch")

    # exact unit vectors e^{i theta} as (cos, sin/sqrt(D)) for the angle opposite each tile side:
    # angle opposite side o with adjacent sides p, q: cos = (p^2+q^2-o^2)/(2pq), sin = 2 area/(pq) = q_t sqrt(D)/(2pq)
    ang = {}
    for o_name, o in sides_t.items():
        p_, q_ = [sides_t[n] for n in "abc" if n != o_name]
        ang[o_name] = ((Fr(p_ * p_ + q_ * q_ - o * o, 2 * p_ * q_), Fr(q_t, 2 * p_ * q_)), (p_, q_), 2 * p_ * q_)

    def cmul(x, y):
        return (x[0] * y[0] - D * x[1] * y[1], x[0] * y[1] + x[1] * y[0])
    for nm in "abc":
        z = ang[nm][0]
        req(z[0] * z[0] + D * z[1] * z[1] == 1, "internal unit")
    # all (i,j,k) != 0 with i*alpha+j*beta+k*gamma < 2pi: exact direction -> list of float angles
    fl = {nm: math.atan2(float(ang[nm][0][1]) * math.sqrt(D), float(ang[nm][0][0])) for nm in "abc"}
    req(abs(fl["a"] + fl["b"] + fl["c"] - math.pi) < 1e-12, "internal angle sum")
    sums = {}
    lim = [int(2 * math.pi / fl[nm]) + 1 for nm in "abc"]
    pw = {}
    for nm in "abc":
        pw[nm] = [(Fr(1), Fr(0))]
        for _ in range(lim["abc".index(nm)]):
            pw[nm].append(cmul(pw[nm][-1], ang[nm][0]))
    for i in range(lim[0] + 1):
        for j in range(lim[1] + 1):
            for k in range(lim[2] + 1):
                if i + j + k == 0:
                    continue
                phi = i * fl["a"] + j * fl["b"] + k * fl["c"]
                if phi > 2 * math.pi + 1e-6:
                    continue
                z = cmul(cmul(pw["a"][i], pw["b"][j]), pw["c"][k])
                if abs(phi - 2 * math.pi) <= 1e-6:
                    # exactly 2pi iff z == 1 (then excluded: the interval is open); else it is < 2pi or > 2pi
                    # by a tiny amount, which floats cannot decide reliably -> refuse to decide
                    if z == (Fr(1), Fr(0)):
                        continue
                    raise Bad("internal: angle sum too close to 2pi to decide in floats")
                sums.setdefault(z, []).append(phi)

    # ---- header
    fh = opn(certpath)
    sha = hashlib.sha256()
    head = fh.readline()
    sha.update(head)
    h = head.split()
    req(len(h) == 13 and h[0] == b"H", "header")
    hD, S, hs0, hs1, hs2, hN = (int(x) for x in h[1:7])
    req(hD == D and hN == N and S >= 1, "header D/N/S")
    req(sorted((hs0, hs1, hs2)) == sorted(tile), "header tile")
    hside = (hs0, hs1, hs2)
    req(case["S"] == S and case["T0"] == tuple(int(x) for x in h[7:13]), "case S/T0 differ from header")
    # scale: Q = lcm of the denominators 2pq, so every candidate vertex is an integer pair
    Q = 1
    for nm in "abc":
        Q = Q * ang[nm][2] // math.gcd(Q, ang[nm][2])
    T = [(Q * int(h[7 + 2 * i]), Q * int(h[8 + 2 * i])) for i in range(3)]

    def cr(u, v):
        return u[0] * v[1] - u[1] * v[0]

    def dt(u, v):
        return u[0] * v[0] + D * u[1] * v[1]

    def sub(u, v):
        return (u[0] - v[0], u[1] - v[1])

    def ori(o, p, q):
        return cr(sub(p, o), sub(q, o))
    req(ori(*T) > 0, "T0 not counterclockwise")
    req(sorted(dt(sub(T[i], T[(i + 1) % 3]), sub(T[i], T[(i + 1) % 3])) for i in range(3)) ==
        sorted((Q * S * x) ** 2 for x in tri), "T0 sides")
    tile_d2 = sorted((Q * S * x) ** 2 for x in tile)

    def same(u, v):
        return cr(u, v) == 0 and dt(u, v) > 0

    def half(ref, u):
        x = cr(ref, u)
        if x > 0 or (x == 0 and dt(ref, u) > 0):
            return 0
        return 1

    def lt(ref, u, v):
        """ccw angle ref->u < ccw angle ref->v (both in [0, 2pi))"""
        hu, hv = half(ref, u), half(ref, v)
        if hu != hv:
            return hu < hv
        if same(ref, u):
            return not same(ref, v)
        return cr(u, v) > 0

    # ---- tiles
    tid, tri_of = {}, []

    def tile_id(six):
        P = [(Q * six[0], Q * six[1]), (Q * six[2], Q * six[3]), (Q * six[4], Q * six[5])]
        key = frozenset(P)
        i = tid.get(key)
        if i is not None:
            return i
        req(len(key) == 3, "repeated vertex")
        o = ori(*P)
        req(o != 0, "degenerate triangle")
        if o < 0:
            P = [P[0], P[2], P[1]]
        req(sorted(dt(sub(P[i], P[(i + 1) % 3]), sub(P[i], P[(i + 1) % 3])) for i in range(3)) == tile_d2,
            "listed triangle not congruent to the tile")
        tid[key] = len(tri_of)
        tri_of.append(tuple(P))
        return tid[key]

    Fids = set(tile_id(x) for x in case["F"])
    req(len(Fids) == len(case["F"]), "fixed tile repeated")
    segs = {}
    for s_, pts in case["sides"].items():
        A_, B_ = T[s_], T[(s_ + 1) % 3]
        P = [(Q * x, Q * y) for x, y in pts]
        req(P[0] == A_ and P[-1] == B_, "side breakpoints do not run from vertex to vertex")
        d_ = sub(B_, A_)
        par = []
        for p_ in P:
            req(ori(A_, B_, p_) == 0, "breakpoint off the side")
            par.append(dt(sub(p_, A_), d_))
        req(all(par[i] < par[i + 1] for i in range(len(par) - 1)), "breakpoints not increasing")
        segs[s_] = set(frozenset((P[i], P[i + 1])) for i in range(len(P) - 1))

    def on_side(s_, p_):
        A_, B_ = T[s_], T[(s_ + 1) % 3]
        if ori(A_, B_, p_) != 0:
            return False
        d_ = sub(B_, A_)
        return 0 <= dt(sub(p_, A_), d_) <= dt(d_, d_)

    def cone(t_, p_):
        for i in range(3):
            if t_[i] == p_:
                return (sub(t_[(i + 1) % 3], p_), sub(t_[(i + 2) % 3], p_))
        for i in range(3):
            A_, B_ = t_[i], t_[(i + 1) % 3]
            d_ = sub(B_, A_)
            if ori(A_, B_, p_) == 0 and 0 < dt(sub(p_, A_), d_) < dt(d_, d_):
                return (d_, (-d_[0], -d_[1]))
        return None

    def overlap(X, Y):
        for P, R in ((X, Y), (Y, X)):
            for i in range(3):
                o, q = P[i], P[(i + 1) % 3]
                if ori(o, q, R[0]) <= 0 and ori(o, q, R[1]) <= 0 and ori(o, q, R[2]) <= 0:
                    return False
        return True

    # rotation numerators: for angle opposite tile side nm, (Q/den)*(cos*den, sin'*den) as integers
    rotint = {}
    for nm in "abc":
        (cz, sz), (p_, q_), den = ang[nm]
        rotint[nm] = (int(cz * den) * (Q // den), int(sz * den) * (Q // den))   # = Q * e^{i theta}

    keep = referenced_records(certpath)
    sets = {}
    last = 0
    nrec = 0
    final = None
    nfallback = 0
    for line in fh:
        sha.update(line)
        t = line.split()
        if not t:
            continue
        req(final is None, "text after FINAL")
        if t[0] == b"FINAL":
            req(len(t) == 2, "FINAL format")
            final = int(t[1])
            continue
        req(t[0] == b"R", "unknown line")
        rid, k = int(t[1]), int(t[2])
        req(rid > last and k >= 0, "record ids")
        last = rid
        lab = {}
        pos = 3
        for _ in range(k):
            req(len(t) >= pos + 7, "truncated")
            l_ = int(t[pos])
            req(l_ not in lab, "label twice")
            lab[l_] = tile_id(tuple(int(x) for x in t[pos + 1:pos + 7]))
            pos += 7
        Sset = frozenset(lab.values())
        kind = t[pos]
        p = (Q * int(t[pos + 1]), Q * int(t[pos + 2]))
        e = (int(t[pos + 3]), int(t[pos + 4]))
        req(dt(e, e) == S * S, "e not unit")
        pos += 5
        o3 = [ori(T[i], T[(i + 1) % 3], p) for i in range(3)]
        req(min(o3) >= 0, "p outside T0")
        on = [i for i in range(3) if o3[i] == 0]
        cones = []
        outside = None
        inward = True
        if len(on) == 2:
            v = [i for i in range(3) if T[i] == p]
            req(len(v) == 1, "internal vertex")
            v = v[0]
            nx, pv = sub(T[(v + 1) % 3], p), sub(T[(v + 2) % 3], p)
            outside = (pv, nx)
            # just ccw of e is inside iff e in [nx, pv)
            inward = (same(e, nx) or lt(nx, e, pv)) and not same(e, pv)
        elif len(on) == 1:
            i = on[0]
            u = sub(T[(i + 1) % 3], T[i])
            outside = ((-u[0], -u[1]), u)
            inward = half(u, e) == 0
        if outside is not None:
            cones.append(outside)
        for i in Sset:
            cn = cone(tri_of[i], p)
            if cn is not None:
                cones.append(cn)
        req(any(same(cn[1], e) for cn in cones), "rec %d: (i) no cone ends at e" % rid)
        if kind == b"A":
            req(len(t) == pos + 2, "A format")
            r = (int(t[pos]), int(t[pos + 1]))
            req(dt(r, r) == S * S, "r not unit")
            req(not same(e, r), "empty wedge")
            req(any(same(cn[0], r) for cn in cones), "rec %d: no cone starts at r" % rid)
            if outside is not None:
                f_, l_ = outside
                # open arcs (f_, l_) and (e, r) disjoint:  f_ != e, angle(e->f_) >= angle(e->r),
                # angle(f_->l_) <= angle(f_->e)
                ok = (not same(f_, e)) and (not lt(e, f_, r)) and (not lt(f_, e, l_))
                req(ok, "rec %d: wedge meets the outside" % rid)
            # wedge direction r * conj(e) / S^2
            zx = Fr(r[0] * e[0] + D * r[1] * e[1], S * S)
            zy = Fr(r[1] * e[0] - r[0] * e[1], S * S)
            om = math.atan2(float(zy) * math.sqrt(D), float(zx))
            if om <= 0:
                om += 2 * math.pi
            hit = any(abs(phi - om) < 1e-6 for phi in sums.get((zx, zy), []))
            req(not hit, "rec %d: wedge angle is a sum of tile angles" % rid)
        else:
            req(kind == b"P" and t[pos] == b"C", "P format")
            m = int(t[pos + 1])
            pos += 2
            req(len(t) == pos + 4 * m, "P length")
            req(inward, "rec %d: (iii) fails" % rid)
            req(any(cr(e, cn[0]) > 0 for cn in cones), "rec %d: (ii) fails" % rid)
            # six candidates, built from the tile: angle opposite nm at p, adjacent sides (x, y) in both orders
            cands = []
            for nm in "abc":
                (p_, q_) = ang[nm][1]
                rx, ry = rotint[nm]
                er = (e[0] * rx - D * e[1] * ry, e[0] * ry + e[1] * rx)      # Q * e * e^{i theta}
                for (x_, y_) in ((p_, q_), (q_, p_)):
                    V1 = (p[0] + Q * x_ * e[0], p[1] + Q * x_ * e[1])
                    V2 = (p[0] + y_ * er[0], p[1] + y_ * er[1])
                    Z = (p, V1, V2)
                    cands.append((Z, frozenset(Z), nm, x_))
            # documented label -> candidate (hint only)
            hint = {}
            for v in range(3):
                o = hside[v]
                x_, y_ = hside[(v + 1) % 3], hside[(v + 2) % 3]
                nm = [n for n in "abc" if sides_t[n] == o][0]
                for ch, xx in ((0, x_), (1, y_)):
                    for ci, cd in enumerate(cands):
                        if cd[2] == nm and cd[3] == xx:
                            hint[(v, ch)] = ci

            def valid(cd, typ, val):
                Z, key, _, _ = cd
                zid = tid.get(key, -1)
                if typ == b"T":
                    return any(ori(T[i], T[(i + 1) % 3], qq) < 0 for qq in Z for i in range(3))
                if typ == b"O":
                    if val not in lab or lab[val] == zid:
                        return False
                    X = tri_of[lab[val]]
                    Zc = Z if ori(*Z) > 0 else (Z[0], Z[2], Z[1])
                    return overlap(Zc, X)
                if typ == b"N":
                    g = sets.get(val)
                    if g is None or val >= rid:
                        return False
                    return all(i in Sset or i == zid for i in g)
                if typ == b"W":
                    if val not in segs:
                        return False
                    for i in range(3):
                        q1, q2 = Z[i], Z[(i + 1) % 3]
                        if on_side(val, q1) and on_side(val, q2) and frozenset((q1, q2)) not in segs[val]:
                            return True
                    return False
                return False          # S and anything else: refused

            refuted = [False] * 6
            q = pos
            for _ in range(m):
                v, ch, typ, val = int(t[q]), int(t[q + 1]), t[q + 2], int(t[q + 3])
                q += 4
                req(typ in (b"T", b"O", b"N", b"W"), "rec %d: reason %r refused" % (rid, typ))
                ci = hint.get((v, ch))
                if ci is not None and valid(cands[ci], typ, val):
                    refuted[ci] = True
                    continue
                nfallback += 1
                hit = False
                for cj in range(6):
                    if valid(cands[cj], typ, val):
                        refuted[cj] = True
                        hit = True
                req(hit, "rec %d: reason %s %d refutes no candidate" % (rid, typ.decode(), val))
            req(all(refuted), "rec %d: a candidate is not refuted" % rid)
        if rid in keep:
            sets[rid] = Sset
        nrec += 1
    req(final is not None, "no FINAL")
    req(final in sets, "FINAL refers to no verified record")
    req(sets[final] <= Fids, "final set not inside F")
    return dict(name=case["name"], case_sha=case_sha, sha=sha.hexdigest(), records=nrec, final_size=len(sets[final]),
                nF=len(Fids), sides=sorted(case["sides"]), fallback=nfallback)


def main(argv):
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--tile", nargs=3, type=int, required=True)
    ap.add_argument("--tri", nargs=3, type=int, required=True)
    ap.add_argument("--case", required=True)
    ap.add_argument("cert")
    try:
        x = ap.parse_args(argv)
        r = run(tuple(x.tile), tuple(x.tri), x.case, x.cert)
    except SystemExit:
        print("IREJECT: usage")
        return 1
    except BaseException as ex:
        print("IREJECT: %s: %s" % (type(ex).__name__, ex))
        return 1
    print("IVALID: tile %s T %s case %s case_sha256 %s: no admissible tiling contains F (|F| = %d, final set %d, "
          "sides %s); %d records, cert sha256 %s, label fallbacks %d" % (
              tuple(x.tile), tuple(x.tri), r["name"], r["case_sha"], r["nF"], r["final_size"], r["sides"], r["records"],
              r["sha"], r["fallback"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
