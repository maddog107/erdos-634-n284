---
id: F-520
title: Thin-range case split for row B. If jm < k ≤ 2jm and B_j is tiled, the tiling contains every fixed tile of one of finitely many explicit cases (a base word, the position and length of the long run L, and an option for L), and its base partition is the word of that case. 104 = B(1,3,2) has 19 cases up to the mirror, 284 = B(2,5,2) has 5,291, and 188 = B(1,4,2) has none, so the cited lemmas alone exclude it (more generally every B(1,2j,j)). The case list is produced by compute/w3x4_cases.py and checked by compute/w3x4_cover.py
status: proved-unrefereed
evidence: the proof below. Every step either cites a refereed clause (F-301 (b), (c) and step 2, refereed in F-444; F-481 (A) first part, (B), (C), (D), refereed in F-501 with its corrections) or is proved here. Its implementation is compute/w3x4_cases.py. compute/w3x4_cover.py re-enumerates every configuration by brute force and checks mirror equivariance (outputs in F-521). Data test against every complete row-B tiling on disk: compute/w3x4_datatest.py → compute/out/w3x4_datatest.txt (326 placements, 0 failures)
tags: [row-b, thin-range, case-split, n-284, boundary, runs, quadratic-block, exhaustive]
related: [F-301, F-444, F-481, F-501, F-480, F-500, F-502, D-480, F-521, F-523, F-431, F-470]
---

## Statement

Setting as in F-301 and F-481:
- coprime 0 < m < k, and tile t = (a, b, c) = (mk, k² − m², k²) with angles α, β, γ, where 3α + 2β = π and γ = 2α + β;
- B_j is the isosceles triangle with base jm(b + 2c), legs jkc, base angles β and apex angle 3α; N = j²(3k² − m²);
- **thin range** means jm < k ≤ 2jm;
- T0 is the placement P0 = (0, 0), P1 = (base, 0), with apex P2 above the base. This is the placement of `w3x4_lib.RowB`, in the convention (x + y√−D)/S of the certificates.

Read the base from P0 ("west") to P1 ("east"). A **configuration** is a quadruple (w, i_L, h, o):
- w is a word in a, b, c whose letter counts are (ξk, jm, (2j − ξ)m) for an integer 0 ≤ ξ ≤ 2j − k/m;
- neither the first nor the last letter of w is b;
- w has exactly one maximal block of c's of length ≥ k. This block is L = w[i_L .. i_L + h − 1], so k ≤ h;
- o is an option for L:
  - if h = k: o ∈ {RW, RE}. RW is not allowed when L starts at P0, and RE is not allowed when L ends at P1;
  - if h = k + 1: o ∈ {A0, B0a, B0g, A1, B1a, B1g, C0, C1}. The options with 0 are not allowed when L starts at P0, except C0. The options with 1 are not allowed when L ends at P1, except C1;
  - if h ≥ k + 2: o = free.

The **case** of a configuration is a set F of fixed tiles together with the base partition W:
- the two corner tiles;
- every a- and b-tile of the base, with its γ-corner toward L;
- the tiles of the option (defined in steps 6–8).

W is the list of breakpoints of w on the base, that is, the partial sums of the letter lengths.

**Theorem.** Let jm < k ≤ 2jm, and let 𝒯 be a tiling of T0 by copies of t. Then there is a configuration whose case satisfies both of the following:
1. every tile of F belongs to 𝒯;
2. the tile edges of 𝒯 that lie on the closed base are exactly the segments between consecutive breakpoints of W. In the language of F-523, 𝒯 is *admissible* for the case.

Moreover, the reflection σ of T0 in its axis maps the case of (w, i_L, h, o) onto the case of the mirror configuration. That is the reversed word, the mirrored run, and the option with 0 ↔ 1 and W ↔ E swapped. So in the theorem one may restrict to the configurations with cfg ≤ mirror(cfg), the **canonical** ones.

**Corollary.** If for every canonical configuration no admissible tiling of T0 contains its F, then B_j is not tiled by t.

**Counts** (output of `w3x4_cases.py`):

| instance | N | configurations | canonical |
|---|---|---|---|
| B(1,3,2), tile (3,8,9) on (54,54,52) | 104 | 38 | 19 |
| B(1,4,2), tile (4,15,16) on (128,128,94) | 188 | **0** | 0 |
| B(2,5,2), tile (10,21,25) on (250,250,284) | 284 | 10,582 | **5,291** |

