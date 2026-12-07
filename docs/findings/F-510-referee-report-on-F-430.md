---
id: F-510
title: Referee report on F-430 — the soundness theorem of the instance-bound checker w3e4_certcheck.py is confirmed with corrections (proof re-derived; no forgery accepted in hand-made files, an exhaustive single-record model attack on 282 verified tilings, seven checker mutants and fault-injected engine runs); one check is redundant, one is never decisive for the census families, one sentence is missing in proof (b), and streamed certificates rest on the driver's log unless regenerated
status: proved-unrefereed
evidence: re-derivation below; code read line by line: compute/w3e4_certcheck.py (409 lines, sha256 cb2f10f0…6e65b01c, unchanged since 2026-12-04 02:34:58); own scripts compute/w3r2_attack.py → compute/out/w3r2_whitebox.log, w3r2_model.log, w3r2_mutants.log; compute/w3r2_forge.py → compute/out/w3r2_forge.log, compute/out/w3r2_forged/; compute/w3r2_faulty.py → compute/out/w3r2_faulty.jsonl; compute/w3r2_a2.py → compute/out/w3r2_a2.txt; compute/w3r2_regen.py → compute/out/w3r2_regen.jsonl; compute/w3r2_recheck.py → compute/out/w3r2_recheck.tsv
tags: [referee, certificate, checker, soundness, forgery, census, wave3]
related: [F-430, F-431, F-470, F-511, F-190, F-360, F-362, F-445]
---

## Verdicts

