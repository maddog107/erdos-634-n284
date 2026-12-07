# Changes from the research workspace

This package was assembled from a private research workspace. This file records every
difference between the files here and the workspace files they come from.

## Code: no edits

All 23 programs in `compute/` (21 Python files, 2 C files) are **byte-identical** to the
workspace files of the same name. No checker logic, search logic, path or default was changed.
The repository keeps the workspace layout (`compute/` for programs, `compute/out/` for data), so the
programs find their inputs through paths relative to their own location and run unchanged.

Absolute paths: none of the 23 programs contains a path under a home directory or a
session-specific temporary directory. Two programs that are **not** run by `verify.py` keep the
generic default `/tmp` for their scratch files, overridable by an environment variable:

| file | line | default | override |
|---|---|---|---|
| `compute/w3e4_one.py` | 26 | `/tmp` | `W3E4_WORK` |
| `compute/w3x4_sweep.py` | 313 | `/tmp` | `W3X4_WORK` or `--work` |

These are the drivers that originally produced the certificates; they are included only so that
the certificates can be regenerated exactly as they were made (see `docs/INDEX.md`). They were left
unchanged on purpose.

Programs of the workspace that the findings mention but that are **not** included (not needed to
check the result): the search and benchmarking drivers (`w3e4_cert.py`, `w3x4_run.py`,
`w3x4_regen.py`, `w3x4_bench.py`, `w3x4_datatest.py`, `w3x1_trial.py`, `w3x1_fill431.py`,
`w3e4_census.py`), the referees' batch wrappers (`w3r4_rerun.py`, `w3r4_icheck_run.py`,
`w3r2_regen.py`, `w3r2_recheck.py`, `w3x4_recheck.py`), whose work `verify.py` does, and the
forgery test suites (`w3e4_forge.py`, `w3x4_forge.py`, `w3r4_forge.py`, `w3r2_attack.py`) and
the window-search programs of F-401/F-411/F-442 (independent evidence, not part of the proof).

## Data: no edits

Every file under `compute/out/` is byte-identical to the workspace file with the same relative
path. Selection:

- `w3x4_certs/B_2_5_2_norm0/` — all 391 certificates of the thin instance (the "norm0" pass of
  F-521). The first-pass `long_rev` certificates (`w3x4_certs/B_2_5_2/`, 392 MB) are not included;
  F-521 §3 says they are not needed for the result.
- `w3x4_cases/B_2_5_2/` (527 case files), `w3x4_nogoods/B_2_5_2/` (90 nogood files), and the three
  logs of the run: `w3x4_sweep_B_2_5_2_norm0.jsonl`, `w3x4_lib_B_2_5_2_norm0.jsonl`,
  `w3x4_regen_B_2_5_2_norm0.jsonl`.
- `w3e4_certs/` — only the three stored certificates of N = 284 (G2a, W, θ). The workspace
  directory holds 450 certificate files (127 MB); 359 of them (102 MB) are the stored certificates
  of the census for N ≠ 284 and are not included.
  The fourth non-thin instance of 284 (ISO120) was never stored (1,510,155 records); `verify.py`
  regenerates it.
- The census tables `w3x1_census_300.tsv`, `w3x1_census_instances.tsv`, the instance lists
  `w3e4_enum_instances.tsv`, `w3r2_enum_instances.tsv`, the checker logs `w3e4_certify*.jsonl`,
  `w3x1_certify*.jsonl` (inputs of the table builder), and the 21 tiling files named in the
  census table, at their workspace paths.
- Reference outputs of the original runs, for comparison: `w3x4_cover_B_2_5_2_norm0only.txt`,
  `w3r3_enum_B_2_5_2.txt`, `w3r4_account_B_2_5_2_independent.txt`,
  `w3r4_account_B_2_5_2_provided.txt`, `w3r2_compare.txt`.

## Documents: no edits

The 25 files in `docs/findings/` are byte-identical copies of the workspace findings. They refer
to many workspace files that are not in this package; `docs/INDEX.md` says which ones are here.

## New files (written for this package)

| file | what it is |
|---|---|
| `README.md` | overview |
| `verify.py` | end-to-end verification script (runs the programs in `compute/`; it decides nothing itself, it compares their output with what the findings state) |
| `tools/final_census.py` | writes `census_N_le_300.tsv` from the census table, changing only the verdict of 284 (after checking that 284 was open through exactly the thin instance) |
| `census_N_le_300.tsv` | its output: one line per N ≤ 300 |
| `docs/INDEX.md`, `docs/CHANGES_FROM_WORKSPACE.md`, `docs/VERIFY_LOG.md` | documentation |
| `SHA256SUMS`, `.gitignore` | integrity list; ignores `verify_work/` and `__pycache__/` |
