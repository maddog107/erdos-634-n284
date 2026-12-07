---
id: F-540
title: Referee report on F-523. The case-bound checker w3x4_certcheck.py is sound. Its theorem ("exit 0 ⇒ no admissible tiling of T0 contains F") is confirmed, the proof was re-derived, the diff against w3e4_certcheck.py is exactly the four changes C1–C4 claimed, an independent re-implementation accepts the same 391 certificates of 284, and no forgery was accepted (about 1,850 submissions: 94 transplants onto cases containing verified tilings, 18 hand-made files, 1,260 single-record attacks, 480 cross-instance re-anchorings). Remarks, no corrections to the theorem
status: proved-unrefereed
evidence: line-by-line diff (compute/w3e4_certcheck.py vs compute/w3x4_certcheck.py); proof re-derived below; independent checker compute/w3r4_icheck.py (no workspace import) → compute/out/w3r4_icheck_B_2_5_2_norm0.tsv; provided checker re-run compute/w3r4_rerun.py → compute/out/w3r4_rerun_B_2_5_2_norm0.tsv; forgeries compute/w3r4_forge.py → compute/out/w3r4_forge_A.log, w3r4_forge_B.log, w3r4_forge_C.log, files under compute/out/w3r4_forged/; cross-instance test compute/w3r4_cross.py → compute/out/w3r4_cross.txt
tags: [referee, certificate, checker, soundness, forgery, case-split, n-284]
related: [F-523, F-430, F-510, F-520, F-521, F-541]
---

# Verdicts

| claim of F-523 | verdict |
|---|---|
| §1 Theorem (case-bound soundness): exit 0 with `--case` ⇒ t, T are triangles, T0 ≅ T, every tile of F ≅ t, the breakpoints are as stated, and **no admissible tiling of T0 contains every tile of F** | **confirmed** (proof re-derived, §2 below) |
| §1 Without `--case` the program behaves as `w3e4_certcheck.py` | **confirmed** by reading the diff (the only behavioural difference: a `W` reason is rejected with another message; w3e4 rejects it as "unknown reason"). I did not re-run F-523's Part A. |
| §2 "the four changes C1–C4, nothing else changed" with the line numbers given | **confirmed** (`diff`: docstring, `read_case`, the frame checks at l. 219–222, `F_ids`/`W_segs`/`on_closed_side` l. 333–361, reason `W` l. 462–469, `S` refused l. 471, FINAL l. 487–490, the `--case` option and the output line; nothing else) |
| §3 proof | **confirmed** |
| §4 forgery tests | not re-run; replaced by my own suite (§4 below), 0 false acceptances |
| §5 use in F-521 | see F-541 (confirmed for 284) |

Status of this file: proved-unrefereed (a referee report is itself unrefereed). The soundness argument is re-derived by me from the program text; the
counts in §3–§4 are computed (scripts and outputs above).

# 1. What I read, line by line