The 5,291 canonical cases of 284, by (number of a-edges, h, option):

| ξ | a-edges | h | options and counts |
|---|---|---|---|
| 0 | 0 | 5 | RW 16, RE 6 |
| 0 | 0 | 6 | A0 6, A1 1, B0a 6, B0g 6, B1a 1, B1g 1, C0 6, C1 5 |
| 0 | 0 | 7 | free 1 |
| 1 | 5 | 5 | RW 2,226, RE 1,540 |
| 1 | 5 | 6 | A0 210, A1 140, B0a 210, B0g 210, B1a 140, B1g 140, C0 210, C1 210 |

For 284 there are 55 canonical cases with ξ = 0 and 5,236 with ξ = 1. h = 8 and ξ = 2 do not occur.

## Proof

Each step is marked [cited], [proved] or [checked-by-computation]. There are no gaps of my own. The points that rest on someone else's reading are listed at the end.

1. **[cited: F-301 step 2, refereed F-444] Corners.** Each base corner of B_j holds exactly one tile, and that tile shows β there. No γ-corner lies at a corner of B_j.
   - The two edges of a tile at its β-corner are its a- and c-edges, since β is opposite b. So the corner tile lays a or c on the base, and **the first and the last letter of the base word are a or c**.
   - The corner tile is determined by that letter. It lies above the base, lays that edge on the first (or last) segment, and has β at the corner.
   - The base is partitioned by the tile edges lying on it (the *base word*, F-301 Setting).
   - The tile edges of 𝒯 on the closed base are exactly the segments of that partition. An edge with both ends on the base lies on the base. Two tiles cannot have overlapping edges on the base, because both lie above it.

2. **[cited: F-301 (b), = F-481 (B)(i); refereed F-444, F-501] Letter counts.** jm < k implies that the base word has (p, q, r) = (ξk, jm, (2j − ξ)m) a-, b- and c-edges, for an integer 0 ≤ ξ ≤ 2j − k/m.
   - For 284 these are (0, 4, 8) and (5, 4, 6).
   - For 104 they are (0, 2, 4) and (3, 2, 2). The second has r = 2 < k = 3 and is removed by step 3.
   - For 188 there is only (0, 2, 4).

3. **[cited: F-481 (B)(ii), confirmed in F-501] The long run.**
   - The base carries exactly one run stopped at both ends, L, with k ≤ h ≤ (2j − ξ)m < 2k. Here a run is a *maximal* block of consecutive c-edges.
   - All other runs have length < k.
   - Hence **L is the unique maximal c-block of length ≥ k**, and the word determines i_L and h. This is the third condition on a configuration.
   - L is stopped at both of its ends, in the sense of F-481: an end is stopped if it is a corner of T0, or if the adjacent base edge belongs to a tile with its γ-corner there.

4. **[cited: F-481 (A), first part, confirmed in F-501. The last clause of (A), corrected in F-501, is not used] γ-pointing.**
   - Since exactly one base run is doubly stopped (step 3), every a- or b-edge of the base west of L has its γ-corner at its east end, and every one east of L has its γ-corner at its west end.
   - A tile above the base is determined by the segment it lays on the base, the type of that edge, and which corner sits at which end. So **all a- and b-tiles of the base are determined by (w, i_L)**. This is what `case_of` builds:
     - a b-tile west of L has α at its west end, and one east of L has γ at its west end;
     - an a-tile west of L has β at its west end, and one east of L has γ at its west end.
   - **[proved] Consistency with step 1.** An a-tile at P0 is west of L, so step 4 puts β at P0, as step 1 does. The same holds at P1 by symmetry.
   - c-tiles other than the corner tiles and the option tiles are **not** fixed: both orientations remain open to the search. They are constrained only through W.

5. **[proved, from steps 1–2] Remark: ξ = 0.**
   - With no a-edge on the base, both corner letters are c (step 1). This is also F-481 (B)(iv).
   - It is used in the corollary below, and needs nothing new.

