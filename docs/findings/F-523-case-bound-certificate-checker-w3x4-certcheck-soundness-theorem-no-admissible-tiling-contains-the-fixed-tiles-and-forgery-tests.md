---
id: F-523
title: Case-bound certificate checker w3x4_certcheck.py (extension of F-430). Theorem: if it accepts a certificate together with a case file (instance, fixed tiles F, prescribed partitions of some sides), then no tiling of T0 by t whose tile edges on each listed side are exactly the prescribed segments contains every tile of F. Proof, the four changes against w3e4_certcheck.py, and forgery tests
status: proved-unrefereed
evidence: compute/w3x4_certcheck.py (a copy of compute/w3e4_certcheck.py with four changes, standard library only, no import from the workspace); proof below (an extension of F-430 §3, written by the author of the extension, not refereed); forgery tests compute/w3x4_forge.py → compute/out/w3x4_forge.log, forged files under compute/out/w3x4_forged/
tags: [certificate, checker, soundness, forgery, case-split, n-284]
related: [F-430, F-510, F-360, F-190, F-362, F-520, F-521]
---

# 1. Statement

`python3 -I compute/w3x4_certcheck.py --tile a b c --tri A B C [--angles …] [--case CASEFILE] FILE[.gz]`

**Without `--case`** the program does exactly what `w3e4_certcheck.py` does: same checks, same output, same theorem (F-430). This is tested by running the whole F-430 forgery suite against it (§4, part A).

**With `--case`.** The case file is plain text with integers only:

```
CASE w3x4-case-v1
NAME <word>
TILE a b c        (must equal --tile, in this order)
TRI A B C         (must equal --tri, in this order)
D <D>             (must equal the D recomputed from the tile)
S <S>             (must equal the scale of the certificate header)
T0 x0 y0 x1 y1 x2 y2   (must equal the three header points of the certificate)
F <n>, then n lines x0 y0 x1 y1 x2 y2     (the fixed tiles)
W <w>, then w lines s nb x y x y …        (side s = T0[s] → T0[s+1] and its nb breakpoints)
END
```

**Theorem (case-bound soundness).** Suppose the program exits with status 0 and prints `VALID … case NAME: no admissible tiling contains the n fixed tiles …`. Then:
- t = (a, b, c) and T = (A, B, C) are triangles, and T0 (the header triangle, which equals the T0 of the case file) is congruent to T;
- every tile of F is congruent to t;
- for every listed side s the breakpoints P_0, …, P_{nb−1} lie on the closed side s, run from T0[s] to T0[s+1], and increase strictly.

Call a tiling 𝒯 of T0 by t **admissible** if, for every listed side s, the edges of tiles of 𝒯 that have both ends on the closed side s are exactly the segments P_i P_{i+1}. Then **no admissible tiling of T0 contains every tile of F**.

With no listed side, every tiling is admissible, and the conclusion reads "no tiling of T0 contains F". The **nogood files** of F-521 are of this kind (W 0), with F = the tile set of a FINAL record.

# 2. The four changes against `w3e4_certcheck.py`

| # | change | lines |
|---|---|---|
| C1 | case file parsed (`read_case`, pure parsing). TILE, TRI, D, S and T0 are compared with the instance and the header. F is interned with the same congruence check [L] as listed tiles. The breakpoints are checked to lie on the closed side, to start and end at its vertices, and to increase strictly | 128–163, 219–222, 333–354 |
| C2 | new candidate reason `W s`. s must be a listed side, and the candidate Z must have an edge with both ends on the closed side s that is not one of the prescribed segments | 462–469 |
| C3 | reason `S` (symmetry image) is **refused** in case mode, because a symmetry of T0 need not preserve F or the partitions | 470–471 |
| C4 | FINAL: in case mode the final record's set must be a **subset of F**. Without a case it must be empty, as before | 487–490 |

Nothing else changed. The header check, the six candidates, the reasons T, O, N, the angle records and the well-formedness checks are byte-for-byte those of `w3e4_certcheck.py`.

# 3. Proof

Fix an accepted run with a case. By the checks of F-430 (H1–H9), t, T, T0 and the six candidates are as stated. By C1, F consists of triangles congruent to t, and the partitions are as stated.

Call a finite set 𝒮 a **case-nogood** if no admissible tiling of T0 contains 𝒮. I show by induction over the records that every verified record lists a case-nogood. F-430 §3 proves the same with "nogood" (no tiling at all) in place of case-nogood, so only the differences need checking:

- **Corner record.** Let 𝒯 be an admissible tiling containing 𝒮. It is a tiling, so Lemma 1′ of F-360 (F-430 §3 (a)) gives a member Z of 𝒯 among the six candidates. Each reason excludes Z:
  - `T` and `O d` exclude Z for any tiling containing 𝒮. These are unchanged from F-430.
  - `N g`: the set of g is a case-nogood by induction and is contained in 𝒮 ∪ {Z} ⊆ 𝒯, which contradicts admissibility of 𝒯.
  - `W s` (C2): Z ∈ 𝒯 has an edge with both ends on the closed side s that is not a prescribed segment, so 𝒯 is not admissible.
  - `S` cannot occur (C3).

  So no admissible tiling contains 𝒮.
- **Angle record.** F-430 §3 (b) shows that no *tiling* contains 𝒮, so in particular no admissible one does.

By C4 the final record lists a subset 𝒮_f ⊆ F that is a case-nogood. Any admissible tiling containing F would contain 𝒮_f. ∎

