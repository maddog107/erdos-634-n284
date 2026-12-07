# Index: what each file is, and the order to read them

Start with `README.md` (the claim, its dependencies, how to verify). Then read the findings in
the order below. The findings are the write-up; they are copied unchanged from the research
workspace, so they mention workspace files that are not in this package (see "What is not here"
at the end). In them, "refereed" means checked by a second AI agent working independently, not
by a human referee; "proved-unrefereed", "computed", "cited" are the workspace's status labels.

## Reading order

**0. The result and its dependencies**

| file | content |
|---|---|
| `findings/F-004-n284-is-not-a-tile-count.md` | statement, proof structure, exact dependency list, novelty |

**1. Reduction of 284 to five candidate instances (and the census N ≤ 300)**

| file | content |
|---|---|
| `findings/F-110-…` | the thirteen rows (tile family × shape of the big triangle) of Laczkovich's classification, as restated in the literature; assumption A1 refers to this list |
| `findings/F-431-…` | the census N ≤ 300; statements of the assumptions A1–A4 and what each verdict uses |
| `findings/F-432-…` | the candidate-instance enumerator `w3e4_enum.py` and which necessary conditions are used |
| `findings/F-470-…` | completion of the census: only 284 open, through the single instance (10,21,25) on (250,250,284); the ISO120 instance of 284 certified and also excluded by χ |
| `findings/F-511-…` | referee report on F-431/F-470: independent enumerator `w3r2_enum.py`, all census certificates re-run, first-hand reading of the sources of A2–A4 |

**2. The checker behind every "no tiling" statement**

| file | content |
|---|---|
| `findings/F-430-…` | soundness theorem and proof of `w3e4_certcheck.py`, forgery tests |
| `findings/F-510-…` | referee report on F-430 |

**3. The thin instance (10,21,25) on (250,250,284) = row B with (m,k,j) = (2,5,2)**

| file | content |
|---|---|
| `findings/F-301-…` | boundary theorem for row B (2jm ≥ k; the base word when jm < k), from the long-run lemma of Beeson–Roşu |
| `findings/F-444-…` | referee report on F-301 |
| `findings/F-481-…` | boundary structure in the thin range: one doubly stopped run, γ-pointing, the block T(k,k), the length-(k+1) options |
| `findings/F-501-…` | referee report on F-481 (one clause of (A) corrected; that clause is not used) |
| `findings/F-520-…` | **the case split**: every tiling contains the fixed tiles of one of 5,291 explicit cases (up to the mirror) |
| `findings/F-530-…` | referee report on F-520, with an independent enumeration (13,131 configurations, none uncovered) |
| `findings/F-523-…` | the case-bound checker `w3x4_certcheck.py` (extension of F-430): theorem, proof, forgery tests |
| `findings/F-540-…` | referee report on F-523, with an independent checker `w3r4_icheck.py` |
| `findings/F-521-…` | **the refutation of all 5,291 cases** (311 direct certificates, 4,980 by certified nogoods), benchmarks |
| `findings/F-541-…` | referee report on F-521: both checkers on all 391 certificates, independent accounting `w3r4_account.py` |

**4. Further material**

| file | content |
|---|---|
| `findings/F-160-…` | the invariant χ for 2π/3 tiles (gives a second exclusion of the ISO120 instance of 284) |
| `findings/F-460-…`, `findings/F-461-…` | 297 is a tile count: referee reports on the tiling of (63,63,99) by (3,5,7) and on the family 33m² (m ≥ 3) |
| `findings/F-401-…`, `findings/F-411-…`, `findings/F-442-…` | consistency evidence not used in the proof: no tiling of (250,250,284) with all edge levels in [−3,3] or [−4,4] |
| `findings/F-542-…` | what public sources said about 284 on 6 Dec 2026 |

## Files

**Top level**

| file | what it is |
|---|---|
| `README.md` | overview |
| `verify.py` | runs the whole check (`--quick` for a 4-minute version) |
| `census_N_le_300.tsv` | verdict for every N ≤ 300 with its basis (130 classical, 21 tile counts by tiling file, 149 not) |
| `tools/final_census.py` | writes / checks `census_N_le_300.tsv` from the census table |
| `SHA256SUMS` | SHA-256 of every file |
| `docs/CHANGES_FROM_WORKSPACE.md` | what differs from the workspace (no code, data or finding was edited) |
| `docs/VERIFY_LOG.md` | outputs of `verify.py` run from a fresh copy of this directory |

**Programs (`compute/`)** — standard-library Python 3 and C; exact integer/rational arithmetic in
every program that decides something.

