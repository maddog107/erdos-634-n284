---
id: F-481
title: Boundary structure of a tiled B_j in the thin range jm < k ≤ 2jm − m (284 = (2,5,2)) — the base (and at j = 2 the run leg) carries exactly one c-run stopped at both ends, every a- and b-edge points its γ-corner towards it; a run of length exactly k stopped at both ends carries the quadratic tile-similar triangle T(k,k) of k² tiles; at length k + 1 either T(k,k) or one explicit "b-ceiling" configuration. Not enough to exclude 284 (D-480)
status: proved-unrefereed
evidence: numbered proof below, built on F-301 (refereed in F-444) and the three run lemmas of Beeson–Roşu (block, rootedblock, longrun; ext/beeson-rosu-2607.23453v4/PrimeTilings-ArxivNov2026.tex lines 1648–1903), whose proofs I re-read for the one change made here (step 5). Data tests: python3 -I compute/w3x2_base.py (output compute/out/w3x2_base.txt) and compute/w3x2_quad.py (compute/out/w3x2_quad.txt) on all 301 distinct row-B tilings on disk, 903 sides, 0 failures
tags: [row-b, thin-range, boundary, runs, quadratic-block, n-284, structure]
related: [F-301, F-444, F-302, D-300, I-300, F-480, D-480, F-311, F-412]
---

Setting and notation as in F-301 and Beeson–Roşu §"Runs of c edges": tile (a, b, c) = (mk, k² − m², k²),
3α + 2β = π, T a triangle tiled with no γ-corner at a corner of T (true for every row-B triangle,
F-301 step 2). On a side S read from one end ("west") to the other: a *run* is a maximal block of
consecutive c-edges; a run end is *stopped* if it is an end of S or the adjacent edge on S belongs to a
tile with its γ-corner at that point. For a run T_1 … T_n supported by X_0 … X_n with T_1 showing α
at X_0, x(u, v) = X_0 + u·c·I + v·b·J (I along S, J along the b-edge of T_1) and T(s, r) is the set
of tiles Δ_{i,j}, ∇_{i,j} of Beeson–Roşu (a trapezoid; T(w, w) is the tile-similar triangle of scale
w with its c-side on S, quadratically tiled). The *T₀-condition at X_0*: some tile other than T_1
has a corner at X_0 and lays its a- or c-edge on the ray X_0 x(0,1).

## Statements

**(A) γ-orientation (any side of any tiled T).** Let S carry s ≥ 1 runs R_1 … R_s (west to east).
At least s + 1 run ends are stopped. If **exactly one** run R_ℓ is stopped at both ends, then every
a- or b-edge on S west of R_ℓ has its γ-corner at its east end, and every one east of R_ℓ at its
west end ("all γ's point to R_ℓ"); every other run is stopped at exactly one end, the one facing R_ℓ.

**(B) Thin range.** Let B_j be tiled with jm < k. Then
 (i) the base word is (ξk, jm, (2j − ξ)m) with 0 ≤ ξ ≤ 2j − k/m (F-301 (b));
 (ii) the base carries exactly one run stopped at both ends, the long run L, of length h with
     k ≤ h ≤ (2j − ξ)m < 2k; all other runs are shorter than k; (A) applies to the base;
 (iii) at j = 2 the leg S given by F-301 (c) has word (ξ′k, 0, 2k − ξ′m), 0 ≤ ξ′ ≤ k/m, or
     (m, k, k), carries exactly one run stopped at both ends, of length ≥ k, and (A) applies to S;
 (iv) if the base has no a-edge (ξ = 0; forced when 2jm < k + m), each base-corner tile lays its
     c-edge on the base and its a-edge on the leg, so no leg is c^{jk}.
 For 284 = (m, k, j) = (2, 5, 2): base (0,4,8) with 5 ≤ h ≤ 8, or (5,4,6) with 5 ≤ h ≤ 6; run leg
 (0,0,10), (5,0,8), (10,0,6) or (2,5,5).

**(C) Quadratic triangle on a run of length exactly k.** Let T_1 … T_k be a run of length exactly k
on S, stopped at X_k, with T_1 showing α at X_0 and the T₀-condition at X_0. Then **T(k, k) occurs**:
the k² tiles of the tile-similar triangle X_0, x(k,0), x(0,k) of scale k are tiles of the tiling.
Consequently, on the base of B_j (and on the run leg of F-301 (c)), **every run of length exactly k
that is stopped at both ends carries T(k, k), rooted at the end where its end tile shows α**.

