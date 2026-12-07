#!/usr/bin/env python3
"""w3x1_census.py -- final census table N <= 300 (Wave 3, agent X1; completes F-431 of agent E4).

The instance list and the verdict logic are those of compute/w3e4_census.py (copied, not imported,
so that the E4 file stays untouched), with three additions:

  1. certificates are read from out/w3e4_certify*.jsonl AND out/w3x1_certify*.jsonl (same
     acceptance rule: the checker's own VALID line must name the tile, T and N of the row);
  2. an instance without tiling and without certificate is EXCLUDED-F301 if it is a row-B (Tbeta)
     instance with 2jm < k or a row-W instance with jm < k (F-301 (a), (d), refereed in F-444);
  3. ... EXCLUDED-CHI if it is an instance with a 2pi/3 tile whose character chi(J(T)) mod 3ab is
     non-zero (F-160 Thm 1 + Thm 2(4), refereed in F-340; computed by w3x1_character.py);
  4. ... EXCLUDED-KAPPA1 if it is an instance with a tile (mk, k^2-m^2, k^2) (3 alpha + 2 beta = pi)
     whose invariant kappa_1 = h(-m/k) mod b is non-zero or whose parity is wrong (F-161 Thms 1-3,
     refereed in F-342; computed by w3x1_kappa1.py).
  For every instance the table also records whether 2, 3, 4 apply (columns "F-301", "chi",
  "kappa1"), so the certified instances that the theorems would exclude anyway are visible.

    python3 -I w3x1_census.py                 -> out/w3x1_census_300.tsv, out/w3x1_census_instances.tsv
    python3 -I w3x1_census.py --w3e4-only     -> out/w3x1_census_300_w3e4only.tsv (E4 logic and E4 data
                                                 only, to compare with out/w3e4_census_300.tsv)
    [--no-verify]  skip re-running a9_verify.py on the tiling files (default: re-verify each one used)

Verdicts: classical | tile count | not a tile count | not a tile count (uncertified) | open
("not a tile count" = every instance CERTIFIED or EXCLUDED-*).
"""
import csv, glob, hashlib, json, os, subprocess, sys
from math import isqrt

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w3e4_enum as E
import w3x1_character as CH
import w3x1_rowb as RB
import w3x1_kappa1 as K1
import a9_driver as drv
ROOT = os.path.dirname(HERE)
NMAX = 300