| claim of F-430 | verdict |
|---|---|
| Theorem, claims 1 and 2 (t, T are triangles; N = area ratio is the printed integer) | confirmed |
| Theorem, claim 3 (exit 0 ⇒ T has no tiling by t), proof §3 (a) corner record | confirmed-with-corrections (C1, C2 below) |
| proof §3 (b) angle record | confirmed-with-corrections (C3: one sentence to add) |
| proof §3 (c) and claim 4 (`--angles`) | confirmed |
| §2, the table of checks H1–X as a description of the program | confirmed-with-corrections (C1, C4: P1 is implied by R1 + P2) |
| §4 part 1, the 35 forged files | not re-run (its outputs are E4's files); replaced by my own 35 hand-made files, all rejected |
| §4 part 2, model attack | confirmed, and extended: exhaustive single-record attack on 282 tilings, 0 acceptances |
| §5, re-check of the 136 a9/w2a3/w2c3 certificates | not re-checked (not used by any census verdict); the 362 stored census certificates were re-checked instead (F-511) |
| Remark (4): the instance is bound only by the command line | confirmed; consequences for the census in W1 below |

**No forgery found.** Nothing I built — by hand, by a model of real tilings, or by corrupting the
engine — was accepted for an instance that has a tiling. Every record any of these tests offered
was rejected, and the rejections came from the check that the proof says must fire.

## 1. What I did, and how

- **Re-derived** by hand: the induction "every verified record
  lists a nogood"; Lemma 1′ of F-360 from the cone partition at p; the separating-axis criterion for
  two triangles (via the Minkowski difference, below); the encoding of Σ and of the wedge angle; the
  exactness of the candidate construction; the barycentric evaluation of the symmetries.
- **Read line by line**: `compute/w3e4_certcheck.py`, all 409 lines, against §2 of F-430. SHA-256
  of the file at the start and at the end of my work: `cb2f10f000b882d797a5cd83f853c688e9cafd7923f6943c6975ca326e65b01c`;
  mtime 2026-12-04 02:34:58, i.e. before the first census certificate (02:43), so every census
  certificate was checked by this text.
- **Computed** (scripts in `compute/`, all mine, prefix `w3r2_`; the checker was never modified —
  black-box tests call it as a process or call its `check()` on a byte stream; white-box tests
  extract its nested helpers with `ast` and run them unchanged): sections 3–4 below.
- **Only read**: F-360 §1 and §3 (Lemma 1′ and Lemma 2 as refereed there), F-362 §2 (rule 4a),
  F-445 (G2, symmetry of nogoods). I did not re-read F-190.

## 2. The proof, re-derived

Fix a run with exit status 0 and suppose T has a tiling. Since T0 (header) is congruent to T (H5),
T0 has a tiling. Call a finite set of triangles *tiling-consistent* if it is a subset of some tiling
of T0 by t. FINAL names a verified record whose set is empty, which is tiling-consistent. So some
verified record is tiling-consistent; let R be the **first** one (in file order) and 𝒯 a tiling
containing its set 𝒮. I derive a contradiction.

**Cones.** p ∈ T0 (R0). R1 gives a member X of 𝒮 ∪ {E} (E = outside of T0) whose cone at p ends at
e; so p lies on the boundary of a member of 𝒯 ∪ {E} and is not interior to any tile of 𝒯 (that
tile would overlap X, or, if X = E, p ∈ ∂T0). Hence the cones at p of the members of 𝒯 ∪ {E} that
contain p are closed arcs with pairwise disjoint interiors covering the circle. *(F-430 asserts the
partition without this sentence; see C2.)*

**P record.** Y from P2 has a cone starting at r with 0 < ∠(e→r) < π. Let Z be the member covering
the directions just counterclockwise of e. Z ≠ E: if E covered them, E's cone would start at e and
have angle ≥ π (π on a side, 2π − θ_T > π at a corner of T0), so it would contain r in its
interior, which is impossible because Y's cone starts at r (if Y = E, E's cone would start both at
e and at r ≠ e). So Z ∈ 𝒯, its cone starts at e, and its angle is not π (the same argument with Z
in place of E), so p is a vertex of Z and one edge of Z leaves p along e, Z on its left. Z is one of
the six candidates of P3: angle θ_v at p (three choices) and which adjacent side lies on e (two
choices, the mirror images). Its reason:
- `T` would say a vertex of Z is outside T0 — false, Z ⊆ T0.
- `O d`: d is a listed member of 𝒮 ⊆ 𝒯, d ≠ Z (the program compares vertex sets), so their
  interiors are disjoint; the program's test (no edge line of either triangle has the other in its
  closed outer half-plane) is exactly "interiors meet" — **separating-axis lemma**: for convex
  polygons P, Q, int P ∩ int Q = ∅ iff 0 ∉ int(P − Q); P − Q is a convex polygon whose edges are
  parallel to edges of P or of Q, and 0 ∉ int(P − Q) iff some edge line of P − Q leaves 0 on its
  closed outer side, which translates back to an edge line of P (or Q) leaving all of Q (or P) on
  its closed outer side. So the program's `O` is true only when the interiors meet. False here.
- `N g`: g is an earlier verified record and sets[g] ⊆ 𝒮 ∪ {Z} ⊆ 𝒯 — g would be an earlier
  tiling-consistent verified record. Contradiction with the choice of R.
