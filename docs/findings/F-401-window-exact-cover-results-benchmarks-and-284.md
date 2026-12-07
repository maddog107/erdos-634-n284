---
id: F-401
title: Window exact cover, results — all benchmarks reproduced (44, 99, 207, 414 found and verified; 92, 104 infeasible; 196 in-window tilings of (16,16,22) for window 3 and 252 for windows 4–6); (250,250,284) by (10,21,25) has NO tiling with edge levels in [−3, 3] (propagation alone; confirmed by CP-SAT, HiGHS MILP and an exact LP certificate on the reduced model, and on the unrefined lattice) and none in [−4, 4] (propagation alone, one run); the open instances 264 (row B) and 369 (row W) have none in their minimal windows either
status: computed
evidence: compute/w3e1_pipeline.py, w3e1_wave.py, w3e1_engine.py, w3e1_geom.py, w3e1_lpcert.py, w3e1_scan.py, w3e1_survivor_check.py, w3e1_check_lattice.py; run records compute/out/w3e1_runs.jsonl (one JSON line per run, field "tag"), stage-1 logs compute/out/w3e1_log_<tag>.txt, LP records compute/out/w3e1_lp_runs.jsonl, certificates compute/out/w3e1_lpcert_*.json, tilings compute/out/w3e1_tilings/, scan compute/out/w3e1_scan_k4_N300.tsv, soundness test compute/out/w3e1_survivor_check.txt
tags: [exact-cover, window, propagation, cp-sat, milp, lp-certificate, benchmark, n-284, n-264, n-369, row-b, row-w, negative-result]
related: [F-400, F-314, F-442, F-411, F-310, F-311, F-440, F-441, F-320, F-321, I-310, I-400, D-400, D-401]
---

Model, universe, rules and soundness proof: F-400 (status proved-unrefereed; everything below
stands on it). "Wave" = stage 1 (cover rule + star rule on the whole placement lattice);
"stage 2" = the complete step model on the survivors, given to a solver. Window L means all edge
levels in [−L, L] for row B (sides at 0, ±3) and, for row W, the five levels 0…4 spanned by the
sides when L = 2. All runs on ≤ 6 cores, ≤ 10 GB, under `timeout`.

**A negative result below says: no tiling whose edge levels all lie in the stated window.** It
says nothing about tilings that leave the window; that step is Hypothesis H (I-310), which is open.

## 1. Benchmarks

T recomputed from the formulas of F-300 in `w3e1_geom.py`, which asserts the side directions,
the levels of all tile edges and N·area(tile) = area(T) for every instance.

| instance | tile | N | universe | wave: sweeps (star) → survivors | stage 2 | result | time |
|---|---|---|---|---|---|---|---|
| B (1,2,2) (16,16,22) | (2,3,4) | 44 | 8 838 | 28 (2) → 98 | CP-SAT, all solutions | **196 tilings** | 1.5 s |
| B (1,2,3) (24,24,33) | (2,3,4) | 99 | 25 256 | 49 (6) → 2 638 | CP-SAT; also HiGHS MILP | **FOUND**, a9_verify OK | 6 s; 29 s |
| B (2,3,3) (81,81,138) | (6,5,9) | 207 | 979 390 | 141 (9) → 1 462 | CP-SAT | **FOUND**, a9_verify OK | 8 s |
| B (2,5,3) (375,375,426) | (10,21,25) | 639 | 114 059 352 | 258 → 7 668 366 | @@639STAGE2@@ | @@639RESULT@@ | @@639TIME@@ |
| W (2,5,3) (276,315,375) | (10,21,25) | 414 | 1 417 342 | 271 (15) → 3 226 | CP-SAT | **FOUND**, a9_verify OK | 24 s |
| B (2,3,2) (54,54,92) | (6,5,9) | 92 | 365 062 | 20 (0): 8 base steps uncovered | — | **INFEASIBLE** (wave) | 0.6 s |
| B (1,3,2) (54,54,52) | (3,8,9) | 104 | 344 064 | 77 (2): a boundary step uncovered | — | **INFEASIBLE** (wave) | 1.7 s |
| the same, cover rule only | | 104 | 344 064 | 43 → 8 416 | CP-SAT; HiGHS MILP; LP | **INFEASIBLE** ×3 | 10 s each |

- Tilings found: compute/out/w3e1_tilings/w3e1_*_pipeline_*.json (a9-tiling-v1), each checked by
  `compute/a9_verify.py` inside the pipeline (field `a9_verify` of the run record) and by the exact
  overlap test of the engine.
