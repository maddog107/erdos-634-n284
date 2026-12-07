---
id: F-530
title: Referee report on F-520 (thin-range case split for row B). Confirmed with corrections. Every tiling of (250,250,284) by (10,21,25) contains the fixed tiles, and has the base partition, of one of the 5,291 canonical cases or of its mirror image. This holds relative to the cited refereed clauses. An independent enumerator covers all of its 13,131 configurations with no gap; it also matches on 13 thin-range instances, on 330 real placements and in a relaxed run on three non-thin instances. One text error (the 104 word (3,2,2) should be (3,2,3)) and minor remarks; no bug in w3x4_cases.py or w3x4_cover.py
status: proved-unrefereed
evidence: re-derivation below; first-hand reading of ext/beeson-rosu-2607.23453v4/PrimeTilings-ArxivNov2026.tex lines 1605–1903 (block, rootedblock, longrun), F-301, F-444, F-481, F-501, F-502; own scripts compute/w3r3_enum.py, compute/w3r3_data.py, compute/w3r3_relaxed.py, compute/w3r3_arith.py, compute/w3r3_mutate.py → compute/out/w3r3_*.txt; re-run of compute/w3x4_cover.py and compute/w3x4_cases.py --selftest
tags: [referee, row-b, thin-range, case-split, n-284, boundary, runs, exhaustive]
related: [F-520, F-521, F-523, F-301, F-444, F-481, F-501, F-502, D-480, F-431]
---

## Verdicts

| claim of F-520 | verdict |
|---|---|
| **Theorem**: for jm < k ≤ 2jm, every tiling of T0 contains every fixed tile of the case of some configuration, and its base partition is that case's W | **confirmed**, relative to the cited clauses (see "What it rests on") |
| Mirror (step 10): σ maps the case of cfg onto the case of mirror(cfg), so canonical configurations suffice | confirmed. I checked the mirror independently, with my own reflection, in the coverage test |
| Counts: 104 has 38/19, 188 has 0, 284 has 10,582/5,291, and the 284 table by (ξ, h, option) | confirmed: the table was reproduced, and my own enumerator gives the same (word, L) skeleta |
| Step 2, sentence on 104: "(0,2,4) and (3,2,2). The second has r = 2 < k = 3 and is removed by step 3" | **wrong as printed**. The second word is **(3,2,3)**: 9 + 16 + 27 = 52, while (3,2,2) has length 43. It has r = 3 = k and is **not** removed. It gives 18 of the 19 canonical cases of 104 (files `aaabbccc_…` etc.). The code is right; only the text is wrong |
| Corollary: B(1,2j,j) is never tiled (11, 188, 963, …) | confirmed (re-derived; my enumerator finds 0 configurations for 11 and 188) |
| Step 12 data test (326 placements, 0 failures) | confirmed. With the two w3x4_bench tilings (176, 207) now on disk there are 330 placements; all pass my own tests |
| Implementation: compute/w3x4_cases.py, compute/w3x4_cover.py | no bug found (details below) |