6. **[cited: F-481 (C), second sentence, confirmed in F-501] h = k.** On the base, every run of length exactly k that is stopped at both ends carries T(k, k), rooted at the end where its end tile shows α. Notation of F-481 and Beeson–Roşu:
   - x(u, v) = X + u·c·I + v·b·J, where X is the root, I is the unit vector along the base into the run, and J = I·e^{±iα} points into T0;
   - Δ_{i,j} = (x(i,j), x(i+1,j), x(i,j+1)) and ∇_{i,j} = (x(i+1,j), x(i,j+1), x(i+1,j+1));
   - T(s, r) = {Δ_{i,j} : j < r, i + j ≤ s − 1} ∪ {∇_{i,j} : j < r, i + j ≤ s − 2}.

   The two options are:
   - RW: root X_0 = start of L, I = east, J = I·e^{iα}, so the k² tiles of T(k,k);
   - RE: root X_h = end of L, I = west, J = I·e^{−iα}.

   By F-501 step 5, Case 3 of the long-run proof is excluded at h = k, so one of the two end tiles shows α.
   - **[proved]** If L starts at P0, its first tile shows β at P0 (step 1), so the α end is X_h and only RE is possible. The mirror statement holds at P1.
   - Each Δ_{i,j}, ∇_{i,j} is congruent to t (c along I, b along J, angle α between them). `w3x4_lib.RowB.block` checks this exactly for every tile it builds.

7. **[cited: F-481 (D), confirmed in F-501, steps 6 and "Last sentence"; plus the T₀ argument of F-481 step 5, second sentence, confirmed in F-501] h = k + 1.** Let T_1 … T_{k+1} be the tiles on the c-edges of L, west to east, with X_0 … X_{k+1} the breakpoints. Each T_i shows α at one end of its c-edge and β at the other. At least one of the following holds:

   (i) **T_1 shows α at X_0.**
   - **[proved, from step 1]** Then X_0 ≠ P0. L is stopped at X_0 (step 3), so the base edge west of X_0 belongs to a tile with γ at X_0.
   - Above the base at X_0, the angle between T_1's b-edge (direction J) and that tile is π − α − γ = β.
   - **[cited: F-301 step 2]** A sector of angle β is filled by one tile, which shows β at X_0. Its two edges there are a and c, and one of them lies on the ray X_0 x(0,1). This is the T₀-condition at X_0 (F-481 Setting), and the argument is F-481 step 5 ("from the stop"), confirmed in F-501.
   - Now (D) applies to L (length k + 1, stopped at X_{k+1}). Either T(k, k) rooted at X_0 occurs (**A0**), or T(k+1, 1) rooted at X_0 occurs and a tile north of the line ℓ_1 through x(0,1) has a corner at x(0,1) and lays its b-edge on ℓ_1 eastward from x(0,1).
   - The corner of that tile at x(0,1) is an end of its b-edge, so it is α or γ: **B0a** or **B0g**. The tile is then determined, and it is built by `w3x4_cases.bceil_tile`.
   - I include γ although F-501 suggests only α occurs. This costs cases, not soundness.

   (ii) **T_{k+1} shows α at X_{k+1}.** This is the mirror image of (i), giving **A1**, **B1a**, **B1g**, with X_{k+1} ≠ P1.

   (iii) **T_1 shows β at X_0 and T_{k+1} shows β at X_{k+1}.**
   - By (D), last sentence (F-501: "Case 3 with h = k + 1 … i = k or i = 1"), T(k,k) occurs, either rooted at X_1 running east over T_2 … T_{k+1} (**C0**), or rooted at X_k running west over T_k … T_1 (**C1**).
   - In C0, the case also contains T_1 with β at X_0, and in C1, T_{k+1} with β at X_{k+1}. These are facts of (iii).
   - (iii) is allowed at the corners, so C0 and C1 are always options.

   (i)–(iii) are exhaustive, because each end tile shows α or β at the end of L. The case of an option contains only tiles that the cited statement asserts, so it is a sub-collection of 𝒯.

8. **[proved] h ≥ k + 2.** No option tiles are added ("free"). For 284 this happens only for ξ = 0 and h = 7, in one canonical case. h = 8 would put all eight c's in L and contradict step 5, since both corner letters are c and are not adjacent.

9. **[proved] The theorem.**
   - Given 𝒯, let w be its base word. By steps 1–3, w satisfies the first three conditions on a configuration, with L its long run.
   - Step 4 puts every a- and b-tile of the case in 𝒯, and step 1 does the same for the corner tiles.
   - Steps 6–8 give an allowed option o whose tiles lie in 𝒯.
   - The base partition of 𝒯 is W(w) by step 1. ∎

