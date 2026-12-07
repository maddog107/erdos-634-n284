---
id: F-442
title: Referee report on F-314 — "no tiling of (250,250,284) by (10,21,25) with all edge levels in [−3, 3]": the restriction of the placement table is sound and NONE_MODULO_OVERFLOW means exactly that statement; reproduced, also with another value order and a perturbed sweep; the engine's window answers agree with my independent slow enumeration on the small cases (11: none, 44: 196 tilings, 104: none); for 284 itself I have no independent exhaustion and there is no certificate, but the exact-cover propagation of track E1 (different method, unrefereed) reports the same answer
status: computed
evidence: code read: compute/w2a2_minheight.py, compute/a9_driver.py, compute/a9_cbj.c (all); re-runs compute/w3e5_rerun.py → compute/out/w3e5_rerun_284.jsonl; independent search compute/w3e5_slow.py, compute/w3e5_slow.c (own code, no learning, no pruning); level check of the saved in-window tilings compute/w3e5_levels.py → compute/out/w3e5_levels.txt
tags: [referee, search, levels, minimal-window, row-b, n-284, restricted-search, soundness]
related: [F-314, F-310, F-311, F-440, F-441, F-190, F-360, F-361, F-330, F-400, F-411, F-321, I-310, D-331, F-443]
---

## Verdicts

| claim of F-314 | verdict |
|---|---|
| the direction table is exactly the 14 directions ±ρ^p, \|p\| ≤ 3 | confirmed (re-derived; asserted again in my driver by set equality) |
| §3 steps 1–4: the restricted search is sound; NONE_MODULO_OVERFLOW = "no tiling with all edge levels in the window" | confirmed (code read line by line; argument below) |
| the 284 runs (rule 2, sweep norm0, prune 1 and 2): none | confirmed as a computation: reproduced, identical node count |
| "terminates in one ordering only" | confirmed-with-corrections: it also terminates with the other value order and with a perturbed sweep; the description of the sweep is wrong (it is the inward normal of the **base**, not of a leg) |
| small-case table (11 none, 44 found, 99 found, 104 none, 92 none, 207 found) | confirmed for 11, 44, 104 by an independent enumeration; 99 and 207 by level check of the saved tilings; **92 not confirmed** (my slow search did not finish) |
| §3 step 5 (no certificate) | agreed; my attempt to produce one failed (below) |
| §4 (what it does and does not say) | confirmed; for the scope of "no additive invariant" see F-443 (weights used with a sign, i.e. LP-dual certificates, are not excluded; F-314 says "or an argument using non-negativity", which is right) |

No error found. The result may be used as "computed, one engine, uncertified".

## 1. Is restricting the placement table sound?

Read in `a9_cbj.c`: a tile is created by `make_tile`, which looks up the three edge directions
in the table and returns 0 if one is missing; the caller counts an overflow and skips the
candidate. The table of `w2a2_minheight.py` holds the directions at scale S = k^L = 125 that
are integral; the script asserts that there are 2(2L+1) = 14 of them and that ρ^(L+1) is not
integral at that scale. By F-310 step 1 every edge direction of a tile is ±ρ^p u₀, so "all three
directions in the table" is the same as "all three edge levels in [−L, L]". Hence:

1. Let 𝒲 be the set of tilings all of whose edges have level in [−L, L]. At a pinned convex
   corner every tiling contains one of at most six placements (F-360); a tiling in 𝒲 contains
   none of the skipped ones. So corner filling with the skipped candidates removed is complete
   for 𝒲, and a skipped candidate needs no reason: its exclusion is unconditional in 𝒲.
2. The angle rule, tight chains and integer alignment reject configurations that extend to no
   tiling at all (F-360, F-361); these rules do not consult the table for anything but
   placements (I checked: the angle rule uses its own list of fillable angles, built from the
   tile, not from the direction table).
3. Conflict sets: after the candidate loop the engine adds the owners of all pieces ending at
   the corner; these owners pin the corner and the direction of the piece, so the set of
   candidates, and which of them overflow, is a function of the conflict set. By induction every
   learned nogood is a set of placements contained in no tiling of 𝒲. Backjumping to the deepest
   member of the conflict set is then valid.
4. Status: `NONE_MODULO_OVERFLOW` is printed when the search space is exhausted and the overflow
   counter is positive; `NONE` when it is zero; a time or node limit prints `TIMEOUT`. So the
   status is not a weaker kind of "none": **it is a complete answer for 𝒲 and no answer outside
   𝒲.** F-314 says exactly this.

The level formalism is correct for every tiling (F-440), so 𝒲 is a well-defined class and the
window of the sides, [−3, 3] for row B, is the smallest window that can contain a tiling.

## 2. Re-runs (same engine, unmodified)

`python3 compute/w2a2_minheight.py B 2 5 2 3 --rule 2 --sweep norm0 --prune 1 --time 500`
→ NONE_MODULO_OVERFLOW, 3 129 231 nodes (the number in F-314), 90.7 s.

`compute/w3e5_rerun.py` builds the same instance (same assertions) but accepts any sweep vector
and rule code; output `compute/out/w3e5_rerun_284.jsonl`:

| run | result | nodes | seconds |
|---|---|---|---|
| rule 2, sweep vector (1, 10000) (upward from the base, ties broken differently) | **none** | 4 778 243 | 168 |
| rule 102 (the other value order), sweep norm0 | **none** | 2 949 829 | 92 |
| rule 2, sweep vector (10000, 1) (left to right) | timeout | 13 401 088 | 600 |
| rule 2, sweep norm1 (inward normal of a leg) | timeout | 9 584 640 | 600 |

