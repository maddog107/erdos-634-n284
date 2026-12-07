---
id: F-461
title: Referee report on F-422 ((21m, 21m, 33m) is tiled by 33m² copies of (3, 5, 7) for every m ≥ 3) — confirmed: both seeds and the twelve files pass a new verifier, the induction was re-derived step by step and rebuilt independently up to m = 12; corrections: the second seed S₄ is not needed, the strip and transfer steps are prior work of Bonfioli and Zhang, and only m = 3 is new
status: computed
evidence: compute/w3e7_verify.py -> compute/out/w3e7_verify_all.txt (20 files); compute/w3e7_family.py (my own assembly from the two seed files, m = 3..12) -> compute/out/w3e7_family_m3_12.txt; compute/w3e7_oneseed.py -> compute/out/w3e7_oneseed_m3_12.txt; compute/w3e4_certcheck.py re-run on the m = 1, 2 certificates -> compute/out/w3e7_certcheck_m1_m2.txt; hand derivations below
tags: [referee, construction, strip, transfer, isosceles, f1, seed, n-297, 33m2, scale-set, wave3]
related: [F-422, F-420, F-421, F-460, F-462, F-463, F-464, F-365, F-191, F-430, F-432]
---

# Verdicts

| Claim of F-422 | Verdict |
|---|---|
| Seed F₃: `w3e3_tiling_f1p216_cp_0_1.json` is a tiling of (45, 63, 72) by 216 tiles | **confirmed** (my verifier) |
| Seed S₄: `w3e3_tiling_strip_S4.json` is a tiling of the trapezoid 0, 15, 15 + 72ζ, 96ζ (sides 15, 72, 21, 96) by 168 tiles | **confirmed** (my verifier with the 4-gon as target; not only through F₄) |
| §2 step 3: S_m = S_{m−1} ∪ Π_m, Π_m a parallelogram with sides 24 and 21 and angle β | **confirmed** (re-derived, §2) |
| §2 step 4: Π_m is 8 × 3 cells of two tiles each (48 tiles) | **confirmed** (re-derived; built and verified m = 5..12) |
| §2 step 5: F_m = (F_{m−1} + 15) ∪ S_m, hence F_m tiled for all m ≥ 3; count 24m² | **confirmed** (re-derived; the one fact F-422 leaves implicit is supplied in §2) |
| §2 steps 6–7: I_m = F_m ∪ Δ_m, Δ_m the tile scaled by 3m; I_m has sides (21m, 21m, 33m); 33m² tiles | **confirmed** (re-derived) |
| "For every m ≥ 3", not only m = 3..8 | **confirmed**: the induction glues exact regions with disjoint interiors, and a union of tilings of such regions is a tiling of the union; no matching of tile edges across the cuts is required. My own assembly passes the verifier for m = 3..12 |
| §3 the twelve files for m = 3..8 | **confirmed** (my verifier, each with its target sides given on the command line) |
| 33m² is never a classical count | **confirmed** (v₃ and v₁₁ of 33m² are odd; brute force for m ≤ 600) |
| Verdict "33m² is a tile count for all m ≥ 3" | **confirmed**, conditional only on the correctness of exact verification of one finite file (F₃; see correction 1) |
| "Two searched seeds" (title, §1) | **confirmed-with-corrections**: S₄ is not needed. S_m has a hand tiling for every m ≥ 3 (F-464), so one seed suffices |
| "the scale set of the target (21m, 21m, 33m) for this tile is exactly {m ≥ 3}" | **confirmed-with-corrections**: yes at the level "certificate accepted by the instance-bound checker" for m = 1, 2; how strong that is, §4 |
| "What was known before": m ≥ 4 by F-120's rule MP "attributed to Paliy's trapezoid constructions"; Bonfioli m ∈ ⟨4, 9⟩; m = 3 the gap | **confirmed-with-corrections** (F-463): m ≥ 4 is public through Paliy's equilateral tilings of side 15m for all m ≥ 4 plus Zhang's gluing, m = 5 (825) also as a Bonfioli Lean tile count; and the strip step and the transfer themselves are Bonfioli's (v6 companion paper, `F1StripLemma.lean`, `IsoTransfer.lean`) and Zhang's. New here: m = 3 and the seed |
| F₃ has no tiling in the window [−1, 0] (CP-SAT) | not checked (I reproduced the counts 198,281 → 104,184 only, F-462) |