| program | role | finding |
|---|---|---|
| `w3e4_enum.py` | enumerates all candidate instances (tile, T) with N ≤ 300 for the 13 rows; `--selftest` checks the tile generators by brute force | F-432 |
| `w3r2_enum.py`, `w3r2_compare.py` | independent enumerator (nothing imported) and comparison with the census list | F-511 |
| `w3x1_census.py` | builds the census tables from the instance list, the checker logs and the tiling files; imports `w3e4_enum.py`, `w3x1_rowb.py` (F-301 test), `w3x1_character.py` (χ of F-160), `w3x1_kappa1.py` (κ₁ of F-161), `a9_driver.py` | F-431, F-470 |
| `a9_verify.py`, `w3e7_verify.py` | two independent exact verifiers for tiling files | F-431, F-460 |
| `w3e4_certcheck.py` | instance-bound checker: exit 0 ⇒ T has no tiling by t | F-430 |
| `w3e4_cbj.c` | search engine that writes the certificates read by `w3e4_certcheck.py` (untrusted) | F-431 |
| `w3e4_lib.py`, `a9_driver.py` | instance builder for `w3e4_cbj` (untrusted search side) | F-431 |
| `w3e4_one.py` | the driver that produced the ISO120 certificate (engine piped into the checker); not run by `verify.py`, which does the same thing portably | F-470 |
| `w3x4_cases.py`, `w3x4_lib.py` | the case split of F-520 (configurations, fixed tiles, case files); `--selftest` | F-520 |
| `w3x4_certcheck.py` | case-bound checker: exit 0 ⇒ no admissible tiling contains the fixed tiles of the case | F-523 |
| `w3x4_cover.py` | coverage: every case refuted by its own certificate or by a certified nogood; mirror equivariance; brute-force re-enumeration | F-520, F-521 |
| `w3x4_cbj.c` | search engine that wrote the 391 thin-instance certificates (untrusted) | F-521 |
| `w3x4_sweep.py` | the driver that ran `w3x4_cbj` on the cases (nogood library); for regeneration only; it writes into `compute/out/`, so run it in a copy | F-521 |
| `w3r3_enum.py` | referee's independent enumeration of all boundary configurations from the lemmas (`--compare` imports `w3x4_cases` only as the object under test) | F-530 |
| `w3r4_icheck.py` | referee's independent case-bound checker (nothing imported) | F-540 |
| `w3r4_account.py` | referee's independent accounting: rebuilds every case from the text of F-520 and matches the certified objects (nothing imported) | F-541 |

**Data (`compute/out/`)**

| path | content |
|---|---|
| `w3e4_enum_instances.tsv` | all candidate instances with N ≤ 300 (7,290 lines; regenerated byte for byte by `w3e4_enum.py`) |
| `w3r2_enum_instances.tsv` | the independent enumerator's list (regenerated by `w3r2_enum.py 300`) |
| `w3x1_census_300.tsv` | census table, one line per N (built before 284 was decided: 284 is "open" there) |
| `w3x1_census_instances.tsv` | census table, one line per candidate instance, with status, evidence and certificate SHA-256 |
| `w3e4_certify*.jsonl`, `w3x1_certify*.jsonl` | the checker lines (VALID, with SHA-256) of every census certificate; inputs of `w3x1_census.py` |
| `a9_tilings/`, `c1_witness/`, `w2a2_tilings/`, `w2c3_tilings/`, `w3e4_tilings/`, `a9_tiling_N88_…json`, `w3e3_tiling_iso_N297_T63-63-99.json` | the 21 tiling files of the non-classical tile counts ≤ 300 (format `a9-tiling-v1`: integer coordinates (px, py) standing for (px/S, py·√D/S)) |
| `w3e4_certs/` | the stored certificates of the G2a, W and θ instances of 284 |
| `w3x4_certs/B_2_5_2_norm0/` | the 391 certificates of the thin instance: `case_<name>.txt.gz` (311, each for its own case) and `lib_<hash>.txt.gz` (80 nogoods); largest file 35.3 MB |
| `w3x4_cases/B_2_5_2/` | 527 case files (the cases on which the engine ran; format in F-523 §1) |
| `w3x4_nogoods/B_2_5_2/` | 90 nogood files (F = a tile set, no prescribed side) |
| `w3x4_sweep_B_2_5_2_norm0.jsonl`, `w3x4_lib_B_2_5_2_norm0.jsonl`, `w3x4_regen_B_2_5_2_norm0.jsonl` | logs of the original run (one line per case / nogood / regenerated certificate, with the checker's VALID line) |
| `w3x4_cover_B_2_5_2_norm0only.txt`, `w3r3_enum_B_2_5_2.txt`, `w3r4_account_B_2_5_2_*.txt`, `w3r2_compare.txt` | outputs of the original runs, for comparison |

## What is not here

- The certificates of the 415 certified census instances with N ≠ 284 (359 stored files, 102 MB;
  the other 56 were streamed into the checker and never stored). The census table and the checker
  lines of every certificate are included, so the table can be rebuilt, but the negative verdicts
  for N ≠ 284 cannot be re-checked from this package alone.
  For N ≤ 283 the same verdicts are in the public census of Paliy (141 tile counts and 142 not,
  F-431 §6); the result claimed here is about 284.
- The first-pass certificates of the thin instance (`w3x4_certs/B_2_5_2/`, 392 MB), not needed
  (F-521 §3).
- Search drivers, benchmarks, forgery suites and window searches (see
  `CHANGES_FROM_WORKSPACE.md`), and the findings not listed above (F-120, F-161, F-191, F-314,
  F-420, F-422, F-463, F-480, F-500, F-502 and others cited inside the findings).
