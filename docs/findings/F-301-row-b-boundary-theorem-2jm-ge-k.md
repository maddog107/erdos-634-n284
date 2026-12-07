---
id: F-301
title: Boundary theorem for rows B and W — a row-B tiling needs 2jm ≥ k, a row-W tiling needs jm ≥ k; exact base word when jm < k; one leg from the apex carries k consecutive c-edges. Proof from the long-run lemma of Beeson–Roşu plus the relation lattice
status: proved-unrefereed
evidence: argument below; step 4 is cited (Beeson–Roşu arXiv 2607.23453v4, Lemma "longrun", TeX lines 1845–1900 of ext/beeson-rosu-2607.23453v4/PrimeTilings-ArxivNov2026.tex; its proof and the two lemmas it rests on re-read line by line by me, no gap found); arithmetic steps also checked by compute/w2a1_words_arith.py (output compute/out/w2a1_words_arith.txt); sanity check compute/out/w2a1_status.txt
tags: [row-b, row-w, boundary, runs, relation-lattice, necessary-condition, thresholds]
related: [F-300, F-302, D-300, I-300, F-156, F-191]
---

This is the strongest statement about row B that I can prove. It is **not new**: (a) and (d) are
Corollary "ebelow" of Bonfioli's paper `erdos-634.tex` (unrefereed, Lean-checked there), (c) is his
Theorem "tapex". What is added is a short derivation that rests only on a lemma of the
Beeson–Roşu arXiv paper, with every other step written out. It excludes no N that the grey census
had not excluded. The target of the brief, "no row-B tiling for j < k", is false (F-300).

## Setting

Coprime integers 0 < m < k; tile with sides (a, b, c) = (mk, k² − m², k²) and angles α, β, γ
opposite them; 3α + 2β = π, γ = 2α + β; α/π irrational. j ≥ 1 an integer.
B_j: isosceles, base angles β, apex 3α, legs jkc, base j·m(b + 2c).
W_j: angles 2α (at A), α + β (at Q), β (at B′); |QB′| = j·m(b + c), |AQ| = jkb, |AB′| = jkc.
An *edge word* of a side is the sequence of tile edges that partition it; (p, q, r) are its numbers
of a-, b-, c-edges. A *run* is a set of consecutive c-edges on a side.

## Theorem

(a) If B_j is tiled, its base carries a run of at least k c-edges, and **2jm ≥ k**.
(b) If B_j is tiled and jm < k, the base word has exactly (p, q, r) = (ξk, jm, (2j − ξ)m) for an
    integer 0 ≤ ξ ≤ 2j − k/m. In particular if 2jm < k + m there is no a-edge on the base, and each
    of the two tiles at the base corners has its c-edge on the base and its a-edge on a leg.
(c) If B_j is tiled, let Y be the middle one of the three tiles at the apex. The leg on the side of
    Y's c-edge carries a run of at least k c-edges.
(d) If W_j is tiled, the side QB′ carries a run of at least k c-edges, and **jm ≥ k**.

## Proof

1. **[proved]** *Shapes.* Put s = sin(α/2). From 3α + 2β = π: β = π/2 − 3α/2, γ = π/2 + α/2, so
   sin α : sin β : sin γ = 2s : (1 − 4s²) : 1, which is (mk, k² − m², k²)/k² for s = m/(2k).
   sin 3α / sin β = 2 sin(3α/2) = 2(3s − 4s³) = m(3k² − m²)/k³: the triangle (β, β, 3α) has sides
   proportional to (k³, k³, m(3k² − m²)), and m(3k² − m²) = m(b + 2c), k³ = kc. Area ratio:
   N = (jk³)² sin 3α / (ab sin γ) = j²(3k² − m²). Row W likewise (not needed below beyond the side
   lengths, which are those of Beeson–Roşu Lemma "sidelengths").
   Irrationality: sin(α/2) = m/(2k) is rational and not in {0, ±1/2, ±1}, so α/π ∉ Q (Niven).

2. **[proved]** *Vertex figures.* If x, y, z tiles show α, β, γ at a point and the angles add up
   to pα + qβ, then x + 2z = p and y + z = q (α, β are independent over Q; π = 3α + 2β). Hence a
   corner β holds one β-corner; a corner 3α holds three α-corners; a corner 2α two α-corners; a
   corner α + β one α- and one β-corner; no γ-corner lies at a corner of B_j or W_j. A sector of
   angle β is one tile, of angle α one tile, of angle α + 2β three tiles (α, β, β).
   Also γ > π/2, so two γ-corners never share a point of a side.

3. **[proved]** *Relation lattice* (= Beeson–Roşu Lemma "lattice"; re-derived). If
   xa + yb + zc = 0 with integers x, y, z then (x, y, z) = ξ(k, 0, −m) + η(m, k, −k) for integers
   ξ, η. Proof: mod k the relation reads −ym² ≡ 0, so k | y = ηk; subtracting η(m, k, −k) leaves
   (x − ηm)mk = −(z + ηk)k², so k | x − ηm = ξk and z + ηk = −ξm.

4. **[cited, re-read]** *Long-run lemma* (Beeson–Roşu, Lemma "longrun", with their Lemmas "block"
   and "rootedblock"). Let a triangle T be tiled by this tile with no γ-corner at a corner of T.
   Let S be a side of T such that: whenever a tile R has its α-corner at an end V of S and its
   c-edge on S, some other tile has a corner at V and its a- or c-edge on the ray from V along
   the b-edge of R. Then S carries a run of at least k c-edges.
   What I checked: the three proofs (TeX lines 1648–1900), every index and angle; the only inputs
   are step 2, γ > π/2, convexity of T, and the uniqueness of edge decompositions of na, nb, nc
   for n < k (their Lemma "edgedecompositions" A–C, which follows from step 3). I found no gap.
   I did not rebuild their Lean library.

