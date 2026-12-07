#!/usr/bin/env python3
"""w3e4_lib.py -- instance builder and runner for the certificate engine w3e4_cbj (Wave 3, E4).
Search side only: nothing here is trusted; the certificates are checked by w3e4_certcheck.py,
which shares no code with this file.  Uses a9_driver.Tile for the direction table.
"""
import math, os, subprocess, sys, time, json, shlex
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import a9_driver as drv

BIN64 = os.path.join(HERE, "w3e4_cbj")
BIN128 = os.path.join(HERE, "w3e4_cbj128")
CHECKER = os.path.join(HERE, "w3e4_certcheck.py")
CPUS = os.environ.get("W3E4_CPUS", "4-7")


def angle_type(tile, tri, maxsum=9):
    """triples (p,q,r) with angle_i(T) = p*alpha + q*beta + r*gamma, or None; exact"""
    t = tri
    hT = (t[0] + t[1] + t[2]) * (-t[0] + t[1] + t[2]) * (t[0] - t[1] + t[2]) * (t[0] + t[1] - t[2])
    if hT <= 0:
        return None
    sT, DT = drv.squarefree_split(hT)
    if DT != tile.D:
        return None
    fl = [math.atan2(float(u[1]) * math.sqrt(tile.D), float(u[0])) for u in tile.unit]
    res = []
    for i in range(3):
        o, p, q = t[i], t[(i + 1) % 3], t[(i + 2) % 3]
        z = (F(p * p + q * q - o * o, 2 * p * q), F(sT, 2 * p * q))
        ang = math.atan2(float(z[1]) * math.sqrt(tile.D), float(z[0]))
        found = None
        for tot in range(1, maxsum + 1):
            for a in range(tot + 1):
                for b in range(tot + 1 - a):
                    c = tot - a - b
                    if abs(a * fl[0] + b * fl[1] + c * fl[2] - ang) < 1e-7 and tile.power((a, b, c)) == z:
                        found = (a, b, c)
                        break
                if found:
                    break
            if found:
                break
        if not found:
            return None
        res.append(found)
    return res


def pick_K(tile, tri, kmax=12, kmin=2):
    """(K, S, wide): the largest K <= kmax whose scale fits 64-bit (limit 2^60) if K >= 6 fits,
    otherwise the largest that fits 128-bit coordinates (limit 2^116)"""
    best = None
    for K in range(kmax, kmin - 1, -1):
        S = tile.default_scale(K)
        if max(tri) * S < 2 ** 60:
            return K, S, False
        if best is None and max(tri) * S * tile.D < 2 ** 116:
            best = (K, S, True)
        if best is not None and K <= 6:
            break
    return best


_CACHE = {}


def build(tile, tri, angles, K, S, rule=2, sweep="long_rev", time_limit=60, node_limit=0, ngmax=10):
    key = (tile.sides, tuple(tri), tuple(map(tuple, angles)), K, S)
    if key not in _CACHE:
        if len(_CACHE) > 4:
            _CACHE.clear()
        _CACHE[key] = _build_parts(tile, tri, angles, K, S)
    head, edges, A, tail, meta, D = _CACHE[key]
    s0, s1, s2 = tri
    d01, d12, d20 = edges["0"], edges["1"], edges["2"]
    if sweep.startswith("side"):
        dd = edges[sweep[4]]
        w = dd if not sweep.endswith("_rev") else (-dd[0], -dd[1])
    elif sweep.startswith("norm"):
        dd = edges[sweep[4]]
        w = (-D * dd[1], dd[0])
    else:
        cand = [(s2, d01, 0, 1), (s0, d12, 1, 2), (s1, d20, 2, 0)]
        cand.sort(key=lambda t: -t[0])
        _, dd, ia, ib = cand[0]
        small_first = A[ia][0] >= A[ib][0]
        if sweep == "long_rev":
            small_first = not small_first
        w = dd if small_first else (-dd[0], -dd[1])
    m = max(abs(w[0]), abs(w[1]))
    w = (int(round(w[0] / m * 2 ** 30)), int(round(w[1] / m * 2 ** 30)))     # small sweep vector
    mid = "%d %d\n%d 0 1 0 %d %d %d\n" % (w[0], w[1], rule, ngmax, time_limit, node_limit)
    meta = dict(meta, rule=rule, sweep=sweep)
    return head + mid + tail, meta


