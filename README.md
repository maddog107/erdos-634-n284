# No triangle can be cut into 284 congruent triangles

Evidence package for a computer-assisted result on Erdős problem 634 (which N allow a triangle to
be cut into N congruent triangles). Everything needed to re-check the result from a fresh clone
is here: the programs, the 391 certificates of the main case, the census data, and one script
(`verify.py`) that runs every check. **The work was done with AI agents, and so far it has been
checked only by AI agents, not by a person** (see "Caveats" and "How this was made").

## The claim

**Theorem (computer-assisted, conditional on the classification results A1–A4 below).** No
triangle is the union of 284 congruent triangles with pairwise disjoint interiors. Together with
the census of N ≤ 300 included here, every N ≤ 300 is decided: the 130 classical values
(x² + y², 3t², 6t²) and 21 further values (28, 44, 63, 77, 84, 88, 99, 112, 126, 143, 175, 176,
189, 207, 224, 240, 252, 264, 275, 280, 297), each with an explicit tiling file, are tile counts;
the other 149 values are not (`census_N_le_300.tsv`).

The new core statement does not depend on A1–A4:

> **The isosceles triangle with sides (250, 250, 284) cannot be tiled by copies of the triangle
> with sides (10, 21, 25).**

A1–A4 are needed only to show that this is the last case for N = 284. They are used only to
*discard* candidate (tile, triangle) pairs, so an error in them could make a "not a tile count"
verdict wrong, never a "tile count" verdict (those rest on tiling files checked here).

## What it depends on

**Classification results (cited, not re-proved here).** Write C = {x² + y², 3t², 6t²}. Let a
triangle T be tiled by N copies of a triangle t with angles α, β, γ opposite the sides a, b, c.

- **(A1) Row classification.** If N ∉ C, then up to similarity t is a primitive integer triangle
  of one of four families —
  (i) γ = 2π/3, c² = a² + ab + b²; (ii) γ = π/3, c² = a² − ab + b²;
  (iii) γ = 2α, t = (k², m² − k², km); (iv) 3α + 2β = π, t = (mk, k² − m², k²) with
  gcd(m, k) = 1, 0 < m < k —
  and T has one of thirteen angle types: equilateral, with t in (i) or (ii); (α, α, π − 2α), with t
  in (iii) or (i); with t in (iv): (α, α, α + 2β), (β, β, 3α), (α + β, α + β, α), (2α, β, α + β),
  (2α, α, 2β); with t in (i): (α, 2α, 3β), (α, 2β, 2α + β), (α, α + β, α + 2β), (2α, 2β, α + β).
  Sources: M. Laczkovich, *Tilings of triangles*, Discrete Math. 140 (1995) 79–94, Thms 4.1, 5.1,
  5.3; M. Laczkovich, *Tilings of convex polygons with congruent triangles*, Discrete Comput. Geom.
  48 (2012) 330–372, Thm 3.3; S. L. Snover, C. Waiveris, J. K. Williams, *Rep-tiling for
  triangles*, Discrete Math. 91 (1991) 193–200; as restated in M. Beeson, *Tilings of an isosceles
  triangle*, arXiv:1206.1974v9, Thm 3.1, and M. Beeson, C. Roşu, *Tiling a triangle into a prime
  number of congruent triangles*, arXiv:2607.23453v4, Thms 3, 4, 5, 7, 9; integrality of the tile:
  M. Beeson, Y. X. Zhang, *Rationality of certain triangle tilings*, arXiv:2604.01314, Thm 1.2;
  commensurable angles give N ∈ C: M. Beeson, *No triangle can be cut into seven congruent
  triangles*, arXiv:1811.09723, Thm 7. The list of rows is `docs/findings/F-110…`.
- **(A2) Double-angle row** (Beeson, arXiv:1206.1974v9, proof of Theorem N45 (v9 Thm 11.11),
  equation `eq:N45tsum`, from Lemma `qandrnotzero`). For t = (k², m² − k², km) with γ = 2α and
  T = s·(k, k, m): s = p·k + q·b + r·m with integers p ≥ 0, q ≥ 1, r ≥ 1, where b = m² − k².
- **(A3) Equilateral rows** (M. Beeson, *Tiling an equilateral triangle*, arXiv:1812.07014v4,
  Thm 7 with Cor 1; the argument is credited there to J. P. Harries). If an equilateral triangle
  of side X is tiled by an integer tile (a, b, c) with γ = π/3 or 2π/3, then ab divides X.
