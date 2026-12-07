---
id: F-110
title: Complete case list (tile shape × triangle shape) with the N-formula and existence status of each row
status: cited
evidence: per-row citations below (Beeson–Roşu arXiv:2607.23453v4; Beeson arXiv:1206.2229v6, 1206.1974v9, 1812.07014v4; Zhang arXiv:2512.22696v4; Laczkovich DCG 2012 Thm 3.3; grey literature marked [G]); notes in sources/
tags: [classification, case-list, literature, necessary-conditions, existence]
related: [F-111, F-112, F-113, D-110, D-111, D-113, D-114, I-110]
---

# What this is

Every tiling of a triangle T by N congruent tiles falls in exactly one row below. The row list is
Laczkovich's classification (1995 Thms 4.1, 5.1, 5.3; 2012 Thm 3.3) as restated in Beeson–Roşu
(Thms 3, 4, 5, 7, 9) and Beeson's isosceles paper (Thm 3.1). I read the restatements and Laczkovich
2012; I did **not** read Laczkovich 1995 or Snover et al. 1991 (see their source notes).

Nothing here is re-verified. Rows marked **[G]** rest on unrefereed GitHub repositories (Bonfioli,
Paliy, Harries); their authors report Lean or exact-arithmetic checks that I did not rerun.

**Notation.** Tile sides (a,b,c) opposite angles (α,β,γ). "Classical set" C = {x²+y² (x,y ≥ 0, not both
0), 3t², 6t²}. Group 1 (3α+2β=π): primitive tile (mk, k²−m², k²), gcd(m,k)=1, 0<m<k; b = k²−m²,
Q = b+c = 2k²−m², P = b+2c = 3k²−m². Group 2 (γ=2π/3): c² = a²+ab+b², a,b,c pairwise coprime.
"Scale" t or j: the integer multiplier in N = D·t². If a (tile, T) pair is tileable at scale t it is
tileable at every multiple of t (cut T into k² copies).

# A. Rows whose N-set is completely known (all inside C)

| # | T | tile | N | Status | Citation |
|---|---|---|---|---|---|
| A1 | any | similar to T | m² | complete | Snover et al. 1991, as Beeson–Roşu Thm 5 |
| A2 | right, legs m:k | similar | m²+k² | complete | same |
| A3 | 30-60-90 | similar | 3m² | complete | same |
| A4 | isosceles (β,β,2α) | right tile (α,β,π/2) | 2n², any isosceles T; 2(r²+p²) iff tan β = r/p; n² iff T right isosceles; 6n² iff base angles π/6 | complete (nec. and suff.) | Beeson isosceles v9 Thms 7.8, 7.10 |
| A5 | equilateral | (π/6,π/3,π/2) | 2n² or 6n² | complete | isosceles v9 Thm 8.2; Laczkovich 2012 Thm 3.3(ii) |
| A6 | equilateral | (π/6,π/6,2π/3) | 3n² | complete | isosceles v9 Thm 8.2 with Lemma 8.1; Laczkovich 2012 Thm 3.3(i) |
| A7 | (π/6,π/6,2π/3) | (π/6,π/3,π/2) | 6n² (and 2n²) | complete | isosceles v9 Thm 8.2 |

Supporting statements: T with commensurable angles that is scalene or right isosceles has only
reptilings (Beeson–Roşu Thm 4, from Laczkovich 1995 Thm 5.3); commensurable angles ⇒ N is a square, a
sum of two squares, or 2, 3, 6 times a square (Beeson no-seven Thm 7).
**Consequence:** every N outside C comes from rows B–E, where the tile is an integer triangle
(Beeson–Zhang Thm 1.2).

# B. Equilateral T, tile with one angle π/3 or 2π/3 and incommensurable angles