**Remark (what "uses W" means).** If a certificate contains no `W` reason, the same induction with "nogood" shows that the final set is a nogood for *all* tilings. The pipeline of F-521 does not rely on this remark. It checks such a certificate again against a nogood file with F = the final set and no listed side, where a `W` reason is rejected outright (C2 needs a listed side).

**Why C3 is needed.** In case mode, a symmetry σ of T0 maps an admissible tiling to a tiling that is admissible for σ(partitions). That is a different case unless the partitions are σ-invariant. For the base of an isosceles T0 the base partition of a case is in general not mirror-symmetric, so `S` would be unsound. The mirror reduction of F-520 is a separate, proved step (F-520 step 10), not a certificate reason.

# 4. Forgery tests (compute/w3x4_forge.py → compute/out/w3x4_forge.log)

Command: `python3 compute/w3x4_forge.py` (CPU 30). It writes `compute/out/w3x4_forge.log` (70 lines) and the re-created F-430 forged files under `compute/out/w3x4_forged/e4/` (35 files; the files of E4 are not touched). The tally of Part C is in `compute/out/w3x4_forge_partc.log` (`--part-c-only`). **Total: 0 failures.**

**Part A: backward compatibility.** The complete F-430 suite (`w3e4_forge.py` parts 1 and 2) was run with `w3x4_certcheck` in place of `w3e4_certcheck`, without `--case`. It covers:
- the 35 forged files (negated sides, transplants between instances, permuted or negated headers, clockwise T, truncations, cut records, text after FINAL, forward and self references);
- 4 controls;
- the model attack on 4 verified tilings (N = 28, 44, 88, 143).

The output is **identical, line for line, to `compute/out/w3e4_forge.log`** (`diff` empty): every forgery is rejected with the same message, the controls are accepted, and the model attack has 0 acceptances.

**Part B: case-mode forgeries**, built from genuine certificates:
- the largest 104 library certificate, 13,879 records;
- a stored 284 certificate that uses W reasons (case `aaaaabbbcbccccc_L10-5_RW`, 13,722 records).

| test | expected | result |
|---|---|---|
| control: nogood case file (F = final set, no side) | accept | ACCEPTED |
| control: the source case (F ⊋ final set, base partition prescribed) | accept | ACCEPTED |
| wrong instance on the command line (284 instead of 104) | reject | header D, N or S does not match |
| instance with T sides permuted | reject | case TILE/TRI differ |
| F without one tile of the final nogood | reject | final record not a subset of F |
| F empty (would claim "no tiling") | reject | final record not a subset of F |
| no `--case` at all (would claim "no tiling") | reject | final record is not the empty nogood |
| case T0 moved by one unit | reject | T0 differs from the header |
| case S doubled | reject | D or S differs |
| case TILE permuted (strict match) | reject | TILE/TRI differ |
| FINAL line removed | reject | no FINAL line |
| file cut in the middle of a record | reject | record truncated |
| FINAL redirected to an earlier record whose set is not inside F | reject | not a subset of F |
| an O reason replaced by `W 0` | reject | candidate has no unprescribed edge on side 0 |
| an N reason replaced by a symmetry reason `S` | reject | symmetry refused in case mode |
| first breakpoint moved off the vertex | reject | breakpoints do not start/end at the vertices |
| a fixed tile moved by one unit | reject | [L] not congruent to the tile |
| control: 284 certificate with W reasons, its own case | accept | ACCEPTED |
| the same with the base partition removed from the case | reject | W reason without a prescribed side |
| the same bound to 104 (transplant) | reject | header does not match |

20 tests, 0 failures.

**Part C: model attack on reason W ("fixed tiles that are not forced").** Five verified tilings were used: 44, 99, 207, 234 and 639. The case is "F = the two corner tiles of the tiling, base partition = its own base partition", so the tiling itself is admissible and contains F.
- At every base breakpoint p, with e = the base direction and the west neighbour of p listed (so that the preconditions (i)–(iii) hold), each of the six candidates was offered with the reason `W 0`. That is 570 records over 95 base points.
- **95/95** records whose W-claimed candidate is the tiling's own tile at p were refused **by the W test itself** ("has no unprescribed edge on side 0"), never by a precondition.
- Of the 475 false candidates, 354 W claims were accepted, because these candidates really have an unprescribed edge on the base. The other 121 were refused.
- **False acceptances: 0.**

**About "fixed tiles that are not forced".** The checker proves "no admissible tiling contains F". It does not, and cannot, prove that the tiles of F are forced; that is the job of the case-split proof (F-520). A case file with arbitrary, unforced F is harmless: if F really is excluded, the statement is true, and if it is not, the checker cannot be made to accept it (Part C, and the induction of §3). The dangerous forgery is a certificate whose final set is not inside F. The C4 check rejects it (tests "F without one tile", "F empty", "FINAL redirected").

# 5. Use in F-521

Every case of 284 and 104 is covered by a VALID line of this program. The line is either for its own case file, or for a nogood file (F = a set S, W 0) with S inside its fixed tiles. `compute/w3x4_cover.py` matches the case files by SHA-256. `compute/w3x4_recheck.py` re-ran the program on every stored certificate and compared the output with the logged VALID line (F-521 §4).

Other agents' findings used: F-430 (the base checker and its proof, F-360 Lemma 1′, F-190 Lemma 2, F-362 §2) and its referee report F-510. F-510's corrections C1–C4 concern the base proof's wording and change no check, so they apply unchanged to the parts of `w3x4_certcheck.py` copied from `w3e4_certcheck.py`. None of them touches the changes C1–C4 of §2 here.
