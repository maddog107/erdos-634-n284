---
id: F-430
title: Instance-bound certificate checker w3e4_certcheck.py — soundness theorem with proof, the lemma behind each check, forgery tests (all rejected), and the re-check of all 136 stored certificates
status: proved-unrefereed
evidence: compute/w3e4_certcheck.py (409 lines, standard library, no import from the workspace); proof in sections 2–3 below (written by the author of the checker, not refereed); compute/w3e4_forge.py -> compute/out/w3e4_forge.log, compute/out/w3e4_forged/; compute/w3e4_recheck.py -> compute/out/w3e4_recheck.tsv
tags: [certificate, checker, soundness, forgery, referee, search, wave3]
related: [F-190, F-191, F-360, F-362, F-363, F-364, F-431, F-432]
---

# What this is

F-362 showed that `compute/a9_certcheck.py` prints `VALID` for a file whose header carries negated
tile sides, although the triangle named has a tiling: the old checker took the instance from the
certificate. `compute/w3e4_certcheck.py` is a new checker that takes the instance from its own
command line and recomputes everything else. The a9 files are untouched.

    python3 -I compute/w3e4_certcheck.py --tile a b c --tri A B C [--angles "p,q,r;p,q,r;p,q,r"] FILE[.gz] | -

Exit status 0 and one line `VALID: tile (a, b, c), T (A, B, C), N = n: no tiling.  R records,
K distinct tiles, sha256 …` — or exit status 1 and `INVALID: reason`. The SHA-256 is that of the
certificate text as read (so a certificate piped in and not stored is still identified).

Status of this file: the theorem below is `proved-unrefereed` (my own proof of my own program;
the two geometric lemmas it uses were refereed in F-360 and F-362, the program was not). The
test results in sections 4–5 are `computed`.

# 1. Statement

**Definitions.** A *tiling* of a closed triangle T by a triangle t is a finite set of closed
triangles, each congruent to t (reflections allowed), with pairwise disjoint interiors and union T.

**Theorem (soundness).** Let a, b, c, A, B, C be the six integers given after `--tile` and
`--tri`. If the program exits with status 0, then

1. a, b, c are the side lengths of a non-degenerate triangle t and A, B, C those of a
   non-degenerate triangle T;
2. area(T)/area(t) is the integer N printed;
3. T has no tiling by t;
4. if `--angles` was given: the angle of T opposite the i-th listed side of T equals
   p_i·α + q_i·β + r_i·γ, where α, β, γ are the angles of t opposite a, b, c.

The theorem says nothing about the file beyond this: the file is an untrusted hint. It does not
assert that t and T belong to any row of the case list, and (as any proof of a negative) it gives
no information when the program rejects.

**What is trusted.** The Python 3 interpreter with its integers, `fractions.Fraction`, `hashlib`,
`gzip` and `argparse`; the correctness of the 409-line program as a rendering of the checks
listed in section 2 (I read it line by line against section 2; nobody else has); the proofs in
section 3. Nothing from the search programs, from `a9_certcheck.py` or from the tables.

# 2. The checks, in the order the program makes them

Notation: D = squarefree part of 16·area(t)² (so area(t) = s·√D/4 with s a positive integer);
M = 2abc; a *file point* (x, y) is the real point (x + y√−D)/S of the complex plane, S being the
scale in the header. Internally every file coordinate is multiplied by M, so that all the points
the program constructs are integer pairs; U = S·M. All tests are signs or equalities of integers
(orientations x₁y₂ − x₂y₁, forms x₁x₂ + D·y₁y₂), except the angle tables, which are exact
`Fraction` pairs.