| # | tile | Necessary | Existence known | Gap |
|---|---|---|---|---|
| B1 | γ=π/3, c²=a²−ab+b² | N = m²ab (Beeson equilateral v4 Thm 7 [Harries] + Cor 1); N not prime (Thm 3) | all m ≥ 3⌈(a²+b²−a−b)/(ab)⌉ (Zhang Thm 5). Explicit: 1440 by (5,8,7), 1944 by (3,8,7) (Herdt) | small m. Equilateral v4 Table 2 lists ~35 undecided (N, tile) with N ≤ 1440. [G] Bonfioli excludes 105, 120; Paliy claims thresholds 3(⌊A/B⌋+1) |
| B2 | γ=2π/3, c²=a²+ab+b² | N = m²ab (same Thm 7 + Cor 1); N not prime (Thm 6) | all m ≥ 3⌈(c²−a−b)/(ab)⌉ (Zhang Thm 4); (3,5,7): m ≥ 9, N = 1215 | small m. [G] 240 = 15·4² exists (Paliy), 135 = 15·3² excluded (Bonfioli, Paliy); "15m² exactly for m ≥ 4" (Paliy) |

# C. Isosceles (not equilateral) T, integer tile

| # | T | tile relation | Necessary | Existence known | Gap |
|---|---|---|---|---|---|
| C1 | (α,α,π−2α) | γ=2α; tile (k², m²−k², km), m/2<k<m | N·b a square, i.e. N = t²(m²−k²); N not squarefree (isosceles v9 Thm 11.7); N ≥ 45 (Thm 11.11). [G] t ≥ 2 and (m+k)/(m−k) ≤ 2t−1 (Bonfioli "Theorem F" as quoted by Paliy) | every rational tile, for some huge N (Laczkovich 1995 Fig. 3, as reported; 6028020 for (4,5,6)); explicit 720, 1125 with (4,5,6) (Herdt) | everything between: "swath of ignorance between 45 and 720" (Beeson). No general small-scale construction found |
| C2 | (α,α,π−2α) | γ=2π/3 | T = λ(c,c,a+2b), N = λ²(a+2b)/b, b ∣ λ² (Beeson–Roşu §8; isosceles v9 §12); N ≥ 33 (Thm 12.10); N not prime (attributed to Bonfioli) | some huge N for every rational tile (Laczkovich 1995 Thm 2.5, as reported); 2673 with (3,5,7) (Herdt); m²b(a+2b) whenever the equilateral triangle of side mab is tileable (Zhang Prop 8) | all small scales; isosceles v9 Thm 12.10 tabulates candidates ≤ 200 |
| C3 | (α,α,α+2β) | Group 1 | (2k+m) ∣ M and N(k−m) = j²(m+k)(2k²−m²) (1206.2229v6 Thm 28); N not prime (Thm 29). [G] N = r²·b·Q (Bonfioli) | 84, 189, 336 with (2,3,4) (v6 §14). [G] 280 with (6,5,9); all sufficiently large r (Paliy) | Beeson's conjecture: tileable iff r ≥ 2; "Both directions are open". [G] r = 1 excluded in three instances: N = 21 with (2,3,4) and N = 70 with (6,5,9) (Bonfioli), N = 136 with (3,8,9) (Paliy); r ≥ 2 confirmed for those three tiles (Paliy) |
| C4 | (β,β,3α) | Group 1 | N = j²P (v6 Thm 21); j ≥ 2 (Beeson–Roşu Thm 37) | k ∣ j (v6 Thm 22); 99 = 3²·11 (Bonfioli). [G] every j ≥ k (Paliy construction, Bonfioli Lean) | 2 ≤ j < k. [G] conjecture "iff j ≥ k"; excluded 92, 104, 156, 188 (all j = 2 < k); first open N = 351, 423 |
| C5 | (α+β,α+β,α) | Group 1 | N/M² = (1+s)/(1−s) (v6 Thm 23); N not prime (Thm 24); N ≥ 45 (Thm 27). [G] N = t²b, t ≥ 2, t·m ≥ 2k (Bonfioli); t·m·(k−m) ≥ k² (Paliy) | every rational tile for some (large) N (v6 Thms 25–26, Cor 5); 48, 75, 108, 192, 300, 432, 2028 with (2,3,4); 288 with (3,8,9). [G] all sufficiently large t (Paliy) | small t for each tile; e.g. N = 112 with (12,7,16) undecided in v6 |

