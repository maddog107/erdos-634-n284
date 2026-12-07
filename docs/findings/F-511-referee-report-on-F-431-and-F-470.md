---
id: F-511
title: Referee report on F-431 and F-470 (census N ≤ 300) — confirmed, conditional on A1–A4, on the checker (F-430, refereed in F-510) and, for N = 291, on F-301; an independent enumerator reproduces the instance list exactly (up to two instances in N = 28, 44, which are tile counts); all 362 stored certificates re-checked; 40 of the 57 streamed certificates (all those of negative N and of 284) regenerated with the same SHA-256; all 21 tiling files accepted by an independent verifier; A1–A4 are used only to discard instances
status: computed
evidence: compute/w3r2_enum.py → compute/out/w3r2_enum_instances.tsv (own enumerator, standard library only, nothing imported from the workspace); compute/w3r2_compare.py → compute/out/w3r2_compare.txt; compute/w3r2_recheck.py → compute/out/w3r2_recheck.tsv; compute/w3r2_regen.py → compute/out/w3r2_regen.jsonl; compute/w3e7_verify.py (unmodified) → compute/out/w3r2_verify_tilings.txt; compute/w3r2_clash.py → compute/out/w3r2_clash.txt; compute/w3r2_spot.py → compute/out/w3r2_spot.txt; first-hand reading of the A2, A3, A4 sources in ext/ (line numbers below)
tags: [referee, census, small-n, certificate, dependencies, wave3]
related: [F-431, F-470, F-432, F-430, F-510, F-110, F-301, F-444, F-160, F-161]
---

## Verdicts

| claim | verdict |
|---|---|
| F-431 Theorem 1: the 21 non-classical tile counts (with the 130 classical N) | confirmed: all 21 tiling files (and the second 297 file `w3e3_tiling_n297_h0_1.json`) accepted by `w3e7_verify.py`, the verifier written for F-460 without consulting `a9_verify.py`; SHA-256 of each file equal to the table's |
| F-431 Theorem 2: 148 N are not tile counts | confirmed, conditional on A1–A4, F-430 and (291 only) F-301 |
| F-431 Theorem 3 / F-470: 284 is open, exactly through (10,21,25) on (250,250,284) | confirmed (same conditions); its four other instances re-checked (three stored, ISO120 regenerated) |
| the instance list (F-431 §1, F-432) | confirmed-with-corrections (K1, K2) |
| verdict per N from the instance statuses (F-431 §1, F-470 §6) | confirmed: recomputed, 0 disagreements in 300 N |
| F-470 §1 (282 decided by E4's own certificate) | confirmed: regenerated, same SHA-256, accepted |
| F-470 §2 (F-301 excludes 291's Tβ (30,91,100) on (1000,1000,873)) | confirmed by hand: (m, k, j) = (3, 10, 1), tile (mk, k²−m², k²) = (30, 91, 100), T = (k³, k³, m(3k²−m²)) = (1000, 1000, 873), 2jm = 6 < 10 |
| F-470 §3, §4 (χ for 284 ISO120, κ₁ for 291 α) | arithmetic confirmed by hand (χ = 936 ≠ 0 mod 1872 with x = 1223, x² ≡ 1; J(T) = (7t²−t+7)(84t⁻²+12t⁻¹+84), κ₁ = 36 ≠ 0 mod 48); the theorems behind them not re-derived. Not used by any verdict |
| F-470 §5 (three new certificates 299, 291, 284) | confirmed: all three regenerated with F-470's configurations and accepted, each with exactly the SHA-256 of F-470 §5 (291: 3,891,993 records, 4,720,666 nodes as in F-470, checker peak 3.14 GB; 299: 2,277,510; 284: 1,510,155) |
| F-431 §4 "stored files = checked text" | confirmed independently: 362 of 362 stored census certificates accepted, SHA-256 equal to the table |
| F-431 §8 "I did not test that the SHA-256 is reproduced on a second run" | now tested: 40 regenerations, every one reproduced the table's SHA-256 |
| F-431 "What the negative verdicts use" | confirmed-with-corrections (K2, K3) |

## 1. The instance list, recomputed independently

`compute/w3r2_enum.py` (mine; standard library; nothing imported from the workspace) generates,
for each of the 13 rows of F-110, every primitive tile of the row's family and every T = λ·T0 with
N = area(T)/area(t) ≤ 300, using exact arithmetic in Q(√−H):

- T0 is computed from the row's angle type (each angle a combination pα + qβ + rγ multiplied out
  exactly, half turns counted), never typed in. For every tile the script asserts the closed form of
  ρ = area(T0)/area(t) (W: 2f² − e², P: (2f²−e²)(3f²−e²), Tβ: 3f² − e², α: (2f² − e²)/b, θ: 1/b
  with T0 = (f, f, e); ISO120: (a+2b)/b, F1: (a+b)/b, F2: (a+2b)(2a+b), F3: 3(a+2b)(a+b), F4:
  (2a+b)(a+b), E120 and E60: 1/(ab); G2a: 1/b with T0 = (k, k, m)), and Heron's formula for every
  instance (`assert H(T) == N²·H(t)`).
- λ is an integer because the sides of T are sums of tile sides and T0 is primitive; λ runs over the
  multiples of the least λ that makes N integral.
- Bounds, each a consequence of the row's least N: Group 1 non-θ rows need f ≤ 17 (searched to 40,
  asserted); θ with A4 has λ = j(f+e) and N = λ²/b = j²(f+e)/(f−e); since gcd(f−e, f+e) ≤ 2, integrality forces (f−e)/2 ≤ j², so N ≥ (f+e)/2 and f + e ≤ 600; Group 2 rows have
  N ≥ a + b (asserted; searched to a + b ≤ 400); E60 and E120 with A3 have N ≥ ab; G2a with A2 has
  N = t²/b > b, so b < 300.
