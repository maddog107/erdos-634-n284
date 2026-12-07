#!/usr/bin/env python3
"""w3x1_rowb.py -- the boundary theorem of F-301 (refereed in F-444) applied to every row-B (Tbeta)
and row-W instance of the census instance list (Wave 3, agent X1).  Own code, standard library.

    python3 -I w3x1_rowb.py out/w3e4_census_instances.tsv > out/w3x1_rowb.tsv

Row B: tile (mk, k^2 - m^2, k^2), gcd(m, k) = 1, 0 < m < k; T = j (k^3, k^3, m(3k^2 - m^2)).
        F-301 (a): a tiling needs 2jm >= k.
Row W: T = j (m(b + c), kb, kc) with b = k^2 - m^2, c = k^2 (sides QB', AQ, AB' of F-301).
        F-301 (d): a tiling needs jm >= k.
(m, k, j) is recovered from the sides and every identity is re-checked exactly; an instance whose
sides do not fit the formula is reported as MISMATCH (none expected).  A verified tiling that
violates the inequality would refute F-301: reported as CONTRADICTION.
"""
import csv, sys
from math import gcd, isqrt


def mk_of_tile(tile):
    c = max(tile)
    k = isqrt(c)
    if k * k != c or k < 2:
        return None
    rest = sorted(tile)
    rest.remove(c)
    for x, y in ((rest[0], rest[1]), (rest[1], rest[0])):
        if x % k == 0:
            m = x // k
            if 0 < m < k and gcd(m, k) == 1 and y == k * k - m * m:
                return m, k
    return None


def main():
    rows = list(csv.DictReader(open(sys.argv[1]), delimiter="\t"))
    print("N\trow\ttile\tT\tm\tk\tj\tinequality\tholds\tcensus status\tnote")
    nex = nbad = 0
    for r in rows:
        if r["case"] not in ("Tbeta", "W"):
            continue
        tile = tuple(int(x) for x in r["tile"].split(","))
        T = tuple(int(x) for x in r["T"].split(","))
        mk = mk_of_tile(tile)
        note = ""
        if mk is None:
            print("%s\t%s\t%s\t%s\t\t\t\t\t\t%s\tMISMATCH (tile)" % (r["N"], r["case"], r["tile"], r["T"], r["status"]))
            continue
        m, k = mk
        b, c = k * k - m * m, k * k
        if r["case"] == "Tbeta":
            base = (k ** 3, k ** 3, m * (3 * k * k - m * m))
            ineq = "2jm >= k"
        else:
            base = (m * (b + c), k * b, k * c)
            ineq = "jm >= k"
        j = max(T) // max(base)
        if j < 1 or sorted(T) != sorted(x * j for x in base):
            print("%s\t%s\t%s\t%s\t%d\t%d\t\t\t\t%s\tMISMATCH (T)" % (r["N"], r["case"], r["tile"], r["T"], m, k, r["status"]))
            continue
        # N re-checked: row B N = j^2 (3k^2 - m^2); row W N = j^2 (2k^2 - m^2)
        Nf = j * j * (3 * k * k - m * m) if r["case"] == "Tbeta" else j * j * (2 * k * k - m * m)
        assert Nf == int(r["N"]), (r, Nf)
        holds = (2 * j * m >= k) if r["case"] == "Tbeta" else (j * m >= k)
        if not holds:
            nex += 1
            note = "excluded by F-301"
            if r["status"] == "TILING":
                note = "CONTRADICTION"
                nbad += 1
        print("%s\t%s\t%s\t%s\t%d\t%d\t%d\t%s\t%s\t%s\t%s" % (r["N"], r["case"], r["tile"], r["T"], m, k, j, ineq,
                                                              "yes" if holds else "NO", r["status"], note))
    print("# instances excluded by F-301: %d; contradictions with verified tilings: %d" % (nex, nbad))


if __name__ == "__main__":
    main()