Most serious problem: none that affects the result. The presentation overstates in two places
(two seeds; the constructions read as if they were the workspace's own).

# 1. Files

```
python3 -I compute/w3e7_verify.py --T 45,63,72 compute/out/w3e3_tiling_f1p216_cp_0_1.json compute/out/w3e3_tiling_F1p_N216_T45-63-72.json
python3 -I compute/w3e7_verify.py compute/out/w3e3_tiling_strip_S4.json
python3 -I compute/w3e7_verify.py --T 63,63,99 compute/out/w3e3_tiling_iso_N297_T63-63-99.json
for m in 4 5 6 7 8: --T 15m,21m,24m on w3e3_tiling_F1p_N<24m²>_…json ; --T 21m,21m,33m on w3e3_tiling_iso_N<33m²>_…json
```

All `OK` (`compute/out/w3e7_verify_all.txt`; method in F-460 §1). The trapezoid file has
`T_vertices` (0,0), (210,0), (714,504), (672,672) with S = 14, i.e. 0, 15, 15 + 72ζ, 96ζ, and the
verifier reports the four sides 15, 72, 21, 96.

Independent assembly: `python3 -I compute/w3e7_family.py compute/out/w3e3_tiling_f1p216_cp_0_1.json
compute/out/w3e3_tiling_strip_S4.json 12`. It does not use `w3e3_strip.py` (which I did not read):
it moves the raw F₃ seed into the frame 0, 45, 72ζ by an isometry found by trying the twelve
lattice isometries, builds Π_m and Δ_m from the formulas of §2, and checks S_m (as a 4-gon), F_m
and I_m for m = 4..12 (and F₃, I₃). 29 regions, all `OK`; largest I₁₂ with 4,752 tiles.

# 2. The induction, re-derived

ζ = e^{iπ/3}. F_m = triangle 0, 15m, 24mζ. Tile (3, 5, 7) with cos β = 11/14 (β opposite 5).

1. *F_{m−1} + 15 sits in the corner 15m of F_m.* Its corners are 15, 15m and 15 + 24(m−1)ζ. The
   last point is 15m + t·(24mζ − 15m) with t = (m−1)/m, so it lies on the side from 15m to 24mζ; the
   corner 15 lies on the side from 0 to 15m. Hence F_m minus the interior of F_{m−1} + 15 is the
   quadrilateral S_m with corners 0, 15, 15 + 24(m−1)ζ, 24mζ. (F-422 says "by the definition of
   S_m"; this is the fact behind it.)
2. *S_m = S_{m−1} ∪ Π_m.* S_{m−1} has corners 0, 15, 15 + 24(m−2)ζ, 24(m−1)ζ; Π_m has corners
   24(m−1)ζ, 15 + 24(m−2)ζ, 15 + 24(m−1)ζ, 24mζ. They share the segment from 15 + 24(m−2)ζ to
   24(m−1)ζ and lie on opposite sides of it; the union has corners 0, 15, 15 + 24(m−1)ζ, 24mζ because
   15, 15 + 24(m−2)ζ, 15 + 24(m−1)ζ are collinear and so are 24mζ, 24(m−1)ζ, 0.
3. *Π_m.* Two sides are 24ζ (length 24 = 8·3); the other two are 24ζ − 15, of length
   √(576 − 360 + 225) = 21 = 3·7. Angle at 15 + 24(m−2)ζ between 24ζ and 24ζ − 15: cosine
   (576 − 180)/(24·21) = 11/14, so it is β. A parallelogram with sides 3 and 7 and angle β has short
   diagonal √(9 + 49 − 2·21·11/14) = 5, so it is two tiles (the angle between the sides 3 and 7 of the
   tile is β). 8 × 3 cells, 48 tiles.
4. *Counts.* |S₄| = 24·16 − 24·9 = 168; |S_m| = 168 + 48(m − 4) = 48m − 24 = 24m² − 24(m−1)².
5. *Transfer.* Δ_m = triangle −9mζ, 0, 15m: sides 9m, 15m and |15m + 9mζ| = m√(225 + 135 + 81) = 21m,
   angle 2π/3 at 0: the tile scaled by 3m, cut into 9m² tiles. F_m has angle π/3 at 0, so −9mζ, 0,
   24mζ are collinear and F_m ∪ Δ_m is the triangle −9mζ, 15m, 24mζ with sides 33m, 21m,
   |15m − 24mζ| = 21m.
6. *Why this is valid for all m.* Each step writes a region as a union of finitely many regions
   with pairwise disjoint interiors, each of which is tiled (by a seed file, by induction, or by
   an explicit grid). The union of the tilings is then a set of congruent triangles with pairwise
   disjoint interiors whose union is the region: a tiling in the sense used throughout the
   workspace (F-430 §1). Tilings are not required to be edge-to-edge, so nothing has to be checked
   along the cuts. The only inputs that are not hand arguments are the seed files.

# 3. Corrections

1. **One seed is enough.** For every m ≥ 3 the trapezoid S_m is tiled by hand: with L = 24m − 49,
   S_m = (parallelogram 0, 15, 15 + Lζ, Lζ) ∪ (triangle Lζ, 15 + Lζ, 15 + 24(m−1)ζ, the tile scaled
   by 5) ∪ (triangle Lζ, 15 + 24(m−1)ζ, 24mζ, the tile scaled by 7), and the parallelogram is cut
   into bands of 3 × 5 cells because L ≥ 23 is of the form 5i + 3j. Proof and verification for
   m = 3..12 in F-464. This is the "cap" of Bonfioli's strip step with (a, b, c) = (5, 3, 7). So
   F-422's step 2 (the searched seed S₄) can be deleted and the family rests on F₃ alone.
2. **Credit.** The strip step (steps 3–5) is the construction of Bonfioli's v6 companion paper
   and of `Draft/F1StripLemma.lean` (already acknowledged for (8,7,13) in F-365 §1); the transfer
   (step 6) is Zhang's proposition `prop:isosceles` and Bonfioli's `Draft/IsoTransfer.lean`. F-422
   should say so where it introduces the steps. Details and line numbers: F-463.
3. **Novelty.** Only m = 3 (N = 297) is new as a tile count, as far as the sources read in F-463
   go. For m ≥ 4 the workspace now has its own construction, which F-422 says correctly.

# 4. What is known for m = 1, 2 and how strong it is

Instance level (target (21m, 21m, 33m), tile (3, 5, 7)):

| m | N | evidence in the workspace | re-run by me |
|---|---|---|---|
| 1 | 33 | `a9_table.tsv`: NONE, 11 of 11 configurations agree, certificate `a9_certs/a9_cert_N33_tile3-5-7_T21-21-33.txt.gz` (1,389 records); second certificate from another engine configuration, `w3e4_certs/w3e4_cert_N33_tile5-3-7_T21-21-33.txt.gz` (423 records) | both `VALID … no tiling` under `compute/w3e4_certcheck.py` (instance given on the command line), same SHA-256 as recorded |
| 2 | 132 | `a9_table.tsv`: NONE, 2 of 2 configurations, "checked, 96915 records", **but the certificate file column is empty: that certificate is not on disk**. E4 regenerated one: `w3e4_certs/w3e4_cert_N132_tile5-3-7_T42-42-66.txt.gz` (79,447 records) | `VALID … no tiling` under `w3e4_certcheck.py` (23 s), SHA-256 25f931e8… as in `w3e4_task3.tsv` |
| F₁, F₂ | 24, 96 | a9 certificates (91 and 33,896 records) | both `VALID` under `w3e4_certcheck.py` |

Independent support: Harries's public certificate for N = 33 and Bonfioli's `SIXIso33.lean`
(F-463); and the window model: neither (21, 21, 33) nor (42, 42, 66) has a tiling with height range
of width ≤ 1, by two independent programs (F-462).

Strength: each negative rests on one checker, `w3e4_certcheck.py`, whose soundness theorem (F-430)
is `proved-unrefereed`; the two geometric lemmas behind the records were refereed (F-360, F-362);
the old checker's header flaw (F-362) does not apply because the instance comes from the command
line. For m = 2 there is a single stored certificate, from one engine. I did not read the checker.
So "certified" is accurate with the qualifier "by an unrefereed checker"; I would not call the
m = 2 negative independently confirmed until either F-430 is refereed or the width-2 window is
decided by the lattice model (F-421 §5 could not do that).

Number level (is 33, is 132 a tile count at all?): outside the scope of F-422. For the record:
`compute/out/w3e4_census_300.tsv` (agent E4, regenerated while I was working; state of 04:15 local
time on 4 Dec) gives "not a tile count" for N = 33 (3 instances) and N = 132 (5 instances), every
instance CERTIFIED; an earlier state of the same table that I read an hour before still had the
θ-instances (28, 33, 49) and (272, 33, 289) as UNDECIDED. I re-ran `w3e4_certcheck.py` on the six
certificates of the further instances in `compute/out/w3e4_certs/`: all `VALID`
(`compute/out/w3e7_certcheck_m1_m2.txt`). Whether the instance lists are complete is the subject of
F-432, which I did not referee.

# 5. What I re-derived, computed, only read

- Re-derived by hand: §2 entirely; the counts; the arithmetic claim.
- Computed: verification of the 14 files of F-422 (two seeds, twelve family files); my own assembly m = 3..12; the hand cap m = 3..12;
  the certificate re-checks.
- Only read: F-422 §1 (search logs), §4.
- Not checked: the CP-SAT verdict for F₃ in [−1, 0]; `w3e3_strip.py`; `w3e4_certcheck.py` itself.
