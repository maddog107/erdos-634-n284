#!/usr/bin/env python3
"""w3x4_sweep.py -- refute the cases of the F-520 case split through a LIBRARY OF NOGOODS
(agent block 520-529).  Search side: nothing here is trusted; what counts is
  (1) for each library nogood S: a checker line "VALID ... case nogood_<h> ..." of
      compute/w3x4_certcheck.py --case <nogood case file: F = S, no prescribed side> on the stored
      certificate (theorem: no tiling of T contains S);
  (2) the exact cover check compute/w3x4_cover.py: every case file has F containing some
      certified S (or has a direct certificate of its own).

Stage 1 (search):  python3 w3x4_sweep.py M K J search --tl T --workers W --cpus LIST [--filter-a A]
   Cases are dispatched one at a time to the workers.  A worker first re-reads the library file; a
   case whose fixed set contains a CERTIFIED W-free nogood already in it is skipped (COVERED);
   otherwise the engine runs on the case (fixed tiles + base
   partition) and the tiles listed in its FINAL record (a subset S of the fixed tiles) are read.
   The certificate is checked at once: if it uses no W reason, against a nogood case file with
   F = S and no prescribed side (theorem: no tiling of T contains S); otherwise against the case
   itself.  Accepted W-free sets enter the library.  Certificates with at most KEEP_MAX records
   are stored; larger ones are deleted after acceptance (the engine is deterministic: the same
   command on the same case file reproduces the file, whose SHA-256 is in the VALID line).
Stage 2 (certify): python3 w3x4_sweep.py M K J certify --workers W --cpus LIST
   Re-checks library entries that have no accepted check yet (same two rules).
Files: out/w3x4_lib_<inst>.jsonl (library), out/w3x4_sweep_<inst>.jsonl (one line per case),
       out/w3x4_certs/<inst>/lib_<h>.txt.gz (certificates), out/w3x4_cases/<inst>/ (case files),
       out/w3x4_nogoods/<inst>/nogood_<h>.txt (nogood case files), out/w3x4_certify_<inst>.jsonl.
"""
import sys, os, json, gzip, hashlib, argparse, time, subprocess
from fractions import Fraction as F
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w3x4_lib as X
import w3x4_cases as C

OUT = os.path.join(HERE, "out")


def keyset_of(G, tiles):
    return frozenset(tuple(sorted(G.sc(p) for p in V)) for V in tiles)


def final_set(path):
    """(list of tiles listed in the FINAL record as 6-tuples of ints, uses_W)"""
    usesW = False
    recs = {}
    fin = None
    with (gzip.open(path, "rt") if path.endswith(".gz") else open(path)) as f:
        for line in f:
            t = line.split()
            if not t:
                continue
            if t[0] == "FINAL":
                fin = int(t[1])
            elif t[0] == "R":
                if "W" in t:
                    usesW = True
                recs[int(t[1])] = line
    if fin is None:
        return None, usesW
    t = recs[fin].split()
    k = int(t[2])
    tiles = []
    for i in range(k):
        v = [int(x) for x in t[3 + 7 * i + 1:3 + 7 * i + 7]]
        tiles.append(tuple(v))
    return tiles, usesW


def skey(tiles6):
    ks = sorted(tuple(sorted(((v[0], v[1]), (v[2], v[3]), (v[4], v[5])))) for v in tiles6)
    return hashlib.sha256(repr(ks).encode()).hexdigest()[:16], frozenset(ks)


_LIBCACHE = {"path": None, "off": 0, "sets": []}


def lib_sets(libp):
    """accepted W-free nogoods of the library file, read incrementally (complete lines only)"""
    c = _LIBCACHE
    if c["path"] != libp:
        c.update(path=libp, off=0, sets=[])
    if os.path.exists(libp):
        with open(libp, "rb") as f:
            f.seek(c["off"])
            data = f.read()
        end = data.rfind(b"\n") + 1
        for line in data[:end].splitlines():
            d = json.loads(line)
            if d.get("accepted") and not d["usesW"]:
                c["sets"].append((d["S_hash"], frozenset(tuple(sorted(((v[0], v[1]), (v[2], v[3]), (v[4], v[5]))))
                                                         for v in d["S_tiles"])))
        c["off"] += end
    return c["sets"]


