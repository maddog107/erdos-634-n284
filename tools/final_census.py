#!/usr/bin/env python3
"""final_census.py -- the census N <= 300 with the 284 result entered (written for this package).

Reads compute/out/w3x1_census_300.tsv and compute/out/w3x1_census_instances.tsv (the census table
of findings F-431/F-470, built by compute/w3x1_census.py before 284 was decided; there 284 is
"open" through exactly one instance) and writes census_N_le_300.tsv with one line per N:

    N   verdict   basis

The only change of a verdict is N = 284: "open" becomes "not a tile count".  The script checks
first that 284 is open in the census table through exactly one undecided instance, the row-B
instance (10,21,25) on (250,250,284), and that its other four candidate instances are CERTIFIED;
the non-existence of a tiling for that instance is the result of part 3 of this package
(docs/findings/F-520, F-521; checked by verify.py).  Nothing else is recomputed here.

    python3 tools/final_census.py            write census_N_le_300.tsv
    python3 tools/final_census.py --check    compare with the file on disk (exit 1 if different)
"""
import csv, os, sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "compute", "out")
TARGET = os.path.join(ROOT, "census_N_le_300.tsv")
OPEN_INSTANCE = "Tbeta (10,21,25) on (250,250,284): UNDECIDED"


def build():
    inst = {}
    for r in csv.DictReader(open(os.path.join(OUT, "w3x1_census_instances.tsv")), delimiter="\t"):
        inst.setdefault(int(r["N"]), []).append(r)
    rows = list(csv.DictReader(open(os.path.join(OUT, "w3x1_census_300.tsv")), delimiter="\t"))
    assert [int(r["N"]) for r in rows] == list(range(1, 301))
    lines = ["N\tverdict\tbasis"]
    for r in rows:
        N, v = int(r["N"]), r["verdict"]
        if v == "classical":
            basis = "classical: N = " + r["detail"]
        elif v == "tile count":
            files = [i["evidence"].split(" sha256 ")[0] for i in inst[N] if i["status"] == "TILING"]
            assert len(files) == 1, (N, files)
            basis = "tiling file " + files[0]
        elif v == "not a tile count":
            n = int(r["instances in the list"])
            nc, nf = int(r["certified"]), int(r["excluded by F-301 (no certificate)"])
            assert nc + nf == n, N
            if n == 0:
                basis = "no candidate instance (under A1-A4)"
            elif nf == 0:
                basis = "%d candidate instance%s, all certified (no tiling)" % (n, "s" if n > 1 else "")
            else:
                basis = "%d candidate instances: %d certified (no tiling), %d excluded by F-301 (2jm >= k)" % (n, nc, nf)
        elif v == "open":
            assert N == 284, "unexpected open N %d" % N
            det = [d.strip() for d in r["detail"].split(";")]
            und = [d for d in det if d.endswith("UNDECIDED")]
            assert und == [OPEN_INSTANCE], und
            assert len(det) == 5 and sum(d.endswith(": CERTIFIED") for d in det) == 4, det
            assert int(r["certified"]) == 4 and int(r["undecided"]) == 1
            v = "not a tile count"
            basis = ("5 candidate instances: 4 certified (no tiling); Tbeta (10,21,25) on (250,250,284) has no tiling "
                     "by the thin-range case split and its certificates (docs/findings/F-520, F-521)")
        else:
            raise AssertionError("unexpected verdict %r for N = %d" % (v, N))
        lines.append("%d\t%s\t%s" % (N, v, basis))
    return "\n".join(lines) + "\n"


def main():
    text = build()
    cnt = Counter(l.split("\t")[1] for l in text.splitlines()[1:])
    print("verdicts for N <= 300: classical %d, tile count (tiling file) %d, not a tile count %d, other %d" % (
        cnt["classical"], cnt["tile count"], cnt["not a tile count"],
        sum(v for k, v in cnt.items() if k not in ("classical", "tile count", "not a tile count"))))
    if "--check" in sys.argv:
        same = os.path.exists(TARGET) and open(TARGET).read() == text
        print("census_N_le_300.tsv equal to the table rebuilt from the census files:", same)
        return 0 if same else 1
    with open(TARGET, "w") as f:
        f.write(text)
    print("written", os.path.relpath(TARGET, ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
