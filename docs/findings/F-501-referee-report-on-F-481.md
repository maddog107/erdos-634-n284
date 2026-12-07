---
id: F-501
title: Referee report on F-481 — thin-range boundary structure: (B), (C), (D) confirmed, including the modified Beeson–Roşu proofs (steps 4–6) and the last sentence of (D); one clause of (A) is stated backwards (runs other than the doubly stopped one are stopped at the end facing AWAY from it; 340 data counterexamples to the printed clause); the data paragraph's conclusion "(C) does not extend to longer runs, the stuck configuration occurs" is refuted — in all 430 rooted runs of length ≥ k on disk T(k,k) is present and the b-ceiling never occurs
status: proved-unrefereed
evidence: re-derivation below; first-hand reading of ext/beeson-rosu-2607.23453v4/PrimeTilings-ArxivNov2026.tex lines 1155–1350 and 1605–1903; own scripts compute/w3r_arith.py → compute/out/w3r_arith.txt and compute/w3r_bd.py → compute/out/w3r_bd.txt (220 distinct tilings, 660 sides; 0 failures of every corrected statement)
tags: [referee, row-b, thin-range, boundary, runs, quadratic-block, n-284]
related: [F-481, F-480, F-301, F-444, F-302, D-480, F-500, F-502]
---

## Verdicts

| claim of F-481 | verdict |
|---|---|
| (A) ≥ s + 1 stopped ends; if exactly one run R_ℓ is doubly stopped, every a/b-edge points its γ to R_ℓ | confirmed |
| (A) last clause: "every other run is stopped at exactly one end, **the one facing R_ℓ**" | **refuted as printed**; correct: the end facing **away** from R_ℓ (what step 2 itself proves). confirmed-with-corrections for (A) |
| (B)(i) base word (ξk, jm, (2j − ξ)m) | confirmed (= F-301 (b)) |
| (B)(ii) exactly one doubly stopped base run, length k ≤ h ≤ (2j − ξ)m < 2k; (A) applies | confirmed |
| (B)(iii) j = 2 run-leg words (ξ′k, 0, 2k − ξ′m), 0 ≤ ξ′ ≤ k/m, or (m, k, k); exactly one doubly stopped run | confirmed |
| (B)(iv) ξ = 0 ⇒ corner tiles lay a on the legs, no leg is c^{jk} | confirmed |
| 284 lists (base (0,4,8)/(5,4,6), run leg (0,0,10)/(5,0,8)/(10,0,6)/(2,5,5)) | confirmed |
| step 4: Lemma block holds for n ≤ k | confirmed |
| (C) first sentence (step 5): run of length exactly k, stopped at X_k, α + T₀ at X_0 ⇒ T(k,k) | confirmed |
| (C) second sentence: on the base / run leg every doubly stopped run of length k carries T(k,k) at its α end | confirmed |
| (D) first part (step 6): length k + 1 ⇒ T(k,k) or the b-ceiling; only (k+1,1,0), (k+1,k,0) escape | confirmed (with a simplification, below) |
| (D) last sentence: doubly stopped, length k + 1, β at both ends ⇒ T(k,k) rooted at X_1 or X_k | confirmed by proof; **no instance on disk** |
| Data paragraph: "So (C) does not extend to longer runs; the stuck configuration of step 4 … occurs" | **refuted** (misread data, below) |
| Data counts ((A) 0 failures; "every doubly stopped run ≥ k" 0 failures; 515 runs of length k all carry T(k,k)) | confirmed with my own code (my counts are smaller: mirror images identified) |

The proofs of (B), (C), (D) are correct. Nothing found affects 284 or D-480's main conclusion; the two
corrections concern a clause nobody uses and the reading of the data.

## (A): the clause about the other runs is backwards

Step 2 proves: R_1 is stopped at its west end; if ℓ > 1 it is not stopped at its east end, so G_1 is all
R and stops R_2 at its **west** end; inductively every run west of R_ℓ is stopped at its west end, which
faces away from R_ℓ (towards the near end of S). Symmetrically east of R_ℓ. The statement says "the one
facing R_ℓ". Direct counterexample to the printed clause: compute/out/a9_tilings/a9_N108_tile2-3-4_T18-36-36.json,
side 2: word b⁶ c c a c c, every a/b-edge with γ at its east end; the second run is doubly stopped; the
first run is stopped at its west end (the b before it has γ there) and not at its east end. In the data
the printed clause fails for **all 340** non-doubly-stopped runs on the 656 sides with exactly one
doubly stopped run, and the corrected clause holds for all 340. The clause is not used later in F-481
or in D-480, so nothing else changes.

