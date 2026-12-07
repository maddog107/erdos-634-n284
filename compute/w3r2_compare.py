#!/usr/bin/env python3
"""w3r2_compare.py -- compare the referee's instance list (out/w3r2_enum_instances.tsv, from
w3r2_enum.py) with the final census list (out/w3x1_census_instances.tsv), instance by instance, and
check every census verdict against the instance statuses (referee R2, F-511).

    python3 -I w3r2_compare.py > out/w3r2_compare.txt
"""
import csv, os
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))


def key(row, tile, T):
    return (row, tuple(sorted(int(x) for x in tile.split(","))), tuple(sorted(int(x) for x in T.split(","))))


mine = defaultdict(set)
theta_excl = defaultdict(int)
for r in csv.DictReader(open(os.path.join(HERE, "out", "w3r2_enum_instances.tsv")), delimiter="\t"):
    N = int(r["N"])
    if r["row"] == "theta" and r["theta: b | lam"] == "0" and r["sides of T in semigroup"] == "0":
        theta_excl[N] += 1          # outside Bonfioli's form and a side of T is not a sum of tile sides
        continue
    mine[N].add(key(r["row"], r["tile"], r["T"]))
cen = defaultdict(set)
status = {}
for r in csv.DictReader(open(os.path.join(HERE, "out", "w3x1_census_instances.tsv")), delimiter="\t"):
    N = int(r["N"])
    k = key(r["case"], r["tile"], r["T"])
    cen[N].add(k)
    status[(N, k)] = r["status"]
verdict = {}
for r in csv.DictReader(open(os.path.join(HERE, "out", "w3x1_census_300.tsv")), delimiter="\t"):
    verdict[int(r["N"])] = (r["verdict"], r)
only_mine, only_cen = [], []
for N in range(1, 301):
    a, b = mine.get(N, set()), cen.get(N, set())
    for k in sorted(a - b):
        only_mine.append((N, k))
    for k in sorted(b - a):
        only_cen.append((N, k))
print("instances: mine %d, census %d" % (sum(len(v) for v in mine.values()), sum(len(v) for v in cen.values())))
print("in my list, not in the census (%d):" % len(only_mine))
for x in only_mine:
    print("   ", x)
print("in the census, not in my list (%d):" % len(only_cen))
for x in only_cen:
    print("   ", x)
# verdicts recomputed from the instance statuses
bad = []
counts = defaultdict(int)
for N in range(1, 301):
    v, r = verdict[N]
    st = [status[(N, k)] for k in cen.get(N, set())]
    if v == "classical":
        exp = "classical"
        if cen.get(N) or mine.get(N):
            bad.append((N, "classical N with instances"))
    elif "TILING" in st:
        exp = "tile count"
    elif all(s in ("CERTIFIED", "EXCLUDED-F301") for s in st):
        exp = "not a tile count"
    else:
        exp = "open"
    counts[exp] += 1
    if exp != v:
        bad.append((N, v, exp))
print("verdicts recomputed from statuses:", dict(counts), "disagreements:", bad)
print("theta instances excluded by the semigroup test, per N (mine):", sum(theta_excl.values()))