- Filters applied without search, as in the census: A2 (G2a: t − b − m in the semigroup ⟨k, b, m⟩),
  A3 (ab | X for E60/E120), A4 ((f + e) | λ for θ), and the elementary side condition for θ outside
  Bonfioli's form (b ∤ λ): every side of T must be a non-negative integer combination of a, b, c
  (a side of T is the union of the tile edges lying on it). The semigroup test is exact (a
  generator g can absorb g copies of another, so the largest generator is used fewer than g times;
  checked against a dynamic program on 20,000 random cases).

**Result** (`python3 -I compute/w3r2_compare.py`, `compute/out/w3r2_compare.txt`): my list has
452 instances, the census 450. Every census instance is in my list, and my list has exactly two
more: (28, G2a (9,7,12) on (42,42,56)) and (44, G2a (25,11,30) on (110,110,132)). Both pass the A2
decomposition (14 = 1·3 + 7 + 4; 22 = 1·5 + 11 + 6) and are removed in the census only by the
*conclusion* N ≥ 45 of Beeson's Theorem N45 — which F-431 §8 states. Both N are tile counts, so no
verdict depends on them. Row by row the counts agree (θ 267, W 50, G2a 48 (+2), Tβ 38, F1 16,
E120 8, ISO120 8, α 7, E60 4, P, F2, F3, F4 1 each); the θ instances removed by the side
condition are 1,698, as in F-431. The 24 N with an empty list (22, 38, …, 286) have an empty list
in mine too.

**Verdicts recomputed** from the instance statuses (`w3r2_compare.py`, last line): 130 classical,
21 tile counts, 148 not, 1 open — 0 disagreements with `w3x1_census_300.tsv`.

**No clash with any known tiling** (`python3 -I compute/w3r2_clash.py`): none of the 420 negative
instances (419 certified, 1 F-301) is, up to scale, the instance of any of the 347 complete tiling
files under `compute/out/` or of any of the 150 FOUND rows of `a9_table.tsv`.

## 2. Certificates re-run

**Stored** (`python3 -I compute/w3r2_recheck.py out/w3r2_recheck.tsv --jobs 1`): for each of the 362
CERTIFIED rows with a stored file, the unmodified checker with `--tile`/`--tri` typed from the
table row (never from the file or its name). **362 of 362 accepted, every VALID line names the
row's tile, T and N, every SHA-256 equals the table's**; 2,473,152 records, 669 s of checker time.

