---
id: F-444
title: Referee report on F-301 — row B needs 2jm ≥ k, row W needs jm ≥ k, forced base word for jm < k: confirmed; the cited long-run lemma of Beeson–Roşu and its two supporting lemmas were read line by line and their hypotheses match (they hold for every triangle T and every scale)
status: proved-unrefereed
evidence: re-derivation below; first-hand reading of ext/beeson-rosu-2607.23453v4/PrimeTilings-ArxivNov2026.tex lines 1030–1100, 1283–1420, 1605–1903; compute/w3e5_runs.py → compute/out/w3e5_runs.txt (73 tilings, 0 failures)
tags: [referee, row-b, row-w, boundary, runs, relation-lattice, necessary-condition]
related: [F-301, F-300, F-311, F-441, I-300, F-314]
---

## Verdicts

| claim | verdict |
|---|---|
| (a) base of a tiled B_j carries a run of ≥ k c-edges; 2jm ≥ k | confirmed |
| (b) if jm < k the base word is (ξk, jm, (2j − ξ)m), 0 ≤ ξ ≤ 2j − k/m | confirmed |
| (c) the leg on the side of the c-edge of the middle apex tile carries a run of ≥ k c-edges | confirmed |
| (d) side QB′ of a tiled W_j carries a run of ≥ k c-edges; jm ≥ k | confirmed |
| step 4 (cited lemma, "re-read, no gap found") | confirmed: I read the three proofs myself and found no gap |

The status of F-301 can be raised to proved-and-refereed **relative to** the Beeson–Roşu lemma as
a published-preprint source that two readers here have now checked by hand; its Lean
formalisation was not rebuilt by either of us.

## The cited lemma, first-hand

Section "Runs of c edges" (TeX line 1605). Standing assumptions of the whole section: T is *a*
triangle tiled by a tile with 3α + 2β = π and sides (mk, k² − m², k²), gcd(m, k) = 1, and no tile has
its γ-corner at a vertex of T. Nothing about N, about primality, about the scale or the shape of T.

- Lemma `block` (trapezoid lemma, line 1648), Lemma `rootedblock` (line 1760), Lemma `longrun`
  (line 1845): statement of `longrun` is word for word step 4 of F-301.
- Inputs used by the three proofs, each located and read: Lemma `angles` (line 1038: unique
  representation pα + qβ; needs α/π irrational), Lemma `nogammacorner` (line 1065: T not similar
  to the tile ⇒ the standing assumption), γ > π/2 (`anglesOK`), parts A, B, C of Lemma
  `edgedecompositions` (line 1283: for 1 ≤ n < k the only decomposition of na is n a-edges, of
  nb is n b-edges, and every decomposition of nc has no b-edge), the second paragraph of the proof
  of Lemma `twocs` (every side has a c-edge; uses only γ > π/2 and the standing assumption, not
  hypotheses (ii), (iv), (v) of that lemma), and convexity of T.
- What I checked in the proofs: every index of Δ_(i,j), ∇_(i,j) and the angles they put at the
  points x(i, j) (five tiles leave a sector α at x(s − j, j); the two new columns are exactly what
  𝒯(s + 1, r) needs); that "R is not a vertex of a tile north of ℓ_r" also covers R ∈ ∂T; the three
  cases at the lower end of σ; the induction H(w) ⇒ w < n and H(w + 1) in `rootedblock`, including
  the case j = w at P; the pigeonhole in `longrun` (s runs, ≥ s + 1 stopped ends) and its three
  cases (Case 3 applies `rootedblock` to a sub-run starting at an interior vertex X_i, which is
  allowed: `rootedblock` does not need the run to be maximal at U).
- Parts A–C of `edgedecompositions` are proved in the paper through a theorem on minimal
  relations which I did not read; I re-derived them from the relation lattice instead:
  A: (p − n, q, r) = ξ(k,0,−m) + η(m,k,−k), q ≥ 0 ⇒ η ≥ 0; η = 0 ⇒ ξ ≤ 0 (r ≥ 0) and ξ ≥ 0 (p ≥ 0,
  n < k); η ≥ 1 ⇒ ξ ≤ −η − 1 and p ≤ n − k − η(k − m) < 0. B: q = n + ηk ≥ 0 ⇒ η ≥ 0; η ≥ 1 ⇒
  −ηm/k ≤ ξ ≤ −ηk/m, impossible. C: η ≥ 1 ⇒ ξ ≥ 1 − η and r ≤ n − m − η(k − m) ≤ n − k < 0.

**Do the hypotheses match?** Yes. B_j and W_j are not similar to the tile, so no γ-corner lies at a
corner (F-301 step 2 proves this directly). The side condition of `longrun` is checked in F-301
step 5 at both ends of each side used: (i) base of B_j — only β-corners at the ends, vacuous;
(ii) QB′ of W_j — at Q the β-tile supplies the a- or c-edge on the dividing ray; (iii) leg of
B_j — at the apex the middle tile Y supplies the c-edge when the outer tile X has its c-edge on
the leg, and the condition is vacuous when X has its b-edge there. I agree with all three.

## Arithmetic re-derived

Base of B_j, length jm(b + 2c): words (ξk + ηm, jm + ηk, 2jm − ξm − ηk). With jm < k and r ≥ k:
η ≥ 0; η ≥ 1 would give ξ ≥ 1 − η from p ≥ 0 and ξm < (1 − η)k from r ≥ k, impossible; so η = 0,
ξ ≥ 0, r = (2j − ξ)m ≥ k. If 2jm < k then jm < k and r ≤ 2jm < k: no run. Side QB′ of W_j, length
jm(b + c): r = jm − ξm − ηk; with jm < k and r ≥ k, η = 0 forces ξ < 0 ≤ ξ and η ≥ 1 forces
−η < ξ < −η. For 284 = (m, k, j) = (2, 5, 2): base words (0, 4, 8) and (5, 4, 6) (4·21 + 8·25 =
50 + 84 + 150 = 284), as stated.

## What I computed

`python3 -I compute/w3e5_runs.py <all tilings on disk, and compute/out/w3e5_tilings/*>` →
`compute/out/w3e5_runs.txt` (own code; the files of compute/out/w3e2_tilings and compute/out/w2d_tiling_*.json included): 41 row-B and 32 row-W tilings, 23 distinct (row, m, k, j); for every side the tile
edges on it form a partition; (a), (c), (d) hold in every file (0 failures). The bound is attained:
e.g. several (1,2,3) row-B tilings have a longest base run of exactly k = 2, and the 639-, 1136-
and one 1775-tiling of (10,21,25) have a longest base run of exactly 5. **(b) cannot be tested on
data**: no tiling on disk has jm < k (none is known in row B with jm < k).

## Remarks

- F-301 says itself that (a), (c), (d) are in Bonfioli's paper; I did not compare with that text.
- F-301 excludes nothing new and does not reach 284 (2jm = 8 ≥ 5); agreed.