def _build_parts(tile, tri, angles, K, S):
    D = tile.D
    dirs, idx = tile.direction_table(S)
    nd = len(dirs)
    A = [tile.power(t) for t in angles]
    tot = (F(1), F(0))
    for z in A:
        assert z[1] > 0
        tot = tile.mul(tot, z)
    assert tot == (F(-1), F(0))
    s0, s1, s2 = tri
    P0, P1 = (F(0), F(0)), (F(s2), F(0))
    P2 = (s1 * A[0][0], s1 * A[0][1])
    d01 = (F(1), F(0))
    d12 = tile.mul((F(-1), F(0)), tile.conj(A[1]))
    d20 = tile.mul((F(-1), F(0)), A[0])
    assert (P1[0] + s0 * d12[0], P1[1] + s0 * d12[1]) == P2
    for d in (d01, d12, d20):
        if d not in idx:
            raise ValueError("scale too small for the sides of T")

    def sc(P):
        x, y = P[0] * S, P[1] * S
        assert x.denominator == 1 and y.denominator == 1
        return int(x), int(y)

    rep = tile.representable_angles()
    L = ["%d %d %d" % (D, S, nd)]
    for u in dirs:
        ng = idx[(-u[0], -u[1])]
        rp = [idx.get(tile.mul(u, g), -1) for g in tile.unit]
        rm = [idx.get(tile.mul(u, tile.conj(g)), -1) for g in tile.unit]
        x, y = sc(u)
        L.append("%d %d %d %d %d %d %d %d %d" % (x, y, ng, rp[0], rp[1], rp[2], rm[0], rm[1], rm[2]))
    cdirs = [tile.conj(u) for u in dirs]
    for i in range(nd):
        L.append(" ".join("1" if tile.mul(dirs[j], cdirs[i]) in rep else "0" for j in range(nd)))
    L.append("%d %d %d" % tile.sides)
    N = F(1, 2) * s1 * s2 * A[0][1] / F(tile.s, 4)
    assert N.denominator == 1
    N = int(N)
    L.append("%d" % N)
    segs = [(P0, P1, d01), (P1, P2, d12), (P2, P0, d20)]
    L.append("3")
    for (P, Q, d) in segs:
        L.append("%d %d %d %d %d" % (sc(P) + sc(Q) + (idx[d],)))
    edges = {"0": d01, "1": d12, "2": d20}
    head = "\n".join(L) + "\n"
    L = []
    # symmetries of T, numbered as in w3e4_certcheck.py
    T = [P0, P1, P2]
    perms = ((0, 1, 2), (1, 2, 0), (2, 0, 1), (0, 2, 1), (2, 1, 0), (1, 0, 2))
    n2 = lambda u: u[0] * u[0] + D * u[1] * u[1]
    sub = lambda p, q: (p[0] - q[0], p[1] - q[1])
    syms = []
    for j in range(1, 6):
        Q = [T[perms[j][i]] for i in range(3)]
        if any(n2(sub(T[a], T[b])) != n2(sub(Q[a], Q[b])) for a, b in ((0, 1), (1, 2), (2, 0))):
            continue
        kind = 0 if j < 3 else 1
        v = sub(T[1], T[0])
        if kind:
            v = tile.conj(v)
        w2 = sub(Q[1], Q[0])
        nv = n2(v)
        u = tile.mul(w2, tile.conj(v))
        u = (u[0] / nv, u[1] / nv)
        p0 = T[0] if kind == 0 else tile.conj(T[0])
        up = tile.mul(u, p0)
        t = (Q[0][0] - up[0], Q[0][1] - up[1])
        # check on the third vertex
        p2 = T[2] if kind == 0 else tile.conj(T[2])
        im = tile.mul(u, p2)
        assert (im[0] + t[0], im[1] + t[1]) == Q[2]
        try:
            syms.append((j, kind) + sc(u) + sc(t))
        except AssertionError:
            continue
    L.append("%d" % len(syms))
    for sy in syms:
        L.append("%d %d %d %d %d %d" % sy)
    meta = dict(tile=list(tile.sides), tri=list(tri), angles=[list(a) for a in angles], D=D, S=S, N=N, K=K,
                ndirs=nd, nsym=len(syms))
    return head, edges, A, "\n".join(L) + "\n", meta, D


def parse_stats(txt):
    r = {}
    for line in txt.split("\n"):
        p = line.split()
        if len(p) == 2:
            r[p[0]] = p[1] if p[0] == "status" else (float(p[1]) if p[0] == "seconds" else int(p[1]))
    return r