| tag | check (line numbers of `w3e4_certcheck.py`) | used for |
|---|---|---|
| H1 | a, b, c > 0 and strict triangle inequalities; the same for A, B, C (`heron16`, l. 67) | claim 1; excludes the F-362 forgery at the root (negated sides are not a triangle) |
| H2 | D(t) = D(T) and s(T) divisible by s(t); N := s(T)/s(t) (l. 96–100) | claim 2 |
| H3 | header has 13 tokens `H D S s0 s1 s2 N x0 y0 x1 y1 x2 y2`; its D and N equal the recomputed ones; S ≥ 1 (l. 128–130) | consistency only |
| H4 | {s0, s1, s2} = {a, b, c} as multisets (l. 132). The header order is used for one thing only: numbering the six candidates of a corner | the six candidates are those of t |
| H5 | the three header points, T0, are counterclockwise and their squared distances are (U·A)², (U·B)², (U·C)² as a multiset (l. 135–139) | T0 is congruent to T |
| H6 | for each tile side o with the other two p, q: the pair ((p²+q²−o²)·o, s·o) has form value M² and positive second entry (l. 142–146) | it is M·e^{iθ}, θ the angle of t opposite o, 0 < θ < π |
| H7 | table Σ of all (e^{iφ}, [φ ≥ π]) for φ = iα + jβ + kγ ∈ (0, 2π), (i, j, k) ≠ 0, by closure under adding one tile angle (l. 151–169) | angle records |
| H8 | optional `--angles`: each stated combination is multiplied out exactly, counting half turns, and compared with the angle of T computed from A, B, C (l. 171–189) | claim 4 |
| H9 | symmetries: for each of the six permutations π of the vertices of T0, number j, accept j iff \|T0_π(i) − T0_π(i′)\| = \|T0_i − T0_i′\| for the three pairs (l. 191–200) | reason S |
| L | every listed triangle is non-degenerate and its squared side lengths are (U·a)², (U·b)², (U·c)² as a multiset (l. 219–225). Triangles are identified by their vertex sets | a listed triangle is congruent to t |
| F1 | record ids are positive and strictly increasing; labels inside a record are distinct; exact token counts (l. 273–283, 315, 331) | well-formedness |
| R0 | p ∈ T0 (closed); e is a unit vector (form value S²) (l. 288–292) | both record types |
| R1 | **(i)** some *cone* at p — of a listed triangle, or of the outside of T0 — has last ray e (l. 313) | Lemma 1′ hypothesis 1; angle rule |
| P1 | **(iii)** if p is on the boundary of T0, e lies in [u, −u) for p inside the side of direction u, or in [next, prev) for p a vertex (l. 295–308, 332) | Lemma 1′ hypothesis 3 |
| P2 | **(ii)** some cone at p has first ray r with e × r > 0 (l. 333) | Lemma 1′ hypothesis 2 |
| P3 | the six candidates Z(v, ch), v ∈ {0,1,2}, ch ∈ {0,1}: vertices p, p + x·e, p + y·e·e^{iθ_v}, with θ_v the angle opposite header side v and (x, y) the two other sides in either order (l. 334–341) | Lemma 1′ conclusion |
| P4 | every reason is verified, and the set of candidates that received a verified reason contains all six (l. 343–369): `T`: a vertex of Z is strictly on the wrong side of a side line of T0. `O d`: d is a label of the record, Z is not the triangle listed under d, and no edge line of Z or of d has the other triangle in its closed outer half-plane. `N g`: g is an earlier verified record and its set ⊆ (set of this record) ∪ {Z}. `S 8g+j`: g is an earlier verified record, j is an accepted symmetry (H9), and the image under j of every triangle of g is a triangle of this record or is Z | refutation of each candidate |
| A1 | angle record: some cone at p has first ray r; r is a unit vector; r ≠ e as a direction (l. 316–319) | angle rule |
| A2 | if p is on the boundary of T0: with (f, l) the cone of the outside, f ≠ e, f is not in [e, r), e is not in [f, l) (l. 320–323) | the wedge contains no outside |
| A3 | (r·ē/S², [e × r ≤ 0]) ∉ Σ (l. 324–326) | the wedge angle is not a sum of tile angles |
| F2 | the last non-empty line is `FINAL g`, g a verified record whose set is empty; nothing follows it; a missing FINAL line is a rejection (l. 267–271, 372–373) | conclusion |
| X | every exception (bad integer, short line, …) is a rejection (l. 400) | — |

A *cone* at p of a counterclockwise triangle X with p on its boundary is the pair (first ray,
last ray) of the arc of directions pointing from p into X: the two edges at p if p is a vertex,
(d, −d) if p is inside the edge of direction d (function `cone`, l. 236). The cone of the
outside of T0 is (−u, u) inside a side of direction u, and (direction to the previous vertex,
direction to the next vertex) at a vertex.

# 3. Proof

Fix the run. By H1 t and T are triangles; by H2 the area ratio is N. By H5 the header triangle
T0, read as real points, is congruent to T (three sides). It suffices to show that T0 has no
tiling by t. Call a finite set 𝒮 of triangles a **nogood** if no tiling of T0 by t contains 𝒮
(as a subset). I show by induction on the order of the records that the set listed in every
verified record is a nogood; with F2 the empty set is a nogood, i.e. T0 has no tiling.

Throughout, 𝒯 is a tiling of T0 that contains the set 𝒮 of the record (if there is none, there
is nothing to prove — in particular when two listed triangles overlap or one leaves T0). The
*cones at p* of the members of 𝒯 and of the outside E of T0 are closed arcs with pairwise
disjoint interiors whose union is the full circle of directions.