- `S 8g+j`: σ_j is an isometry with σ(T0) = T0 (H9: an affine map that preserves the three side
  lengths of T0); σ(sets[g]) ⊆ 𝒮 ∪ {Z} ⊆ 𝒯, so sets[g] ⊆ σ⁻¹(𝒯), which is a tiling of T0.
  Again an earlier tiling-consistent record. (The induction must be over "consistent with *some*
  tiling", not with a fixed 𝒯, for this step; F-430's induction on "nogood" does exactly that.)

So Z has no valid reason, and R would have been rejected (lines 347–369: a false `T` or `O` is
rejected on the spot, a missing reason by the final test at line 369).

**A record.** X ends at e, Y starts at r ≠ e. No cone of 𝒯 ∪ {E} has e or r in its interior
(it would share interior directions with X's or Y's cone). X's and Y's cones lie outside the open
wedge W = (e, r): if X = Y the cone is exactly [r, e]; otherwise a cone of X reaching into W would
contain r in its interior or start at r, and in both cases share the directions just after r with
Y's cone. So the closure of W is a union of whole cones. E's cone is not among them: it would start
at f ∈ [e, r), which A2 forbids — **and when E = X or E = Y the previous sentence already covers
it** (C3). Hence W is a union of tile cones, each of angle α, β, γ or π, at least one, total < 2π:
the wedge angle is in Σ, and A3 rejects R.

**Σ and the wedge encoding.** A state (z, b) encodes φ ∈ (0, 2π) by z = e^{iφ} and b = [φ ≥ π].
From b = 0 adding θ ∈ (0, π) stays below 2π and lands at or above π iff Im ≤ 0; from b = 1 the sum
is in (π, 3π) and below 2π iff Im < 0. The closure (lines 151–169) therefore produces exactly the
states of all non-empty sums below 2π (every prefix of such a sum is below 2π). The wedge is
entered as (r·ē/S², [e × r ≤ 0]) — the same encoding (ω = π gives e × r = 0, b = 1, and π = α+β+γ
is in Σ). Exact `Fraction` arithmetic throughout; the H6 unit vectors are exactly M·e^{iθ}:
((p²+q²−o²)o)² + D(so)² = o²((p²+q²−o²)² + 16·area²) = (2opq)².

**Candidates are exact.** Internal coordinates are M·(file coordinates); a real displacement L·u
(u a unit direction) is L·M·e for u = e/S, and L·mul(e, rot_v) for u rotated by θ_v. All are
integers (this is why M = 2abc is used), and listed tiles are scaled by the same M, so the vertex-set
comparisons (`key_id`, `zkey`) are exact.

## 3. Corrections

- **C1 (redundancy, harmless).** Check P1 = hypothesis (iii) of Lemma 1′ is implied by R1 and P2
  for every tiling-consistent record: the argument "Z ≠ E" above uses only (i) and (ii). So P1 can
  never be the reason a *tiling-consistent* record is rejected; it is not needed for soundness.
  Confirmed by computation: the mutant without P1 accepts nothing (M2 below). F-430 calls (iii) a
  hypothesis that the program must check; it is a consequence.
- **C2 (missing sentence).** §3 asserts that the cones at p "are closed arcs with pairwise
  disjoint interiors whose union is the full circle". This needs p not to be interior to a tile of
  𝒯; it follows from R1 (one sentence, given in §2 above).
- **C3 (missing sentence in (b)).** The A2 bullet treats the cone of E as "another" cone. When E is
  X or Y (e.g. an angle record at a corner of T whose wedge starts or ends on a side of T), the
  bullet "the cones of X and Y do not meet W" is what applies. One clause.
- **C4 (description of check P1).** §2 says (iii) is checked "for p a vertex, e ∈ [next, prev)".
  The program tests `cross(nxt, e) ≥ 0 and cross(e, prv) > 0`, which is [next, prev) because the
  angle of T0 at a vertex is < π. Correct; I note it because the closed/open ends matter.
None of C1–C4 changes the theorem. Every line reference in the table of F-430 §2 matches the file
as it is now.

## 4. Attempts to forge, and other tests

All runs on cores 26–28 under `timeout` and `ulimit -v`; checker unmodified.

**4.1 Hand-made certificates** (`python3 -I compute/w3r2_forge.py`, log `compute/out/w3r2_forge.log`,
files `compute/out/w3r2_forged/`). Bound to instances with a verified tiling: (2,3,4) on (16,16,22)
[N = 44, tiling `a9_tilings/a9_N44…`], (3,5,7) on (63,63,99) [N = 297, tiling
`w3e3_tiling_n297_h0_1.json`, header rescaled by 105 so that all side directions are integral unit
vectors], (3,5,7) on (21,55,56) [N = 88], (3,5,7) on (55,49,39) [N = 143]. **35 forged files, all
rejected (one, f08, ineffective as a test); 2 controls (genuine N = 7 certificates) accepted.**

| files | forgery | rejected by |
|---|---|---|
| f01, f02 (×2), f20 (×3), f30 (×6) | at each corner of T: a corner record with no tile, all six candidates "outside T" (one candidate is the true corner tile) | P4: candidate (0,0) is inside T |
| f03, f21 (×3), f31 (×6) | at each corner: angle record with the outside cone as both X and Y (wedge = the angle of T) | A3: the wedge angle is a sum of tile angles |
| f04, f05 | angle record with e and r exchanged; corner record with e reversed on a side | R1: no cone ends at e |
| f06, f07 (×2) | header D replaced by 4D; header S = 0 and S < 0 | H3 |
| f09 (×3) | reasons `N 0`, `N −1`, `N 7` (forward reference) | P4: reference to record … |
| f10 | two FINAL lines | F2 |
| f11 | integers written `+0`, `0_0` (Python `int` accepts them) | P4 (the record is still false) |
| f12 | plain text named `.gz` | X (BadGzipFile) |
| f13 | genuine N = 11 certificate of (8,8,11), header doubled to (16,16,22), N := 44 | P4: image of record 4 under a symmetry is not inside S + candidate |
| f08 | meant to test a false symmetry reason | **ineffective**: its first record is already rejected (A3), so the S test is not reached; the S reason is exercised by f13 (rejected at an `S` reason) and by the white-box test W4 instead |

**4.2 Exhaustive single-record model attack** (`python3 -I compute/w3r2_attack.py model … --full 20`,
log `compute/out/w3r2_model.log`). By §2 a forged certificate for a tileable T is accepted only if
some single record R whose set lies in a tiling 𝒯 is accepted; the checks R is subject to depend
only on the cones at p of its listed tiles, on e (and r), and on the one reason given for the true
tile Z (the other five candidates overlap Z, so `O Z` refutes them truthfully; listing more tiles
only adds cones and `O` targets). For every tiling 𝒯 below, every vertex p of 𝒯 (vertices of tiles, so T-junctions are
included; at any other point of T0 the only cones are two opposite half-planes or none, so R1, P2
or A3 rejects every record there), every cone ending at e (X, including the
outside), every cone starting in (e, e+π) (Y), the attack builds records listing {X, Y, Z}, refutes
the five other candidates by their true reason `O Z`, and refutes Z by a forged `T`, by a forged
`O d` for every tile d at p, or omits it, or omits all mirror candidates; plus the two situations in
which Lemma 1′ does not apply (e pointing out of T: all six `T` reasons true; p inside an edge of the
tile after e: all six `O` reasons true) and every angle record (X, Y) at p.

**Result: 282 tilings, 11,546 vertices, 96,634 corner records and 167,412 angle records, all
rejected; 0 accepted.** The tilings: all 252 tilings of (16,16,22) by (2,3,4) (N = 44), the 14 of
(14,12,16) (N = 28) and the 9 of (8,12,16) (N = 16) from the complete lists
`compute/out/w3e2_all_{B_1_2_2,W_1_2_2,S_1_2_4}_L8.txt`, and the verified tilings for N = 88
(`a9_tiling_N88_3-5-7_in_21-55-56.json`), 143 (`a9_tilings/a9_N143…`), 297 (both files,
`w3e3_tiling_n297_h0_1.json` and `w3e3_tiling_iso_N297_T63-63-99.json`), 207, 240
(`c1_witness/`) and 280 (`w3e4_tilings/`). Lemma 1′ applied in 44,048 situations; in all of them
the true tile was one of the six recomputed candidates (0 violations, an empirical check of the
lemma). Every rejection came from the check the proof designates:

| attempted record | rejected | by |
|---|---|---|
| true tile Z refuted by a forged `T` | 71,224 | P4: candidate is inside T |
| Z refuted by a forged `O d`, d any tile at p | 10,778 | P4: does not overlap tile d |
| Z's label omitted / all mirror labels omitted | 2,640 / 2,640 | P4: a candidate is not refuted |
| e pointing out of T0 (all six `T` reasons true) | 4,832 | P1 (iii) |
| p inside the edge of the tile after e (all six `O` true) | 4,520 | P2 (ii) |
| angle records, wedge inside T0 | 140,773 | A3: the wedge angle is a sum of tile angles |
| angle records, wedge containing the outside | 26,639 | A2 |

Run time 1,123 s.

`--full 20`: the `O d` and "omit" variants for the first 20 tilings of each run, `T` for all; the
`O d` reason with d anywhere in 𝒯 is covered by the white-box test W1 (below) on all pairs of tiles.

**4.3 Sensitivity of the model attack: seven mutants of the checker** (`--mutant`, each a one-line
change made in memory; log `compute/out/w3r2_mutants.log`; tilings N = 44 and N = 88).

| mutant | change | forged records accepted (of 3,450 P, 1,764 A) |
|---|---|---|
| M1 | overlap test with `≤` changed to strict | 1,460 P |
| M2 | P1 = (iii) removed | **0** — redundant (C1) |
| M3 | P2 = (ii) removed | 26 P |
| M4 | A2 removed | **0** — never decisive for these families (4.5) |
| M5 | mirror candidates (ch = 1) not generated | 111 P |
| M6 | half-turn flag `> 0` → `≥ 0` in Σ | 258 A |
| M7 | `O d` allowed with d = the candidate itself | 396 P |

So the attack detects each of the five mutations that weaken a check that can matter; the two it
cannot detect remove the two checks that are (provably, C1 and 4.5) never decisive for
tiling-consistent records of these families.

**4.4 White-box tests of the helper functions** (`python3 -I compute/w3r2_attack.py whitebox …`,
`compute/out/w3r2_whitebox.log`), on 283 tilings (the 282 above and `c1_witness/c1_tiling_143…`): `interiors_meet` on all 891,742 pairs of
distinct tiles (0 false "meet"; W1); `cone` against my own cone computation and the partition of
the circle at all 11,650 vertices (0 errors; W2); 113,200 random candidate–tile pairs against an
exact Sutherland–Hodgman clipping area (0 disagreements; W1′); `before` against an own comparator,
84,900 triples (0; W3); `image` for all accepted symmetries, 13,369 tests (0; W4).

**4.5 A2 is never decisive for the census.** In a tiling-consistent record, a wedge containing E's
cone has angle (tile cones) + angle(E); on a side angle(E) = π ∈ Σ; at a corner with angle θ it is
2π − θ. If 2π − θ ∈ Σ, A3 rejects the record anyway. `python3 -I compute/w3r2_a2.py` computes Σ
exactly for all 450 census instances: **2π − θ ∈ Σ at all 1,350 corners.** So A2 is needed by the
proof but cannot change any census verdict; the mutant M4 confirms it.

**4.6 Fault injection: a corrupted search engine** (`python3 -I compute/w3r2_faulty.py
compute/out/w3r2_faulty.jsonl 20`). For six tileable instances (N = 28, 44, 84, 88, 99, 143) the
engine's instance file was corrupted (20 %, 50 %, 100 % of its "wedge angle is a sum" table zeroed;
α and β rotation tables swapped; symmetries of T translated) and the engine (`w3e4_cbj`, unmodified)
run for 20 s; every certificate it finished was given to the checker with the **true** instance.