**Streamed** (`w3r2_regen.py N a,b,c A,B,C K rule sweep sym OUT`): the instance is rebuilt by
`w3e4_lib.build`, the unmodified engine (`w3e4_cbj`/`w3e4_cbj128`) writes into a FIFO, `tee` sends
the text both to coreutils `sha256sum` (independent of the checker) and to the unmodified checker
bound to the table's instance. Configuration (K, rule, sweep, symmetry) taken from the accepted
JSON line.

**40 certificates regenerated, 21,954,624 records, every one accepted by the checker bound to the table's instance, every one with exactly the table's SHA-256 (computed by coreutils, not by the checker), 0 failures.** This covers every streamed certificate of every negative N and of 284 (the 17 not regenerated belong to instances in N = 176, 189, 207, 224, 240, 275, 280, 297, which are tile counts through a verified tiling, so they bear on no verdict). Five 128-bit runs first failed for lack of memory (the 128-bit engine needs more than 1.5 GB of address space; core dump, empty output, correctly not accepted) and were repeated with 2.3 GB; those failed attempts are also in the JSON file. Peak checker memory 3,141,136 kB (291).

| N | row | tile | T | records | engine configuration | engine s | wall s | checker peak MiB | SHA-256 (first 16) | accepted, SHA = table |
|---|---|---|---|---|---|---|---|---|---|---|
| 135 | E120 | (3,5,7) | (45,45,45) | 307,261 | K=10 r1 long_rev sym 64 | 18.82 | 79.2 | 273 | edb08978ae17832d… | yes |
| 138 | Tbeta | (21,40,49) | (343,343,414) | 73,475 | K=10 r2 norm1 128 | 4.767 | 19.9 | 74 | 34fbeff7b577475a… | yes |
| 156 | Tbeta | (12,7,16) | (128,128,234) | 373,233 | K=8 r2 norm1 sym 64 | 21.014 | 84.0 | 296 | 823b292e400182b1… | yes |
| 161 | alpha | (12,7,16) | (112,112,161) | 340,215 | K=8 r2 norm1 sym 64 | 19.74 | 88.5 | 267 | 19575850660d4100… | yes |
| 167 | Tbeta | (40,39,64) | (512,512,835) | 115,483 | K=10 r2 norm1 128 | 8.615 | 32.0 | 104 | e247c3ef32bec43d… | yes |
| 179 | Tbeta | (72,17,81) | (729,729,1432) | 94,584 | K=10 r2 norm1 128 | 8.638 | 27.0 | 94 | 5e16d763cc8fd1c5… | yes |
| 183 | Tbeta | (24,55,64) | (512,512,549) | 372,563 | K=10 r2 norm1 128 | 40.63 | 134.0 | 312 | dbbb5b629e7a2e31… | yes |
| 184 | ISO120 | (7,8,13) | (104,104,184) | 87,485 | K=10 r1 long_rev sym 64 | 3.912 | 19.3 | 85 | 02948edfbddbfbe6… | yes |
| 198 | G2a | (81,88,117) | (1188,1188,1716) | 144,614 | K=10 r2 norm1 128 | 10.796 | 48.7 | 131 | eb5ed3e2ed6d2319… | yes |
| 204 | G2a | (49,51,70) | (714,714,1020) | 262,672 | K=10 r2 norm1 128 | 21.25 | 87.3 | 217 | ba46207ea5adc08a… | yes |
| 204 | theta | (70,51,100) | (1020,1020,714) | 120,120 | K=10 r2 norm0 128 | 9.707 | 37.9 | 108 | 9ebb4ad38e379f6b… | yes |
| 206 | W | (66,85,121) | (1236,935,1331) | 200,790 | K=9 r2 norm1 128 | 18.341 | 71.7 | 165 | 8afe80c84cdbc818… | yes |
| 217 | W | (55,96,121) | (1085,1056,1331) | 154,272 | K=9 r2 norm1 128 | 12.304 | 55.3 | 140 | 8c0511d95ab7eeb9… | yes |
| 219 | Tbeta | (90,19,100) | (1000,1000,1971) | 382,281 | K=9 r2 norm1 128 | 32.692 | 118.6 | 316 | 535b1a3d90682fa6… | yes |
| 220 | F1 | (39,16,49) | (312,392,440) | 214,568 | K=8 r2 norm1 64 | 11.079 | 63.7 | 183 | 1637e2e7107ab4f3… | yes |
| 227 | Tbeta | (36,65,81) | (729,729,908) | 673,879 | K=10 r2 norm1 128 | 82.967 | 284.6 | 548 | 3c74ec7fafebe275… | yes |
| 228 | G2a | (784,57,812) | (3192,3192,3306) | 89,524 | K=6 r2 norm1 128 | 8.983 | 34.0 | 89 | 2b08f4debd83a030… | yes |
| 228 | G2a | (64,57,88) | (912,912,1254) | 264,498 | K=10 r2 norm2 128 | 25.8 | 96.4 | 220 | 157c5922f29c917e… | yes |
| 228 | theta | (88,57,121) | (1254,1254,912) | 162,719 | K=9 r2 norm0 128 | 13.64 | 57.6 | 136 | d1e8e49fb3803d5a… | yes |
| 231 | E120 | (7,33,37) | (231,231,231) | 197,681 | K=9 r2 norm1 sym 64 | 14.403 | 59.5 | 167 | 4ad300f766f2bba3… | yes |
| 236 | Tbeta | (20,9,25) | (250,250,472) | 1,141,102 | K=7 r1 long sym 64 | 90.552 | 386.7 | 1039 | d75b15e4b40211fc… | yes |
| 239 | W | (84,95,144) | (1673,1140,1728) | 76,311 | K=8 r2 norm2 128 | 5.114 | 20.6 | 74 | 6d642f2620ddda6a… | yes |
| 251 | Tbeta | (70,51,100) | (1000,1000,1757) | 1,117,957 | K=9 r2 norm1 128 | 148.136 | 437.4 | 880 | 983401f8f4f80f15… | yes |
| 263 | Tbeta | (110,21,121) | (1331,1331,2630) | 986,986 | K=9 r2 norm1 128 | 112.527 | 316.5 | 762 | 17d256eec5154288… | yes |
| 263 | W | (60,119,144) | (1315,1428,1728) | 236,568 | K=8 r2 norm1 128 | 19.199 | 80.7 | 206 | fd867c31bef0a2b1… | yes |
| 270 | F1 | (7,8,13) | (84,156,180) | 168,577 | K=10 r2 norm1 64 | 8.03 | 39.8 | 139 | e8cb0135c263d243… | yes |
| 270 | G2a | (841,120,899) | (5220,5220,5580) | 221,922 | K=6 r2 norm1 128 | 18.42 | 99.2 | 193 | 7b702f8f450b35f6… | yes |
| 270 | G2a | (169,120,221) | (2340,2340,3060) | 286,533 | K=8 r2 norm1 128 | 22.236 | 126.9 | 240 | 8c8132bb873753a1… | yes |
| 270 | G2a | (49,120,91) | (1260,1260,2340) | 504,400 | K=10 r1 long_rev 128 | 47.513 | 203.5 | 402 | e42baa61b19ec943… | yes |
| 270 | theta | (91,120,169) | (2340,2340,1260) | 123,490 | K=8 r2 norm0 128 | 7.032 | 39.1 | 106 | 8c0ac41de812d7af… | yes |
| 276 | G2a | (1156,69,1190) | (4692,4692,4830) | 181,200 | K=5 r2 norm1 128 | 15.744 | 68.7 | 159 | 0cfeb45b041c47e4… | yes |
| 276 | G2a | (100,69,130) | (1380,1380,1794) | 962,087 | K=9 r2 norm1 128 | 108.195 | 362.2 | 803 | 2188cbb0cb7c287d… | yes |
| 276 | theta | (1190,69,1225) | (4830,4830,4692) | 95,594 | K=6 r2 norm1 128 | 7.707 | 24.4 | 87 | 9f30280044910c2a… | yes |
| 276 | theta | (130,69,169) | (1794,1794,1380) | 549,626 | K=9 r2 norm0 128 | 57.833 | 211.9 | 443 | a1812daf2bf868f9… | yes |
| 279 | G2a | (225,31,240) | (1395,1395,1488) | 278,817 | K=8 r2 norm2 128 | 29.534 | 94.2 | 220 | 8d838fab75eceaeb… | yes |
| 279 | theta | (240,31,256) | (1488,1488,1395) | 713,761 | K=7 r2 norm1 128 | 87.326 | 289.0 | 590 | dfe3db416a76321f… | yes |
| 282 | Tbeta | (99,40,121) | (1331,1331,2538) | 1,998,118 | K=9 r1 long_rev 128 | 243.621 | 763.0 | 1579 | e77a65d8a711f943… | yes |
| 284 | ISO120 | (39,16,49) | (392,392,568) | 1,510,155 | K=8 r1 long_rev sym 64 | 132.086 | 386.1 | 1193 | d12a5136aa1e5a9c… | yes |
| 291 | alpha | (7,48,49) | (588,588,1164) | 3,891,993 | K=5 r1 long_rev sym 64 | 479.539 | 1572.0 | 3067 | 7918c372190550f7… | yes |
| 299 | Tbeta | (88,57,121) | (1331,1331,2392) | 2,277,510 | K=9 r1 long_rev 128 | 329.238 | 902.8 | 1917 | 87667238b30345e6… | yes |

