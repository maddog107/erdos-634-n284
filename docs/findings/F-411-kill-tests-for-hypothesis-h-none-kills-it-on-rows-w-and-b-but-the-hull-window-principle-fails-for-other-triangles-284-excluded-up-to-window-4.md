---
id: F-411
title: Kill tests for Hypothesis H — all 21 tiled row-W / row-B instances on disk (N = 28 … 1071, including (m,k) = (3,5), (3,7), (3,8) with 2m > k or j < k) have a tiling inside the exact window of their sides, so H survives; but "a tiled triangle has a tiling inside the window of its side levels" is false for other shapes: (24,24,42) and (36,36,63) by (2,3,4) need one more level, the θ-row three more. For 284 the window search gives "none" in [−5,5], [−6,3], [−3,6], i.e. for every window with at most three extra levels. New: the open instances 369 = W(3,5,3) and 264 = B(3,5,2) have no in-window tiling either
status: computed
evidence: compute/w3e2_killscan.py → compute/out/w3e2_killscan.tsv, .txt, tilings compute/out/w3e2_tilings/; compute/w3e2_othertri.py → compute/out/w3e2_othertri.tsv, cross-checked by compute/w3e2_crosscheck.py → compute/out/w3e2_crosscheck_othertri.txt; compute/w3e2_window.py B 2 5 2 LO HI → compute/out/w3e2_284_window_*.json; compute/w3e2_window.py W 3 5 3 … and B 3 5 2 … → compute/out/w3e2_W_3_5_3_window*, w3e2_B_3_5_2_window*. Engines: a9_cbj (unmodified, F-190) for searches, w3e2_enum (plain corner filling, no learning) for the cross-check
tags: [hypothesis-h, kill-test, minimal-window, row-w, row-b, alpha-row, theta-row, n-284, n-369, n-264, window-search]
related: [I-310, I-300, F-314, F-442, F-300, F-312, F-320, F-322, F-410, F-412, D-410, I-411]
---

Levels as in F-310. The tool `compute/w3e2_window.py ROW m k j LO HI` searches (or enumerates) the
tilings with every edge level in an **arbitrary** window [LO, HI]: it takes the instance of
a9_driver with the direction table of levels −L…L, L = max(|LO|, |HI|), and replaces by −1 every
rotation-table entry that points to a level outside [LO, HI]; both engines skip a placement as
soon as one of the two rotations it needs is −1, so no placed tile has an edge outside the
window and no tile inside it is lost. (w2a2_minheight.py could only do symmetric windows, so for
row W it tested [−4, 4] instead of the window 0…4.) Status NONE_MODULO_OVERFLOW = no tiling in
the window. With the driver's placement the sides are at 0, −3, +3 (row B) and 0, −3, −4 (row W).
Check of the tool against the complete lists of F-410 (`--mode enum`): W(1,2,3) in [−4, 0]: 24 568
tilings, in [−5, 0]: 44 804 = 24 568 + 20 236; B(1,2,2) in [−3, 3]: 196, in [−4, 3]: 224 = 196 + 28 —
the numbers obtained by classifying the unrestricted lists by level range.

## 1. Kill test (a): the 2m > k witnesses

The witnesses 656 = W(3,5,4) and 1056 = B(3,5,4) of F-300 (compute/out/w2a1_witness/) have level
ranges exactly equal to the window of their sides (W: 5 levels, B: −3…3); also 801 = W(3,7,3),
414 = W(2,5,3), 639 = B(2,5,3). No kill. (ext/w2a1-bonfioli-v3-witnesses/ named in the brief does
not exist in this workspace; I used the converted files.)

## 2. Kill test (b): every tiled row-W / row-B instance on disk

`python3 compute/w3e2_killscan.py --time 40`: instances = FOUND rows of w2a3_thwb_table.tsv plus
every tiling file under compute/out whose triangle is a row-W or row-B triangle (21 instances).
For each: exact-window search (7 orderings, 40 s each); a tiling found is saved, verified with
a9_verify.py, and its levels recomputed independently (w3e2_lib). If no ordering finishes, the
tilings on disk are classified.

| row (m,k,j) | N | result | | row (m,k,j) | N | result |
|---|---|---|---|---|---|---|
| W(1,2,2) | 28 | found in window | | W(1,3,4) | 272 | found (file on disk was outside by 2 and 2) |
| B(1,2,2) | 44 | found | | B(1,2,5) | 275 | found |
| W(1,2,3) | 63 | found | | W(2,5,3) | 414 | found (652 181 nodes) |
| B(1,2,3) | 99 | found | | B(2,5,3) | 639 | search timed out; 2 in-window tilings on disk |
| W(1,2,4) | 112 | found | | W(3,5,4) | 656 | found (361 441 nodes) |
| W(2,3,3) | 126 | found | | W(2,5,4) | 736 | found (2 254 861 nodes) |
| W(1,3,3) | 153 | found | | W(3,7,3) | 801 | found |
| W(1,2,5) | 175 | found | | B(3,5,4) | 1056 | timed out; in-window tiling on disk |
| B(1,2,4) | 176 | found | | W(3,8,3) | 1071 | timed out; in-window tiling on disk |
| B(2,3,3) | 207 | found | | | | |
| W(2,3,4) | 224 | found | | | | |
| B(1,3,3) | 234 | found | | | | |

