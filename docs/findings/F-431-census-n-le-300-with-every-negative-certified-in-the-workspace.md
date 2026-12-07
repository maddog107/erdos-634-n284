---
id: F-431
title: Census of tile counts for N ≤ 300 in which every "not a tile count" is backed by certificates accepted by the instance-bound checker — 151 tile counts (130 classical, 21 with verified tiling files), 148 not (every candidate certified, except one instance of 291 excluded by the refereed theorem F-301), only 284 open (one instance, (10,21,25) on (250,250,284))
status: computed
evidence: compute/out/w3e4_census_300.tsv (one line per N), compute/out/w3e4_census_instances.tsv (one line per instance); certificates compute/out/w3e4_certify.jsonl, w3e4_certify_heavy.jsonl, w3e4_certify_long*.jsonl, w3e4_certify_extra.jsonl (checker output and SHA-256 per instance), stored certificates compute/out/w3e4_certs/; engine compute/w3e4_cbj.c, drivers compute/w3e4_cert.py, w3e4_one.py, w3e4_lib.py; checker compute/w3e4_certcheck.py (F-430); instance list compute/w3e4_enum.py (F-432); tilings verified by compute/a9_verify.py; table builder compute/w3e4_census.py. Completion (agent X1, F-470): final tables compute/out/w3x1_census_300.tsv, w3x1_census_instances.tsv (builder compute/w3x1_census.py), three further certificates in compute/out/w3x1_certify.jsonl, F-301 applied by compute/w3x1_rowb.py, data pieces of this file by compute/w3x1_fill431.py -> compute/out/w3x1_fill431.md
tags: [census, small-n, certificate, search, n-236, n-280, n-282, n-284, n-291, n-299, reliability, wave3]
related: [F-110, F-113, F-120, F-190, F-191, F-301, F-320, F-360, F-362, F-364, F-365, F-420, F-430, F-432, F-444, F-445, F-470, D-430]
---

# Result

Write C = {x² + y² (x, y ≥ 0, not both 0), 3t², 6t²} for the classical set. Call N a *tile
count* if some triangle is a union of N congruent triangles with disjoint interiors.

**Assumptions (cited, not re-proved here; standing in F-432 §5).**

- (A1) *Row classification* (Laczkovich 1995, 2012; Snover–Waiveris–Williams 1991; Beeson's
  isosceles paper; integrality of the tile from Beeson–Zhang arXiv:2604.01314): if N ∉ C and T
  is tiled by N copies of t, then up to similarity t is a primitive integer triangle of one of
  the four families of F-110 and T has one of the thirteen angle types B1–E4 of F-110.
- (A2) *γ = 2α row* (Beeson, isosceles paper, arXiv:1206.1974v9, *Integers* 2026 per its
  header; proof of Theorem N45, equation `eq:N45tsum`, from Lemma `qandrnotzero`): for the tile
  (k², m² − k², km) and T = t·(k, k, m), t = p·k + q′·b + r·m with integers p ≥ 0, q′ ≥ 1, r ≥ 1.
- (A3) *Equilateral rows* (Beeson arXiv:1812.07014v4, Thm 7 with Cor 1): the side of T is a
  multiple of ab.
- (A4) *Row θ* (Beeson arXiv:1206.2229v6, theorem `isosceles1`): for the tile (ef, f² − e², f²)
  and T = λ·(f, f, e), (f + e) divides λ.

**Theorem (computed, conditional on A1–A4 and, for N = 291, on F-301).** For 1 ≤ N ≤ 300:

1. **151 tile counts.** The 130 classical N ≤ 300 (N = x² + y², 3t² or 6t²) and the 21
   non-classical N

   28, 44, 63, 77, 84, 88, 99, 112, 126, 143, 175, 176, 189, 207, 224, 240, 252, 264, 275, 280, 297,

   each with a tiling file accepted by `compute/a9_verify.py` (§1).