- **N = 44, count.** Window 3: **196** tilings, by five routes (line model; step model on the full
  universe; pipeline with the cover rule only; with both rules; on the unrefined lattice
  `--extk 0`). Windows 4, 5, 6: **252**, the number of all tilings of (16,16,22) by (2,3,4) (F-321).
  So 56 of the 252 tilings leave the window [−3, 3], none leaves [−4, 4]. The referee F-442 found
  the same 196 by an independent slow enumeration.
- 639: @@639TEXT@@

## 2. The 284 triangle: (250,250,284) by (10,21,25), row B (m,k,j) = (2,5,2)

| window | universe | method | result | record (tag) |
|---|---|---|---|---|
| [−3, 3] | 46 498 200 | wave, dense arrays | **INFEASIBLE** at sweep 246 (7 star sweeps): a step of ∂T has no surviving placement; 378 s | pipe_B_2_5_2_L3_star_cpsat |
| [−3, 3] | 46 498 200 | wave, bit-packed arrays, other schedule (`--eager 1`) | **INFEASIBLE** at sweep 200 (7 star sweeps): the 30 middle steps 127…156 of the base are uncovered; 87 s | pipe_B_2_5_2_L3_star_packed_eager |
| [−3, 3] | 46 498 200 | wave stopped at 59 574 survivors, then step model (49 316 variables, 276 232 equations) in **CP-SAT** | **INFEASIBLE** (presolve, 0 conflicts) | pipe_B_2_5_2_L3_star_stop60k_cpsat |
| [−3, 3] | the same reduced model | **HiGHS MILP** | **INFEASIBLE** | pipe_B_2_5_2_L3_star_stop60k_highs |
| [−3, 3] | the same reduced model | **LP relaxation** (HiGHS) | **INFEASIBLE**, exact integer Farkas certificate (§3) | compute/out/w3e1_lpcert_B_2_5_2_L3.json |
| [−3, 3], unrefined lattice 5⁻³Z[θ], unit steps (`--extk 0`) | 1 162 169 792 | wave | **INFEASIBLE** at sweep 200 (7 star sweeps): the same 30 base steps 127…156 uncovered and the same 8 668 placements left as in row 2; 6 392 s | pipe_B_2_5_2_L3_extk0_star |
| [−4, 4] | 1 737 932 854 | wave, bit-packed | **INFEASIBLE** at sweep 262 (10 star sweeps): a step of ∂T has no surviving placement (5 152 placements left); 8 166 s, 7.7 GB | pipe_B_2_5_2_L4_star_cpsat |
| [−5, 5] | 5.8·10¹⁰ (32 orientations) | — | **not run**: the bit arrays alone need about 27 GB | |

So F-314 ("no tiling of the 284 triangle inside the window [−3, 3]") is **confirmed** by a method
that shares nothing with a9_cbj: no search, no learned nogoods, no overflow caveat — every
placement of the universe is deleted for a local reason, until the base cannot be covered.
**Window [−4, 4]: also no tiling.** One run, one implementation (bit-packed wave, both rules); I have
no second method of my own for L = 4. It agrees with the search of F-411 (a9_cbj, "none" in
[−4, 4] and [−5, 5]), which is a different engine. Window 5 is out of reach for the array
representation in 10 GB; the asymmetric windows of F-411 ([−3, 4], [−6, 3]) are not implemented
(the code assumes a symmetric window; [−3, 4] is contained in [−4, 4]).

What the window-3 answer depends on, exactly:
1. F-310 steps 1–3 (levels; the 16 orientations) — refereed in F-440.
2. F-400 steps 2, 5, 8, 9 (segment lemma, cover rule, star rule, greatest fixpoint) — mine, unrefereed.
3. The correctness of `w3e1_wave.py`. Evidence: §4. There is no independent checker of the wave's
   deletions.
4. Not on F-311 and not on the shortened lattice: the `--extk 0` row uses the lattice 5⁻³Z[θ] of
   F-310 with unit steps at all levels and ends in the same state.
5. Not on any solver (rows 1, 2); rows 3–5 replace the last 59 574 placements of the wave by
   CP-SAT / HiGHS / an LP certificate checked in integer arithmetic.
6. With Hypothesis H (I-310, open): 284 is not a tile count for this pair. Without H: nothing about N = 284.

## 3. LP relaxation and dual certificate