## Re-derivation of steps 4–6 (the parts flagged by the author)

I read Lemma block (1648–1758), rootedblock (1760–1843), longrun (1845–1903) and edgedecompositions
(1283–1348) and re-derived A–C from the relation lattice (as F-444 did).

**Step 4.** In the proof of block the hypothesis n < k enters only through Lemma edgedecompositions,
which is invoked three times: part C for the north edges between x(i₀, r) and R (needs s − r − i₀ < k),
and part A twice on σ of length ra (the case s = n with V not a vertex, and the case s < n or V a vertex;
needs r < k). The other steps (sector β at R, γ at V contradicting the standing assumption, the five
tiles at x(s − j, j), the extension to s + 1 ≤ n) use no bound on n. With 1 ≤ r < s ≤ n ≤ k and i₀ ≥ 0:
s − r − i₀ ≤ k − 1 and r ≤ k − 1. **Confirmed.**

**Step 5.** Induction of rootedblock with n = k, for w = 1, …, k − 1: the line UP has length wb, w < k
(part B; the T₀ tile gives the first west edge, a or c); the line PQ has length wa (part A; at Q the run
continues because w < n, T_{w+1} lies east of PQ with a vertex at Q); T_{w+1} = Δ_{w,0} (angles at Q);
a failure G_{j*} ≠ Δ gives (i), (ii) of block for (s, r, i₀) = (w + 1, j*, w − j*), 1 ≤ j* ≤ w < w + 1 ≤ k,
contradicting step 4. The step "H(w) ⇒ w < n" is not needed. H(k) = T(k,k). That no contradiction is
claimed at w = k is right: kb = (k − m)(a + c) and ka = mc (brute force, W5/W7 in w3r_arith.txt).
Second sentence: Cases 1/2 of longrun give the T₀-condition at the α end (from the stop, or at a corner
of T from the side hypothesis: vacuous on the base, F-301 5 (iii) at the apex of the run leg); Case 3
at h = k gives two sub-runs of lengths i, k − i < k, one of them rooted and stopped at the far end,
which rootedblock excludes. **Confirmed.** (If both ends showed α, T(k,k) rooted at X_0 would give
T_k = Δ_{k−1,0} with β at X_k — so that case is empty, consistent with the statement.)