2. **148 N are not tile counts:**

   7, 11, 14, 15, 19, 21, 22, 23, 30, 31, 33, 35, 38, 39, 42, 43, 46, 47, 51, 55, 56, 57, 59, 60,
   62, 66, 67, 69, 70, 71, 76, 78, 79, 83, 86, 87, 91, 92, 93, 94, 95, 102, 103, 105, 107, 110,
   111, 114, 115, 118, 119, 120, 123, 124, 127, 129, 131, 132, 133, 134, 135, 138, 139, 140, 141,
   142, 151, 152, 154, 155, 156, 158, 159, 161, 163, 165, 166, 167, 168, 171, 172, 174, 177,
   179, 182, 183, 184, 186, 187, 188, 190, 191, 195, 198, 199, 201, 203, 204, 206, 209, 210,
   211, 213, 214, 215, 217, 219, 220, 222, 223, 227, 228, 230, 231, 235, 236, 237, 238, 239,
   246, 247, 248, 249, 251, 253, 254, 255, 258, 259, 262, 263, 266, 267, 268, 270, 271, 273,
   276, 278, 279, 282, 283, 285, 286, 287, 291, 295, 299.

   For each of them every candidate instance of the list (§1) has a certificate accepted by
   `w3e4_certcheck.py` bound to the instance, **with one exception**: for N = 291 the row-B
   instance (30, 91, 100) on (1000, 1000, 873), (m, k, j) = (3, 10, 1), is excluded by the
   theorem 2jm ≥ k of F-301 (refereed in F-444) instead. For 24 of the 148 (22, 38, 42, 78, 86,
   102, 110, 114, 118, 134, 166, 174, 182, 186, 190, 214, 222, 230, 246, 258, 262, 266, 278,
   286) the list is empty after A2 and the θ side condition: there is no candidate at all.
3. **One N is open: 284.** It is a tile count if and only if the triangle (250, 250, 284) is tiled
   by (10, 21, 25) (row B, (m, k, j) = (2, 5, 2)); its four other candidates are certified (§3).

**What the negative verdicts use** (precise dependency list):

- A1 (row classification) for every N; A3 and A4 to make the equilateral and θ lists finite, for
  every N; A2 for the 1,122 G2a instances not searched (every one of the 170 non-classical N has some).
- The soundness of the checker (F-430, `proved-unrefereed`) for every certified instance: 419
  certificates in all (416 by E4, 3 at completion).
- F-301 (2jm ≥ k for row B; `proved-unrefereed`, confirmed in F-444 relative to the long-run lemma
  of Beeson–Roşu arXiv:2607.23453v4, which both author and referee read line by line; Lean library
  not rebuilt) — **for N = 291 only**.
- **Not used for any verdict:** the character χ of F-160 and the invariant κ₁ of F-161 (both
  refereed; they exclude 284's ISO120 instance and 291's α instance, which are certified anyway,
  F-470 §§3–4); Beeson–Roşu's scale ≥ 2 theorems (Thms 37, 41) and "two c edges"; Bonfioli's
  forms, admissibility conditions and θ inequalities; published search tables; anything from
  GitHub except Paliy's 280 coordinates used as a witness (§2).

The table: `compute/out/w3x1_census_300.tsv` and `compute/out/w3x1_census_instances.tsv`, built
by `compute/w3x1_census.py` at completion (F-470 §6). E4's own table `w3e4_census_300.tsv` was
written before E4's last certificate (282) and before the completion runs; with E4's logic on E4's
data the builder reproduces it exactly except that 282 becomes "not a tile count" (F-470 §1).

Unconditional parts: every "tile count" line with a tiling file (the file is a witness, checked
by `compute/a9_verify.py`), and every single statement "triangle T has no tiling by tile t"
(checked by `compute/w3e4_certcheck.py`, soundness in F-430). Only the passage from "these
instances have no tiling" to "N is not a tile count" uses A1–A4. The one instance statement that
is not a certificate (291, row B) is the refereed theorem F-301.

Nothing from the GitHub layer (Bonfioli, Paliy, Harries) is used for a negative verdict. One
tiling (N = 280) uses coordinates published by Paliy; they are data, and the tiling is verified
here.

Status `computed`. The checker's soundness theorem is `proved-unrefereed` (F-430); a referee of
this file should start there.

# 1. The table

`compute/out/w3e4_census_300.tsv`, columns: N; verdict; number of instances in the list; with a
verified tiling; certified; confirmed twice without certificate; undecided; γ = 2α instances
removed by A2 (not searched); θ instances outside Bonfioli's form removed by the elementary
side condition (F-432 §4); detail (every instance with its status).
`compute/out/w3e4_census_instances.tsv` has one line per instance: row, tile, T, status,
evidence (tiling file with SHA-256, or certificate file / "streamed"), number of records,
SHA-256 of the certificate text, engine configuration.

The final table at completion is `compute/out/w3x1_census_300.tsv` /
`compute/out/w3x1_census_instances.tsv` (same columns, plus per instance whether F-301, the
character χ of F-160 and κ₁ of F-161 exclude it, and per N how many instances were decided by
each of these without a certificate; F-470 §6). `w3e4_census_*.tsv` are E4's tables of 4 Dec
05:22, before E4's 282 certificate; they were left unchanged.