- **(A4) Row (α + β, α + β, α)** (M. Beeson, *Triangle tiling: the case 3α + 2β = π*,
  arXiv:1206.2229v6, theorem `isosceles1`). For t = (ef, f² − e², f²) and T = λ·(f, f, e),
  (f + e) divides λ.
- Elementary: the sides of T are integer combinations of a, b, c with non-negative coefficients.

**A lemma from the literature used in the main case.** The lemma "longrun", with the lemmas
"block" and "rootedblock" it rests on, of Beeson–Roşu (arXiv:2607.23453v4, section "Runs of c
edges"): if a triangle T is tiled by t = (mk, k² − m², k²) (3α + 2β = π) with no γ-corner at a
corner of T, and S is a side of T such that whenever a tile R has its α-corner at an end V of S and
its c-edge on S some other tile has a corner at V and its a- or c-edge on the ray from V along the
b-edge of R, then S carries at least k consecutive c-edges. It enters through
`docs/findings/F-301` (step 4) and `F-481`, which also modifies the proofs of "block" and
"rootedblock" for runs of length exactly k and k + 1. The author of F-301 and its referee (F-444)
read the three proofs by hand, and the referee of F-481 (F-501) checked the modified ones; the
authors' Lean formalization was not rebuilt.

**Proved in this package (with agent referee reports):** the boundary theorem F-301 (refereed in
F-444), the thin-range structure F-481 (F-501), the case split F-520 (F-530), and the soundness
theorems of the two certificate checkers, F-430 (F-510) and F-523 (F-540).

## Proof structure

**1. Reduction to five instances** (`docs/findings/F-431`, `F-432`, `F-470`; independent
reproduction `F-511`). `compute/w3e4_enum.py` lists, for every N ≤ 300 and each of the thirteen
rows, every pair (t, T) with T = λ·T₀ and N = area(T)/area(t); A2–A4 and the side condition cut
infinite rows down to finite lists. For N = 284 five candidates remain:

| row | tile t | triangle T | how it is excluded |
|---|---|---|---|
| (α, α, π − 2α), γ = 2α | (1225, 71, 1260) | (4970, 4970, 5112) | certificate, 23,011 records |
| (2α, β, α + β), 3α + 2β = π | (6, 35, 36) | (142, 420, 432) | certificate, 2,594 records (also F-301: jm = 2 < k = 6) |
| (α + β, α + β, α), 3α + 2β = π | (1260, 71, 1296) | (5112, 5112, 4970) | certificate, 18,034 records |
| (α, α, π − 2α), γ = 2π/3 | (39, 16, 49) | (392, 392, 568) | certificate, 1,510,155 records, regenerated by `verify.py` (also the invariant χ of F-160: χ = 936 ≠ 0 mod 1872) |
| (β, β, 3α), 3α + 2β = π | (10, 21, 25) | (250, 250, 284) | **step 3** |

**2. The four non-thin instances** have no tiling: their certificates are accepted by the
instance-bound checker `compute/w3e4_cbj.c` → `compute/w3e4_certcheck.py` (soundness theorem and
proof in F-430, refereed in F-510). A certificate is a list of records, each proving that a finite
set of tiles lies in no tiling of T, by a corner lemma (at a boundary point p, along a direction e,
any tiling containing the listed tiles contains one of six candidate tiles, each of which is
refuted) or an angle rule; the last record is the empty set. The search engine is untrusted; only
the checker's verdict counts.

**3. The thin instance** (250, 250, 284) by (10, 21, 25) is the row-B triangle B_j with
(m, k, j) = (2, 5, 2) (legs jk·k² = 250, base jm(3k² − m²) = 284, N = j²(3k² − m²) = 284), in the
"thin range" jm < k ≤ 2jm, where the inequality 2jm ≥ k of F-301 does not exclude it.

- *Case split* (F-520, refereed in F-530). Every tiling contains the fixed tiles of one of 10,582
  explicit configurations (5,291 up to the reflection of T) and has that configuration's base
  partition. Steps: the corner tiles show β (F-301 step 2); the base carries 0 or 5 a-edges, 4
  b-edges and 8 or 6 c-edges (F-301 (b)); exactly one maximal run of ≥ k c-edges, stopped at both
  ends (F-481 (B)); every a- and b-tile of the base points its γ-corner toward that run, which
  fixes all of them (F-481 (A)); a run of length k carries the k² tiles of the block T(k,k) at its
  α end, a run of length k + 1 one of eight explicit options (F-481 (C), (D)).
- *Certificates* (F-521, refereed in F-541). Each case is refuted either by a certificate for the
  case itself (311 cases) or by a certificate that a smaller set of tiles contained in the case
  (a "nogood") lies in no tiling at all (4,980 cases, 80 distinct nogoods). That is 391 certificate
  files, 166 MB compressed, the largest 35.3 MB. Five nogoods of two or three base tiles cover
  most cases; e.g. the base word cannot begin "ab" with the b-tile's γ-corner to the east (2,085
  cases).