On disk there are also two terminating runs of the Wave 2 engine w2b with the same table
(`compute/out/w2b_n284_level1.txt`: `--K 1`, sweep norm0, with and without generalised nogoods:
1 487 511 and 2 549 684 nodes, NONE_MODULO_OVERFLOW) and the larger windows of F-411. All of them
are the same code lineage and all sweep upward from the base.

Correction: in `a9_driver.py` the sweep `norm0` is the inward normal of side 0 = the edge
P0P1 = the base of length 284 (T = (0,0), (35500,0), (17750,10500) at scale 125). F-314 §2 calls
it "the inward normal of one leg". Sweeping upward from the base is plausible as the only
efficient order: by F-301 the base word is forced to (0,4,8) or (5,4,6).

## 3. Independent slow search on small cases

`compute/w3e5_slow.py` (and its C port `compute/w3e5_slow.c`; they agree on node counts) is my
own enumerator and shares nothing with a9: integer coordinates (X + Y√−D₀)/(2k)^L, the list of
admissible triangles is built from the 2(2L+1) unit vectors by the law of cosines, coverage is
tracked by angular bit masks at the known points, and the branching is "lowest-leftmost point
with an uncovered direction, every placement with a corner there covering it". No boundary
representation, no pruning rule, no learning, no backjumping.

    python3 -I compute/w3e5_slow.py B 1 2 1 3            → 0 tilings (117 nodes)
    python3 -I compute/w3e5_slow.py B 1 2 2 3 --emit F ; compute/w3e5_slow F
                                                        → 196 tilings (1 623 258 nodes)
    the same with L = 5 and L = 6                         → 252 tilings; level ranges −4…3: 28,
                                                           −3…3: 196, −3…4: 28
    python3 -I compute/w3e5_slow.py B 1 3 2 3 --emit F ; compute/w3e5_slow F
                                                        → 0 tilings, exhaustive (148 672 110 nodes)
    B 2 3 2 3 (N = 92)                                    → not finished in 1800 s: no result

Comparison: 252 is the number of tilings of (16,16,22) by (2,3,4) found in F-321 by a9's count
mode, and 196 / 252 / 252 are the numbers of the Wave 3 enumerator of track E2
(compute/out/w3e2_all_B_1_2_2_L{3,5,8}.txt.meta.json), written independently of mine. The
"none" of F-314 for (1,3,2), N = 104, where a9 needs 3 440 nodes, is confirmed by exhaustion
without any pruning. The in-window tilings saved by F-314 for 44, 99 and 207
(compute/out/w2a2_tilings/w2a2_window3_B_*.json) have all levels in [−3, 3] by my own level
computation (compute/out/w3e5_levels.txt).

So the window mechanism (table = window, completeness of the restricted candidate list) is
confirmed independently; what I did not confirm independently is the learned-nogood machinery
on the 284 instance itself.

**Evidence from another track, found on disk while writing this (not refereed by me).** The
run log of track E1, `compute/out/w3e1_runs.jsonl`, has for the window [−3, 3]:
(1,3,2) N = 104 INFEASIBLE (CP-SAT, HiGHS, an LP relaxation, and the "support wave"),
(2,3,2) N = 92 INFEASIBLE (support wave; CP-SAT), 44 with 196 solutions, 99 and 207 FOUND, and
**(2,5,2) N = 284: INFEASIBLE, "proved by support wave (stage 1)"** (tag
pipe_B_2_5_2_L3_star_cpsat, 388 s). That pipeline is an exact-cover model on the lattice Λ′ with
its own geometry code and a propagation argument (F-400, status proved-unrefereed; its results
file was not yet written); it shares no code with a9_cbj. If F-400's soundness proof of the star
rule is refereed, F-314 has an independent confirmation, and the line for 92, which my slow
search could not finish, has one too.

## 4. What I could not do

- **No independent exhaustion of 284 by me.** The slow search is hopeless at N = 284 (it needs
  1.5·10⁸ nodes at N = 104). I did not read the code of track E1.
- **No certificate.** I made a copy of the engine in which an overflow candidate gets its own
  record type in certificate mode (`compute/w3e5_cbj.c`, one changed block; driver
  `compute/w3e5_wincert.py`). Certificate mode switches off tight chains and alignment, and the
  284 run was INCOMPLETE after 400 s with a 2.6 GB file, which I deleted. No checker for the new
  record type was written, and the modified engine was only smoke-tested (on the 44 instance,
  where a tiling exists). These two files prove nothing and should not be used. A certificate
  for the window result needs the pruning rules inside the certificate format, i.e. the work
  of track E4.
- The false-"none" battery of §3 step 6 was not re-run.
- Windows [−3, 4], [−4, 3], [−4, 4] (F-411) were not refereed.

## 5. Remarks for the users of this result

- Exact-cover / SAT models for the window [−3, 3] can use the smaller lattice
  Λ′ = u₀ρ⁻²𝔎̄⁻⁴ (F-440): about 284 · 21 · 625 ≈ 3.7·10⁶ points instead of 9·10⁷, and 16 triangle
  shapes. Every shape must be allowed at every point (tilings in the window are in general not
  anchored).
- An LP-dual certificate for the window is not excluded by F-345 (F-443).