**21 instances, 21 with an in-window tiling, no kill.** 14 of the tilings on disk for these
instances leave the window (by up to 2 levels on a side); each of these triangles also has an
in-window tiling.

How much this is worth: little. Every tiled instance known is tiled by a classical
construction (j ≥ k) or by the four-patch / P2 family, and those are in the window by
construction. H can only be killed by a tiled instance of a new kind, and none is known. The
test that could have hurt, the 2m > k witnesses outside the four-patch family (I-310's own test),
did not.

## 3. The same statement for other shapes is false

`python3 compute/w3e2_othertri.py --time 15 --maxn 200`: every tiled non-similar triangle of
a9_table.tsv with a tile (mk, k² − m², k²), N ≤ 200. For each, the minimal extensions (u, v) such
that a tiling exists with levels in [s_min − u, s_max + v] (s_min, s_max the least and greatest
side level).

| shape (angles) | N (tile (2,3,4) unless said) | side levels | hull width | minimal (u, v) |
|---|---|---|---|---|
| W (2α, β, α+β) | 28, 63, 112, 175; 126 with (6,5,9) | 0, 3, 4 (up to shift/sign) | 4 | (0, 0) |
| B (β, β, 3α) | 44, 99, 176 | −3, 0, 3 | 6 | (0, 0) |
| P (2α, α, 2β) | 77 | 0, 2, 6 | 6 | (0, 0) |
| **α-row (α, α, α+2β)** | **84, 189** | −2, 0, 2 | 4 | **(0, 1) and (1, 0); (0, 0) is NONE** |
| θ (α+β, α+β, α) | 48, 75, 108, 147, 192 | 0, 1, 2 | 2 | (0,3), (1,2), (2,1), (3,0); everything smaller NONE |

The θ-row is no surprise (no tile fits in a window of width 2; width 3 or 4 gives NONE as well).
**The α-row is a counterexample to the hull-window principle with room to spare**: the
triangle (24, 24, 42) is tiled by 84 copies of (2,3,4), its window [−2, 2] contains the four
classes D_(−1), D_0, M_0, M_1 — the same configuration of four classes (two strata in the sense of
F-412) that suffices for row W — and it has **no** tiling in that window. Cross-check with the
plain enumerator (no backjumping, no learned nogoods), `compute/w3e2_crosscheck.py`:

| triangle | window | tilings (prune on / off) | nodes |
|---|---|---|---|
| (24,24,42), N = 84 | [−2, 2] | **0 / 0** | 516 262 / 1 547 628 |
| (24,24,42) | [−2, 3] | 2 017 860 / 2 017 860 | 4.5·10⁷ / 6.1·10⁷ |
| (12,24,24), N = 48 | [−4, 1] | 620 / 620 | |
| (12,24,24) | [−4, 2] | 1240 / 1240 | |
| (12,24,24) | [−7, 5] | 2152 (prune off: time limit) | 2.4·10⁷ |

Why the α-row needs the extra level: (24, 24, 42) = two tile-similar triangles of scale 6 with
their b-sides on the base + the θ-triangle (12, 12, 6) between them, and the θ-piece has sides
at levels −1, 0, 1 and needs width 5. The NONE in [−2, 2] says there is no other way.

Consequence for H: it is not an instance of a general law "tilings can be pushed into the
hull of the side levels". If it is true for rows W and B, the reason is specific to these
shapes. Minimal window width observed: tile-similar 3, W 4, α 5, θ 5, P 6, B 6.

## 4. 284 in larger windows

`python3 compute/w3e2_window.py B 2 5 2 LO HI --time … --rule 2 --sweep norm0 --prune 1` (the
ordering that terminated in F-314; nogood learning on; one core):

| window | result | nodes | seconds | file |
|---|---|---|---|---|
| [−3, 3] | none (F-314) | 3 129 231 | 83 | compute/out/w2a2_minheight_284.jsonl |
| [−3, 4] | **none** | 5 718 297 | 219 | compute/out/w3e2_284_window_m3_p4.json |
| [−4, 3] | none, by the reflection of T (levels p ↦ −p) | | | |
| [−4, 4] | **none** | 9 120 836 | 469 | compute/out/w3e2_284_window_m4_p4.json |
| [−5, 5] | **none** | 16 477 021 | 1160 | compute/out/w3e2_284_window_m5_p5.json |
| [−6, 3] | **none** | 10 852 448 | 548 | compute/out/w3e2_284_window_m6_p3.json |
| [−3, 6] | none, by the reflection of T | | | |

So a tiling of (250, 250, 284) by (10, 21, 25), if there is one, has an edge at level ≥ 6 or ≤ −6
(11 levels are not enough; the sides use 7).
Same caveats as F-314 §3: one search ordering, soundness of learned nogoods under a restricted
table is argued there but not certified, no certificate file. F-314 reported a timeout for
[−4, 4] at 300 s; the same run finishes at 469 s. The referee of F-314 (F-442) confirmed that the
masking of the table is sound and that NONE_MODULO_OVERFLOW is a complete answer for the window,
and reproduced [−3, 3]; the larger windows of this table were not refereed. These results are
superseded by any certified exact-cover result of the agents 400–409.

**Consequence.** Every window [−3 − u, 3 + v] with u + v ≤ 3 is contained in one of [−5, 5], [−6, 3],
[−3, 6]. So 284 is excluded not only under H but under the weaker hypothesis H₃ of I-411 ("a
tiled triangle has a tiling with at most three levels beyond those of its sides in total"),
which is the weakest statement of this kind consistent with section 3 (the θ-row needs
three). All of this is uncertified search output of one engine.

## 5. Two more open instances have no in-window tiling: 369 (bottom rung of row W) and 264 (thick range of row B)

Both are "UNDECIDED" in compute/out/w2a3_thwb_table.tsv and are kill tests 2 and 3 of I-300.

| instance | window | engine / ordering | result | nodes | seconds |
|---|---|---|---|---|---|
| W(3,5,3), N = 369, (369, 240, 375) by (15,16,25) | [−4, 0] = window of the sides | a9_cbj, rule 2, sweep long_rev, prune 2 | **none** | 73 144 | 1.9 |
| | [−4, 0] | the same with nogood learning off (`--learn 0`) | **none** | 4 398 264 | 85 |
| | [−4, 0] | w3e2_enum (plain corner filling, no backjumping, no learning), count mode | **0 tilings** | 20 292 789 | 108 |
| | [−4, 0] | a9_cbj, rule 2 norm0; rule 1 long | time limit 300 s | | |
| | [−5, 0] | a9_cbj, rule 2, long_rev | **none** | 362 900 | 17 |
| | [−6, 0] | a9_cbj, rule 2, long_rev | **none** | 2 060 935 | 134 |
| | [−4, 1], [−5, 1] | a9_cbj, rule 2, long_rev | time limit 300 s each | | |
| B(3,5,2), N = 264, (250, 250, 396) by (15,16,25) | [−3, 3] = window of the sides | a9_cbj, rule 2, long_rev, prune 2 | **none** | 2 251 125 | 216 |
| | [−3, 3] | a9_cbj, rule 2, long, prune 2 | **none** | 2 706 939 | 256 |
| | [−3, 3] | a9_cbj, rule 2, norm0, prune 1 (800 s) and prune 2 (400 s) | time limit | | |

Files: compute/out/w3e2_W_3_5_3_window.jsonl, w3e2_W_3_5_3_window_enum.json,
w3e2_W_3_5_3_window_nolearn.json, w3e2_B_3_5_2_window.json, w3e2_B_3_5_2_window_more.jsonl,
w3e2_B_3_5_2_window_nolearn.json (runs that were still going when this was written are in these
files; a line with TIMEOUT is no result).

What this means.
- **Under H, (240, 369, 375) is not tiled by 369 copies of (15,16,25) and (250, 250, 396) is not
  tiled by 264 copies.** The first would settle the smallest bottom-rung case of row W
  (I-300 leaves it open; P2 of F-300 does not apply because (j − 1)(k − m) = 4 < k), the second
  the smallest "thick" case of row B. 369 and 264 as numbers are not affected (264 is a tile
  count through another triangle).
- These are now the sharpest kill tests of H: **a tiling of either triangle, found by any
  method, refutes H**. For 369, one and two levels below the window ([−5, 0], [−6, 0]) there is
  none either; one level above ([−4, 1]) is undecided (time limit).
- The in-window problem is decidable in seconds to minutes where the unrestricted search
  stalls (max depth 321 of 369 and 235 of 264 in F-322). This is the practical content of
  the two-strata / four-strata structure (F-412 step 7b).

Other open instances, same tool, exact window, rule 2, sweep long_rev, prune 2, 240 s each
(compute/out/w3e2_open_instances_window.jsonl, w3e2_open_instances_window_b.jsonl): **no result**
(time limit) for W(4,7,3) N = 738, B(3,4,3) N = 351, B(5,6,2) N = 332, B(1,4,3) N = 423,
B(3,7,2) N = 552, W(5,8,3) N = 927. So the in-window question
is settled for 284, 264, 369 only.

## Unsure

- All "none" results for 284 rest on one engine and one ordering; 264: one engine, two
  orderings, and the run without nogood learning did not finish in 700 s (no confirmation); 369 in its exact window: three runs, two engines of the same lineage, with and
  without learning.
- Section 3 covers one tile, (2,3,4), except one row-W case; whether the α-row needs exactly one
  extra level for other tiles was not tested.