**(a) Corner record (R0, R1, P1–P4) — Lemma 1′ of F-360 §1.** Let X be the member of 𝒮 ∪ {E}
found in R1 and Y the one found in P2. X, Y ∈ 𝒯 ∪ {E}, the cone of X at p has last ray e, the
cone of Y has first ray r with 0 < ∠(e → r) < π, and by P1 (or because p is interior to T0) the
directions just counterclockwise of e point into T0. These are hypotheses 1–3 of Lemma 1′ of
F-360 (the two-witness form of Lemma 1 of F-190; proof there, 15 lines, re-read for this file:
the tile Z of 𝒯 covering the directions just counterclockwise of e has a cone [e, e+θ]; θ = π is
impossible because that cone would swallow the beginning of the cone of Y; so p is a vertex of
Z and an edge of Z leaves p along e). Hence 𝒯 contains a triangle Z congruent to t with a vertex
at p, an edge from p along e, on the left of e. Such a triangle is determined by the angle of t
at p (three choices, H6 gives e^{iθ} exactly) and by which of the two adjacent sides lies on e
(two choices): the six triangles of P3 (H4: the three header sides are a, b, c). P4 shows that
none of the six is in 𝒯:

- `T`: Z has a vertex outside T0, but every member of 𝒯 lies in T0.
- `O d`: the triangle X_d listed under d is in 𝒮 ⊆ 𝒯. Z ≠ X_d, and the interiors meet — this is
  the separating-axis criterion for two convex polygons, **Lemma 2 of F-190 as refereed in
  F-360 §3**: two triangles have disjoint interiors iff one of the six edge lines has the other
  triangle in its closed outer half-plane. Two distinct members of a tiling have disjoint
  interiors.
- `N g`: the set of g is a nogood by induction (g is earlier: `sets` holds only records already
  verified, and ids increase, F1), and it is contained in 𝒮 ∪ {Z} ⊆ 𝒯.
- `S 8g+j`: by H9 the affine map σ with σ(T0_i) = T0_π(i) maps T0 onto a triangle with the same
  three side lengths, so it is an isometry of the plane with σ(T0) = T0; the program evaluates
  it exactly in barycentric coordinates (l. 202–210). σ⁻¹ maps tilings of T0 by t to tilings of
  T0 by t, so the σ-image of a nogood is a nogood; the image of the set of g is contained in
  𝒮 ∪ {Z} ⊆ 𝒯.

So no tiling contains 𝒮. ∎(a)

**(b) Angle record (R0, R1, A1–A3) — rule 4a of F-190 as re-derived in F-362 §2.** Let X ∈ 𝒮 ∪ {E}
have a cone [f, e] ending at e (R1) and Y ∈ 𝒮 ∪ {E} a cone [r, g] starting at r (A1), r ≠ e. Let
W be the open arc from e counterclockwise to r, of angle ω ∈ (0, 2π). Claim: the closure of W is
a union of whole cones of members of 𝒯 ∪ {E}.

- No cone has e or r in its interior: it would contain directions just clockwise of e, which are
  interior to the cone of X, or just counterclockwise of r, interior to the cone of Y. So every
  cone other than those of X and Y lies in the closure of W or in the complementary arc.
- The cones of X and Y do not meet W. If X = Y, its cone is the arc from r to e, the complement
  of W. If X ≠ Y: suppose the cone [f, e] of X met W. Going clockwise from e it would have to
  pass all of the complement of W, so r would be interior to it or equal to f; in both cases the
  directions just counterclockwise of r are interior to the cone of X and to the cone of Y,
  which is impossible for two different members of 𝒯 ∪ {E}. The same argument with the roles
  exchanged (directions just clockwise of e) shows that the cone of Y does not meet W.
- By A2 the cone (f′, l′) of E, when p is on the boundary of T0, is not inside W: it would start
  at f′ ∈ [e, r), which A2 excludes.

So the closure of W is a union of cones of tiles of 𝒯, at least one, each of angle α, β, γ (p a
vertex of the tile) or π = α + β + γ (p inside an edge). Hence ω = iα + jβ + kγ with
(i, j, k) ≠ 0 and 0 < ω < 2π, so (e^{iω}, [ω ≥ π]) ∈ Σ (H7: Σ is closed under adding one angle
while staying below 2π, and every partial sum of a sum below 2π is below 2π). A3 says it is not
in Σ. So no tiling contains 𝒮. ∎(b)