`diff compute/w3e4_certcheck.py compute/w3x4_certcheck.py` and the full text of both. Points
checked specifically (the brief's questions):

1. **How fixed tiles enter.** `F_ids = frozenset(intern(t) for t in case["fixed"])` (l. 336):
   each fixed tile goes through the same `intern` as a listed tile, i.e. check [L] (non-degenerate,
   squared sides = (U·a)², (U·b)², (U·c)²). Duplicates are rejected (l. 337). **They are not
   checked to lie in T0, nor to be pairwise interior-disjoint.** This does not affect soundness:
   if F is not contained in any tiling, "no admissible tiling contains F" is true. It does mean
   that a VALID line never certifies that its case is *non-vacuous*; that question is decided
   outside the checker (`w3x4_cover.py` `vacuous()`, and my `w3r4_account.py`, which finds **0**
   vacuous or self-inconsistent cases among all 10,582 configurations of 284; F-541).
2. **Can a record use a fixed tile as if it were present?** No. `F_ids` is used in exactly one
   place, the FINAL test `sets[final] <= F_ids` (l. 490). Cones (l. 414–417), `O` reasons
   (`listed[val]`, l. 456) and `N` reasons (`S_ids`, l. 460) use only the tiles listed **in the
   record itself**. So a fixed tile that is not actually forced can only make the conclusion
   weaker (it is an extra hypothesis of the case), never stronger. Tests B5, B9 and Part A (§4)
   exercise this.
3. **Binding to the case.** The case file's TILE and TRI must equal `--tile`/`--tri` *in order*,
   its D and S equal the recomputed D and the header S, its T0 equals the six header integers
   (l. 219–222). The VALID line prints the instance, the case NAME, |F|, the size of the final
   set, the words of the prescribed sides, the SHA-256 of the case file's raw bytes and the
   SHA-256 of the certificate text. Binding "VALID line ↔ configuration of F-520" is *not* done
   by the checker: `w3x4_cover.py` matches the case SHA against the generator's text, and my
   independent accounting matches the case file's integer tile set against an independent
   construction (F-541).
4. **Reason `W s`** (l. 462–469): s must be a listed side (`val in W_segs`; with no listed side
   `W_segs` is empty, so a nogood file can never use `W`); the candidate must have an edge with
   both ends on the closed side s (`on_closed_side`: collinear and between the endpoints, exact)
   that is not one of the prescribed segments (stored as sorted endpoint pairs, exact).
5. **Reason `S`** refused whenever `--case` is given (l. 471), including nogood files.
6. **Breakpoints** (l. 338–347): first = T0[s], last = T0[s+1], all collinear with the side,
   strictly increasing along it. Segment lengths are not checked to be tile sides; a partition
   with a non-tile segment admits no admissible tiling, so this is harmless.

# 2. Soundness, re-derived

Fix an accepted run with a case. By the unchanged checks of F-430 (H1–H9, refereed in F-510
with corrections C1–C4 that do not touch the theorem) t, T are triangles, T0 ≅ T, every listed
triangle and (by item 1) every fixed tile is ≅ t. Let W = {(s, P_0 … P_nb)} be the listed sides.
Call a tiling 𝒯 of T0 by t *admissible* if for every listed side s, every edge of a tile of 𝒯
with both ends on the closed side s is one of the segments P_iP_{i+1} (this one inclusion is all
that is used; F-523's "exactly" is stronger and also true for the tilings of F-520's cases).
Claim: the set 𝒮 of every verified record lies in no admissible tiling. Induction over records.

*Corner record.* Let 𝒯 be admissible with 𝒮 ⊆ 𝒯. I re-derived Lemma 1′: by (iii) the
directions just counterclockwise of e at p point into T0; finitely many closed cones at p of
members of 𝒯 cover them, so one tile Z has a cone containing [e, e+ε]. The cone of X (R1) ends
at e and has positive angle, so directions just clockwise of e are interior to it; cones of
distinct members of 𝒯 ∪ {E} have disjoint interiors (their members have disjoint interiors and
lie in T0 resp. outside it), so Z ≠ X and Z's cone starts exactly at e. If p were inside an
edge of Z, Z's cone would be [e, e+π] and would contain directions just counterclockwise of r
(0 < ∠(e→r) < π by P2), which are interior to Y's cone; Y ≠ Z because Y's cone starts at r ≠ e.
So p is a vertex of Z and an edge of Z leaves p along e with Z on its left: Z is one of the six
triangles (angle α, β or γ at p, either adjacent side along e). Each reason excludes Z:
`T` (Z ⊄ T0), `O d` (Z ≠ X_d ∈ 𝒮 ⊆ 𝒯 and interiors meet, by the separating-axis criterion),
`N g` (g's set is a case-nogood by induction and lies in 𝒮 ∪ {Z} ⊆ 𝒯), `W s` (Z ∈ 𝒯 has a tile
edge with both ends on the closed listed side s that is not a prescribed segment, so 𝒯 is not
admissible). `S` cannot occur. Contradiction.

*Angle record.* The F-430 proof (b), with F-510's added sentence C3, shows no *tiling*
contains 𝒮; a fortiori no admissible one. I re-derived it: the closure of the open wedge from e
to r is a union of whole cones of tiles of 𝒯 (the cones of X and Y do not meet the wedge; the
outside cone does not meet it by A2, which is exactly "the open outside arc and the open wedge
are disjoint": f ≠ e, ∠(e→f) ≥ ∠(e→r), ∠(f→l) ≤ ∠(f→e)), each of angle α, β, γ or π, so the
wedge angle lies in Σ, which A3 excludes.

*Final record.* Its set 𝒮_f ⊆ F is a case-nogood, so no admissible tiling contains F. ∎

*Remark.* For a nogood file (no listed side) every admissible tiling is a tiling, `W` cannot
occur and the conclusion is "no tiling of T0 contains F". The pipeline of F-521 uses exactly
this for its library (F-523 "Remark" is not relied on). Confirmed.

# 3. Computation

- **Provided checker, all 391 stored certificates of 284** (`compute/w3r4_rerun.py`, instance
  typed from the row-B formulas, 4 cores, 208 s wall): 391/391 VALID. Each output line is
  byte-identical to a VALID line logged for a certificate with the same SHA-256 in
  `w3x4_sweep_/w3x4_lib_/w3x4_regen_B_2_5_2_norm0.jsonl`. (Three library entries cite the line
  of a sibling run with the same nogood, not of the stored file; F-541 §3.)
- **Independent checker** `compute/w3r4_icheck.py` (written from F-430/F-523's statement and the
  record format only; no import from the workspace; builds the six candidates from the tile
  sides, enumerates Σ as integer triples with an exact direction match, stores only referenced
  records). On **all 391** certificates (311 direct, 80 nogood; the four largest have 317,625–
  657,649 records): **391/391 accepted**, same certificate SHA-256, same case SHA-256 and same
  record count as the provided checker; 953 CPU-seconds. The documented candidate labelling
  `(v, ch)` matched in every record (0 fall-backs).
- Same on the 104 benchmark (B(1,3,2), 9 stored certificates): 9/9 by both checkers.

# 4. Forgery attempts (all verdicts by both checkers; "P" = provided, "I" = independent)

**Part A — transplants onto cases that contain a verified tiling** (`w3r4_forge.py --parts A`).
For the verified tilings of 44 (B(1,2,2)), 99 (B(1,2,3)) and 207 (B(2,3,3)), each in both
placements: TRUE case = all base tiles of the tiling + its base partition; TRUE nogoods = corner
pair, first/last two and three base tiles. Mutants (one base tile flipped on its segment; two
adjacent base segments of different type swapped, F = the untouched base tiles; one base tile
dropped) were given to the engine `w3x4_cbj` with the 284 options. Each certificate was offered
against its mutant (control), the TRUE case, the TRUE nogoods containing its final set, and a
nogood file of its final set when that set lies in the tiling. Any acceptance there would be a
false refutation. Result (`compute/out/w3r4_forge_A.log`): 120 mutants, 72 self-inconsistent
(skipped), 48 engine runs (32 NONE, 14 FOUND, 2 TIMEOUT); certificate vs TRUE case **48/48
rejected** by both checkers; certificate vs nogood of its final set inside the tiling **14/14
rejected**; controls 32/32 accepted. The W-using certificates of swapped-partition mutants fail
exactly at a `W 0` claim against the true partition ("has no unprescribed edge on side 0").

**Part B — hand-made forgeries** (`compute/out/w3r4_forge_B.log`, base: the smallest stored
W-using certificate of 284, `case_acbabababaccccc_L10-5_RW`). Both checkers reject: `W 0` → `W 1`
(unlisted side); breakpoints reversed; a breakpoint repeated; fixed tiles mirrored; case T0
rotated; an `N` reason replaced by `S`; FINAL redirected to record 1; final record moved to the
front; the W-using certificate offered against a nogood file of its own final set. Accepted, and
correctly so: the control; the case with an extra fixed tile far outside T0 (weaker, true
statement); the case with its base partition mirrored and the certificate unchanged, and six
other 284 case files that contain the final set with another partition — by the theorem these
acceptances are true statements about those case files (the W reasons used are valid for them
too). This shows that a VALID line is tied to a case only through the case SHA-256, which is
how F-521 and my accounting use it.

**Part C — model attack on the true tile** (`compute/out/w3r4_forge_C.log`). Cases = the base
tiles of the 44, 99, 207 tilings with **all three** side partitions prescribed. At every inner
base breakpoint p, e = east, record set = {west neighbour} ⊆ F, each of the six candidates in
turn given `T`, `O 1`, `W 0`, `W 1` or `W 2` and the others `W 0`: 1,260 single-record
certificates, **0 accepted** by either checker (the tiling's own tile at p always survives).

**Cross-instance test** (`compute/w3r4_cross.py` → `compute/out/w3r4_cross.txt`). B(2,5,j)
for j = 3, 4, 5 (639, 1136, 1775) share the base corners of 284 = B(2,5,2) up to translation and
have verified tilings on disk (6 files, 12 placements). Each of the 80 nogood certificates was
re-anchored at P0 and at P1 of B_j (header rewritten, x shifted for P1) and checked for the
instance B_j; the accepted ones are corner-local lemmas that now say "no tiling of B_j contains
S". 13 of the 80 transfer (39 acceptances by both checkers); **none of the 39 sets is contained
in any verified tiling** (largest overlap |S| − 1, in 6 cases), so no contradiction with
soundness. The test is weak, because the verified tilings have other corner words.

# 5. Remarks (not corrections)

- R1. F-523 §1 lists "every tile of F is congruent to t" among the guarantees; it should add
  that F is **not** checked to lie in T0 or to be interior-disjoint, so an accepted case can be
  vacuous. F-523 §4 says so in words ("a case file with arbitrary, unforced F is harmless"); the
  vacuity question is answered outside the checker.
- R2. The checker accepts a certificate for every case file for which its W reasons happen to
  be valid (Part B). This is sound; it is why binding by case SHA-256 is essential.
- R3. The theorem trusts the Python interpreter and the reading of 538 lines; the independent
  re-implementation reduces but does not remove the common-mode risk: both rest on Lemma 1′, the
  separating-axis criterion and the angle rule, which I re-derived above.

Other agents' findings used: F-430, F-510 (base checker and its referee report), F-520, F-521,
F-523. I did not referee F-520's case split itself (another referee does).

# 6. Reproduction

```
diff compute/w3e4_certcheck.py compute/w3x4_certcheck.py
python3 -I compute/w3r4_rerun.py --inst B_2_5_2_norm0 --cpus 4,5,6,7        # provided checker on all 391
python3 -I compute/w3r4_icheck_run.py --inst B_2_5_2_norm0 --cpus 4,5,6,7    # independent checker on all 391
W3X4_WORK=<scratch> python3 compute/w3r4_forge.py --parts B --cpu 4           # then --parts A (--tl 20), --parts C
python3 -I compute/w3r4_cross.py --cpu 6
```