**Step 6.** With n = k + 1, the bounds of step 4 fail exactly when s − r − i₀ ≥ k or r ≥ k with
1 ≤ r < s ≤ k + 1, 0 ≤ i₀ < s − r: that is (k + 1, 1, 0) or (k + 1, k, 0) — the author's list is right.
Every tuple with s ≤ k satisfies both bounds, so for it block's argument either gives a contradiction
or a tuple with s + 1; hence if (i), (ii) hold for any tuple, the tuples of maximal s are exceptional.
(k + 1, k, 0) gives T(k + 1, k) ⊃ T(k, k). (k + 1, 1, 0): if the failing step had w ≥ 2, Δ_{0,1} ∈ T(w,w)
would occupy the north side of ℓ_1 at x(0,1), so no north tile could lay a b-edge east from x(0,1);
hence w = 1. At that tuple I re-ran the rest of block's proof: if R = x(k, 1) were not a corner of a north
tile, R would be interior to a north edge, hence interior to T (the segment [x(0,1), R] is parallel to S
at positive height, so it is not on ∂T); T_R fills the sector β at R; at V = x(k + 1, 0): stopped and not a
corner ⇒ an α-tile lays b or c on σ of length a, impossible (part A, r = 1); a corner with angle β ⇒ R on
∂T; another corner ⇒ σ is one a-edge whose tile has γ at V, contradicting the standing assumption. So R
is a north corner, the north edges partition [x(0,1), x(k,1)] (both ends are corners of north tiles), and
a word of kc containing a b-edge is (m, k, 0) (lattice; brute force W6, k ≤ 40). **Confirmed.**
*Simplification* (does not change the result): along the chain of tuples in block's proof r never
increases (new tuples are (s + 1, r, i₀) or (s + 1, j*, s − j*) with j* < r), and it starts at
r = j* ≤ w ≤ k − 1, so the tuple (k + 1, k, 0) can never be reached; the top length s − r − i₀ grows by 1 or
resets to 1, so (k + 1, 1, 0) is reached only from w = 1, j* = 1 through (2,1,0), …, (k+1,1,0). The same
bookkeeping shows that for any run length the **only** way the induction can stop before H(k) is a top
segment of length exactly kc with north word a^m b^k (this supports D-480's description).

**Last sentence of (D).** Case 3 with h = k + 1: i = the largest index with T_i showing α at X_i;
1 ≤ i ≤ k; at X_i the sector α + 2β holds α, β, β, so at least one outer tile shows β and lays a or c on
the adjacent b-ray: that sub-run (T_i … T_1, length i, or T_{i+1} … T_{k+1}, length k + 1 − i) is rooted and
stopped at its far end (X_0 or X_{k+1}, stops of the original run). rootedblock: its length is ≥ k, so
i = k or i = 1, length exactly k, and (C) applies (it needs no maximality at the root; rootedblock and
block never look west of UP except at T₀). Both sub-runs rooted would need i = 1 = k. **Confirmed.**
Untested: among 220 distinct tilings there is no doubly stopped run of length k + 1 with β at both ends.

## (B)(iii), (iv) and the 284 lists

Leg words of 2kc: p = ξ′k + ηm, q = ηk, r = 2k − ξ′m − ηk; r ≥ k forces η ≤ 1 (η ≥ 2 gives r ≤ m); η = 1
forces ξ′ = 0. Brute force for all coprime m < k ≤ 40 (W4): exactly the stated set. Base words for j ≤ 5,
jm < k (W3): exactly (ξk, jm, (2j − ξ)m). For (2, 5): base words with r ≥ 5 are (0,4,8), (5,4,6); run-leg
words (0,0,10), (5,0,8), (10,0,6), (2,5,5). On data (126 distinct B(1,2,2) tilings) all four allowed
run-leg words occur ((0,0,4) 28, (1,2,2) 28, (2,0,3) 56, (4,0,2) 14), nothing else, and the run leg always
has exactly one doubly stopped run.

## The data paragraph is misread

F-481 counts doubly stopped runs of length h ≥ k + 2 on the base "with T(k,k) rooted at an end: 13 yes,
58 no" and concludes "(C) does not extend to longer runs; the stuck configuration … occurs". My script
lists the end angles of those runs: **all 29 distinct base runs without T(k,k) at an end (58 in the
author's count) have β at both ends** — Case 3, where nothing predicts a block at an end — and in every
one T(k,k) is present, rooted at the interior α-α point X_i (e.g. w2a3_cross2_B_k3_m2_j3_N207: h = 10,
rooted sub-run from X_6 of length 4 = k + 1, T(3,3) present). The right test of an extension of (C) is
on *rooted* runs (α at the root, T₀-condition, stopped at the far end). Over all 660 sides of the 220
distinct tilings (any triangle, not only row B), **every rooted run of length n ≥ k carries T(k,k) at its
root: 275 with n = k, 64 with n = k + 1, 91 with n ≥ k + 2 (on the row-B base 112, 41, 13), 0 exceptions;
the b-ceiling of (D) occurs 0 times**, and no rooted run with n < k exists (rootedblock, 0 exceptions).
So the data support the extension "(C′): a rooted run of any length n ≥ k, stopped at its far end, carries
T(k,k)", which is unproved. Caveat: the data have k ∈ {2, 3, 5} only, small j, and no thin-range tiling.

## Computations

    python3 -I compute/w3r_arith.py 40 5 > compute/out/w3r_arith.txt
    FILES=$(find compute/out -name "*.json" | xargs grep -l '"a9-tiling-v1"' | sort)
    python3 -I compute/w3r_bd.py --dump compute/out/w3e2_all_B_1_2_2_L8.txt $FILES > compute/out/w3r_bd.txt

Own code, exact integers; tests G1–G7 and B1–B6 in the script header. Inputs: 412 verified tilings,
220 distinct (163 row B, 57 other triangles) after removing mirror/similar duplicates and 14 triangles
similar to the tile. Results: G1 (side words partition), G2 ((A) with the corrected clause), G3
(rootedblock), G4 ((C) first sentence), G5 ((D) first part), G6 (every doubly stopped run ≥ k on every
side with the longrun hypothesis; in fact on every side), C2 ((C) second sentence, 242 runs): 0 failures.

## Read only / not checked

Read only: B–R Theorem minlengths and Lemma twocs (replaced by the lattice and F-302 Lemma 4). Not
checked: the author's scripts (compared outputs only: compute/out/w3x2_base.txt has the same pattern of
"no" cases, all at h ≥ k + 2). (D)'s last sentence has no data instance.