- *Checker* (F-523, refereed in F-540). `compute/w3x4_certcheck.py` is `w3e4_certcheck.py` with
  four changes: it reads a case file (fixed tiles F, prescribed base partition W), allows a
  reason "this candidate puts an edge on the base that is not a segment of W", refuses symmetry
  reasons, and requires the final record to be a subset of F. Theorem: exit status 0 ⇒ no tiling
  of T with base partition W contains F.
- *Accounting.* `compute/w3x4_cover.py` regenerates every case, matches each checker line to its
  case file by SHA-256, accepts a nogood for a case only if its tiles are among the case's fixed
  tiles (exact integer comparison), checks mirror equivariance and re-enumerates the
  configurations by brute force: 5,291 cases, 0 not covered.

## How to verify

Requirements: Python 3 (standard library only; tested with 3.12), a C compiler (`cc`, or set
`CC`; needed for the full check only), Linux or another POSIX system with GNU `timeout` (macOS:
`brew install coreutils`). About 180 MB of disk for the clone, a few MB of scratch space, and
up to about 1.5 GB of memory per process (the ISO120 checker).

```
git clone <this repository> erdos-634-n284 && cd erdos-634-n284
python3 verify.py --quick            # quick check: about 4 minutes on one core
python3 verify.py                    # full check: about 50 minutes on one core
python3 verify.py --jobs 4           # full check with 4 parallel tasks
```

Measured on one machine (`docs/VERIFY_LOG.md`): the quick check took 3.6 minutes on one core of a
lightly loaded machine and 8.8 minutes with the machine at load 48 on 32 cores; the full check
took 42 minutes with `--jobs 2` at that load. The one-core figure for the full check is an
estimate from the per-step times (the 391 thin-instance certificates take about 14 and 16 minutes
with the two checkers, the regenerated ISO120 certificate about 7, the independent enumeration
about 3, the two accountings about 3 each). `--jobs N` runs at most N + 2 processes (this script,
N tasks, and the engine that the ISO120 step pipes into its checker).

`verify.py` writes its log and scratch files to `./verify_work/` (`--work DIR` to change), limits
every process to 4 GB of address space (`--mem-gb`), and restores any file in `compute/out/` that a
program rewrites. It ends with `ALL CHECKS PASSED (full mode)` and exit status 0, after these
steps (S7, S11–S14 only in the full check):

| step | what is checked | expected |
|---|---|---|
| S0 | SHA-256 of every file against `SHA256SUMS` | 0 differ, 0 missing |
| S1 | `w3e4_enum.py --nmax 300 --selftest` regenerates the candidate list | identical, 7,290 instances |
| S2 | independent enumerator `w3r2_enum.py` and `w3r2_compare.py` | every census instance found; verdicts 130 / 21 / 148 / 1 open; 0 disagreements |
| S3 | `w3x1_census.py` rebuilds the census tables, re-verifying the 21 tiling files | identical; `{'classical': 130, 'yes': 21, 'no': 148, 'no_unc': 0, 'open': 1}` |
| S4 | the five candidates of 284; `tools/final_census.py --check` | the table above; 130 / 21 / 149 |
| S5 | the 21 tiling files (incl. 297) with `a9_verify.py` and the independent `w3e7_verify.py` | 21 accepted by both, SHA-256 as in the table |
| S6 | the three stored certificates of 284 with `w3e4_certcheck.py`; χ for the ISO120 instance | 3 `VALID`, SHA-256 as in the table; χ = 936 |
| S7 | ISO120 certificate regenerated by `w3e4_cbj.c` and streamed into `w3e4_certcheck.py` | `VALID`, 1,510,155 records, SHA-256 `d12a5136…` as in the table |
| S8 | `w3x4_cases.py 2 5 2 --selftest` | 10,582 configurations, 5,291 up to the mirror, self-test passed |
| S9 | `w3x4_certcheck.py` on the thin-instance certificates (quick: the 348 files ≤ 200 kB) | all `VALID`; output equal to the line logged in the original run |
| S10 | `w3x4_cover.py` on the checker lines of S9 (quick: plus the original logs) | `5291 cases; … NOT covered 0` |
| S11 | independent checker `w3r4_icheck.py` on all 391 certificates | 391 `IVALID` |
| S12 | independent accounting `w3r4_account.py` on the outputs of S9 and S11 | `configurations NOT refuted: 0`, 0 vacuous, 527 case files equal to an independent construction |
| S13 | independent enumeration `w3r3_enum.py 2 5 2 --compare` | 13,131 configurations, `UNCOVERED 0` |
| S14 | 10 certificates regenerated from `w3x4_cbj.c` (informational; a difference is reported as WARN, not FAIL) | identical byte for byte |