## 3. Spot-checked N

The brief asked for at least 15 negative N, including 7, 11, 135, 236, 282, 291, 299 and the 284
instances other than (10,21,25). `python3 -I compute/w3r2_spot.py` (`compute/out/w3r2_spot.txt`)
marks an N as re-checked when every instance of my list is in the census list and every census
instance of that N is a stored certificate I re-ran, a streamed certificate I regenerated with the
table's SHA-256, or the F-301 exclusion (291 Tβ). **Result: all 148 negative N are re-checked in this sense** ("not fully re-checked: []"), and all 21 non-classical tile counts have a tiling accepted by `w3e7_verify.py`. For 284 the four decided instances are re-checked; the fifth is the open one. The N the brief named:

| N | instances | how each was re-checked here |
|---|---|---|
| 7, 11 | 2 each | stored certificates re-run |
| 22, 286 (and the other 22 N with an empty list) | 0 | my enumerator also finds none |
| 135 | 6 | 5 stored; E120 (3,5,7) on the equilateral 45 regenerated (307,261 records) |
| 156 | 5 | 4 stored; Tβ (12,7,16) on (128,128,234) regenerated |
| 219 | 3 | 2 stored; Tβ (90,19,100) on (1000,1000,1971) regenerated |
| 236 | 3 | G2a and θ stored; Tβ (20,9,25) on (250,250,472) regenerated (1,141,102 records) |
| 270 | 7 | 2 stored; the five streamed ones (θ, F1, three G2a) regenerated |
| 282 | 1 | Tβ (99,40,121) on (1331,1331,2538) regenerated (1,998,118 records) |
| 284 | 5 | G2a, W, θ stored; ISO120 (39,16,49) on (392,392,568) regenerated (1,510,155); Tβ (10,21,25) on (250,250,284) undecided |
| 291 | 4 | 2 θ stored; α (7,48,49) on (588,588,1164) regenerated (3,891,993 records); Tβ (30,91,100) by F-301 (checked by hand above) |
| 299 | 5 | 4 stored; Tβ (88,57,121) on (1331,1331,2392) regenerated (2,277,510) |