**Overall: confirmed-with-corrections.** Corrections: (1) the 104 sentence of step 2, as above.
Remarks that do not change the result:
- (2) The evidence line cites F-301 (c), which the proof never uses.
- (3) Step 11 calls the brute-force enumeration in w3x4_cover.py "independent". It is independent of the skeleton construction, but it applies the same rules (corner letters, unique long block, option lists). An enumeration that derives those rules is in §3 below.
- (4) Step 7: B0g/B1g are redundant. Along the tuple chain of Lemma block, the ceiling tile of (k+1,1,0) is the tile G_1 of step w = 1, which has α at x(0,1) (F-501's simplification). The (α,α) end pattern is likewise impossible for h = k and h = k+1. Including these cases is harmless: it adds cases, it does not drop any.
- (5) Step 8: "both corner letters are c and are not adjacent" should read "an all-c block of 8 would force a b at an end".

## 1. The cited clauses, first-hand, and their hypotheses

| used in F-520 | source says | hypotheses | holds for 284 = B(2,5,2)? |
|---|---|---|---|
| step 1 | F-301 step 2: angle sums pα + qβ; corner β holds one β-tile; no γ at a corner of B_j; a sector β is one tile | α/π irrational; any B_j | yes |
| step 2 | F-301 (b): base word (ξk, jm, (2j−ξ)m), 0 ≤ ξ ≤ 2j − k/m | B_j tiled and **jm < k** (r ≥ k comes from (a)) | jm = 4 < 5 |
| steps 3, 4 | F-481 (B)(ii): exactly one doubly stopped base run L, k ≤ h ≤ (2j−ξ)m < 2k, all other runs < k; (A) applies. F-481 (A), first part: γ's point to L | **jm < k** only; (A) holds on any side of any tiled T | yes |
| step 6 | F-481 (C), second sentence: a doubly stopped run of length exactly k carries T(k,k) at its α end | any side where the longrun hypothesis holds; on the base it holds vacuously | yes |
| step 7 | F-481 (D), first part and last sentence, plus the T₀-from-the-stop argument (F-481 step 5, B–R Case 1) | the same | yes |

- **Ranges.** F-481's title range jm < k ≤ 2jm − m is only the range of interest; no clause of (A)–(D) needs k ≤ 2jm − m. The upper bound k ≤ 2jm in F-520 is F-301 (a), and without it there are no configurations. So F-520's range jm < k ≤ 2jm is correct.
- **188 = B(1,4,2)** has k = 2jm > 2jm − m. It lies outside F-481's title range but inside what the lemmas need, so its corollary is legitimate.
- **284**: gcd(2,5) = 1, jm = 4 < k = 5 ≤ 2jm − m = 6 ≤ 2jm = 8. Every hypothesis holds.
- **Corrections of F-501 / F-502.** The backwards last clause of (A) is not used (correct). F-502 corrects only D-480's far-side lists, which F-520 does not use.

## 2. Re-derivation (what I checked myself)

I read Lemmas block, rootedblock and longrun (TeX lines 1605–1903) myself.

1. **Corners.** Re-derived from the angle arithmetic: β = xα + yβ + zγ gives y = 1, x = z = 0. The corner tile's edges there are a and c, so no b at either end. An a at a corner has γ at its inner end.
2. **Letter counts.** Brute force over all (p, q, r) with 10p + 21q + 25r = 284 gives seven classes. Exactly two have r ≥ k: (0,4,8) and (5,4,6), equal to F-301 (b). For 104 the two are (0,2,4) and (3,2,3); for 188 only (0,2,4). Edge decompositions A–C for n < k, and their failure at n = k, hold for all coprime m < k ≤ 40 (`w3r3_arith.py`).
3. **(B)(ii) and (A).** Every maximal doubly stopped run has length ≥ k. This follows from B–R Cases 1–3:
   - Case 1 at a base corner is vacuous (the corner tile shows β).
   - Off a corner, the stop gives the T₀ tile.
   - In Case 3, X_i is interior.

   r ≤ 2jm < 2k gives uniqueness. I did not take (A) on trust. For each of the 631,125 words of 284 my enumerator tries **every** γ-orientation of the a/b edges and keeps those allowed by the corner, γ and run-length rules. Each surviving word has exactly one valid orientation, and it is the γ-pointing one (§3).
4. **h = k.** End angles (e0, e1) at X_0, X_h:
   - (α,β) → T(k,k) at X_0 (C, first sentence, with T₀ from the stop).
   - (β,α) → the mirror.
   - (α,α) is impossible: T(k,k) at X_0 contains T_k = Δ_{k−1,0}, which shows β at X_k.
   - (β,β) is impossible: Case 3 gives a rooted sub-run of length < k, stopped at its far end, against rootedblock.
   - At a corner end the end tile shows β. So RW is not allowed at P0 and RE is not allowed at P1. Correct.
5. **(C) and (D) at n = k, k+1.** I re-checked the two edge-decomposition calls in block (C: (s−r−i₀)c; A: r·a on σ). With n ≤ k both bounds hold. With n = k+1 they fail only at (k+1,1,0) and (k+1,k,0). Every tuple with s ≤ k extends to s + 1, so the maximal tuple is one of the two:
   - (k+1,k,0) ⊇ T(k,k) gives A0;
   - (k+1,1,0) gives T(k+1,1) plus a north tile with a vertex at x(0,1) and its b-edge east on ℓ_1, which is B0a/B0g.

   The induction of rootedblock for w ≤ k−1 < n needs only parts A and B at w < k.
6. **h = k+1, (β,β).** Let i be the largest index with α at X_i. The sector α + 2β at X_i holds α, β, β, and an outer β-tile lays a or c on the adjacent b-ray. The rooted sub-run (length i westward, or k+1−i eastward) is stopped at the end of L. rootedblock forces its length ≥ k, so i = k (T(k,k) at X_k west, C1) or i = 1 (T(k,k) at X_1 east, C0). The two end tiles with β are facts of the case. So (i)–(iii) are exhaustive.
7. **h ≥ k+2** puts nothing beyond what is forced (free). For 284 this means only c⁷b⁴c and its mirror image.
8. **Admissibility.** An edge with both ends on the closed base lies on the base, and tiles above it cannot overlap there. So the base partition is exactly W. This matches the definition in F-523.

No step drops a case: both base words, every position and length of L, both ends, the corners, all three branches at h = k+1, and the mirror (checked independently, §3).

## 3. Independent enumeration (`compute/w3r3_enum.py`)

**My own code.**
- Geometry: points u + v√−D as Fractions, e^{iα}, e^{iβ}, e^{iγ} in closed form. T(s,r), Δ and ∇ are built from B–R's definitions; every tile is checked congruent.
- Words: all words for every letter-count class with r ≥ k (brute force, not via F-301 (b)).
- Orientations: all γ-orientations allowed by the corner and γ rules, filtered by "every doubly stopped run ≥ k".
- For the run L: every allowed pair of end angles, and the options of §2 steps 4–7. At h = k+1 with α at both ends, all 3 × 3 unions are formed.

**Forced set** = corner tiles + a/b tiles + both end tiles of L + option tiles.

**Coverage test.** w3x4_cases is used only as a black box (`thin_configs`, `canonical_list`, `case_of`). For every configuration of mine I look for a canonical case with the same base partition and F_case ⊆ forced set. If there is none, I repeat the search with the reflection of my forced set and partition.

| instance (m,k,j) | N | my configurations | their canonical cases | (word, L) equal | **uncovered** | cases whose F ⊆ some forced set of mine |
|---|---|---|---|---|---|---|
| (2,5,2) | 284 | 13,131 (4,917 word/orientation) | 5,291 | yes (4,917) | **0** | 5,291 / 5,291 |
| (1,3,2) | 104 | 38 | 19 | yes | 0 | 19 / 19 |
| (1,4,2) | 188 | 0 | 0 | yes | 0 | – |
| (1,2,1) | 11 | 0 | 0 | yes | 0 | – |
| (2,3,1), (3,5,1), (4,7,1) | 23, 66, 131 | 2 each | 1 each | yes | 0 | all |
| (3,4,1), (4,5,1), (5,6,1) | 39, 59, 83 | 20, 139, 720 | 10, 55, 258 | yes | 0 | all |
| (1,4,3), (1,5,3), (2,7,2) | 423, 666, 572 | 4,550, 352, 2 | 2,005, 176, 1 | yes | 0 | all |

- For 284, every word that survives has exactly one valid orientation, and it is the γ-pointing one. No word has two doubly stopped runs. Every canonical case is used by the cover.
- Every case's F is contained in some forced set of mine. So no case fixes a tile that the lemmas do not force.
- **Mutation test** (`w3r3_mutate.py`, instance 423), to check that the comparison can fail:
  - dropping the C1 cases leaves 102 configurations uncovered;
  - dropping one case leaves 2;
  - re-rooting the RE/A1 blocks leaves 1,442.

**Reading of the code** (after the enumeration).
- `thin_configs`: the a/b skeleton, the gap of L, compositions of the rest. rest = r − h < k, so no second long block can arise.
- `l_options`: corner exclusions exactly as in §2.
- `case_of`: corner c-tiles (β at P0; α west, i.e. β east, at P1). The a/b west angles (b: α/γ, a: β/γ) are correct.
- `option_tiles` / `bceil_tile`: C1's end tile is on the last segment with α west; J = I·e^{∓iα}; the ceiling is rotated toward the north.
- `mirror` (n − iL − h, options swapped) is correct.
- `w3x4_cover.py`:
  - matches by SHA-256 of the regenerated case text;
  - the nogood test is an exact subset test on integer coordinates with an equal frame;
  - the vacuity test is a correct separating-axis test.

  I re-ran it: `python3 -I compute/w3x4_cover.py 2 5 2 out/w3x4_sweep_B_2_5_2_norm0.jsonl out/w3x4_lib_B_2_5_2_norm0.jsonl` gives output identical to `out/w3x4_cover_B_2_5_2_norm0only.txt` (311 own + 4,980 nogood, NOT covered 0). `w3x4_cases.py 2 5 2 --selftest` reproduces the table, and the self-test passes.

**No off-by-one, orientation or mirror bug found.**

## 4. Tests against real tilings

**(a) `compute/w3r3_data.py`** (my code; each tiling verified by `a9_verify.verify` and mapped exactly to the standard placement; both mirror placements).
- Input: all 381 a9 JSON files plus the 252-line B(1,2,2) dump. This gives 345 row-B files and 330 distinct placements (30 incomplete files skipped), with (m,k,j) ∈ {(1,2,2–5), (1,3,3), (2,3,3), (2,5,3–5), (3,5,4)}. None is thin.
- Results, **0 failures**:
  - partition and corner rule: 330 of 330;
  - γ rules and "every doubly stopped run ≥ k": 330;
  - γ-pointing: 328 of 328 placements with exactly one doubly stopped run;
  - h = k: 184 runs, all with end angles (α,β) or (β,α), and my T(k,k) present (92 RW, 92 RE);
  - h = k+1: 66 runs, some option present every time (A0 33, A1 33);
  - membership of the tiling in one of my configurations for its own word: 328 of 328;
  - membership in a `w3x4_cases.case_of` case: 328 of 328 (RW 91, RE 91, A0 33, A1 33, free 80).
- This includes 4 placements of 639 = B(2,5,3), the same tile as 284. No tiling on disk has a b-ceiling or a (β,β) run of length k+1, so the B*/C* option tiles are checked only geometrically and against my independent construction, which agrees tile for tile.

**(b) 104 and 188.** 104 gets 19 cases (all refuted in F-521) and 188 gets 0. Both agree with the census certificates `w3e4_cert_N104_tile3-8-9_T54-54-52`, `w3e4_cert_N188_tile4-15-16_T128-128-94` (F-431, refereed in F-511). Since every known thin-range instance is untiled, this is a consistency check only. It cannot reveal a missing case.

**(c) Relaxed split on non-thin instances with tilings** (`compute/w3r3_relaxed.py`).
- I drop the thin-range inputs (F-301 (b), uniqueness of L, (A)). All words of the base length are enumerated, with all orientations allowed by the corner, γ and run-length rules. For **every** doubly stopped run, its end angles and options are kept.
- Result: every known tiling lies in some configuration:
  - B(1,2,2): 252 of 252 placements (606 configurations);
  - B(1,2,3): 30 of 30 (94,972 configurations);
  - B(1,3,3): 6 of 6 (37,339 configurations).

## 5. Answer to the question asked

**"Every tiling of (250,250,284) by (10,21,25) contains the fixed tiles of one of the 5,291 cases" is proved.** Precisely: of a canonical case, or of the mirror image of one, with that case's base partition. This is proved relative to:
- F-301 (b) and step 2, refereed in F-444;
- F-481 (A) first part, (B)(i)(ii), (C), (D), refereed in F-501.

These in turn rest on the Beeson–Roşu lemmas block, rootedblock and longrun (preprint). Three readers have checked them by hand: F-444, F-501, and me for the parts used. They also rest on edge decompositions A–C, which I checked by brute force for k ≤ 40.

I found no gap. The weakest links:
- the n = k+1 modification (D), and its last sentence, which has no data instance anywhere;
- the fact that no thin-range tiling exists on which to test anything.

## What I only read / could not check

- The Lean formalisation of Beeson–Roşu (not rebuilt).
- The certificates and the checker (F-521, F-523: the other referee).
- B–R Lemma twocs, second paragraph (used only for "a side has a c-edge"), which F-444 checked.
- The status COUNT_INCOMPLETE of the B(1,2,2) dump: (c) tests the 252 tilings on disk, not every tiling.

## Commands (from compute/, one core, `ulimit -v 4000000`)

    python3 -I w3r3_enum.py 2 5 2 --compare > out/w3r3_enum_B_2_5_2.txt          # 2.5 min
    for i in "1 3 2" "1 4 2" "1 2 1" "2 3 1" "3 5 1" "3 4 1" "4 5 1" "4 7 1" "5 6 1" "1 4 3" "1 5 3" "2 7 2"; do
      python3 -I w3r3_enum.py $i --compare > out/w3r3_enum_B_${i// /_}.txt; done
    FILES=$(find out -name "*.json" | xargs grep -l '"a9-tiling-v1"' | sort)
    python3 -I w3r3_data.py --dump out/w3e2_all_B_1_2_2_L8.txt $FILES > out/w3r3_data.txt
    for i in "1 2 2" "1 2 3" "1 3 3"; do python3 -I w3r3_relaxed.py $i --dump out/w3e2_all_B_1_2_2_L8.txt $FILES > out/w3r3_relaxed_B_${i// /_}.txt; done
    python3 -I w3r3_arith.py > out/w3r3_arith.txt
    python3 w3r3_mutate.py 1 4 3 dropC1|droplast|flipRE      # → out/w3r3_mutate_B_1_4_3.txt