S2 and S3 rebuild the census as it stood before the thin instance was decided, so they report
284 as the one open value; S4 combines that table with step 3 and gives the final 130 / 21 / 149.

The quick check re-runs everything except S7 and S11–S14 and re-checks 348 of the 391
thin-instance certificates; the 43 largest are covered in quick mode by the logged checker lines
of the original run. Single checks by hand, from the repository root:

```
python3 -I compute/w3x4_cases.py 2 5 2 --selftest
python3 -I compute/w3x4_certcheck.py --tile 10 21 25 --tri 250 250 284 --angles '0,1,0;0,1,0;3,0,0' \
    --case compute/out/w3x4_nogoods/B_2_5_2/nogood_877359bbed599649.txt \
    compute/out/w3x4_certs/B_2_5_2_norm0/lib_877359bbed599649.txt.gz
#   VALID: tile (10, 21, 25), T (250, 250, 284), N = 284: case nogood_877359bbed599649: no admissible
#   tiling contains the 2 fixed tiles (final nogood uses 2 of them); prescribed sides none; …
python3 -I compute/w3e4_certcheck.py --tile 6 35 36 --tri 420 142 432 \
    compute/out/w3e4_certs/w3e4_cert_N284_tile6-35-36_T420-142-432.txt.gz
#   VALID: tile (6, 35, 36), T (420, 142, 432), N = 284: no tiling.  2594 records, …
python3 -I compute/w3e7_verify.py --tile 5,3,7 --T 63,63,99 compute/out/w3e3_tiling_iso_N297_T63-63-99.json
#   OK   …: N=297 target=3-gon sides=['63', '63', '99'] …
```

Outputs of the run from a fresh copy of this directory: `docs/VERIFY_LOG.md`.

## Independent checks

Each part was re-derived by a second agent, working from the text and writing its own code (the
results are reproduced by `verify.py`):

- **Candidate list**: an independent enumerator (`w3r2_enum.py`, nothing imported) finds every
  census instance (and two more, for N = 28 and 44, which the census drops by the bound N ≥ 45 of
  that row; both N are tile counts anyway); recomputed verdicts agree for all 300 N (F-511).
- **Case split**: an independent enumeration from the lemmas (`w3r3_enum.py`) tries every base
  word and every γ-orientation: 13,131 configurations, each covered by one of the 5,291 cases,
  none uncovered; it also agrees on 13 other thin-range instances (F-530).
- **Certificates**: an independently written checker (`w3r4_icheck.py`) accepts all 391
  certificates with the same SHA-256 (F-540); an independent accounting (`w3r4_account.py`)
  rebuilds every case from the text of F-520 in exact arithmetic, finds the 527 case files on disk
  identical to its construction and no vacuous case, and refutes all 10,582 configurations,
  mirror images included, without using the mirror reduction (F-541).
- **Forgery tests**: about 1,850 deliberately wrong certificates (transplants onto cases that
  contain a real tiling, hand-made edits, single-record attacks, re-anchoring at other triangles)
  were offered to both case checkers; none was accepted (F-523, F-540).
- **Census**: all stored census certificates re-checked and all streamed ones of negative N
  regenerated with identical SHA-256; all 21 tiling files accepted by a second verifier (F-511).
- **Consistency, not used in the proof**: no tiling of (250, 250, 284) by (10, 21, 25) has all
  edge levels in [−3, 3] (four methods, including an exact LP certificate) or [−4, 4] (two
  engines) (F-401, F-411, F-442).

## 297

297 is a tile count: the file `compute/out/w3e3_tiling_iso_N297_T63-63-99.json` is a tiling of the
isosceles triangle (63, 63, 99) by 297 copies of (5, 3, 7) (the 2π/3 tile), accepted by two
independent exact verifiers (step S5; F-460). More generally (21m, 21m, 33m) is tiled by 33m²
copies for every m ≥ 3 (F-461); for m ≥ 4 this was already public (Paliy's equilateral tilings
with Zhang's gluing; Bonfioli's strip construction), so only m = 3 is new. We found 297 stated
nowhere, but one public census treats it as decided, so we do not claim to be first.