def search_one(args):
    (m, k, j, cfg, tl, cpus, work, rule, sweep, tag, libp) = args
    if cpus:
        import multiprocessing as mp
        lst = cpus.split(",")
        cpus = lst[(mp.current_process()._identity[0] - 1) % len(lst)]
    G = X.RowB(m, k, j)
    inst = "B_%d_%d_%d" % (m, k, j)
    cs = C.case_of(G, cfg)
    fk = keyset_of(G, cs.fixed)
    hit = next((h for (h, S_) in lib_sets(libp) if S_ <= fk), None)
    if hit:
        return dict(case=cs.name, cfg=list(cfg), status="COVERED", by=hit)
    cdir = os.path.join(OUT, "w3x4_cases", inst)
    kdir = os.path.join(OUT, "w3x4_certs", inst + tag)
    fdir = os.path.join(OUT, "w3x4_found")
    for d in (cdir, kdir, fdir):
        os.makedirs(d, exist_ok=True)
    ctext = cs.case_text()
    with open(os.path.join(cdir, cs.name + ".txt"), "w") as f:
        f.write(ctext)
    if not X.tiles_consistent(G, cs.fixed):
        return dict(case=cs.name, cfg=list(cfg), status="INCONSISTENT-F")
    tmpcert = os.path.join(work, "cert_%s_%s.txt" % (inst, cs.name))      # plain text; gzipped only if stored
    sol = os.path.join(fdir, "%s_%s.json" % (inst, cs.name))
    r = X.run_case(G, cs, work, "%s_%s" % (inst, cs.name), time_limit=tl, check=False, keep=tmpcert, cpus=cpus, rule=rule, sweep=sweep,
                   sol_path=sol)
    r.update(case=cs.name, cfg=list(cfg))
    if r.get("status") == "NONE":
        tiles6, usesW = final_set(tmpcert)
        h, ks = skey(tiles6)
        h = h if not usesW else "W_" + cs.name
        r.update(S_hash=h, S_size=len(tiles6), usesW=usesW, S_tiles=tiles6)
        # check at once: against the nogood file F = S (W-free) or against the case itself
        chk = do_check(G, inst, h, tiles6, usesW, cs.name, tmpcert, cpus)
        r.update(check=chk["check"], accepted=chk["accepted"], case_file=chk["case_file"], check_seconds=chk["seconds"])
        dest = os.path.join(kdir, ("lib_%s.txt.gz" % h) if not usesW else ("case_%s.txt.gz" % cs.name))
        if chk["accepted"] and (r.get("cert_records") or 0) <= KEEP_MAX and not os.path.exists(dest):
            with open(dest, "wb") as fo:
                subprocess.run((["taskset", "-c", str(cpus)] if cpus else []) + ["gzip", "-c", tmpcert], stdout=fo, check=True)
            os.unlink(tmpcert)
            r["cert_file"] = os.path.relpath(dest, os.path.dirname(HERE))
        else:
            r["cert_file"] = os.path.relpath(dest, os.path.dirname(HERE)) if os.path.exists(dest) else None
            os.unlink(tmpcert)
    else:
        if os.path.exists(tmpcert):
            os.unlink(tmpcert)
    if r.get("status") == "FOUND":
        v = subprocess.run(["python3", "-I", os.path.join(HERE, "a9_verify.py"), sol], capture_output=True, text=True)
        r["verify_a9"] = v.stdout.strip()[-200:]
    return r


def load_lib(path):
    lib = {}
    if os.path.exists(path):
        for line in open(path):
            d = json.loads(line)
            lib[d["S_hash"]] = d
    return lib