| corruption | runs | engine result | certificates with FINAL | accepted by the checker |
|---|---|---|---|---|
| none (control) | 12 | FOUND (a tiling) in all 12 | 0 | — |
| "sum" table 20 % / 50 % / 100 % zeroed | 36 | NONE (claims "no tiling") in all 36 | 36 (1 to 370 records) | **0** — all rejected by A3 ("the wedge angle is a sum of tile angles"), at record 1 (34 files), 3 or 23 |
| α/β rotation tables swapped | 12 | engine stops: "FATAL: direction table inconsistency" | 0 | — (the engine's own consistency check fires; ineffective as a test of the checker) |
| symmetries of T translated | 12 | FOUND in all 12 | 0 | — (ineffective: the engine found the tiling before a wrong image mattered) |

So 36 genuinely false "no tiling" certificates, produced by a plausible engine bug, were all caught.
Two of the four corruptions turned out not to produce certificates; I report them as ineffective.

## 5. Weaknesses (all I found)

- **W1 — what binds a streamed certificate to the census.** For the 57 census certificates that
  were not stored, the only record is the JSON line written by the driver (`w3e4_lib.run_checked`):
  the `check` string and the SHA-256 are copied from the checker's output by untrusted code. A reader
  who does not trust that log must regenerate the certificate. I regenerated 40 of them (F-511 §2) — every streamed certificate of a negative N and of 284,
  including the largest (291: 3,891,993 records; 299, 282, 284, 236): every one reproduced the
  SHA-256 in the table and was accepted.
- **W2 — the instance list is outside the checker's theorem.** The checker proves "T has no tiling
  by t" for the six integers it is given. That these are the right instances is the census's
  responsibility (F-511).
- **W3 — P1 redundant, A2 never decisive** (C1, 4.5). Neither weakens soundness. A2 does fire
  (26,639 rejections in 4.2), but every record it rejects would also be rejected by A3, so no test on
  these families can show that A2 is right; its correctness rests on the proof (§2) and my reading.
- **W4 — integer syntax.** `int()` accepts `+5`, `0_5`; so two different texts (different SHA-256)
  can denote the same certificate. Harmless (the SHA identifies a text, not a proof).
- **W5 — resources.** The checker is pure Python, about 3,000–4,000 records/s in a pipe, and keeps
  every record's set: peak RSS 1.96 GB for 2,277,510 records (299), about 0.85 kB per record; the
  3,891,993-record certificate of 291 needed 3.14 GB. `sq_split` is trial division up to √(16·area²):
  fine for the census tiles, but a hostile header could make it hang (rejection by timeout, never
  acceptance).
- **W6 — what a VALID line does not say.** It does not say that the angle type passed by the
  census (`--angles`, found by untrusted code) is the right one — only that it is *a* correct one
  if accepted (claim 4); a wrong one makes the checker reject, never accept.

## 6. Reproduction

    cd compute
    python3 -I w3r2_forge.py > out/w3r2_forge.log
    python3 -I w3r2_attack.py whitebox out/w3e2_all_B_1_2_2_L8.txt out/w3e2_all_W_1_2_2_L8.txt \
        out/w3e2_all_S_1_2_4_L8.txt out/a9_tiling_N88_3-5-7_in_21-55-56.json \
        out/a9_tilings/a9_N143_tile3-5-7_T55-49-39.json out/c1_witness/c1_tiling_143_3_5_7_on_39_49_55.json \
        out/w3e3_tiling_n297_h0_1.json out/w3e3_tiling_iso_N297_T63-63-99.json \
        out/c1_witness/c1_tiling_207_6_5_9_on_81_81_138.json out/c1_witness/c1_tiling_240_3_5_7_on_60_60_60.json \
        out/w3e4_tilings/w3e4_N280_tile6-5-9_T140-90-90.json > out/w3r2_whitebox.log
    python3 -I w3r2_attack.py model  <the same files except the second c1_witness 143> --full 20 > out/w3r2_model.log
    for m in M1-overlap-strict "M2-no-(iii)" "M3-no-(ii)" M4-no-A2 M5-no-mirror M6-halfturn M7-O-same-tile; do
        python3 -I w3r2_attack.py model out/a9_tilings/a9_N44_tile2-3-4_T16-16-22.json \
            out/a9_tiling_N88_3-5-7_in_21-55-56.json --mutant "$m"; done          # → out/w3r2_mutants.log
    python3 -I w3r2_a2.py > out/w3r2_a2.txt
    python3 -I w3r2_faulty.py out/w3r2_faulty.jsonl 20

Each under `taskset -c 26-28`, `timeout` and `ulimit -v` (0.8–1.5 GB). Run times: forge 1 min,
white-box a few minutes, model 19 min, mutants 4 min, A2 1 min, faults 2 min.

## 7. What I could not check

- The Python interpreter, `fractions`, `hashlib`, `gzip` (trusted, as F-430 says).
- F-430 §4 part 1 and §5 were not re-run: they write into E4's output files. My own forgeries and
  the re-check of the 362 stored census certificates (F-511) take their place.
- The model attack is exhaustive only on the 282 tilings it was given; soundness for other
  configurations rests on the proof in §2, not on tests.