| verdict | N ≤ 300 |
|---|---|
| classical | 130 |
| tile count (non-classical; tiling file) | 21 |
| not a tile count | 148 (24 of them with no candidate instance) |
| not a tile count (uncertified) | 0 |
| open | 1 (284) |

| instances (170 non-classical N) | number |
|---|---|
| in the list | 450 (θ 267, W 50, G2a 48, Tβ 38, F1 16, E120 8, ISO120 8, α 7, E60 4, P, F2, F3, F4 one each) |
| with a verified tiling file | 21 |
| certified (checker, bound to the instance) | 419 (416 by E4; 299 Tβ, 291 α, 284 ISO120 at completion) |
| excluded by the refereed theorem F-301 instead of a certificate | 1 (291 Tβ) |
| undecided | 9: 284 Tβ (10,21,25) on (250,250,284), and 8 in N that are tile counts (§3) |
| not searched: G2a removed by A2 | 1,122 |
| not searched: θ allowed by A4 but with a side of T that is not a sum of tile sides | 1,698 |

Cross-checks by refereed necessary conditions (F-470): F-301 excludes 49 instances of the list
(48 certified, 291 Tβ not); the character χ of F-160 excludes 15 (all certified); κ₁ of F-161
excludes 11 (all certified). None of them excludes an instance with a tiling file.