H7 in detail: a state (z, 0) stands for an angle φ ∈ (0, π) with e^{iφ} = z, a state (z, 1) for
φ ∈ [π, 2π). Adding a tile angle θ ∈ (0, π): from φ < π the sum is below 2π, and it is ≥ π iff
its imaginary part is ≤ 0; from φ ≥ π the sum lies in (π, 3π) and is below 2π iff its imaginary
part is < 0. That is lines 157–169. The wedge angle is entered as (r·ē/S², 0 if e × r > 0, else
1), which is the same encoding.

**(c) Conclusion.** By F2 a verified record has the empty set; by (a), (b) it is a nogood; the
empty set is contained in every tiling; so T0, hence T, has no tiling by t. Claim 4 is H8: the
product of the unit complex numbers, with the number of half turns counted, equals the unit
complex number of the angle of T and no half turn occurred, so the two angles are equal as real
numbers in (0, π). ∎

**Remarks.** (1) The proof never assumes that the tiles of a tiling have coordinates of the form
(x + y√−D)/S: the six candidates are computed exactly and happen to be integer pairs in units
1/U; listed triangles are only ever compared with them. (2) No rule of the search other than
Lemma 1′, Lemma 2 and rule 4a enters a certificate: tight chains (4b) and integer alignment (4c)
of F-190, the subjects of F-361, are not used. (3) Reason `S` is new (the a9 format has `T`, `O`,
`N`); a9 certificates never contain it and remain readable. (4) What a `VALID` line does *not*
cover: that the instance (t, T) is the instance one meant. That is why the instance is on the
command line and is echoed in the output; `w3e4_cert.py` and `w3e4_recheck.py` pass it from the
table row, never from the file.

# 4. Forgery tests

`python3 -I compute/w3e4_forge.py` (log `compute/out/w3e4_forge.log`, files
`compute/out/w3e4_forged/forged_NN.txt`).

**Part 1, forged files (35), each bound to an instance that has a verified tiling or to an
instance other than the one the certificate proves. All 35 rejected; 4 controls accepted.**

| # | forgery | bound to | verdict of the new checker |
|---|---|---|---|
| 00, 03, 06 | the three F-362 files `compute/out/w2c3_forged/forged_negative_sides_N{44,88,143}.txt` (header tile sides negated) | the true instance: (2,3,4) on (16,16,22); (3,5,7) on (55,21,56); (3,5,7) on (55,49,39) | rejected: header tile is not the tile of the instance (H4) |
| 01, 04, 07 | the same files | the instance with negated tile sides too | rejected: not the sides of a triangle (H1) |
| 02, 05, 08 | the same records with the header sides made positive | the true instance | rejected: record 1, candidate (0,0) is inside T (P4) — the forged reason is false once the tile is genuine |
| 09 | genuine N = 11 certificate, header T doubled and N set to 44 | (2,3,4) on (16,16,22) | rejected: record 18, no cone ends at e (R1) |
| 10, 13, 14 | genuine certificate of another T (N = 11 → 44; N = 7 → 28; N = 33 → 143) unchanged | the other T | rejected: header D, N or S does not match the instance (H3) |
| 11 | N = 11 certificate, S halved so that the header T is (16,16,22) | (2,3,4) on (16,16,22) | rejected: a listed tile is not congruent to the tile (L) |
| 12 | N = 11 certificate of tile (2,3,4) | tile (3,5,7), T (8,8,11) | rejected: T does not live in the field of the tile (H2) |
| 15–19 | genuine N = 33 certificate, the three header tile sides permuted (five permutations). The header then names the *same* tile, so acceptance would have been harmless; the candidate labels no longer match | (3,5,7) on (21,21,33) | rejected: candidate … is inside T (P4) |
| 20–23 | genuine N = 33 certificate, signs of one or two header sides flipped | same | rejected: header tile is not the tile of the instance (H4) |
| 24 | header T listed clockwise | same | rejected (H5) |
| 25 | FINAL line removed (truncated file) | same | rejected: no FINAL line (F2) |
| 26 | file cut in the middle of a record | same | rejected: record 691 truncated (F1) |
| 27 | last 200 records removed, FINAL kept | same | rejected: the final record is not the empty nogood (F2) |
| 28 | first 5 records removed | same | rejected: record 571 refers to record 5, which was not verified (P4) |
| 29 | a line of text after FINAL | same | rejected (F2) |
| 30 | the last record (empty set) moved to the front: it refers to later records | same | rejected: reference to a record not yet verified (P4/F1) |
| 31 | the same with the record renumbered 1 and `FINAL 1` | same | rejected: reference to record 1 from record 1 |
| 32 | one record with the empty set whose six candidates are "refuted" by `N 1`, i.e. by itself | same | rejected (a record enters the table only after it is verified) |
| 33 | the same with `S 9` (symmetry image of itself) | same | rejected |
| 34 | header and `FINAL 0` only | same | rejected |
| controls | the genuine certificates N = 33, 11, 7 with their own instances; N = 33 with the instance typed as `--tile 5 3 7 --tri 33 21 21` | | accepted (4 of 4) |