Remark on C3: Beeson's Theorem 28 form and Bonfioli's form differ. Theorem 28 alone allows, for
(m,k) = (1,3), N = 34j²; Bonfioli's condition N = r²bQ = 136r² removes N = 34 (v6 §14.3 lists 34 as
excluded on that basis, with the footnote "We have not checked them in Lean"). Beeson's conjecture is
stated with Bonfioli's form: N = j²b(b+c), j ≥ 2.

# D. Scalene T, Group 1 (3α+2β=π)

| # | T | Necessary | Existence known | Gap |
|---|---|---|---|---|
| D1 | (2α,β,α+β) "triquadratic" | N = j²Q; squarefree part of N a product of distinct primes ≡ ±1 mod 8, possibly times 2 (v6 Thm 10, Cor 1); j ≥ 2 (Beeson–Roşu Thm 41) | k ∣ j (v6 Thm 11); smallest 28. [G] every j ≥ k (Paliy/Bonfioli) | 2 ≤ j < k. [G] proved "iff j ≥ k" for m = 1 and m = k−1; first open N = 656, 736 |
| D2 | (2α,α,2β) | N = j²·Q·P (v6 Thm 16) | **every j ≥ 1** (v6 Thm 18, due to Paliy); 77, 322, 897 | **none: complete** (v6 section "Complete solution…") |

# E. Scalene T, Group 2 (γ=2π/3)

| # | T | Necessary (Beeson–Roşu) | Existence known | Gap |
|---|---|---|---|---|
| E1 | (α,2α,3β) | N = 3λ²(a+2b)(a+b) (Thm 19) | 312 and 4830 at λ=1 (Beeson–Roşu §9); 7800, 6600 with (3,5,7) (Zhang table). [G] 264 with (5,3,7) (Paliy) | which λ occur for each tile: could not find a theorem |
| E2 | (α,2β,2α+β) | N = λ²(2a+b)(a+b) (Thm 20) | 330 at λ=1 (§9); 7128, 8424 (Zhang). [G] 88 with (3,5,7) (Harries) | same |
| E3 | (α,α+β,α+2β) | N = λ²(a+b)/b, b ∣ λ² (Thm 21) | 3240, 1944 with (3,5,7) (Zhang Prop 9 + Thm 4) | same; no small example found |
| E4 | (2α,2β,α+β) | N = λ²(a+2b)(2a+b) (Thm 22) | all λ > bc−c−b (Zhang Thm 7); 143 at λ=1 with (3,5,7) (§9). [G] "(3,5,7): iff N = 143k²" (Bonfioli) | 1 ≤ λ ≤ bc−c−b for other tiles |

# Summary form (my assembly of the rows above; the union statement itself is [G], Paliy "uniform reduction")

N is a tile count iff N ∈ C, or N = D·t² where (D, t) is realized in one of the rows B–E, with D from

- Group 1: Q, P, b, bQ, QP;  double angle: m²−k²;
- 60°: ab;  120°: ab, b(a+b), b(a+2b), (a+2b)(2a+b), 3(a+b)(a+2b), (a+b)(2a+b) (both orders of a, b).

So the classification problem is exactly: **for each row and each primitive tile, which scales t
occur?** Fully answered for the rows A and D2 only. For every other row the published record gives a
necessary form, an existence result for large or special t, and an undetermined finite window per tile;
since tiles are unbounded, the windows do not add up to a finite list.

# Could not find

- A statement of Laczkovich's theorem in Soifer's book (existence for every squarefree part).
- Any published construction for rows C1 and C2 at small scale.
- Any published complete scale set for a Group 2 row other than E4 with tile (3,5,7) ([G]).
- Laczkovich 2020 (elliptic curve related to equilateral tilings), cited by Zhang.