`python3 compute/w3e1_lpcert.py B 2 5 2 3 --star 1 --stop-below 60000 --out compute/out/w3e1_lpcert_B_2_5_2_L3.json`

- The LP relaxation of the step model on the reduced universe (x ≥ 0; equations (B), (E)) is
  **infeasible** for 284 and for 104; feasible with an integral optimum for the tiled case 44.
- Phase 1 (slack on the boundary rows only) has optimum 384 for 284 and 88 for 104 — the number of
  steps of ∂T: no fractional solution covers any part of the boundary.
- Certificate: integers y_K, one per step, such that every placement of the reduced universe has
  (Σ y over its steps on ∂T) + (Σ ± y over its other steps, + if the tile lies left of the step)
  ≤ 0, while Σ_{K ⊂ ∂T} y_K = 384 > 0. Checked in exact integer arithmetic by the script.
  284: 18 468 non-zero weights (all 384 boundary steps with weight 1; 18 084 interior steps,
  |y| ≤ 24 333); 104: 2 755 non-zero weights.
- Structure: none that I could read (D-401). The certificate is relative to the 49 316 survivors,
  so it certifies stage 2, not the wave. An LP on the whole universe (46.5 million columns) was
  not attempted; it would need column generation (D-401, I-400).

## 4. Tests of the engine

1. **Known tilings survive the wave.** `python3 compute/w3e1_survivor_check.py --maxgrid 6000000 <files>`
   → compute/out/w3e1_survivor_check.txt: for 35 tilings on disk (rows W and B; tiles (2,3,4) ×21,
   (6,5,9) ×6, (3,8,9) ×3, (10,21,25) ×3, (15,16,25), (21,40,49); N = 44 … 801; windows 2 to 5)
   every tile is among the survivors of the wave of its least window. 0 failures; 5 files skipped
   as too large for that script, 2 are another tile type. For 639 the same test is in the
   pipeline run: both known tilings, 639 of 639 tiles each, survive among 7 668 366 of
   114 059 352 placements (6.7 %). An over-deleting rule would have to miss all of these.
2. **Counts.** 196 and 252 for N = 44 (§1).
3. **Three implementations of the cover rule** (Python dictionaries `IvEngine.propagate`; numpy
   dense; numpy bit-packed) give identical survivor numbers (44: 144; 99: 4 258; 104: 8 416; 92: refuted); dense and
   packed agree on 284 at every logged sweep (e.g. 2 672 080 after sweep 70, 73 436 after 173).
4. **Refined versus unrefined lattice** (`--extk 1` / `0`): same survivors (98, 128, 2 638) and same
   verdicts for 44 (L = 3, 4), 99, 92, 104.
5. **Comparison with the exhaustive search table** compute/out/w2a3_thwb_table.tsv (a9_cbj, F-320):
   `python3 compute/w3e1_scan.py 4 300 3000000 --time 120` → compute/out/w3e1_scan_k4_N300.tsv, all
   row-W/B instances with k ≤ 4, N ≤ 300 in the minimal window. Of the 34 instances, 29 have an answer in both
   tables: **29 agree, 0 disagree** — 20 NONE (two of them, B (3,4,2) N = 156 and B (1,4,2) N = 188,
   run separately through the pipeline because of their size) and 9 FOUND. Three more are FOUND and
   verified here but absent from the table (W (1,2,4) N = 112, W (1,2,5) N = 175, B (1,2,4) N = 176).
   **Every NONE was decided by the wave alone**; no instance needed a solver to be refuted (the
   evidence for I-400). In this range NONE coincides with j·min(m, k − m) < k. Two tiled instances, B (1,3,3) N = 234 and B (1,2,5) N = 275, were left UNDECIDED by
   CP-SAT within 120 s in the scan (86 226 and 37 466 survivors); with the clause encoding of §7
   (`w3e1_pipeline.py B 1 3 3 3 --star 1 --raw 1`, `… B 1 2 5 3 …`) both are FOUND and verified
   (42 s and 10 s of solver time). So all 34 instances are decided: 20 NONE, 14 FOUND.
6. **Corner depths** (least r with the corner in k⁻ʳZ[θ]; F-400 step 3 says r ≤ L − 1): the bound holds
   in all 35 tilings of item 1 and is attained in 33 of them, e.g. 207 (L = 3): {0: 164, 1: 313, 2: 144};
   414 (row W, L = 2): {0: 1135, 1: 107}; 99 in window 4: {0: 133, 1: 124, 2: 28, 3: 12}. So the
   lattice 5⁻²Z[θ] for 284 cannot be shortened further by this argument.

