---
id: F-460
title: Referee report on F-420 (N = 297 is a tile count; explicit tiling of (63, 63, 99) by 297 copies of (3, 5, 7)) — confirmed by a new exact verifier using two methods not used before (slab decomposition, planar subdivision with Euler and vertex-star checks); one wording correction
status: computed
evidence: compute/w3e7_verify.py (written for this report, no code or method description of the earlier verifiers consulted) -> compute/out/w3e7_verify_all.txt; controls compute/w3e7_controls.py -> compute/out/w3e7_controls_297.txt; arithmetic compute/w3e7_arith.py -> compute/out/w3e7_arith.txt; window counts compute/w3e7_window.py -> compute/out/w3e7_window_counts.txt, compute/out/w3e7_replay.txt
tags: [referee, n-297, tile-count, witness, verifier, 2pi-3, isosceles, wave3]
related: [F-420, F-421, F-422, F-461, F-462, F-463, F-365, F-204, F-352]
---

# Verdicts

| Claim of F-420 | Verdict |
|---|---|
| The file `compute/out/w3e3_tiling_n297_h0_1.json` (SHA-256 7febdbb3…5c6b8f) is a tiling of the triangle (63, 63, 99) by 297 triangles congruent to (3, 5, 7) | **confirmed** (my verifier, two independent partition methods; §1) |
| 297 = 3³·11 is not m², m² + k², 2m², 3m², 6m² and not prime; hence a new value in the sense of the README table and no conflict with the prime theorem | **confirmed** (§2) |
| §1 angles of T: base angles β, apex 3α + β; N = area ratio = 297 | **confirmed** (re-derived; also consistent with Beeson's necessary conditions for this row, §2) |
| §2 window data: 280,317 placements, 15,679 lattice points, 148,644 after the fixpoint; window [0, 0] dies in the fixpoint (20,532 placements), so width 1 is minimal | **confirmed** by an independent enumeration and fixpoint (F-462) |
| §4 heights 164 + 133; chirality 198 / 99; boundary words 3⁴5⁵7⁵3⁹, 7·3⁷·7⁵, 7⁹ | **confirmed** (recomputed) |
| §4 patch statistics (17 patches etc.) | not checked (read only) |
| §5 "the 13 disagreements of F-365 … are now all resolved in favour of the census" | **confirmed-with-corrections**: the public census list only *omits* 297 from its undecided values; no public source says it is a tile count, and the same repository's README still calls it undecided (F-463). Supported wording: "consistent with the census list". |
| §5 "284 the only open value" among the 50 candidates | not checked (depends on F-364, F-432) |
| §6 second tiling `w3e3_tiling_iso_N297_T63-63-99.json` | **confirmed** (same verifier; also rebuilt from the seed by my own assembly, F-461) |
| Novelty | not claimed by F-420; see F-463 for what was public |

I tried to break the file and could not. The most serious thing I found in F-420 is the wording
in §5 above; nothing mathematical.

# 1. The verifier (what was checked and how)

`compute/w3e7_verify.py`, standard library, integers and `Fraction` only. I wrote it before
opening `a9_verify.py`, `w2c3_run.py` or `w3e3_verify.py` and still have not read them; I know
their methods only from the sentences in F-420 §3. A file point (px, py) is (px/S, py·√D/S); since
√D > 0, orientations are integer cross products of the file coordinates and squared distances are
(dx² + D·dy²)/S².

Checks, all exact:

- **H** header: every coordinate is a Python `int` (floats and booleans rejected); `N` equals the
  number of tiles; the target polygon is strictly convex.
- **T** target: with `--T 63,63,99` the three squared side lengths of `T_vertices` must be
  {63², 63², 99²}·S². Here: |(0,0)−(1386,0)|² = 1386² = (99·14)²; |(0,0)−(693,315)|² = 693² + 3·315² =
  777,924 = (63·14)²; the third side likewise.
- **C** congruence: each tile has squared side lengths {9, 25, 49}·S² (SSS).
- **I** inside: every tile corner is in the closed target (target convex, so the tile is).
- **A, method 1, slab decomposition.** Cut the plane by the vertical lines through all 235 distinct
  corners (202 distinct abscissae, 201 slabs). In an open slab no tile and not T has a corner, so each tile meeting the slab
  meets it in a region {lo(x) ≤ y ≤ hi(x)} with lo, hi affine. Sort the tiles of the slab by lo and
  require lo₁ = lo_T, hi_i = lo_{i+1}, hi_last = hi_T as affine functions (equality at both slab
  ends, exact rationals). Then the tiles of the slab partition T's part of the slab. Over all
  slabs: interiors pairwise disjoint (two overlapping open triangles would overlap inside some open
  slab) and union = T (closed sets, union dense in T). 4,294 tile sections were chained.
- **B, method 2, planar subdivision.** Every tile edge is cut at every corner lying on it
  (corners bucketed by supporting line). Each elementary directed segment, with its tile on the
  left, must occur at most once; it must have its reverse present (two tiles on opposite sides) or
  lie on ∂T with T on its left; every elementary segment of ∂T must occur. 531 undirected segments,
  45 on the boundary. This is equality of 1-chains ∂(Σ tiles) = ∂T, which forces Σ 1_tile = 1_T
  almost everywhere.
- **E** Euler: V − E + F = 235 − 531 + 297 = 1.
- **S** vertex stars: around each of the 235 vertices the sectors of the incident tiles (corner
  sectors, and half-planes for tiles having the vertex inside an edge) chain ray to ray exactly
  once around (190 interior vertices), from one boundary ray to the other (42 vertices on sides,
  3 corners of T).
- **R** area sum equals the area of T (redundant).

Method A alone is a complete proof of "tiling"; so is B. They share only the file parser and the
`cross` function. Neither is "pairwise separating axes plus area sum", and neither is the polygon
clipping of `w3e3_verify.py`; B is the same idea as that program's "edge-chain test" but an
independent implementation, and A, E, S are new.

```
python3 -I compute/w3e7_verify.py --T 63,63,99 --tile 3,5,7 compute/out/w3e3_tiling_n297_h0_1.json
OK   compute/out/w3e3_tiling_n297_h0_1.json: N=297 target=3-gon sides=['99', '63', '63'] slabs=201 tile-sections=4294 V=235 E=531 bndsegs=45 stars={'corner': 3, 'side': 42, 'interior': 190}
sha256sum compute/out/w3e3_tiling_n297_h0_1.json
7febdbb3b0b4e3f3a115340c8200d5be60ab2e35e5c6d3038bf6259ada5c6b8f
```

Run time 0.3 s. Exit status 0 only if every check passes.

**Controls** (`python3 -I compute/w3e7_controls.py compute/out/w3e3_tiling_n297_h0_1.json`, output
`compute/out/w3e7_controls_297.txt`; the mutations are made in memory, methods A and B are called
separately): one tile removed; one tile duplicated; one removed and another duplicated (area
unchanged); one tile translated by 3 units; one tile point-reflected in the midpoint of its long
edge (lands on its neighbour, area unchanged, still congruent); one corner moved by 1/14: each is
rejected by A **and** by B. Positive control: two tiles sharing an edge re-cut along the other
diagonal of their quadrilateral: still a partition (A and B accept), no longer congruent (check C
rejects). So the partition tests and the congruence test are each doing their own job.

The verifier also accepts the five known witnesses 143, 207, 234, 240, 264 of
`compute/out/c1_witness/` (20 files accepted in all, `compute/out/w3e7_verify_all.txt`).

What the verifier does not do: it is not a Lean proof, and nobody has refereed it. It is 372
lines; the slab method (functions `method_slab` and `section`, about 60 lines together) is the
part to read if one wants to trust a single piece.

# 2. Arithmetic

`python3 -I compute/w3e7_arith.py` → `compute/out/w3e7_arith.txt`: 297 = 3³·11; 297 − a² for
a = 1..17 is never a square; 297, 297/2, 297/3 = 99, 297/6 are not squares; 297 is divisible by 3.
So 297 is none of m², m² + k² (m, k ≥ 1), 2m², 3m², 6m², and it is composite: the theorem on prime
counts (Beeson–Roşu) is not involved.

Consistency with the necessary conditions of the row (Beeson, arXiv 1206.1974v9, lemma before
Thm 12.10, as recorded in `sources/beeson-2026-isosceles-tilings.md`): for (a, b, c) = (5, 3, 7),
(2b + a) = 11 divides N = 297; N·b/(2b + a) = 81 = 9²; X = 9c = 63, Y = 9(2b + a) = 99. So the
tiling is of the one shape that row allows at N = 297, at scale 9 of (7, 7, 11), i.e. scale m = 3
of (21, 21, 33).

# 3. What I re-derived, computed, only read

- Re-derived by hand: side lengths of T from the coordinates; angles (cos of the base angle is
  (99/2)/63 = 11/14 = cos β); area ratio 297; the arithmetic of §2.
- Computed with my own programs: everything in the verdict table marked confirmed.
- Only read: F-420 §1 candidate table and the F-432 instance list; §4 patch statistics; the CP-SAT
  log.
- Not done: a Lean check; reading the three earlier verifiers.