10. **[proved] Mirror.**
    - σ maps tilings of T0 to tilings of T0. It maps the base word to its reverse, and γ-pointing to γ-pointing.
    - It maps the tiles of RW / A0 / B0a / B0g / C0 at one end of L to those of RE / A1 / B1a / B1g / C1 at the mirror end.
    - **[checked-by-computation]** `w3x4_cover.py` checks, for every configuration (all 10,582 of 284 and all 38 of 104, canonical or not), that σ maps its case exactly onto the case of the mirrored configuration, comparing fixed tiles and breakpoints as integer coordinates.
    - Hence if 𝒯 lies in the case of a non-canonical cfg, σ(𝒯) lies in the case of the canonical mirror(cfg). With 9 this gives the corollary. ∎

11. **[checked-by-computation] Enumeration.**
    - `w3x4_cases.thin_configs` builds the configurations from a/b skeletons, the gap of L, and compositions of the remaining c's into the other gaps. It removes words with b at either end.
    - `w3x4_cover.py` re-enumerates them independently, by brute force over **all** words with the letter counts of step 2 (630,630 words for ξ = 1 of 284). It applies the conditions of the definition literally and gets the same set: 10,582 for 284, 38 for 104, 0 for 188.
    - `canonical_list` asserts that the list is closed under the mirror and that the canonical representatives cover it.

12. **[checked-by-computation] Data test.** `w3x4_datatest.py` (out/w3x4_datatest.txt) uses every complete row-B tiling on disk: 163 distinct tilings, each in both placements, so 326, with (m, k, j) ∈ {(1,2,2–5), (1,3,3), (2,3,3), (2,5,3–5), (3,5,4)}. It checks:
    - the corner statement (326 of 326);
    - "≥ 1 doubly stopped base run, all of length ≥ k" (326);
    - γ-pointing whenever there is exactly one doubly stopped run (324);
    - T(k,k) at the α end for every doubly stopped run of length k (182 runs, 91 RW and 91 RE);
    - some option for every doubly stopped run of length k + 1 (64 runs, all A0/A1);
    - membership: in all 324 placements with exactly one doubly stopped run, the case built by `case_of` for the tiling's own configuration has every fixed tile in the tiling and the tiling's base partition.

    0 failures. None of these tilings is in the thin range (no thin-range tiling exists on disk), so this tests the tile constructions, not the thin-range hypotheses.

    The B* and C* options never occur in these tilings, so their tiles are checked separately. `python3 -I compute/w3x4_cases.py 2 5 2 --selftest` checks exactly, for all 2,290 configurations of 284 with such an option, that each option tile is congruent to t and has the vertex, edge and angle that step 7 (i) and (iii) prescribe (the end tile has β at the end of L, the T(k,k) root tile has α at its root, the b-ceiling tile lies on ℓ_1 from x(0,1)). All pass.

## Corollary: 188, and every B(1, 2j, j), is excluded by the cited lemmas alone [proved]

If k = 2jm, coprimality forces m = 1 and k = 2j.
- Step 2 gives ξ ≤ 2j − k/m = 0, so ξ = 0 and the word has 0 a's, j b's and 2j c's.
- Step 3 needs a run L of length h ≥ k = 2j, so all 2j c's form one block.
- Step 1 (with step 5) needs both end letters to be c. This is impossible with j ≥ 1 b's present.

So B(1, 2j, j) is never tiled by (2j, 4j² − 1, 4j²), which gives N = j²(12j² − 1) = 11, 188, 963, … For 11 = B(1,2,1) and 188 = B(1,4,2) this agrees with the certified census (a9 certificate for 11; `w3e4_cert_N188_tile4-15-16_T128-128-94` for 188, F-431). This is a consequence of F-301 and F-481. I have not checked whether it is already stated elsewhere (F-300 calls 188 a "known row-B negative").

## Points where this proof leans on others' work

- That a run of length exactly k stopped at both ends has an α end and carries T(k,k) there (F-481 (C), second sentence). This rests on the modified Beeson–Roşu Lemma block / rootedblock proofs, which I did not re-derive. They were confirmed by the referee F-501, steps 4–5.
- (D), including its last sentence. F-501 confirmed it by proof, but notes that the last sentence has **no data instance on disk**.
- That the corner tiles and the base partition behave as in step 1. This is elementary.

## Other agents' findings used

F-301 (b), (c) and step 2 (refereed in F-444); F-481 (A) first part, (B), (C), (D) (refereed in F-501, whose corrections are respected: the last clause of (A) is not used); F-501; F-500 and F-502 (context only, not used as input); F-480 (notation); D-480 (the route that stopped short).