## 4. Corrections

- **K1 (wording).** F-431 says A2 "removes 1,122 γ = 2α instances without search". That number is
  relative to F-432's enumeration box (b ≤ 1999). Without A2 the set of G2a candidates with
  N ≤ 300 is infinite (F-432 §2 says so: b = N·q²); e.g. N = 7, tile (1369, 567, 1628), T =
  (2331, 2331, 2772) (m = 44, k = 37, λ = 63 < b + m). A2 is what makes the G2a list finite
  (t ≥ b + m ⇒ b < N). With my box b < 300 (sufficient under A2) the count is 254 removed, 50 kept.
  The kept instances agree; no verdict changes.
- **K2 (dependency).** The two G2a instances of N = 28 and 44 are removed by the theorem N ≥ 45
  itself, not by the decomposition; F-431 §8 says this, its dependency list (Result section) does
  not. Harmless: both N are tile counts.
- **K3 (A4 has more inside it than the line suggests).** A4 is the theorem `isosceles1` of
  arXiv:1206.2229; its proof (TeX lines 4782–4900, read) obtains X = μc and λ = M(f + e) from the
  Coloring theorem (line 1101, whose proof I read: the fan argument and the parity of edges at each
  interior vertex) and from Lemma XY (law of sines). The coloring argument in turn uses Lemma
  `standardvertices` and Laczkovich's linear independence of α, β over Q (Lemma `angles`), which I
  did not check. So A4 is "read first-hand, two cited ingredients not re-checked".