## Caveats

- **All checking so far was done by AI agents, not by human mathematicians.** The "referee
  reports" in `docs/findings/` are written by separate agent instances that re-derived the proofs
  and wrote their own code; they are not peer review.
- **A1–A4 are cited, not re-proved.** A1 was **not read first-hand**: Laczkovich 1995 and
  Snover–Waiveris–Williams 1991 could not be obtained, and are known here only through their
  restatements in Beeson's and Beeson–Roşu's papers; Laczkovich 2012 was read by one agent up
  to its Theorem 3.3 and has a known gap (Lemma 7.1) that has been repaired only in an arXiv paper. A2–A4 were read first-hand by one agent, with some cited
  ingredients not re-checked (F-511 §4–5). If the list of thirteen rows were incomplete, 284 (and
  other "not a tile count" verdicts) could be wrong.
- The long-run lemma is from an arXiv preprint. The modified block arguments of F-481 (C), (D)
  were confirmed by one referee agent; the last sentence of (D) (options C0, C1) has no instance
  in any known tiling, and no tiling in the thin range exists to test the case split against (if
  the result is true there can be none).
- The checkers are trusted together with the Python interpreter. The two case checkers are
  independent programs but share the record format and the three lemmas behind it.
- The census certificates for N ≠ 284 are not in this package (359 stored files, 102 MB; 56 more
  were streamed into the checker and never stored); the census table and every checker line are. For N ≤ 283 the verdicts agree with Paliy's public
  census. The verdict for 291 uses the theorem F-301 for one instance instead of a certificate.
- Classical N are tile counts by the classical constructions; no tiling files are given for them.

## How this was made

The result was found and checked by AI agents (Claude models by Anthropic, run through Claude
Code) in a research workspace: they wrote the search programs, the proofs, the checkers, the
referee reports and this package, under the direction of the repository owner. Every finding
states what it rests on and who (which agent) checked it. Independent checking by people is
welcome; the most useful targets are the case split (F-520 with F-481) and the two checker
soundness proofs (F-430, F-523).

## Prior work and credits

This builds directly on:

- **M. Laczkovich** — the classification of tilings of triangles by congruent triangles
  (Discrete Math. 140 (1995) 79–94; Discrete Comput. Geom. 48 (2012) 330–372).
- **S. L. Snover, C. Waiveris, J. K. Williams** — rep-tiling for triangles (Discrete Math. 91
  (1991) 193–200).
- **M. Beeson** — the series on triangle tilings (arXiv:1811.09723, 1206.1974, 1206.2229,
  1812.07014), the source of A2–A4.
- **M. Beeson and C. Roşu** — the prime case and the run lemmas "block", "rootedblock", "longrun"
  (arXiv:2607.23453v4), on which the main case rests.
- **M. Beeson and Y. X. Zhang** — rationality of the tile (arXiv:2604.01314); **Y. X. Zhang** —
  tilings by 2π/3 tiles (arXiv:2512.22696).
- **V. Bonfioli** — Lean-backed boundary results and census (github.com/ElVec1o/erdos_634_proof,
  github.com/ElVec1o/erdos634_primes_and_N200, release 6.0, doi:10.5281/zenodo.24345081); parts
  (a), (c), (d) of F-301 are his Corollary "ebelow" and Theorem "tapex", re-derived here from the
  Beeson–Roşu lemma.
- **D. Paliy** — census and constructions (github.com/DenisUkranian/erdos-634-tilings); the tiling
  of 280 in this package uses his published coordinates (verified here).
- **J. P. Harries** — the additive-function argument behind A3 (github.com/jphme/math-problems).
- The problem: erdosproblems.com/634, from A. Soifer, *How Does One Cut a Triangle?*, 2nd ed.,
  Springer 2009.

As of 7 December 2026 the public sources we could reach (Paliy's and Bonfioli's census
repositories, the erdosproblems database on GitHub, arXiv, and the erdosproblems.com forum thread
for problem 634) listed 284 as undecided or did not mention it (F-542, and a later scan the same day).

## Layout

`compute/` programs, `compute/out/` data, `docs/findings/` the write-up (25 findings, unchanged
copies), `docs/INDEX.md` what each file is and the order to read them,
`docs/CHANGES_FROM_WORKSPACE.md` differences from the workspace (none in code, data or findings),
`docs/VERIFY_LOG.md` verification outputs, `census_N_le_300.tsv` the census, `verify.py` the check.