def search(a):
    inst = "B_%d_%d_%d" % (a.m, a.k, a.j)
    G = X.RowB(a.m, a.k, a.j)
    cfgs = C.canonical_list(C.thin_configs(a.m, a.k, a.j))
    if a.filter_a is not None:
        cfgs = [c for c in cfgs if c[0].count('a') == a.filter_a]
    # cluster cases with the same neighbourhood of L (sharing is local)
    cfgs.sort(key=lambda c: (c[3], c[2], len(c[0]) - c[1], c[0][::-1]))
    libp = os.path.join(OUT, "w3x4_lib_%s%s.jsonl" % (inst, a.tag))
    swp = os.path.join(OUT, "w3x4_sweep_%s%s.jsonl" % (inst, a.tag))
    lib = load_lib(libp)
    cfp = os.path.join(OUT, "w3x4_certify_%s%s.jsonl" % (inst, a.tag))          # results of the certify stage
    if os.path.exists(cfp):
        for line in open(cfp):
            d = json.loads(line)
            if d.get("accepted") and d["S_hash"] in lib:
                lib[d["S_hash"]].update(accepted=True, case_file=d["case_file"], check=d["check"])
    lib = {h: d for h, d in lib.items() if d.get("accepted")}
    libsets = [(h, frozenset(tuple(sorted(((v[0], v[1]), (v[2], v[3]), (v[4], v[5])))) for v in d["S_tiles"]))
               for h, d in lib.items() if not d["usesW"]]
    done = {}
    if os.path.exists(swp):
        for line in open(swp):
            d = json.loads(line)
            done[d["case"]] = d
    rp = os.path.join(OUT, "w3x4_runs_%s.jsonl" % inst)             # direct runs of w3x4_run.py (checked against the case)
    if os.path.exists(rp) and not a.no_runs:
        for line in open(rp):
            d = json.loads(line)
            if d.get("status") == "NONE" and d.get("accepted"):
                done.setdefault(d["case"], d)
    todo = [c for c in cfgs if C.cfg_name(c) not in done or done[C.cfg_name(c)].get("status") == "TIMEOUT" and a.redo]
    print("cases %d, already recorded %d, to do %d, library %d" % (len(cfgs), len(done), len(todo), len(lib)), flush=True)
    # covered-by-library check for the cases already known; the rest is decided in the workers,
    # which re-read the library file just before running a case (streaming, no batches)
    pre, todo2 = [], []
    for c in todo:
        fk = keyset_of(G, C.case_of(G, c).fixed)
        hit = next((h for (h, S_) in libsets if S_ <= fk), None)
        if hit:
            pre.append(dict(case=C.cfg_name(c), cfg=list(c), status="COVERED", by=hit))
        else:
            todo2.append(c)
    with open(swp, "a") as f:
        for r in pre:
            f.write(json.dumps(r) + "\n")
    print("covered by the library at start: %d; to dispatch: %d" % (len(pre), len(todo2)), flush=True)
    pool = Pool(a.workers)
    t0 = time.time()
    nrun = ncov = n = 0
    jobs = [(a.m, a.k, a.j, c, a.tl, a.cpus, a.work, a.rule, a.sweep, a.tag, libp) for c in todo2]
    for r in pool.imap_unordered(search_one, jobs, chunksize=1):
        n += 1
        if r.get("status") == "COVERED":
            ncov += 1
        else:
            nrun += 1
        if r.get("status") == "NONE" and r.get("accepted"):
            h = r["S_hash"]
            if h not in lib:
                ent = dict(S_hash=h, S_tiles=r["S_tiles"], usesW=r["usesW"], source=r["case"], cert_file=r["cert_file"],
                           nodes=r.get("nodes"), cert_records=r.get("cert_records"), case_file=r["case_file"],
                           check=r["check"], accepted=True)
                lib[h] = ent
                with open(libp, "a") as f:
                    f.write(json.dumps(ent) + "\n")
            r = {kk: vv for kk, vv in r.items() if kk != "S_tiles"}
        with open(swp, "a") as f:
            f.write(json.dumps(r) + "\n")
        if r.get("status") != "COVERED":
            print("%s %s nodes=%s rec=%s S=%s/%s W=%s acc=%s %.1fs+%.1fs" % (r.get("case"), r.get("status"), r.get("nodes"),
                  r.get("cert_records"), r.get("S_hash"), r.get("S_size"), r.get("usesW"), r.get("accepted"), r.get("wall", 0),
                  r.get("check_seconds", 0)), flush=True)
        if n % 50 == 0 or n == len(jobs):
            print("progress %d/%d  run %d covered %d  library %d  %.0fs" % (n, len(jobs), nrun, ncov, len(lib), time.time() - t0),
                  flush=True)
    pool.close()


KEEP_MAX = 300000       # certificates with more records are checked, then deleted (the engine is deterministic)