- **Remark (classical N).** The 130 classical N are tile counts by the classical constructions
  (n² by similarity; x² + y² by a right triangle cut along its altitude into two similar triangles
  tiled by x² and y² copies; 3t² and 6t² by the equilateral triangle cut into three 30-30-120 or six
  30-60-90 triangles). No tiling file exists for them and none is needed; F-431 says so (§8).

## 5. Dependencies, in plain terms

Every negative verdict says: "for this N, every possible (tile, triangle) pair has no tiling". The
list of possible pairs is cut down by four results from the literature. All four are used **only to
throw instances away** — never to add an instance and never to make a positive claim. So an error in
any of them can only make a "not a tile count" verdict wrong (an instance that should have been
searched was skipped); it can never make a "tile count" verdict wrong, because those rest on tiling
files checked here.

| | what it says | used for | source read first-hand? |
|---|---|---|---|
| A1 | if N is not classical, the tile and T are, up to similarity, one of the 13 row types of F-110 (four tile families) | everything: defines the candidate list | **No.** Laczkovich 1995 (*Discrete Math.* 140) and Snover–Waiveris–Williams 1991 were not obtainable (HTTP 403; `sources/laczkovich-1995-tilings-of-triangles.md`, `sources/snover-waiveris-williams-1991-reptiling.md`: "NOT READ", known only from restatements in Beeson's isosceles paper Thm 3.1, Beeson–Roşu Thm 9, Beeson–Laczkovich–Zhang Thm 11). Laczkovich 2012 (`ext/a1-papers/laczkovich2012-dcg.pdf`) was read through Thm 3.3 by agent A1 (`sources/laczkovich-2012-convex-polygons.md`), with a known gap in its Lemma 7.1 repaired only in an arXiv paper; integrality of the tile, Beeson–Zhang arXiv:2604.01314: statements read by A1, proofs not checked. I did not re-read either; my A1 knowledge is these notes and F-110. |
| A2 | for the γ = 2α tile (k², m²−k², km) and T = t·(k,k,m): t = pk + q′b + rm with q′, r ≥ 1 | to make the G2a list finite (and, for N = 28, 44, the conclusion N ≥ 45) | **Yes**: `ext/arxiv-1206.1974/IsoscelesTilings-OctoberRevision.tex` lines 2700–2990: Lemma `qandrnotzero` (line 2810; pigeonhole, using Lemma `twobeta`: no vertex has two β or two γ angles, and the position of the α angles at A and B) and the proof of Theorem N45 (line 2935; equation `eq:N45tsum` at line 2969: X = pa + qb + rc, k ∣ q because gcd(k, b) = 1). Read and followed; Lemma `twobeta` (line 1880), `rationaltile` and `luthar` not re-checked. A step of a journal proof, not a numbered statement. |
| A3 | equilateral T tiled by a 2π/3 or π/3 tile (a, b, c): ab divides the side of T | E60, E120 lists | **Yes, and re-derived**: `ext/arxiv-1812.07014/TriangleTilingEquilateral-Arxiv-Nov2026.tex` lines 1181–1300, Thm `abdividesX` and Cor `abdividesN` (Harries' additive-function argument). I re-derived each step; I found no gap. |
| A4 | θ row, tile (ef, f²−e², f²), T = λ(f, f, e): (f + e) ∣ λ | θ list | **Yes, with two ingredients cited** (K3): `ext/arxiv-1206.2229/TriangleTiling3Arxiv-Nov2026.tex` lines 1101–1180 (Coloring theorem) and 4782–4900 (Lemma XY at 4782, theorem `isosceles1` at 4811). |
| side condition | each side of T is a sum of tile sides | θ instances outside Bonfioli's form | elementary; proved in §1 |
| F-301 | row B needs 2jm ≥ k | 291 Tβ only | refereed in F-444 (relative to Beeson–Roşu's Lemma `longrun`, read by two readers) |
| checker | a VALID line means no tiling | all 419 certified instances | F-430, refereed in F-510 (confirmed-with-corrections, no soundness gap) |

**What a reader must trust**, after this report:

1. **A1** on citation alone — nobody in this workspace has read the 1995 and 1991 papers. This is
   the weakest link: if the 13-row list missed a family, some "not a tile count" could be false.
2. Inside A2 and A4, the cited lemmas named above (Lemma `twobeta`, the Coloring theorem's inputs,
   Lemma `rationaltile`, Laczkovich's linear independence).
3. The Python interpreter and the 409 lines of `w3e4_certcheck.py` (proof re-derived in F-510).
4. Nothing from the driver logs: every certificate behind a negative verdict (and behind 284's four
   decided instances) was re-run by me, the stored ones from disk and the streamed ones regenerated
   (F-510 W1). The 17 streamed certificates I did not regenerate lie in N that are tile counts.
5. For 291: F-301 and its source lemma (F-444).

## 6. What I could not check

- A1's primary sources (not obtainable); the proofs of the cited lemmas inside A2 and A4.
- The 17 streamed certificates of instances in N that are tile counts (not needed for any verdict).
- The "two checkers" cross-check of F-431 §4 and the w3e4 forge/recheck of F-430 were not re-run
  (they write into E4's output files).
- Paliy's census numbers (F-431 §6 item 6): I only confirmed that the table gives 141 tile counts
  and 142 non-tile counts through 283; I did not open Paliy's census.

## 7. Reproduction

    cd compute
    python3 -I w3r2_enum.py 300 > out/w3r2_enum_instances.tsv          # 21 s
    python3 -I w3r2_compare.py > out/w3r2_compare.txt
    python3 -I w3r2_clash.py > out/w3r2_clash.txt
    python3 -I w3r2_recheck.py out/w3r2_recheck.tsv --jobs 1            # 362 stored certificates
    W3R2_VMEM_KB=2300000 python3 -I w3r2_regen.py 299 88,57,121 1331,1331,2392 9 1 long_rev 0 out/w3r2_regen.jsonl 3600
    W3R2_VMEM_KB=3600000 python3 -I w3r2_regen.py 291 7,48,49 588,588,1164 5 1 long_rev 1 out/w3r2_regen.jsonl 1800
    # … one line per regenerated certificate, configurations as in out/w3r2_regen.jsonl; the last 27 were
    # run as two chains of w3r2_regen.py lines (W3R2_VMEM_KB=2300000), list built from the accepted
    # JSON lines of w3e4_certify*.jsonl for streamed certificates of negative N
    for each tiling file F with tile t and triangle T in the table:
        python3 -I w3e7_verify.py --tile t --T T F; sha256sum F          # → out/w3r2_verify_tilings.txt (22 files, 3 s)
    python3 -I w3r2_spot.py > out/w3r2_spot.txt

All on cores 26–28 (`taskset`), each process under `timeout` and `ulimit -v` (1.2–3.6 GB; the 291
checker alone needs about 3 GB, so it ran with nothing else of mine beside it).
