---
id: F-541
title: Referee report on F-521 (the refutations). Every one of the 5,291 canonical cases of 284, and indeed every one of the 10,582 configurations of F-520 (mirror images included, without using the mirror reduction), has a valid refutation. Both the provided checker and an independent re-implementation accept all 391 stored certificates (311 direct, 80 nogoods). An independent construction of the cases from the text of F-520 equals the 527 case files on disk, finds no vacuous case, and finds 0 configurations without a valid refutation. No forgery was accepted. Confirmed with one bookkeeping correction. The theorem "(250,250,284) is not tiled by (10,21,25)" still rests on F-520 (refereed separately) and on F-430/F-523
status: computed
evidence: compute/w3r4_rerun.py → compute/out/w3r4_rerun_B_2_5_2_norm0.tsv; compute/w3r4_icheck.py + compute/w3r4_icheck_run.py → compute/out/w3r4_icheck_B_2_5_2_norm0.tsv; compute/w3r4_account.py → compute/out/w3r4_account_B_2_5_2_independent.txt and compute/out/w3r4_account_B_2_5_2_provided.txt; 104: compute/out/w3r4_*_B_1_3_2*; forgeries compute/w3r4_forge.py → compute/out/w3r4_forge_{A,B,C}.log; cross-instance test compute/w3r4_cross.py → compute/out/w3r4_cross.txt
tags: [referee, n-284, row-b, certificate, case-split, census]
related: [F-521, F-520, F-523, F-540, F-430, F-510, F-431, F-470, F-511, F-542]
---

# Verdicts