def run_engine(tile_s, tri, rule, sweep, K=None, time_limit=60, sym=0, cert="/dev/null", workdir=None, tag="x", kmax=12):
    """one run of the engine; returns stats dict (status NONE / TIMEOUT / OVERFLOW / ERROR ...)"""
    tile = drv.Tile(*tile_s)
    ang = angle_type(tile, tri)
    if ang is None:
        return dict(status="ERROR", error="angles of T not matched")
    if K is None:
        K, S, wide = pick_K(tile, tri, kmax=kmax)
    else:
        S = tile.default_scale(K)
        wide = max(tri) * S >= 2 ** 60
        if wide and max(tri) * S * tile.D >= 2 ** 116:
            return dict(status="ERROR", error="scale too large")
    text, meta = build(tile, tri, ang, K, S, rule=rule, sweep=sweep, time_limit=time_limit)
    inst = os.path.join(workdir, "inst_%s.txt" % tag)
    with open(inst, "w") as f:
        f.write(text)
    cmd = ["taskset", "-c", CPUS, "timeout", str(int(time_limit * 2 + 60)), BIN128 if wide else BIN64, cert]
    if sym and not wide:
        cmd.append("sym=1")
    t = time.time()
    p = subprocess.run(cmd, stdin=open(inst), capture_output=True, text=True)
    r = dict(meta)
    r.update(wide=wide, sym=int(bool(sym and not wide)), wall=round(time.time() - t, 2))
    if p.returncode == 5:
        r["status"] = "OVERFLOW"
    elif p.returncode != 0:
        r["status"] = "ERROR"
        r["error"] = p.stderr[:300] + " rc=%d" % p.returncode
    else:
        r.update(parse_stats(p.stdout))
    return r


def run_checked(tile_s, tri, rule, sweep, K, sym, time_limit, workdir, tag, keep=None, check_timeout=14400):
    """engine -> fifo -> checker (bound to the instance tile_s, tri and its angle type).
    keep: path of a .gz file to store the certificate in (or None).  Returns dict."""
    tile = drv.Tile(*tile_s)
    ang = angle_type(tile, tri)
    S = tile.default_scale(K)
    wide = max(tri) * S >= 2 ** 60
    text, meta = build(tile, tri, ang, K, S, rule=rule, sweep=sweep, time_limit=time_limit)
    inst = os.path.join(workdir, "inst_%s.txt" % tag)
    fifo = os.path.join(workdir, "fifo_%s" % tag)
    stats = os.path.join(workdir, "stats_%s.txt" % tag)
    chk = os.path.join(workdir, "check_%s.txt" % tag)
    with open(inst, "w") as f:
        f.write(text)
    if os.path.exists(fifo):
        os.unlink(fifo)
    os.mkfifo(fifo)
    eng = "taskset -c %s timeout %d %s %s %s < %s > %s 2>&1" % (
        CPUS, int(time_limit * 2 + 60) + check_timeout, BIN128 if wide else BIN64, shlex.quote(fifo),
        "sym=1" if (sym and not wide) else "", shlex.quote(inst), shlex.quote(stats))
    angs = ";".join(",".join(str(x) for x in a) for a in ang)
    ck = "taskset -c %s timeout %d python3 -I %s --tile %d %d %d --tri %d %d %d --angles '%s' -" % (
        (CPUS, check_timeout, shlex.quote(CHECKER)) + tuple(tile_s) + tuple(tri) + (angs,))
    if keep:
        pipe = "tee >(gzip -c > %s) < %s | %s > %s 2>&1" % (shlex.quote(keep), shlex.quote(fifo), ck, shlex.quote(chk))
    else:
        pipe = "%s < %s > %s 2>&1" % (ck, shlex.quote(fifo), shlex.quote(chk))
    t = time.time()
    p = subprocess.run(["bash", "-c", "(%s) & %s; rc=$?; wait; exit $rc" % (eng, pipe)])
    r = dict(meta)
    r.update(wide=wide, sym=int(bool(sym and not wide)), wall_total=round(time.time() - t, 1), check_rc=p.returncode,
             angles_checked=angs)
    r.update(parse_stats(open(stats).read()))
    r["check"] = open(chk).read().strip()[-400:]
    r["accepted"] = (p.returncode == 0 and r["check"].startswith("VALID"))
    os.unlink(fifo)
    os.unlink(inst)
    return r