def classical(N):
    forms = []
    for x in range(0, isqrt(N) + 1):
        y2 = N - x * x
        y = isqrt(y2)
        if y * y == y2 and x <= y:
            forms.append("%d^2+%d^2" % (x, y) if x else "%d^2" % y)
            break
    for k in (3, 6):
        if N % k == 0 and isqrt(N // k) ** 2 == N // k:
            forms.append("%d*%d^2" % (k, isqrt(N // k)))
    return forms


def key(tile, T):
    return (tuple(sorted(tile)), tuple(sorted(T)))


def f301(case, tile, T):
    """'excluded' / 'holds' / '' (not row B or W)"""
    if case not in ("Tbeta", "W"):
        return ""
    mk = RB.mk_of_tile(tile)
    assert mk, (case, tile)
    m, k = mk
    b, c = k * k - m * m, k * k
    base = (k ** 3, k ** 3, m * (3 * k * k - m * m)) if case == "Tbeta" else (m * (b + c), k * b, k * c)
    j = max(T) // max(base)
    assert sorted(T) == sorted(x * j for x in base), (case, tile, T)
    ok = (2 * j * m >= k) if case == "Tbeta" else (j * m >= k)
    return "holds (m,k,j)=(%d,%d,%d)" % (m, k, j) if ok else "excluded (m,k,j)=(%d,%d,%d)" % (m, k, j)


def chi_test(tile, T):
    a, b, c = tile
    if c != max(tile) or c * c != a * a + a * b + b * b:
        return ""
    r = CH.analyse(a, b, c, *T)
    assert "error" not in r, r
    return "pass" if r["chi"] == 0 else "excluded (chi = %d mod %d)" % (r["chi"], r["mod"])


def kappa1_test(tile, T):
    if K1.mk_of(*tile) is None:
        return ""
    r = K1.analyse(*tile, *T)
    assert "error" not in r, r
    if r["kappa1"]:
        return "excluded (kappa1 = %d mod %d)" % (r["kappa1"], r["b"])
    if not r["parity_ok"]:
        return "excluded (parity)"
    return "pass"


def main():
    w3e4_only = "--w3e4-only" in sys.argv
    do_verify = "--no-verify" not in sys.argv
    tilings = {}
    for fn in sorted(glob.glob(os.path.join(HERE, "out", "**", "*.json"), recursive=True)):
        try:
            if os.path.getsize(fn) > 30e6:
                continue
            d = json.load(open(fn))
        except Exception:
            continue
        if not isinstance(d, dict) or d.get("format") != "a9-tiling-v1" or "partial" in fn:
            continue
        if d.get("N", 10 ** 9) > NMAX:
            continue
        tilings.setdefault(key(d["tile_sides"], d["T_sides"]), []).append(fn)
    cert = {}
    pats = ["w3e4_certify*.jsonl"] + ([] if w3e4_only else ["w3x1_certify*.jsonl"])
    for pat in pats:
        for fn in sorted(glob.glob(os.path.join(HERE, "out", pat))):
            for l in open(fn):
                r = json.loads(l)
                if r.get("accepted"):
                    k = key(r["tile"], r["tri"])
                    want = "VALID: tile (%d, %d, %d), T (%d, %d, %d), N = %d: no tiling." % (tuple(r["tile"]) + tuple(r["tri"]) + (r["N"],))
                    if not r.get("check", "").startswith(want):
                        print("IGNORED (checker line does not match the row):", r["N"], r["tile"], r["tri"], r.get("check", "")[:90])
                        continue
                    r["_file"] = os.path.relpath(fn, ROOT)
                    if k not in cert or r["cert_records"] < cert[k]["cert_records"]:
                        cert[k] = r
    second = {}
    inst = {}
    g2a_excl = {}
    noform = {}
    th_side = {}
    for r in csv.DictReader(open(os.path.join(HERE, "out", "w3e4_enum_instances.tsv")), delimiter="\t"):
        N = int(r["N"])
        if r["classical"] == "1":
            continue
        fails = r["fails"]
        if r["case"] == "G2a" and ("N>=45" in fails or "beeson" in fails):
            g2a_excl[N] = g2a_excl.get(N, 0) + 1
            continue
        if r["case"] == "theta":
            if r["theta: coloring equation"] != "1":
                noform[N] = noform.get(N, 0) + 1
                continue
            if r["row form"] != "1":
                tile = tuple(int(x) for x in r["tile"].split(","))
                if not all(E.in_semigroup(int(x), tile) for x in set(r["T"].split(","))):
                    th_side[N] = th_side.get(N, 0) + 1
                    continue
        elif r["row form"] != "1" and r["case"] != "alpha":
            noform[N] = noform.get(N, 0) + 1
            continue
        inst.setdefault(N, []).append(r)
    verified = {}

    def verify(fn):
        if not do_verify:
            return True
        if fn not in verified:
            p = subprocess.run(["timeout", "900", sys.executable, "-I", os.path.join(HERE, "a9_verify.py"), fn],
                               capture_output=True, text=True)
            verified[fn] = p.returncode == 0 and p.stdout.startswith("OK")
        return verified[fn]

    suffix = "_w3e4only" if w3e4_only else ""
    out = open(os.path.join(HERE, "out", "w3x1_census_300%s.tsv" % suffix), "w")
    oi = open(os.path.join(HERE, "out", "w3x1_census_instances%s.tsv" % suffix), "w")
    out.write("N\tverdict\tinstances in the list\twith tiling\tcertified\tconfirmed twice, no certificate\tundecided\t"
              "G2a instances excluded by the refereed theorem (not searched)\t"
              "theta instances allowed by the coloring equation, outside Bonfioli's form, excluded because a side of T is not a sum of tile sides\t"
              "excluded by F-301 (no certificate)\texcluded by chi of F-160 (no certificate)\texcluded by kappa1 of F-161 (no certificate)\tdetail\n")
    oi.write("N\tcase\ttile\tT\trow form\tfilters failed (literature)\tstatus\tevidence\trecords\tsha256 of certificate text\tengine config\tF-301\tchi (F-160)\tkappa1 (F-161)\n")
    tot = dict(classical=0, yes=0, no=0, no_unc=0, open=0)
    wide_note = []
    for N in range(1, NMAX + 1):
        cl = classical(N)
        if cl:
            out.write("%d\tclassical\t\t\t\t\t\t\t\t\t\t\t%s\n" % (N, ", ".join(cl)))
            tot["classical"] += 1
            continue
        L = inst.get(N, [])
        nt = nc = n2 = nu = nf = nx = nk = 0
        det = []
        seen = set()
        for r in sorted(L, key=lambda r: (r["case"], r["tile"], r["T"])):
            tile = tuple(int(x) for x in r["tile"].split(","))
            T = tuple(int(x) for x in r["T"].split(","))
            k = key(tile, T)
            if (r["case"], k) in seen:
                continue
            seen.add((r["case"], k))
            fa = "" if w3e4_only else f301(r["case"], tile, T)
            ch = "" if w3e4_only else chi_test(tile, T)
            k1 = "" if w3e4_only else kappa1_test(tile, T)
            st, ev, recs, sha, cfg = "UNDECIDED", "", "", "", ""
            good = None
            for fn in tilings.get(k, []):
                if verify(fn):
                    good = fn
                    break
            if good:
                st = "TILING"
                ev = os.path.relpath(good, ROOT) + " sha256 " + hashlib.sha256(open(good, "rb").read()).hexdigest()
                nt += 1
            elif k in cert and cert[k]["N"] == N:
                c = cert[k]
                st = "CERTIFIED"
                ev = (c.get("cert_file") or "certificate streamed to the checker, not stored") + " [" + c["_file"] + "]"
                recs = str(c["cert_records"])
                sha = c["check"].split("sha256 ")[1].strip() if "sha256 " in c.get("check", "") else ""
                # the build actually used is recomputed as in w3e4_lib.run_checked (w3e4_one.py records the
                # "wide" flag of the automatic K even when K is given explicitly; F-470 section 7)
                wide_used = max(c["tri"]) * drv.Tile(*c["tile"]).default_scale(int(c["K"])) >= 2 ** 60
                if bool(c.get("wide")) != wide_used:
                    wide_note.append("%d %s %s: record says wide=%s, build used %s" % (N, c["tile"], c["tri"], c.get("wide"), "128-bit" if wide_used else "64-bit"))
                sym_used = int(bool(c.get("sym")) and not wide_used)
                cfg = "K=%s rule=%s sweep=%s sym=%s %s" % (c.get("K"), c.get("rule"), c.get("sweep"), sym_used, "128-bit" if wide_used else "64-bit")
                nc += 1
            elif k in second:
                st = "CONFIRMED-TWICE"
                n2 += 1
            elif fa.startswith("excluded"):
                st = "EXCLUDED-F301"
                ev = "F-301 (refereed in F-444): " + fa
                nf += 1
            elif ch.startswith("excluded"):
                st = "EXCLUDED-CHI"
                ev = "F-160 Thm 1 + Thm 2(4) (refereed in F-340): " + ch
                nx += 1
            elif k1.startswith("excluded"):
                st = "EXCLUDED-KAPPA1"
                ev = "F-161 Thms 1-3 (refereed in F-342): " + k1
                nk += 1
            else:
                nu += 1
            if k in cert and good:
                st = "CONTRADICTION"
            if good and (fa.startswith("excluded") or ch.startswith("excluded") or k1.startswith("excluded")):
                st = "CONTRADICTION-THEOREM"
            oi.write("%d\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n" % (N, r["case"], r["tile"], r["T"], r["row form"], r["fails"], st, ev, recs, sha, cfg, fa, ch, k1))
            det.append("%s (%s) on (%s): %s" % (r["case"], r["tile"], r["T"], st))
        if nt:
            v = "tile count"
            tot["yes"] += 1
        elif nu == 0 and n2 == 0:
            v = "not a tile count"
            tot["no"] += 1
        elif nu == 0:
            v = "not a tile count (uncertified)"
            tot["no_unc"] += 1
        else:
            v = "open"
            tot["open"] += 1
        out.write("%d\t%s\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%s\n" % (N, v, len(seen), nt, nc, n2, nu, g2a_excl.get(N, 0), th_side.get(N, 0), nf, nx, nk, "; ".join(det)))
    out.close()
    oi.close()
    print(tot)
    print("records whose 'wide' flag differs from the build used: %d %s" % (len(wide_note), wide_note))
    bad = [f for f, ok in verified.items() if not ok]
    print("tiling files verified: %d, rejected: %d %s" % (sum(verified.values()), len(bad), bad))


if __name__ == "__main__":
    main()
