---
id: F-004
title: N = 284 is not a tile count; with the census, every N ≤ 300 is decided. Statement, exact dependencies, referee record, novelty status
status: computed
evidence: F-520 (case split; refereed confirmed-with-corrections in F-530), F-521 (refutations; refereed confirmed-with-corrections in F-541), F-523 (case-bound checker; refereed confirmed in F-540), F-431/F-470 (census; refereed confirmed in F-511), F-430 (instance-bound checker; refereed confirmed-with-corrections in F-510), F-542 (priority)
tags: [n-284, headline, census, case-split, certificate, thin-range, row-b, novelty]
related: [F-520, F-521, F-523, F-530, F-540, F-541, F-542, F-431, F-470, F-510, F-511, F-301, F-444, F-481, F-501, F-401, F-411]
---

## Statement

**Theorem (computed, conditional on the cited classification results A1–A4 of F-431).**
No triangle can be cut into 284 congruent triangles. Together with the census of F-431/F-470,
every N ≤ 300 is decided: 130 classical counts, 21 further tile counts (each with a verified
tiling file), and 149 values that are not tile counts.

The core new statement is unconditional on A1–A4:

**The isosceles triangle (250, 250, 284) cannot be tiled by 284 copies of the triangle
(10, 21, 25).**

## Proof structure and what each part rests on

1. **Reduction of 284 to five instances** (tile, big triangle). Census enumeration F-432,
   independently reproduced in F-511. Uses A1–A4 of F-431 only to discard instances. A1 (the list
   of 13 row types; Laczkovich 1995, 2012; Snover–Waiveris–Williams 1991) was not read first-hand
   here and is the weakest link. An error in A1–A4 could only make a negative verdict wrong.
2. **Four of the five instances** have no tiling: certificates accepted by the instance-bound
   checker `compute/w3e4_certcheck.py` (soundness F-430, refereed F-510; all certificates re-checked
   and regenerated with identical SHA-256 in F-511). One of them (ISO120 (39,16,49) on
   (392,392,568)) is also excluded by the χ invariant of F-160 (F-470).
3. **The fifth instance, (10,21,25) on (250,250,284)** = row B with (m, k, j) = (2, 5, 2):
   - Case split F-520: every tiling contains the fixed tiles of one of 5,291 explicit cases (up to
     the mirror). It uses only F-301 (b) and step 2 (refereed F-444; rests on Lemma "longrun" of
     Beeson–Roşu arXiv 2607.23453v4, read first-hand) and F-481 (A first part, B, C, D) (refereed
     F-501). Referee F-530 re-derived it and wrote an independent enumerator that tries every
     boundary word and orientation: 13,131 configurations, 0 uncovered.
   - Refutation F-521: every case refuted, 311 by a direct certificate and 4,980 by a certified
     nogood contained in the case. Checker `compute/w3x4_certcheck.py` (F-523; refereed F-540).
     Referee F-541 re-checked all 391 certificates with the provided checker and with an
     independently written checker (identical SHA-256), and rebuilt all 10,582 configurations from
     the text of F-520: none without a valid refutation. About 1,850 forgery attempts across the
     referees: none accepted.
4. **Independent consistency evidence (not used in the proof):** no tiling with edge levels in
   [−3, 3] (four methods incl. an exact Farkas certificate) or [−4, 4] (two engines) (F-401, F-411,
   F-442); prediction of the corrected conjecture I-300.

## Novelty

As of 6 Dec 2026 every public source reachable lists 284 as undecided: Paliy's repository (latest
commit 2 Dec: "next undecided count is 284"), Bonfioli's v6 census (1 Dec), the erdosproblems
database on GitHub (634 open); no arXiv paper mentions it (F-542). erdosproblems.com itself refused
automated access, so its forum after 3 Dec is unchecked. The method's ingredients are not new
(boundary lemmas of Beeson–Roşu and Bonfioli; certificate-producing search); the decision of 284
appears to be.

Caveats to state with the result: all checking was done by AI agents in this workspace, not by
human referees; the classification inputs A1–A4 are cited, not re-proved; the thin-range parts of
the case split could not be tested against a real tiling, because none exists if the result is
true.

## Reproduction

Case list: `python3 compute/w3x4_cases.py 2 5 2 …` (see F-520). Refutations and checker: commands
in F-521 §§3–5 (`compute/w3x4_sweep.py`, `compute/w3x4_certcheck.py`, `compute/w3x4_cover.py`).
Independent checks: `compute/w3r3_enum.py` (F-530), `compute/w3r4_icheck.py` and
`compute/w3r4_account.py` (F-541). Certificates: `compute/out/w3x4_certs/` (561 MB).