5. **[proved]** *The hypothesis of step 4 holds* in three situations.
   (i) Base of B_j: both ends are corners β, each holding a single β-corner; no tile has an
   α-corner at an end, so the hypothesis is vacuous.
   (ii) Side QB′ of W_j: at B′ as in (i). At Q there are exactly two tiles, R₁ with an α-corner
   and R₂ with a β-corner, separated by one ray ρ. If the tile with the α-corner has its c-edge on
   QB′, then its other edge at Q, the b-edge, lies on ρ; R₂ has a corner at Q and its two edges at
   Q are its a- and c-edge, one of which lies on ρ. So the hypothesis holds.
   (iii) Legs of B_j. At the base corner as in (i). At the apex there are three tiles X, Y, Z with
   α-corners, in this order, separated by rays ρ₁ (between X and Y) and ρ₂. Each has its b- and
   c-edge at the apex; say Y's c-edge is on ρ₁. Consider the leg S of X. If X has its c-edge on S,
   its b-edge is on ρ₁ and Y has a corner at the apex and its c-edge on ρ₁: the hypothesis holds.
   If X has its b-edge on S, no tile has an α-corner at the apex and a c-edge on S: vacuous.

6. **[proved; checked by computation]** *Arithmetic of the base of B_j.* Let (p, q, r) be an edge
   word of length jm(b + 2c). By step 3, (p, q − jm, r − 2jm) = ξ(k,0,−m) + η(m,k,−k):
   p = ξk + ηm, q = jm + ηk, r = 2jm − ξm − ηk.
   Assume jm < k and r ≥ k. From q ≥ 0: η ≥ 0. Suppose η ≥ 1. From p ≥ 0: ξ ≥ −ηm/k > −η, so
   ξ ≥ −(η − 1). From r ≥ k: ξm ≤ 2jm − (η + 1)k < (1 − η)k, so ξ < −(η − 1)k/m ≤ −(η − 1)
   (for η = 1 this reads ξ < 0). Contradiction. Hence η = 0, ξ ≥ 0, and
   (p, q, r) = (ξk, jm, (2j − ξ)m) with (2j − ξ)m ≥ k.
   Consequently: if 2jm < k there is no word with r ≥ k (then jm < k and r ≤ 2jm < k);
   if 2jm < k + m then ξ = 0.
   Script: `python3 -I compute/w2a1_words_arith.py 16` enumerates all words for all coprime
   m < k ≤ 16, j ≤ 2k (1724 triples): 0 failures of "r ≥ k possible iff 2jm ≥ k" and of the
   classification for jm < k.

7. **[proved; checked by computation]** *Arithmetic of QB′ in W_j.* A word of length jm(b + c)
   has p = ξk + ηm, q = jm + ηk, r = jm − ξm − ηk. If jm < k: η ≥ 0; p ≥ 0 gives ξ ≥ 0 for η = 0
   and ξ > −η for η ≥ 1; r ≥ k gives ξm ≤ jm − (η + 1)k < −ηk, so ξ < −ηk/m ≤ −η.
   Contradiction in both cases. So r < k whenever jm < k. Same script, 0 failures.

8. **[proved]** *Conclusion.* (a): steps 4, 5(i) give the run; a run of k c-edges needs r ≥ k, and
   step 6 gives 2jm ≥ k. (b): step 6; if ξ = 0 the base has no a-edge, and the tile at a base
   corner, whose edges there are its a- and c-edge (step 2), has the c-edge on the base and the
   a-edge on the leg. (c): steps 4, 5(iii). (d): steps 4, 5(ii), 7. ∎

## Remarks

- (d) at j = 1 is Beeson–Roşu's Theorem 41 (jm = m < k always). (a) at j = 1 excludes row B only
  for 2m < k; for j = 1 and 2m ≥ k their Theorem 37 needs in addition the leg argument of their
  paper (the leg has length kc, so a run of k c-edges fills it).
- The legs give no inequality: a leg has length jk·c and the all-c word always exists.
  The word of a leg with a run of k c-edges at j = 2 is (ξk, 0, 2k − ξm) with ξm ≤ k, or (m, k, k).
- The theorem does not reach N = 284 (m, k, j) = (2, 5, 2): 2jm = 8 ≥ 5. There (b) applies
  (jm = 4 < 5): the base word is (0, 4, 8) or (5, 4, 6), i.e. exactly four b-edges, and a run of
  five c-edges. Bonfioli's band theorem (N4 of F-300) would need 2jm < k + m = 7.

## Sanity check against the data

`compute/out/w2a1_status.txt` (statements N1 and N3 are (d) and (a)): no row-W or row-B entry of
`compute/out/a9_table.tsv` with a tiling, and none of the 15 verified W/B tilings (including 207,
234 in `compute/out/c1_witness/` and the five of F-300), violates 2jm ≥ k or jm ≥ k. Direct check
of (a), (c) on files (`compute/w2a1_words.py`): base of 207 has the run AcB AcB AcB (k = 3), of 234
AcB AcB AcB (k = 3), of 639 AcB×5 (k = 5), of 1056 a run of 10 ≥ 5; in each a leg is c^{jk}.
The base word of 639 is (28, 1, 5) = (ξk + ηm, jm + ηk, 2jm − ξm − ηk) with (ξ, η) = (6, −1).