| claim of F-521 | verdict |
|---|---|
| Every one of the 5,291 canonical cases of F-520 for B(2,5,2) is refuted by an accepted certificate: 311 by a certificate for its own case, 4,980 by a certified W-free nogood contained in its fixed tiles; none is vacuous | **confirmed** (§2, by two checkers and an independent accounting) |
| Hence, *given F-520*, (250,250,284) has no tiling by (10,21,25) | **confirmed as an inference**; F-520 itself is not refereed here (F-530, written by another referee while I worked, confirms F-520 with one text correction about 104, relative to the cited clauses of F-301/F-481) |
| "284 is not a tile count" | follows from the line above together with F-470/F-511 (other instances of 284) and A1–A4 of F-431; not re-checked here |
| §3 re-check and determinism (387/387 identical, 4/4 regenerated) | **confirmed-with-corrections**: correction C1 below (three library entries cite a sibling run's VALID line). All 391 stored files re-check identically |
| §2 benchmarks | 104 re-checked (§2.4); 11, 23, 39, 59, 66, 83, 131, 188 and the positive benchmarks not re-run |

Overall verdict on the refutation claim of F-521: **confirmed-with-corrections** (C1 is
bookkeeping only and changes no case).

# 1. The inference being checked

F-520 (Theorem + step 10) says: every tiling 𝒯 of T0 contains the fixed tiles F_C of some
configuration C and is admissible for its base partition W_C. A configuration is refuted if

- (direct) a certificate is accepted by the case-bound checker for a case file (F′, W′) with
  W′ = W_C and F′ ⊆ F_C, or for σ(F′), σ(W′) when C is a mirror image (σ = reflection of T0 in its
  axis; σ maps admissible tilings for W to admissible tilings for σ(W)); or
- (nogood) a certificate is accepted for a nogood file (F = S, no prescribed side), i.e. no tiling
  of T0 contains S, and S ⊆ F_C or σ(S) ⊆ F_C.

Both inferences are elementary given the checker theorem (F-523, refereed in F-540). The
pipeline of F-521 uses W-using certificates only for their own case (matched by SHA-256 in
`w3x4_cover.py`) and only W-free certificates, re-checked against nogood files where `W` is
rejected, for other cases. I confirmed this by reading `w3x4_sweep.py` (`do_check`, `lib_sets`
keeps only `usesW = false` entries) and `w3x4_cover.py` (rule (b) uses only VALID lines whose
case file has no prescribed side).

# 2. Independent accounting

## 2.1 Certificates re-checked

- Provided checker `w3x4_certcheck.py` on **all 391** stored certificates of
  `compute/out/w3x4_certs/B_2_5_2_norm0/`, instance typed from the row-B formulas, case file by
  name (`compute/w3r4_rerun.py`): **391/391 VALID**; every printed case SHA-256 equals the SHA-256
  of the case file on disk; every output line is byte-identical to a logged VALID line for the
  same certificate SHA-256.
- Independent checker `compute/w3r4_icheck.py` (F-540 §3) on the same 391: **391/391 accepted**,
  same certificate SHA-256, case SHA-256 and record counts. This is more than the requested
  sample (≥ 300 cases, ≥ 100 of the 311 direct ones, the largest certificates): it covers all
  311 direct certificates, all 80 nogood certificates and hence all 5,291 cases; the largest
  certificates (657,649; 329,370; 324,688; 317,625 records) are included.

## 2.2 Cases rebuilt from the text of F-520

`compute/w3r4_account.py` imports nothing from the workspace. It

1. enumerates the configurations from the definition in F-520 (positions of the a's, then of the
   b's; first/last letter not b; exactly one maximal c-block of length ≥ k; the options of
   h = k, k+1, ≥ k+2 with the corner exclusions) — **10,582 configurations, 5,291 canonical**,
   with exactly the per-option counts of F-520's table (ξ = 0: 55, ξ = 1: 5,236);
2. builds each case in exact arithmetic in ℚ(√−6) from F-520's words: T0 = (0, 284, 250·e^{iβ}),
   the corner tiles with β at P0/P1, every a-/b-tile with γ toward L, T(k,k) / T(k+1,1) +
   b-ceiling tile / end tile + T(k,k) for the options, and checks 3α + 2β = π, γ = 2α + β and
   every tile's congruence exactly;
3. converts to the integer convention (x + y√−D)/S with S = 5²¹ read from the files, and compares
   with the 527 case files on disk (all engine-run cases): **527/527 identical** (same T0, same
   fixed tiles as vertex sets, same base breakpoints);
4. tests every one of the 10,582 cases for consistency: tiles inside T0, pairwise
   interior-disjoint, every fixed-tile edge on the base a segment of W — **0 vacuous or
   inconsistent cases**; and mirror equivariance of its own construction — **0 failures**;
5. matches the certified objects: a line counts only if the checker accepted, the instance in
   the line is (10,21,25) on (250,250,284), the case file's SHA-256 equals the one printed, and
   its TILE/TRI/D/S/T0 are those of F-520's placement. Exact integer comparison of vertex sets
   (orientation-free).

Result (identical with either checker's output as input):

```
configurations: 10582 (canonical under the mirror: 5291)
canonical refuted: direct 311, nogood 4980
all configurations: direct 311 + direct (mirror) 311, nogood 9766 + nogood (mirror) 194
inconsistent (vacuous or self-contradictory) cases: 0
case files on disk that differ from this construction: 0
configurations NOT refuted: 0
```

So the 311 / 4,980 split of F-521 is reproduced exactly, every case is non-vacuous, and the
mirror half is covered directly by σ-images of certified objects, without using F-520 step 10.

## 2.3 What the nogoods are

80 distinct certified nogood sets, sizes 2 (7 sets), 3 (10), 4 (4), 5 (2), 6–19 (57). The
dominant ones are the 2–3-tile corner statements listed in F-521 §3.

## 2.4 104 (B(1,3,2), a certified negative of the census)

Both checkers accept the 9 stored certificates of `B_1_3_2_norm0`; the same accounting gives
38 configurations (19 canonical, by option RW 13 / RE 6), all refuted by nogoods, 19/19 case
files identical to the independent construction, 0 not refuted
(`compute/out/w3r4_account_B_1_3_2.txt`). Agrees with the census certificate for 104.

# 3. Correction

- **C1 (bookkeeping).** For three nogoods found by two or three runs each, the library entry in
  `w3x4_lib_B_2_5_2_norm0.jsonl` cites the VALID line of one run, while the stored file
  `lib_<h>.txt.gz` is the certificate of another run: `9df7e5a321f403af` (cited 8 records,
  stored 7), `d726d3f0cccdeaf7` (cited 9, stored 10), `ec7d3d82f79800b5` (cited 83, stored 58).
  The stored files are accepted for the same nogood file (same case SHA-256), and their own VALID
  lines are in `w3x4_sweep_B_2_5_2_norm0.jsonl`, so no case is affected; but the library's
  `cert_file`/`check` pairs should not be read as describing the same certificate.
  (`w3x4_recheck.py` tolerates this by design: "equal to one of the logged VALID lines".)

# 4. Forgeries and consistency tests (details in F-540 §4)

- Part A (certificates of mutated cases offered against cases containing the verified 44, 99,
  207 tilings, both placements): 120 mutant cases, 72 of them self-inconsistent and skipped, 48
  run by the engine (32 NONE, 14 FOUND, 2 TIMEOUT). All 48 certificates (complete or partial)
  offered against the TRUE case: **48/48 rejected by both checkers**. The 14 complete
  certificates whose final set lies inside the verified tiling, offered against a nogood file of
  that set: **14/14 rejected by both**. Controls (certificate vs its own mutant): 32/32 accepted
  by both. Rejections are by the intended checks (W reason invalid for the true partition,
  "final set not inside F", missing FINAL).
- Part B (18 hand-made submissions): 0 false acceptances.
- Part C (1,260 single-record attacks on the true tile, all three sides prescribed): 0 accepted.
- Cross-instance (`compute/out/w3r4_cross.txt`): of the 80 nogood certificates, 13 are
  corner-local — re-anchored at P0 or P1 of B(2,5,j), j = 3, 4, 5 (639, 1136, 1775), they are
  accepted by both checkers for those triangles (39 acceptances), among them the most used
  nogood `877359bbed599649` (word cannot begin "ab" with the b-tile's γ east) and `2bda511fd1b8d01d`.
  None of the 39 sets is contained in any of the 12 verified placements of the 6 tilings of
  those triangles on disk. The test is weak (the largest overlap of an accepted set with a
  verified tiling is |S| − 1 in 6 of the 39, 0 tiles in 27), but it found no contradiction.

# 5. What I did not check

- F-520 (the case split itself, including F-481 (C)/(D) and the corner/γ-pointing lemmas): my
  construction implements F-520's *text* and agrees with the files; whether the text is a correct
  theorem is the other referee's task.
- A1–A4 of F-431 and the other instances of 284 (F-470/F-511).
- The engine and the benchmarks of F-521 §2 other than 104 (they do not enter the proof).
- The first-pass `long_rev` certificates (`compute/out/w3x4_certs/B_2_5_2/`, not needed).
- That the Python interpreter is correct; the two checkers are independent programs but share
  the record format and the three lemmas (Lemma 1′, separating axis, angle rule), re-derived in
  F-540 §2.

# 6. Reproduction

```
python3 -I compute/w3r4_rerun.py --inst B_2_5_2_norm0 --cpus 4,5,6,7        # provided checker, 208 s wall
python3 -I compute/w3r4_icheck_run.py --inst B_2_5_2_norm0 --cpus 4,5,6,7    # independent checker, 953 CPU-s
python3 -I compute/w3r4_account.py 2 5 2 --tsv compute/out/w3r4_icheck_B_2_5_2_norm0.tsv \
        --out compute/out/w3r4_account_B_2_5_2_independent.txt                # 2 min 40 s
python3 -I compute/w3r4_account.py 2 5 2 --tsv compute/out/w3r4_rerun_B_2_5_2_norm0.tsv \
        --out compute/out/w3r4_account_B_2_5_2_provided.txt
W3X4_WORK=<scratch> python3 compute/w3r4_forge.py --parts A --cpu 4 --tl 20   # also --parts B, --parts C
python3 -I compute/w3r4_cross.py --cpu 6
```

Other agents' findings used: F-520, F-521, F-523, F-430, F-510, F-431, F-470, F-511, F-530 (read
at the end, for the status of F-520 only).