**(D) Length k + 1.** Same hypotheses with a run of length k + 1 stopped at X_{k+1}, T_1 showing α
at X_0 and the T₀-condition there. Then either T(k, k) occurs, or all of the following hold:
T(k+1, 1) occurs (T_i = Δ_{i−1,0} for i ≤ k + 1 and ∇_{i,0} for i < k); a tile north of the line
ℓ_1 through x(0,1) parallel to S has a corner at x(0,1) and lays its b-edge on ℓ_1 eastwards; x(k,1)
is a corner of a tile north of ℓ_1; and the tiles north of ℓ_1 lay on [x(0,1), x(k,1)] (length kc)
exactly m a-edges and k b-edges ("b-ceiling", the relation kc = ma + kb). For a run of length k + 1
stopped at both ends whose end tiles both show β, T(k,k) occurs, rooted at X_1 or at X_k.

## Proof

1. **[proved; F-302 Lemma 4 / Beeson–Roşu proof of Lemma longrun]** On S, an a- or b-edge has its
   tile's γ at exactly one end; two γ's never share a point of S (2γ > π); none is at an end of S.
   Hence in a gap between consecutive runs the edges with γ at the west end come first (pattern
   L…L R…R); the gap before R_1 is all R (or empty, R_1 then starts at a corner: stopped), the gap
   after R_s all L. A gap stops its west neighbour iff its first edge is L, its east neighbour iff its
   last edge is R; so each inner gap gives ≥ 1 stop, the two outer gaps exactly one each: ≥ s + 1.
2. **[proved] (A).** If exactly one run is doubly stopped, the count is ≤ 2 + (s − 1) = s + 1, so
   it is exactly s + 1: each run other than R_ℓ is stopped once and each inner gap gives exactly one
   stop, i.e. is all L or all R. R_1 is stopped at its west end; if ℓ > 1 it is then not stopped at its
   east end, so G_1 is all R and stops R_2 at its west end; inductively G_1 … G_{ℓ−1} are all R.
   Symmetrically G_ℓ … G_{s−1} and the last gap are all L. ∎
3. **[proved] (B).** (i) is F-301 (b). (ii): by the long-run lemma (hypothesis on the base checked in
   F-301 step 5 (i)), at least one run is stopped at both ends, and the proof of that lemma
   (Beeson–Roşu, Cases 1–3, which use only that the run is stopped at both ends and the hypothesis on
   S) shows that **every** run stopped at both ends has length ≥ k. The base has
   (2j − ξ)m ≤ 2jm < 2k c-edges, so at most one run has length ≥ k; hence exactly one is doubly
   stopped and (A) applies. (iii): leg words of length 2kc are (ξ′k + ηm, ηk, 2k − ξ′m − ηk) (F-301
   step 3); r ≥ k forces η ∈ {0, 1}, and η = 1 forces ξ′ = 0 (from p ≥ 0 and r ≥ k); two runs of
   length ≥ k would need r ≥ 2k plus a separating edge, impossible (r = 2k only for c^{2k}, one run).
   The long-run hypothesis holds on S (F-301 step 5 (iii)), so as in (ii). (iv): F-480 step 5. The
   284 lists are these formulas evaluated. Checked by computation: compute/w3x2_j1.py parts A4
   (base words, j ≤ 5) and A5 (j = 2 leg words), all coprime 0 < m < k ≤ 30, 0 failures
   (compute/out/w3x2_j1_check.txt).
4. **[proved] Lemma block holds for n ≤ k.** In Beeson–Roşu's proof of Lemma "block" the hypothesis
   n < k is used only through: the decomposition of (s − r − i₀)c in "R is not a vertex of a tile
   north of ℓ_r" (needs s − r − i₀ < k), and the decompositions of r·a on σ (needs r < k). With
   1 ≤ r < s ≤ n ≤ k and i₀ ≥ 0 both hold (s − r − i₀ ≤ n − 1, r ≤ n − 1). All other steps (the tile
   at R, the two cases at the lower end of σ, the extension to s + 1 with s + 1 ≤ n) use no bound on n.
5. **[proved] (C).** Run the induction of Lemma "rootedblock" with n = k. H(1) holds. For
   1 ≤ w ≤ k − 1, H(w) ⇒ H(w + 1): the line UP has length wb with w < k (Lemma "edgedecompositions"
   B), the line PQ length wa with w < k (part A), the run continues past Q because w < n, and a
   failure G_{j*} ≠ Δ gives the conditions of Lemma block with s = w + 1 ≤ n = k, r = j* ≤ w,
   contradicted by step 4. (The step "H(w) ⇒ w < n" of the original proof is not needed for w < n.)
   So H(k): T(k, k) occurs. The only place where the original proof gets its contradiction, H(n) ⇒
   n < n, needs the uniqueness of the words of length kb and ka, which fails (kb = (k − m)(a + c),
   ka = mc); so no contradiction, and none is claimed.
   Second sentence: a run of length exactly k stopped at both ends falls under Case 1, 2 or 3 of the
   proof of Lemma longrun. Cases 1/2 give the T₀-condition at the end where the end tile shows α
   (from the stop: the tile beyond shows γ, the remaining sector β is one tile laying a or c on the
   ray; at a corner of T from the side hypothesis, which on the base is vacuous because no tile shows
   α at a base corner); then the first sentence applies. In Case 3 both sub-runs at X_i have length
   < k and one of them satisfies the conditions of Lemma rootedblock: impossible. ∎
