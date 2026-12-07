#!/usr/bin/env python3
"""w3e4_one.py -- certify one instance with a given engine configuration (Wave 3, agent E4).

    python3 -I w3e4_one.py N a,b,c A,B,C rule sweep sym K timelimit OUT.jsonl [tag]

One engine run (compute/w3e4_cbj or w3e4_cbj128) whose certificate is piped into
w3e4_certcheck.py bound to the instance; nothing is stored except the JSON line (with the
SHA-256 of the certificate text computed by the checker).  K = 0: chosen automatically.
"""
import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w3e4_lib as L
import a9_driver as drv

N = int(sys.argv[1])
tile = tuple(int(x) for x in sys.argv[2].split(","))
tri = tuple(int(x) for x in sys.argv[3].split(","))
rule, sweep, sym, K, tl, out = int(sys.argv[4]), sys.argv[5], int(sys.argv[6]), int(sys.argv[7]), float(sys.argv[8]), sys.argv[9]
tag = sys.argv[10] if len(sys.argv) > 10 else ""
T = drv.Tile(*tile)
K0, S0, wide = L.pick_K(T, tri, kmax=10)
if K:
    K0 = K
key = "N%d_tile%s_T%s_%d%s" % (N, "-".join(map(str, tile)), "-".join(map(str, tri)), rule, sweep)
wdir = os.environ.get("W3E4_WORK", "/tmp")
t0 = time.time()
if os.environ.get("W3E4_TRIAL"):
    # engine-only trial first (certificate discarded): the checked run is made only if it ends
    # with at most W3E4_MAXREC records (the checker keeps every record in memory)
    st = L.run_engine(tile, tri, rule, sweep, K=K0, time_limit=tl, sym=sym, workdir=wdir, tag=key)
    print("trial", N, tile, tri, st, flush=True)
    if st.get("status") != "NONE" or st.get("cert_records", 0) > float(os.environ.get("W3E4_MAXREC", "8e6")):
        rec = dict(N=N, tile=list(tile), tri=list(tri), tag=tag, K=K0, wide=wide, rule=rule, sweep=sweep, sym=sym,
                   status=st.get("status"), nodes=st.get("nodes"), cert_records=st.get("cert_records"),
                   engine_seconds=st.get("seconds"), accepted=False, error="trial did not finish or certificate too large",
                   seconds_total=round(time.time() - t0, 1))
        open(out, "a").write(json.dumps(rec) + "\n")
        sys.exit(0)
res = L.run_checked(tile, tri, rule, sweep, K0, sym, tl, wdir, key, keep=None, check_timeout=int(tl * 12 + 3600))
rec = dict(N=N, tile=list(tile), tri=list(tri), tag=tag, trials=[], K=K0, wide=wide, rule=rule, sweep=sweep, sym=sym,
           angles=res.get("angles"), status=res.get("status"), nodes=res.get("nodes"), cert_records=res.get("cert_records"),
           engine_seconds=res.get("seconds"), check=res.get("check"), accepted=res.get("accepted"), wall_total=res.get("wall_total"),
           seconds_total=round(time.time() - t0, 1))
open(out, "a").write(json.dumps(rec) + "\n")
print(N, tile, tri, rec["status"], rec["nodes"], rec["cert_records"], rec["accepted"], rec["seconds_total"], flush=True)