def do_check(G, inst, h, tiles6, usesW, source, cert_path, cpus):
    """run compute/w3x4_certcheck.py on cert_path: against the nogood case file F = S (no
    prescribed side) if the certificate uses no W reason, else against the source case file"""
    if not usesW:
        tiles = [((F(v[0], G.S), F(v[1], G.S)), (F(v[2], G.S), F(v[3], G.S)), (F(v[4], G.S), F(v[5], G.S))) for v in tiles6]
        cs = X.Case(G, "nogood_%s" % h, tiles, {})
        ndir = os.path.join(OUT, "w3x4_nogoods", inst)
        os.makedirs(ndir, exist_ok=True)
        cpath = os.path.join(ndir, "nogood_%s.txt" % h)
        with open(cpath, "w") as f:
            f.write(cs.case_text())
    else:
        cpath = os.path.join(OUT, "w3x4_cases", inst, source + ".txt")
    ang = ";".join(",".join(str(x) for x in a) for a in G.angles)
    cmd = ["python3", "-I", X.CHECKER, "--tile"] + [str(x) for x in G.tile.sides] + ["--tri"] + [str(x) for x in G.tri] + \
          ["--angles", ang, "--case", cpath, cert_path]
    if cpus:
        cmd = ["taskset", "-c", str(cpus)] + cmd
    t = time.time()
    p = subprocess.run(["timeout", "20000"] + cmd, capture_output=True, text=True)
    return dict(case_file=os.path.relpath(cpath, os.path.dirname(HERE)), rc=p.returncode, check=p.stdout.strip()[-900:],
                accepted=(p.returncode == 0 and p.stdout.startswith("VALID")), seconds=round(time.time() - t, 1))


def certify_one(args):
    (m, k, j, ent, cpus, work) = args
    if cpus:
        import multiprocessing as mp
        lst = cpus.split(",")
        cpus = lst[(mp.current_process()._identity[0] - 1) % len(lst)]
    G = X.RowB(m, k, j)
    inst = "B_%d_%d_%d" % (m, k, j)
    r = do_check(G, inst, ent["S_hash"], ent["S_tiles"], ent["usesW"], ent["source"],
                 os.path.join(os.path.dirname(HERE), ent["cert_file"]), cpus)
    r.update(S_hash=ent["S_hash"], usesW=ent["usesW"], cert_file=ent["cert_file"])
    return r


def certify(a):
    inst = "B_%d_%d_%d" % (a.m, a.k, a.j)
    lib = load_lib(os.path.join(OUT, "w3x4_lib_%s%s.jsonl" % (inst, a.tag)))
    outp = os.path.join(OUT, "w3x4_certify_%s%s.jsonl" % (inst, a.tag))
    done = set()
    if os.path.exists(outp):
        for line in open(outp):
            d = json.loads(line)
            if d.get("accepted"):
                done.add(d["S_hash"])
    todo = [e for h, e in lib.items() if h not in done]
    print("library %d, certified %d, to check %d" % (len(lib), len(done), len(todo)), flush=True)
    with Pool(a.workers) as pool:
        for r in pool.imap_unordered(certify_one, [(a.m, a.k, a.j, e, a.cpus, a.work) for e in todo]):
            with open(outp, "a") as f:
                f.write(json.dumps(r) + "\n")
            print(r["S_hash"], r["accepted"], r["seconds"], r["check"][:160], flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("m", type=int)
    ap.add_argument("k", type=int)
    ap.add_argument("j", type=int)
    ap.add_argument("stage", choices=["search", "certify"])
    ap.add_argument("--tl", type=float, default=300)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--cpus", default=None)
    ap.add_argument("--filter-a", type=int, default=None)
    ap.add_argument("--redo", action="store_true")
    ap.add_argument("--rule", type=int, default=1)
    ap.add_argument("--sweep", default="long_rev", help="engine sweep: long_rev (first runs), norm0 (from the base upward)")
    ap.add_argument("--tag", default="", help="suffix of the output file names, e.g. _norm0")
    ap.add_argument("--no-runs", action="store_true", help="do not skip cases already refuted by w3x4_run.py")
    ap.add_argument("--work", default=os.environ.get("W3X4_WORK", "/tmp"))
    a = ap.parse_args()
    if a.stage == "search":
        search(a)
    else:
        certify(a)


if __name__ == "__main__":
    main()