6. **[proved] (D).** n = k + 1. In step 4 the two bounds can fail only for a tuple with
   s − r − i₀ = k or r = k, i.e. (s, r, i₀) = (k + 1, 1, 0) or (k + 1, k, 0). In the induction of step 5
   (now w ≤ k − 1 < n, so all the line arguments hold) a failure at step w leads, by the maximal-s
   argument, to a contradiction unless the maximal tuple is one of these two. (k + 1, k, 0): T(k+1, k)
   occurs, which contains T(k, k). (k + 1, 1, 0) requires a tile north of ℓ_1 with corner x(0,1) laying
   b eastwards; if w ≥ 2 the tile Δ_{0,1} ∈ T(w, w) lies there (its c-edge starts at x(0,1) on ℓ_1),
   impossible; so it arises only from w = 1, i.e. G_1 ≠ Δ_{0,1}, and the extension chain (s, 1, 0),
   s = 2, …, k + 1, forces T(k+1, 1). At the tuple (k + 1, 1, 0): if R = x(k, 1) were not a corner of a
   tile north of ℓ_1, the rest of the proof of Lemma block goes through unchanged (σ has length a,
   s = n, the run is stopped at V) and gives a contradiction; so R is such a corner, and the north
   word of [x(0,1), x(k,1)], of length kc and containing a b-edge, is (m, k, 0) by the lattice
   (q ≥ 1 forces η = 1, ξ = 0, as in F-480 step 7). Last sentence: Case 3 with h = k + 1 splits into
   sub-runs of lengths i and k + 1 − i; the rooted one must have length ≥ k (rootedblock), so it has
   length exactly k and (C) applies to it, rooted at X_1 or X_k. ∎

## Data (all 301 distinct complete row-B tilings on disk: the 252 of B(1,2,2), and 49 others with
(m, k) ∈ {(1,2), (1,3), (2,3), (2,5), (3,5)}, j = 2 … 5)

`python3 -I compute/w3x2_base.py --dump compute/out/w3e2_all_B_1_2_2_L8.txt $FILES` (FILES as in
F-480) → `compute/out/w3x2_base.txt`:
- (A) on all 903 sides: ≥ s + 1 stopped ends, and γ-pointing whenever exactly one run is doubly
  stopped: **0 failures**.
- "every doubly stopped run has length ≥ k" on all 903 sides (the theorem covers the base and one
  leg): **0 failures**.
- (C): **515** doubly stopped runs of length exactly k; every one carries T(k, k) rooted at an end:
  **0 failures**.
- Longer runs, for information (h − k, T(k,k) rooted at an end yes/no): h = k + 1: 132 yes, 0 no;
  h ≥ k + 2 on the base: 13 yes, 58 no; on the legs most yes. So (C) does **not** extend to longer
  runs; the stuck configuration of step 4 (a top segment of length kc carrying kc = ma + kb) occurs.
- No tiling on disk is in the thin range (none is known), so (B) is tested only through (A) and the
  arithmetic.

## What it gives for 284, and what it does not

For (250, 250, 284) by (10, 21, 25): one long base run L of length 5–8; all four b-edges (and the five
a-edges if ξ = 1) point their γ to L; if h = 5 the quadratic triangle Q = T(5,5) (25 tiles, sides 125
on the base, 105 and 50) sits on L; if h = 6, Q or the b-ceiling. The two free sides of Q have lengths
kb = 105 = 3a + 3c and ka = 50 = 2c, exactly where the propagation stops (D-300): the far side of each
is not forced. **No contradiction follows**, and none is claimed; see D-480 for where it stops.

## Unsure

- Steps 4–6 modify a cited proof; I re-read the cited proof for exactly the inequalities listed, not
  every other line again (F-301 and F-444 did that). A referee should check step 6 in particular
  (the claim that the only failing tuples are the two listed) and the last sentence of (D), which
  uses the structure of Case 3 of the long-run proof (the rooted sub-run is stopped at the split
  point). The data agree (all 132 doubly stopped runs of length k + 1 carry T(k, k) at an end) but
  contain only k = 2, 3, 5 with small j.

## Commands

    FILES=$(find compute/out -name "*.json" | xargs grep -l '"a9-tiling-v1"')
    timeout 1500 python3 -I compute/w3x2_base.py --dump compute/out/w3e2_all_B_1_2_2_L8.txt $FILES > compute/out/w3x2_base.txt
    timeout 1500 python3 -I compute/w3x2_quad.py --dump compute/out/w3e2_all_B_1_2_2_L8.txt $FILES > compute/out/w3x2_quad.txt
    timeout 1500 python3 -I compute/w3x2_j1.py --kmax 40 --jmax 5 --dump compute/out/w3e2_all_B_1_2_2_L8.txt $FILES > compute/out/w3x2_j1_check.txt