**Instance list.** For non-classical N the list is that of F-432: every (tile, T) from the
independent enumerator in the published row form, plus in row α the elementary instances
outside Bonfioli's form, plus in row θ every instance allowed by A4 whose sides are sums of
tile sides; minus the γ = 2α instances removed by A2. No other literature filter is applied:
instances that F-120 discards by "two c edges", scale ≥ 2 for rows W and Tβ, Bonfioli's
integrality and admissibility conditions, Bonfioli's θ inequalities, or published search tables
are all in the list and are certified here like the others. [Completion: with one exception,
291's Tβ instance (scale 1), which is excluded by F-301 instead (§3, F-470 §2).]

**Tile counts with a tiling file (non-classical N ≤ 300), each re-verified by
`python3 -I compute/a9_verify.py FILE` when the table is built:**

| N | row | tile | T | file (under `compute/out/`) | SHA-256 (first 16 hex) |
|---|---|---|---|---|---|
| 28 | W | (2, 3, 4) | (14, 12, 16) | `a9_tilings/a9_N28_tile2-3-4_T12-16-14.json` | 63ed2a1ed9fe133b… |
| 44 | Tβ | (2, 3, 4) | (16, 16, 22) | `a9_tilings/a9_N44_tile2-3-4_T16-16-22.json` | d94b56a4c90565ea… |
| 63 | W | (2, 3, 4) | (21, 18, 24) | `a9_tilings/a9_N63_tile2-3-4_T18-24-21.json` | e1788aa58afa4374… |
| 77 | P | (2, 3, 4) | (28, 16, 33) | `a9_tilings/a9_N77_tile2-3-4_T33-16-28.json` | 5798ae56abbd4d96… |
| 84 | α | (2, 3, 4) | (24, 24, 42) | `a9_tilings/a9_N84_tile2-3-4_T24-24-42.json` | 11d359623e0393bd… |
| 88 | F4 | (3, 5, 7) | (21, 55, 56) | `a9_tiling_N88_3-5-7_in_21-55-56.json` | a342b3d0310c2e7d… |
| 99 | Tβ | (2, 3, 4) | (24, 24, 33) | `a9_tilings/a9_N99_tile2-3-4_T24-24-33.json` | 25405f1368cb4668… |
| 112 | W | (2, 3, 4) | (28, 24, 32) | `a9_tilings/a9_N112_tile2-3-4_T24-32-28.json` | 40ade790c256c054… |
| 126 | W | (6, 5, 9) | (84, 45, 81) | `a9_tilings/a9_N126_tile6-5-9_T45-81-84.json` | 95a710091c54a479… |
| 143 | F2 | (3, 5, 7) | (39, 55, 49) | `a9_tilings/a9_N143_tile3-5-7_T55-49-39.json` | 29f4ccaf7b51341d… |
| 175 | W | (2, 3, 4) | (35, 30, 40) | `a9_tilings/a9_N175_tile2-3-4_T30-40-35.json` | fc0569e90fd900c7… |
| 176 | Tβ | (2, 3, 4) | (32, 32, 44) | `a9_tilings/a9_N176_tile2-3-4_T32-32-44.json` | 691d7e114ebd0b2d… |
| 189 | α | (2, 3, 4) | (36, 36, 63) | `a9_tilings/a9_N189_tile2-3-4_T36-36-63.json` | 8005fbedcdb19742… |
| 207 | Tβ | (6, 5, 9) | (81, 81, 138) | `c1_witness/c1_tiling_207_6_5_9_on_81_81_138.json` | 567e81838f3458cf… |
| 224 | W | (6, 5, 9) | (112, 60, 108) | `w2a2_tilings/w2a2_fourpatch_W_m2_k3_j4_t2_u1_N224.json` | ca4629bd423c1606… |
| 240 | E120 | (3, 5, 7) | (60, 60, 60) | `c1_witness/c1_tiling_240_3_5_7_on_60_60_60.json` | 1af199b83b5f85a2… |
| 252 | W | (2, 3, 4) | (42, 36, 48) | `w2c3_tilings/w2c3_N252_tile2-3-4_T36-42-48.json` | e3c8cbcdc09617b9… |
| 264 | F3 | (5, 3, 7) | (49, 77, 72) | `a9_tilings/a9_N264_tile3-5-7_T49-77-72.json` | 769a78190b135214… |
| 275 | Tβ | (2, 3, 4) | (40, 40, 55) | `w2a2_tilings/w2a2_fourpatch_B_m1_k2_j5_t2_u1_N275.json` | 29586943b23cf0bc… |
| 280 | α | (6, 5, 9) | (90, 90, 140) | `w3e4_tilings/w3e4_N280_tile6-5-9_T140-90-90.json` | 6aa1bf1a4b055ecc… |
| 297 | ISO120 | (5, 3, 7) | (63, 63, 99) | `w3e3_tiling_iso_N297_T63-63-99.json` | ca546969b7e01773… |

The full SHA-256 of each file is in column "evidence" of the instance table. Of these 21, the
files for 280 (Paliy's coordinates, §2) and 297 (agent E3, F-420) are new since F-364. In six of
these N (175, 224, 252, 264, 275, 297) other candidate instances remain undecided; one tiling
suffices, so they do not affect the verdict (§3).

# 2. 236 and 280

**236 is not a tile count.** The list has three candidate instances, all certified:

| row | tile | T | records | certificate |
|---|---|---|---|---|
| Tβ, (m, k, j) = (4, 5, 2) | (20, 9, 25) | (250, 250, 472) | 1,141,102 | streamed (64-bit build, K = 7, corner rule 1, sweep long, symmetry images); SHA-256 d75b15e4…1bda9; `w3e4_certify_heavy.jsonl` |
| G2a | (841, 59, 870) | (3422, 3422, 3540) | 14,937 | stored, `w3e4_certs/w3e4_cert_N236_tile841-59-870_T3422-3422-3540.txt.gz` |
| θ, t = 2 | (870, 59, 900) | (3540, 3540, 3422) | 13,028 | stored, `w3e4_certs/w3e4_cert_N236_tile870-59-900_T3540-3540-3422.txt.gz` |

Five further G2a instances of 236 are removed by A2 without search and 14 θ instances by the
elementary side condition (F-432 §4). Before this census 236 was "NO, sources only" (F-364): the
workspace had one uncertified a9 search of the Tβ instance (one engine, one corner order, rules 4b/4c
active), F-364's audit listed two candidates, and the θ instance was not in its list (§6 items 4,
5). The Tβ instance is not reached by the refereed row-B bound F-301 (2jm = 16 ≥ k = 5), so the
certificate is needed; it was produced by a run of 147 s of engine time and checked in 660 s
(`w3e4_one.py 236 20,9,25 250,250,472 1 long 1 0 2400 …`, §7).

**280 is a tile count.** Candidate instances: α (6,5,9) on (90,90,140); E60 (7,40,37) on the
equilateral triangle of side 280; F1 (33,7,37) on (231,259,280); four θ instances. The workspace
had no tiling file for the first one (F-364 left it as "expected YES, Paliy, not verified
here"). The coordinate list published in Paliy's repository
(`github.com/DenisUkranian/erdos-634-tilings`, commit a837eb58, file
`research/2026-11-19/positive280/tiling_280.csv`, SHA-256 d2d57d4b…835ae9, as its README
states) was downloaded by GET to `ext/w3e4-paliy-positive280/` (data only; none of the
repository's programs was run), converted without change of coordinates by
`compute/w3e4_import280.py` to `compute/out/w3e4_tilings/w3e4_N280_tile6-5-9_T140-90-90.json`
(D = 2, S = 81, 280 triangles; SHA-256 6aa1bf1a…06b8e8), and **accepted by
`compute/a9_verify.py` and by `compute/w3e3_verify.py`** (a different method: polygon clipping
and edge cancellation). So 280 is a tile count by a witness checked here; the search that found
it is not ours. The two other non-θ candidates were certified to have no tiling (E60: 266,741
records; F1: in `w3e4_census_instances.tsv`), which is not needed for the verdict.

# 3. What remains open for N ≤ 300

**One N: 284**, and it hangs on one instance.

| instance of 284 | status |
|---|---|
| Tβ (10, 21, 25) on (250, 250, 284), (m, k, j) = (2, 5, 2) | **undecided**. Not reached by F-301 (2jm = 8 ≥ 5). a9 searches undecided (F-191, about 90 CPU-minutes, deepest partial tiling 270 of 284). No tiling with all edge levels in [−3, 3] or [−4, 4] (F-314, F-401, F-411): window-restricted results, which exclude the instance only together with Hypothesis H (I-310, open). Not attempted here (brief). |
| G2a (1225, 71, 1260) on (4970, 4970, 5112) | certified, 23,011 records (stored) |
| W (6, 35, 36) on (142, 420, 432) | certified, 2,594 records (stored); also excluded by F-301 (jm = 2 < 6) |
| θ (1260, 71, 1296) on (5112, 5112, 4970) | certified, 18,034 records (stored) |
| ISO120 (39, 16, 49) on (392, 392, 568) | certified at completion (F-470 §5, 1,510,155 records); also excluded by the character χ of F-160 (F-470 §3) |

So **284 is a tile count if and only if (250, 250, 284) can be tiled by (10, 21, 25)** (given
A1–A4 and the checker).

**The other three N that E4's table on disk (written 4 Dec 05:22) listed as open** were decided at
completion (F-470):

- **282**: its only candidate, Tβ (99,40,121) on (1331,1331,2538), (m,k,j) = (9,11,1), was
  certified by E4 itself at 05:55 (`w3e4_certify_long.jsonl`, 1,998,118 records, streamed); the
  table had not been rebuilt. Not a tile count.
- **299**: Tβ (88,57,121) on (1331,1331,2392), (m,k,j) = (8,11,1), certified at completion
  (2,277,510 records, streamed; F-470 §5). Its other four candidates (F1, Tβ (10,99,100), two θ)
  were certified by E4. Not a tile count.
- **291**: Tβ (30,91,100) on (1000,1000,873), (m,k,j) = (3,10,1), is excluded by **F-301**
  (2jm = 6 < k = 10; refereed in F-444) — no certificate (all 18 of E4's trial configurations
  timed out). α (7,48,49) on (588,588,1164) (outside the published row form, λ = 12, b = 48 ∤ λ)
  was certified at completion (F-470 §5) and is also excluded by κ₁ of F-161 (refereed in F-342;
  F-470 §4). The two θ instances were certified by E4. Not a tile count; this is the one verdict
  that uses a theorem in place of a certificate.

**Undecided instances that do not matter** (their N is a tile count through another instance):
175 G2a (9,7,12) on (105,105,140); 224 E120 (7,8,13) on the equilateral 112; 252 G2a (9,7,12) on
(126,126,168) and θ (12,7,16) on (168,168,126); 264 E120 (11,24,31) on the equilateral 264 and Tβ
(15,16,25) on (250,250,396); 275 G2a (25,11,30) on (275,275,330); 297 G2a (16,33,28) on
(396,396,693).

"Open" means open here: not evidence either way.

# 4. How the certificates were made

- **Engine** `compute/w3e4_cbj.c` (719 lines; builds `w3e4_cbj` with 64-bit and `w3e4_cbj128`
  with 128-bit coordinates): a copy of the certificate mode of `a9_cbj.c` (corner branching by
  Lemma 1′, angle rule 4a, conflict-directed backjumping, learned nogoods; no tight chains, no
  integer alignment) with three changes: every geometric decision is the sign of a 2×2
  determinant computed in double width (so the instances that stopped the a9 engine with
  "direction table overflow in certificate mode" run in the 128-bit build); a small sweep
  vector; and, for isosceles and equilateral T in the 64-bit build, nogoods are also stored in
  their images under the symmetries of T (reason `S` of the checker; the principle is G2 of
  F-330, refereed in F-445). The engine is untrusted: only what the checker accepts counts.
- **Driver** `compute/w3e4_cert.py`: for each instance short trial runs over nine corner orders,
  then one run of the best order piped directly into
  `w3e4_certcheck.py --tile … --tri … --angles …` with the instance taken from the list row.
  Certificates of at most 400,000 records and 3 MB (gzip) are stored in
  `compute/out/w3e4_certs/`; for the others the SHA-256 of the certificate text, computed by
  the checker, is recorded and the certificate can be regenerated by the command in §7.
- The table builder accepts a certificate only if the checker's own output line names the tile,
  the triangle and the N of the row.

**Certificates behind the table** (`python3 -I compute/w3x1_fill431.py`, final table):

- 419 certified instances: 362 certificates stored in `compute/out/w3e4_certs/` (the directory
  holds 450 files, 131.7 MB; the other 88 are for instances outside the final list: 83 with
  classical N, 5 equilateral instances outside the published form ab | X, F-432 §3); 57 streamed into the checker with
  only the SHA-256 kept (54 by E4, the 3 completion certificates).
- 30,120,438 records in all; median 3,870; 16 certificates above 400,000 records, 7 above 10⁶.
  The largest: 291 α (7,48,49) 3,891,993; 299 Tβ (88,57,121) 2,277,510; 282 Tβ (99,40,121)
  1,998,118; 284 ISO120 (39,16,49) 1,510,155; 275 θ (30,11,36) 1,358,743; 236 Tβ (20,9,25)
  1,141,102; 251 Tβ (70,51,100) 1,117,957.
- Engine build: 128-bit 319, 64-bit 100; symmetry images (reason `S`) in 63.
- Corner rule / sweep: rule 2 with sweep norm1 252, norm0 95, norm2 34, long_rev 3; rule 1 with
  long_rev 29, long 6.
- Sources: `w3e4_certify.jsonl` 403, `w3e4_certify_extra.jsonl` 10, `w3e4_certify_heavy.jsonl` 2,
  `w3e4_certify_long.jsonl` 1 (282), `w3x1_certify.jsonl` 3.
- Every `VALID` line used names the tile, T and N of its table row (the builder ignores any other).
- **Stored files = checked text.** `python3 -I compute/w3e4_stored_sha.py` →
  `compute/out/w3e4_stored_sha.txt`: for all 436 stored certificates cited by accepted rows of
  `w3e4_certify*.jsonl`, the SHA-256 of the uncompressed file equals the one the checker printed
  when it accepted the text in the pipe (0 different, 0 missing).
- **Two checkers.** `python3 -I compute/w3e4_twochk.py` → `compute/out/w3e4_twocheck.txt`: the
  197 stored certificates without symmetry reasons and with at most 3,000 records were also given
  to the old checker `a9_certcheck.py`: 197 accepted by both, 0 disagreements (148 s).
- **Determinism** (completion, F-470 §1): re-running the 282 certificate reproduced its node count,
  record count and SHA-256 exactly.

# 5. The instances that had no checked certificate before (Task 3)

`compute/w3e4_task3.py` → `compute/out/w3e4_task3.tsv` joins every negative or exhausted row of
the earlier tables (`w2c3_audit.tsv`, `w2a3_thwb.jsonl`, `a9_table.tsv`) with the stored
certificates re-checked in F-430 and with the new certificates.

225 rows (every row of the three earlier tables whose answer was "no tiling", exhausted, or
open; collected in `compute/out/w3e4_list_all.tsv`):

| | rows |
|---|---|
| stored certificate re-checked by the new checker (F-430 §5) **and** a new certificate | 134 |
| no stored certificate before, new certificate now | 79 |
| no new certificate | 12 |

The 79 include every instance that F-191 and F-364 counted as certified with a file that was
later deleted (§6 item 2) and the 14 negatives that F-364 left without a full certificate. Of the
12 without a new certificate, 11 were marked OPEN in the earlier tables, not negative: 175 G2a
(9,7,12) on (105,105,140), 224 E120 (7,8,13) on the equilateral 112, 252 G2a (9,7,12) on
(126,126,168) and θ (12,7,16) on (168,168,126), 264 E120 (11,24,31) on the equilateral 264 and Tβ
(15,16,25) on (250,250,396), 275 G2a (25,11,30) on (275,275,330), 280 α (6,5,9) on (90,90,140)
(tiling file now, §2), 284 Tβ (10,21,25) on (250,250,284) (§3), 297 G2a (16,33,28) on
(396,396,693) and ISO120 (5,3,7) on (63,63,99) (tiling file now). All except 284's lie in N that
are tile counts. The twelfth was an earlier **negative without certificate**: 284 ISO120
(39,16,49) on (392,392,568) (F-191: "no tiling", 1.8·10⁶ nodes in one configuration; its a9
certificate run was stopped at 5.7 GB). E4's run for it did not finish (`w3e4_certify_284iso.log`
has no result). **It was certified when this file was completed** (F-470 §5: 1,510,155 records,
64-bit build with symmetry images, `compute/out/w3x1_certify.jsonl`); it is also excluded by the
character χ of F-160 (refereed in F-340; F-470 §3). So every negative entry of the earlier
tables now has a certificate accepted by the instance-bound checker. (`w3e4_task3.tsv` reads only
`w3e4_certify*.jsonl` and therefore still shows "none" for this row; X1 left E4's file unchanged.)

# 6. Errors and weak points found in earlier tables

1. **F-362 defect, no casualty.** All 136 stored certificates are accepted by the new checker
   bound to the instance of their table row (F-430 §5). No earlier "certified" entry whose file
   exists is wrong.
2. **Certificates counted but not kept.** F-191 (8 of 73) and F-364 (25 w2c3 certificates
   "checked", 8 on disk) quote checks of files that were deleted. All those instances are
   certified again here; `w3e4_task3.tsv` lists them.
3. **F-120 list cut-off.** 39 θ instances (t = 1, tile sides above 2000) are missing from
   `a2_instances_B2000.json` (F-432 §2). Harmless for F-120's flags; all 39 certified here.
4. **F-364's "every N ≤ 283 is decided"** rested, for 236, on one uncertified search of
   (20,9,25) on (250,250,472) (one engine, one corner order, rules 4b/4c active) and, for 280,
   on a tiling not present in the workspace. Both are now backed here (§2).
5. **F-364, list of candidates.** For several N the audit table lists fewer candidates than
   there are once the literature filters are not trusted (e.g. 236: the audit has two, the
   θ instance (870,59,900) on (3540,3540,3422) with t = 2 is a third). No verdict changes.
6. **No contradiction found**: no instance has both a verified tiling and an accepted
   certificate (the table builder would print `CONTRADICTION`); no certified instance
   contradicts a positive entry of the Bonfioli or Paliy ledgers as recorded in F-120/F-364; the
   numbers of tile counts and non-tile counts through 283 (141 and 142) equal those of Paliy's
   census as recorded in `sources/paliy-2026-status-and-census-279.md`.

# 7. Reproduction

    cd compute
    gcc -O2 -o w3e4_cbj w3e4_cbj.c && gcc -O2 -DWIDE -o w3e4_cbj128 w3e4_cbj.c
    python3 -I w3e4_enum.py --nmax 300 --selftest --compare          # instance list, 20 s
    python3 -I w3e4_cert.py --list out/w3e4_list_main.tsv --out out/w3e4_certify.jsonl --jobs 3 --trial 3 30 240 --final 1800
    python3 -I w3e4_cert.py --list out/w3e4_list_heavy3.tsv --out out/w3e4_certify_heavy.jsonl --jobs 1 --trial 90 400 --final 1800
    python3 -I w3e4_one.py 236 20,9,25 250,250,472 1 long 1 0 2400 out/w3e4_certify_heavy.jsonl
    python3 -I w3e4_cert.py --list out/w3e4_list_extra.tsv --out out/w3e4_certify_extra.jsonl --jobs 2 --trial 3 30 300 --final 1800
    python3 -I w3e4_recheck.py --dirs w3e4                           # stored certificates again, from disk
    python3 -I w3e4_import280.py && python3 -I a9_verify.py out/w3e4_tilings/w3e4_N280_tile6-5-9_T140-90-90.json
    python3 -I w3e4_census.py                                        # the table; re-verifies the tilings
    python3 -I w3e4_task3.py
    python3 -I w3e4_stored_sha.py && python3 -I w3e4_twochk.py       # stored = checked text; old checker agrees
    # completion (X1, F-470): the three remaining certificates, F-301, the final table
    python3 -I w3e4_one.py 299 88,57,121 1331,1331,2392 1 long_rev 0 0 3600 out/w3x1_certify.jsonl w3x1-Tbeta-299-j1
    python3 -I w3e4_one.py 291 7,48,49 588,588,1164 1 long_rev 1 5 1800 out/w3x1_certify.jsonl w3x1-alpha-291
    python3 -I w3e4_one.py 284 39,16,49 392,392,568 1 long_rev 1 8 1500 out/w3x1_certify.jsonl w3x1-ISO120-284
    python3 -I w3x1_rowb.py out/w3e4_census_instances.tsv > out/w3x1_rowb.tsv
    python3 -I w3x1_census.py                                        # final table; re-verifies the tilings
    python3 -I w3x1_fill431.py > out/w3x1_fill431.md                 # the numbers quoted in this file

Environment: `W3E4_CPUS` (cores for `taskset`, default 4-7), `W3E4_WORK` (scratch directory for
the pipes). A single instance: `python3 -I w3e4_one.py N a,b,c A,B,C rule sweep sym K seconds OUT.jsonl`.

**Compute time** (from the logs; CPU time was not logged directly). E4: 514 certificate runs in
`w3e4_certify*.jsonl` (510 accepted); per-instance wall times (trials plus the checked run, in
which engine and checker run side by side) add up to 8.0 h (6.28 + 0.12 + 0.80 + 0.82 h), of
which 1.1 h is engine time of the final runs; the 282 trials (`w3e4_trials_282.jsonl`) add 0.8 h.
Two or three instances ran at a time on four cores. Re-check of the 136 stored certificates 623 s,
forgery tests 2 min 14 s, enumeration about 20 s. Completion (X1, F-470): the three certificates
0.66 h of per-instance wall time (0.22 h engine), trials 0.23 h, the 282 reproduction 0.2 h, table
and invariant scripts a few seconds each; on cores 18–21. The checker (pure Python; 2,700–4,300
records per second in the completion pipes, about 6,000 from a file per F-430) dominates every
large run.

# 8. Limits and what I am unsure of

- **The conditional part.** A1–A4 are cited. A1 includes a journal theorem with a known gap
  (Laczkovich 2012, Lemma 7.1) repaired only in an arXiv paper, and the integrality of the tile
  from an arXiv paper; A3 and A4 are arXiv theorems formalized by their authors, not rebuilt
  here. I did not read Laczkovich 1995 or Snover et al. If the list of thirteen angle types is
  incomplete, the negative verdicts are incomplete in the same way.
- **A2 removes 1,122 γ = 2α instances without search** (non-classical N ≤ 300; 48 remain and
  are searched). It is a step in the proof of a journal theorem, read by me in TeX, not a
  numbered statement. (Two of the 1,122, for N = 28 and 44, are removed only by the theorem
  N ≥ 45 itself; both N are tile counts, so no verdict depends on them.)
- **The checker is the trust anchor and has one author.** F-430 gives the proof of soundness and
  the tests; it is unrefereed. As a cross-check, the old checker `a9_certcheck.py` was run on
  stored new certificates that contain no symmetry reason (§4).
- **Certificates not stored.** For the instances with more than 400,000 records only the SHA-256
  of the text is kept. They were checked once, in a pipe; re-checking means re-running the
  engine (deterministic for a fixed binary; I did not test that the SHA-256 is reproduced on a
  second run).
- **Classical N** are quoted as tile counts from the classical constructions (squares, sums of
  two squares, 3t², 6t²); no tiling file was produced or checked for them here.
- **"Open" means open here**: no tiling file and at least one candidate instance without a
  certificate within my budget. It is not evidence either way.
- Enumerator bounds are stated in F-432 §7.

# Completion note (agent X1, 6 Dec 2026)

This file was written by agent E4 (IDs 430–439), who stopped before filling it in; **agent X1
(IDs 470–479) completed it.** The first person in §§4–8 is E4. What X1 changed:

- Replaced the nine placeholders (headline, theorem, counts, tilings, 236, open, statistics,
  Task 3, time) with text computed from the data on disk (`compute/w3x1_fill431.py` →
  `compute/out/w3x1_fill431.md`); extended the header (evidence, tags, related), the theorem's
  hypothesis ("and, for N = 291, on F-301"), one sentence under "Unconditional parts", and §7
  (completion commands; E4's integrity scripts `w3e4_stored_sha.py`, `w3e4_twochk.py`, whose
  outputs were on disk but not cited). No other sentence of E4's was changed.
- Substance beyond E4's table on disk, all in F-470: (1) E4's `w3e4_census_300.tsv` was written
  before E4's own 282 certificate, so it showed 282 as open; (2) three new certificates (299 Tβ,
  291 α, 284 ISO120); (3) 291's Tβ instance is excluded by the refereed theorem F-301, not by a
  certificate — so the title's "every 'not a tile count' backed by certificates" holds for 147 of
  the 148 N and for all instances of 291 but one; (4) F-432 §3's statement that the 291 α instance
  "is certified" was not true when written; it is now.
- §8, item "Certificates not stored": the SHA-256 reproduction is now tested (282, identical
  hash, node and record counts; F-470 §1).
- Status unchanged: computed; the checker F-430 is still unrefereed.