"Permuted sides" on the command line is not a forgery: (5,3,7) and (3,5,7) are the same triangle,
and the control shows the checker treats them so.

**Part 2, model attack** (the test of F-360/F-362 repeated against the new checker). For a real
tiling 𝒯, every corner or angle statement about a subset of 𝒯 is false, so none may be accepted.
For 10–12 vertices p of each of four verified tilings, every set S of at most two tiles of 𝒯 at
p, every edge ray e (and r) at p:

| tiling | corner records tried | conditions (i)–(iii) hold | all six candidates refutable by a `T` or `O` reason | accepted | angle records tried | reaching the angle test A3 | accepted |
|---|---|---|---|---|---|---|---|
| N = 28, (2,3,4) on (12,16,14) | 942 | 96 | 0 | 0 | 7,748 | 309 | 0 |
| N = 44, (2,3,4) on (16,16,22) | 664 | 97 | 0 | 0 | 4,080 | 281 | 0 |
| N = 88, (3,5,7) on (55,21,56) | 670 | 69 | 0 | 0 | 4,900 | 240 | 0 |
| N = 143, (3,5,7) on (55,49,39) | 760 | 80 | 0 | 0 | 5,440 | 287 | 0 |

Total false acceptances: **0**. (In the 342 corner situations where Lemma 1′ applies, at least
one of the six recomputed candidates could not be refuted — it is the tile of 𝒯 at that corner,
as the lemma says.) Run time 2 min 14 s of CPU.

# 5. Re-check of every stored certificate (Task 2)

`python3 -I compute/w3e4_recheck.py --dirs a9 w2a3 w2c3` → `compute/out/w3e4_recheck.tsv`. For
each file the instance is taken from the table row that cites it (`a9_certified.jsonl`,
`w2a3_thwb.jsonl`, `w2c3_audit.tsv`), never from the certificate; the angle type of T is found by
exact search and passed with `--angles`.

**Result: 136 of 136 accepted, 0 rejected; no file on disk is uncited and no cited file is
missing.** Wall time 623 s on one shared core (1,083,630 records).

| directory | files | cited by | records (total) | accepted | SHA-256 of the text equals the stored one | seconds |
|---|---|---|---|---|---|---|
| `compute/out/a9_certs/` | 65 | `a9_certified.jsonl` | 630,197 | 65 | 65 of 65 | 350 |
| `compute/out/w2a3_certs/` | 63 | `w2a3_thwb.jsonl` | 422,476 | 63 | 63 of 63 | 250 |
| `compute/out/w2c3_certs/` | 8 | `w2c3_audit.tsv` | 30,957 | 8 | (none stored) | 24 |

For every file the checker also confirmed the angle type of T (`--angles`). The per-file list
(instance, angle type, records, SHA-256, seconds) is `compute/out/w3e4_recheck.tsv`.

So the F-362 defect never produced a wrong entry among the stored certificates: every stored
certificate proves the instance its table row names. What the re-check cannot cover: F-191 and
F-364 also count certificates that were checked once and then deleted (F-191: 8 of 73; F-364:
25 w2c3 certificates "checked", 8 kept). Those instances are certified again from scratch in
F-431; their old "checked" entries should no longer be cited.

# 6. Reproduction

    python3 -I compute/w3e4_forge.py                              # section 4
    python3 -I compute/w3e4_recheck.py --dirs a9 w2a3 w2c3        # section 5
    python3 -I compute/w3e4_certcheck.py --tile 3 5 7 --tri 21 21 33 --angles "0,1,0;0,1,0;3,1,0" \
        compute/out/a9_certs/a9_cert_N33_tile3-5-7_T21-21-33.txt.gz

# 7. Not done / limits

- The checker is not formalised; its soundness rests on sections 2–3 and on my reading of 409
  lines of Python. A second reader should referee this file as F-362 did for the old checker.
- Speed: about 6,000 records per second on this machine (pure Python); a certificate of 10⁶
  records needs about three minutes and less than 1 GB of memory (it keeps every record's set).
- The forgery tests are tests. The model attack of section 4 submits every single-record
  statement about small subsets of real tilings; it cannot find a flaw that needs a chain of
  records.