## 5. The two open instances of the brief (minimal windows)

| instance | tile | N | universe | wave | result |
|---|---|---|---|---|---|
| B (3,5,2) (250,250,396) | (15,16,25) | 264 | 48 970 916 | 123 sweeps (2 star): the 34 middle steps 181…214 of the base uncovered; 55 s | **INFEASIBLE in [−3, 3]** |
| W (3,5,3) (240,369,375) | (15,16,25) | 369 | 1 438 939 | 318 sweeps (11 star): a boundary step uncovered; 10 s | **INFEASIBLE in the minimal window** |

Single runs each (tags pipe_B_3_5_2_L3_star, pipe_W_3_5_3_L2_x1_s1_cpsat); no second method.

## 6. Commands

```
python3 compute/w3e1_geom.py                                   # placement counts (F-400 table)
python3 compute/w3e1_pipeline.py B 1 2 2 3 --star 1 --solver count        # 44: 196  (L = 4, 5: 252)
python3 compute/w3e1_pipeline.py B 1 2 3 3 --star 1                       # 99   (--extk 0 --solver highs: MILP)
python3 compute/w3e1_pipeline.py B 2 3 3 3 --star 1                       # 207
python3 compute/w3e1_pipeline.py W 2 5 3 2 --star 1                       # 414
python3 compute/w3e1_pipeline.py B 2 3 2 3 --star 1                       # 92
python3 compute/w3e1_pipeline.py B 1 3 2 3 --star 1                       # 104  (--star 0 --solver cpsat|highs|lp)
python3 compute/w3e1_pipeline.py B 2 5 3 3 --star 1 --eager 1 --threads 2 --workers 2 --time 3600 --maxpl 400000 \
        --check-tilings compute/out/w2a2_tilings/w2a2_fourpatch_B_m2_k5_j3_t1_u1_N639.json compute/out/w2a1_witness/w2a1_tiling_639_T_2_5_M3.json   # 639: wave + survivor test (stage 2 stalled, stopped)
@@639CMD@@
python3 compute/w3e1_pipeline.py B 2 5 2 3 --star 1 --packed 0 --threads 4          # 284, dense
python3 compute/w3e1_pipeline.py B 2 5 2 3 --star 1 --eager 1 --threads 2           # 284, packed
python3 compute/w3e1_pipeline.py B 2 5 2 3 --star 1 --stop-below 60000 --solver cpsat   # and --solver highs
python3 compute/w3e1_lpcert.py   B 2 5 2 3 --star 1 --stop-below 60000 --out compute/out/w3e1_lpcert_B_2_5_2_L3.json
python3 compute/w3e1_pipeline.py B 2 5 2 3 --extk 0 --star 1 --eager 1 --threads 2  # 284, unrefined lattice
python3 compute/w3e1_pipeline.py B 2 5 2 4 --star 1 --eager 1 --threads 3           # 284, window 4
python3 compute/w3e1_pipeline.py B 3 5 2 3 --star 1 --eager 1 --threads 2           # 264
python3 compute/w3e1_pipeline.py W 3 5 3 2 --star 1                                 # 369
```
(Python must be started without `-I`, for ortools and scipy.)

## 7. A remark on the solver side (what made stage 2 slow, and the fix)

The step model has, per interior step, the equation Σ(left covers) = Σ(right covers) with
at-most-one on each side. Given to CP-SAT as a linear equation, a model with 86 226 variables
(N = 234) is not solved in 150 s, with or without presolve (≤ 61 conflicts: the time goes into
presolve and the linear propagators). The same constraint as clauses — "x ⇒ one of the covers on
the other side", for every x on either side — with presolve, LP and symmetry detection switched
off is solved in 37–47 s (14–73 conflicts). Option `--raw 1` of `w3e1_pipeline.py`, default in
`w3e1_commit.py`. The negative results above do not use it (they come from the wave, or from the
linear encoding in CP-SAT and HiGHS).

## Unsure

- The whole negative side rests on F-400 steps 2, 5, 8, 9 (unrefereed) and on one code base for the
  star rule; the tests of §4 are strong against over-deletion on tiled instances but they are tests.
- The step numbers "uncovered" in the tables are those at the moment the wave stopped; they depend
  on the schedule and are not canonical.
- @@UNSURE@@
