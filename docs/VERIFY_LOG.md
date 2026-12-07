# Verification log
Outputs of `verify.py` run on a fresh copy of this directory (made with `cp -R` from the staging
directory, with no `verify_work/` and no `__pycache__/`), on one machine:
- Linux 6.12.0-124.45.1.el10_1.x86_64, CPU Intel(R) Xeon(R) Silver 4110 CPU @ 2.10GHz
- Python 3.12.16; C compiler: cc (GCC) 14.4.1 20260724 (Red Hat 14.4.1-5)
- environment: `TMPDIR` set to a scratch directory; nothing else configured
Absolute paths in the logs are replaced by `<clean copy>`; nothing else is edited.
The copy was taken before this file was written and before the run times in `README.md` were
filled in. No program in `compute/`, no data file and no finding changed afterwards. One change
was made to `verify.py` itself after these runs: step S14 (informational) chose
`lib_2bda511fd1b8d01d.txt.gz` for regeneration although its engine run is not recorded in the
shipped sweep log, which gave the `KeyError` and the WARN below; S14 now samples only
certificates whose run is in the log. The full check has not been re-run with that change.
`SHA256SUMS` was regenerated and lists the final state.

## Quick check, one core
```
$ python3 verify.py --quick --jobs 1
```
Wall-clock time: 527 s (8.8 min), machine at load about 48 on 32 cores.
```
verify.py, quick mode, 1 job(s), memory limit 4 GB per process; Python 3.12.16 on Linux-6.12.0-124.45.1.el10_1.x86_64-x86_64-with-glibc2.39
repository: <clean copy>
work directory: <clean copy>/verify_work

== integrity
[PASS] S0 SHA256SUMS: 1105 files listed, 0 differ, 0 missing  (2 s)

== 1. census and reduction of 284 to five candidate instances
    selftest closed forms area(T0)/area(tile) = Q, P, QP, 1/b, Q/b for rows W, Tbeta, P, theta, alpha, all tiles with f <= 24: True
    selftest g1   brute force   41 tiles, generator   41, equal: True
    selftest g2a  brute force   26 tiles, generator   26, equal: True
    selftest 120  brute force   17 tiles, generator   17, equal: True
    selftest 60   brute force   32 tiles, generator   32, equal: True
    selftest passed
    instances with N <= 300: 7290 (non-classical N: 3387)
[PASS] S1 candidate list (w3e4_enum.py): selftest passed: True; regenerated list identical to compute/out/w3e4_enum_instances.tsv: True  (17 s)
    instances: mine 452, census 450
    in my list, not in the census (2):
        (28, ('G2a', (7, 9, 12), (42, 42, 56)))
        (44, ('G2a', (11, 25, 30), (110, 110, 132)))
    in the census, not in my list (0):
    verdicts recomputed from statuses: {'classical': 130, 'not a tile count': 148, 'tile count': 21, 'open': 1} disagreements: []
    theta instances excluded by the semigroup test, per N (mine): 1698
[PASS] S2 independent candidate list (w3r2_enum.py, w3r2_compare.py): list identical: True; every census instance found independently, verdicts recomputed with 0 disagreements: True  (37 s)
    {'classical': 130, 'yes': 21, 'no': 148, 'no_unc': 0, 'open': 1}
    records whose 'wide' flag differs from the build used: 1 ['291 [7, 48, 49] [588, 588, 1164]: record says wide=True, build used 64-bit']
    tiling files verified: 21, rejected: 0 []
[PASS] S3 census table (w3x1_census.py): 130 classical / 21 tile counts / 148 not / 1 open (284): True; tables identical to the shipped ones: {'w3x1_census_300.tsv': True, 'w3x1_census_instances.tsv': True}  (11 s)
    284: G2a    tile (1225,71,1260) on T (4970,4970,5112): CERTIFIED 95dcad91f4c7009b6b764d885c49f255999385cff76e0b1934b63f2db22b4821
    284: ISO120 tile (39,16,49) on T (392,392,568): CERTIFIED d12a5136aa1e5a9c8f4ff57683b3c6a76b284ad0ca92394ba6bdd23a2cd7e21c
    284: Tbeta  tile (10,21,25) on T (250,250,284): UNDECIDED 
    284: W      tile (6,35,36) on T (142,420,432): CERTIFIED 03c01facef3b6e55eeb654dc0398b481ae09d2fb9299857c2158996518ceb435
    284: theta  tile (1260,71,1296) on T (5112,5112,4970): CERTIFIED b8b876993332c9a14163faba1a4a169586232d203e890ce08710bba0d9a0ba00
    verdicts for N <= 300: classical 130, tile count (tiling file) 21, not a tile count 149, other 0
    census_N_le_300.tsv equal to the table rebuilt from the census files: True
[PASS] S4 the five candidates of 284; final census: five candidates as stated: True; census_N_le_300.tsv: 130 classical, 21 tile counts, 149 not tile counts: True  (0 s)

== 2. the four non-thin candidates of 284
    ok    VALID: tile (6, 35, 36), T (420, 142, 432), N = 284: no tiling.  2594 records, 1130 distinct tiles, sha256 03c01facef3b6e55eeb654dc0398b481ae09d2fb9299857c2158996518ceb435
    ok    VALID: tile (1225, 71, 1260), T (4970, 4970, 5112), N = 284: no tiling.  23011 records, 3602 distinct tiles, sha256 95dcad91f4c7009b6b764d885c49f255999385cff76e0b1934b63f2db22b4821
    ok    VALID: tile (1260, 71, 1296), T (5112, 5112, 4970), N = 284: no tiling.  18034 records, 3858 distinct tiles, sha256 b8b876993332c9a14163faba1a4a169586232d203e890ce08710bba0d9a0ba00
    ISO120 (39,16,49) on (392,392,568): chi = 936 mod 1872 (nonzero): True
[PASS] S6 284: G2a, W, theta certificates; ISO120 invariant: 3 stored certificates accepted, bound to the instance, SHA-256 = census table: True; chi excludes ISO120: True  (15 s)

== 3. the thin instance (10,21,25) on (250,250,284)
    (m,k,j) = (2,5,2), N = 284: 10582 configurations, 5291 up to the mirror
    selftest of the B*/C* option tiles: 2290 configurations checked, all passed
[PASS] S8 thin instance: case list of F-520 and self-test: 10,582 configurations, 5,291 canonical, option-tile self-test passed: True  (11 s)

== parallel part: tiling files and certificate checks
    provided checker: 50/348 certificates done (46 s)
    provided checker: 100/348 certificates done (58 s)
    provided checker: 150/348 certificates done (67 s)
    provided checker: 200/348 certificates done (76 s)
    provided checker: 250/348 certificates done (85 s)
    provided checker: 300/348 certificates done (92 s)
    provided checker: 348/348 certificates done (102 s)
    N =  28 W      tile (2,3,4) on (14,12,16): a9_verify OK, w3e7_verify OK
    N =  44 Tbeta  tile (2,3,4) on (16,16,22): a9_verify OK, w3e7_verify OK
    N =  63 W      tile (2,3,4) on (21,18,24): a9_verify OK, w3e7_verify OK
    N =  77 P      tile (2,3,4) on (28,16,33): a9_verify OK, w3e7_verify OK
    N =  84 alpha  tile (2,3,4) on (24,24,42): a9_verify OK, w3e7_verify OK
    N =  88 F4     tile (3,5,7) on (21,55,56): a9_verify OK, w3e7_verify OK
    N =  99 Tbeta  tile (2,3,4) on (24,24,33): a9_verify OK, w3e7_verify OK
    N = 112 W      tile (2,3,4) on (28,24,32): a9_verify OK, w3e7_verify OK
    N = 126 W      tile (6,5,9) on (84,45,81): a9_verify OK, w3e7_verify OK
    N = 143 F2     tile (3,5,7) on (39,55,49): a9_verify OK, w3e7_verify OK
    N = 175 W      tile (2,3,4) on (35,30,40): a9_verify OK, w3e7_verify OK
    N = 176 Tbeta  tile (2,3,4) on (32,32,44): a9_verify OK, w3e7_verify OK
    N = 189 alpha  tile (2,3,4) on (36,36,63): a9_verify OK, w3e7_verify OK
    N = 207 Tbeta  tile (6,5,9) on (81,81,138): a9_verify OK, w3e7_verify OK
    N = 224 W      tile (6,5,9) on (112,60,108): a9_verify OK, w3e7_verify OK
    N = 240 E120   tile (3,5,7) on (60,60,60): a9_verify OK, w3e7_verify OK
    N = 252 W      tile (2,3,4) on (42,36,48): a9_verify OK, w3e7_verify OK
    N = 264 F3     tile (5,3,7) on (49,77,72): a9_verify OK, w3e7_verify OK
    N = 275 Tbeta  tile (2,3,4) on (40,40,55): a9_verify OK, w3e7_verify OK
    N = 280 alpha  tile (6,5,9) on (90,90,140): a9_verify OK, w3e7_verify OK
    N = 297 ISO120 tile (5,3,7) on (63,63,99): a9_verify OK, w3e7_verify OK
[PASS] S5 tiling files N <= 300 (21, incl. 297 = (63,63,99) by (5,3,7)): 21 files, accepted by both verifiers with the table's SHA-256: 21; failures []  (109 s)
[PASS] S9 thin instance: provided checker on the 348 smaller certificates (quick): 348 of 348 accepted; certificate and case SHA-256 as computed here: 348; output identical to the logged checker line: 348  (111 s)
    mirror equivariance: 10582 configurations (5291 canonical), failures 0
    independent enumeration: 10582 configurations; equal to the generator's list: True
    instance B_2_5_2: 5291 cases; VALID lines used 1144 (nogood files 238); covered by own certificate 311, by a nogood 4980, vacuous 0 ; NOT covered 0
[PASS] S10 thin instance: coverage (w3x4_cover.py) with the logged lines: all 5,291 canonical cases refuted (own certificate or certified nogood), mirror equivariance and brute-force re-enumeration agree: True  (322 s)

== summary (quick mode, 8.8 min wall)
  PASS S0 SHA256SUMS
  PASS S1 candidate list (w3e4_enum.py)
  PASS S2 independent candidate list (w3r2_enum.py, w3r2_compare.py)
  PASS S3 census table (w3x1_census.py)
  PASS S4 the five candidates of 284; final census
  PASS S5 tiling files N <= 300 (21, incl. 297 = (63,63,99) by (5,3,7))
  PASS S6 284: G2a, W, theta certificates; ISO120 invariant
  PASS S8 thin instance: case list of F-520 and self-test
  PASS S9 thin instance: provided checker on the 348 smaller certificates (quick)
  PASS S10 thin instance: coverage (w3x4_cover.py) with the logged lines

ALL CHECKS PASSED (quick mode)
quick mode re-checked 348 of 391 thin-instance certificates and used the logged checker lines for the rest; run without --quick for the complete check
```

## Full check, two parallel tasks
Run with `--jobs 2` (at most four processes: this script, two tasks, and the engine of the
ISO120 step) because the machine was shared.
```
$ python3 verify.py --jobs 2
```
Wall-clock time: 2545 s (42.4 min), same load.
```
verify.py, full mode, 2 job(s), memory limit 4 GB per process; Python 3.12.16 on Linux-6.12.0-124.45.1.el10_1.x86_64-x86_64-with-glibc2.39
repository: <clean copy>
work directory: <clean copy>/verify_work

== integrity
[PASS] S0 SHA256SUMS: 1105 files listed, 0 differ, 0 missing  (1 s)

== 1. census and reduction of 284 to five candidate instances
    selftest closed forms area(T0)/area(tile) = Q, P, QP, 1/b, Q/b for rows W, Tbeta, P, theta, alpha, all tiles with f <= 24: True
    selftest g1   brute force   41 tiles, generator   41, equal: True
    selftest g2a  brute force   26 tiles, generator   26, equal: True
    selftest 120  brute force   17 tiles, generator   17, equal: True
    selftest 60   brute force   32 tiles, generator   32, equal: True
    selftest passed
    instances with N <= 300: 7290 (non-classical N: 3387)
[PASS] S1 candidate list (w3e4_enum.py): selftest passed: True; regenerated list identical to compute/out/w3e4_enum_instances.tsv: True  (25 s)
    instances: mine 452, census 450
    in my list, not in the census (2):
        (28, ('G2a', (7, 9, 12), (42, 42, 56)))
        (44, ('G2a', (11, 25, 30), (110, 110, 132)))
    in the census, not in my list (0):
    verdicts recomputed from statuses: {'classical': 130, 'not a tile count': 148, 'tile count': 21, 'open': 1} disagreements: []
    theta instances excluded by the semigroup test, per N (mine): 1698
[PASS] S2 independent candidate list (w3r2_enum.py, w3r2_compare.py): list identical: True; every census instance found independently, verdicts recomputed with 0 disagreements: True  (48 s)
    {'classical': 130, 'yes': 21, 'no': 148, 'no_unc': 0, 'open': 1}
    records whose 'wide' flag differs from the build used: 1 ['291 [7, 48, 49] [588, 588, 1164]: record says wide=True, build used 64-bit']
    tiling files verified: 21, rejected: 0 []
[PASS] S3 census table (w3x1_census.py): 130 classical / 21 tile counts / 148 not / 1 open (284): True; tables identical to the shipped ones: {'w3x1_census_300.tsv': True, 'w3x1_census_instances.tsv': True}  (10 s)
    284: G2a    tile (1225,71,1260) on T (4970,4970,5112): CERTIFIED 95dcad91f4c7009b6b764d885c49f255999385cff76e0b1934b63f2db22b4821
    284: ISO120 tile (39,16,49) on T (392,392,568): CERTIFIED d12a5136aa1e5a9c8f4ff57683b3c6a76b284ad0ca92394ba6bdd23a2cd7e21c
    284: Tbeta  tile (10,21,25) on T (250,250,284): UNDECIDED 
    284: W      tile (6,35,36) on T (142,420,432): CERTIFIED 03c01facef3b6e55eeb654dc0398b481ae09d2fb9299857c2158996518ceb435
    284: theta  tile (1260,71,1296) on T (5112,5112,4970): CERTIFIED b8b876993332c9a14163faba1a4a169586232d203e890ce08710bba0d9a0ba00
    verdicts for N <= 300: classical 130, tile count (tiling file) 21, not a tile count 149, other 0
    census_N_le_300.tsv equal to the table rebuilt from the census files: True
[PASS] S4 the five candidates of 284; final census: five candidates as stated: True; census_N_le_300.tsv: 130 classical, 21 tile counts, 149 not tile counts: True  (0 s)

== 2. the four non-thin candidates of 284
    ok    VALID: tile (6, 35, 36), T (420, 142, 432), N = 284: no tiling.  2594 records, 1130 distinct tiles, sha256 03c01facef3b6e55eeb654dc0398b481ae09d2fb9299857c2158996518ceb435
    ok    VALID: tile (1225, 71, 1260), T (4970, 4970, 5112), N = 284: no tiling.  23011 records, 3602 distinct tiles, sha256 95dcad91f4c7009b6b764d885c49f255999385cff76e0b1934b63f2db22b4821
    ok    VALID: tile (1260, 71, 1296), T (5112, 5112, 4970), N = 284: no tiling.  18034 records, 3858 distinct tiles, sha256 b8b876993332c9a14163faba1a4a169586232d203e890ce08710bba0d9a0ba00
    ISO120 (39,16,49) on (392,392,568): chi = 936 mod 1872 (nonzero): True
[PASS] S6 284: G2a, W, theta certificates; ISO120 invariant: 3 stored certificates accepted, bound to the instance, SHA-256 = census table: True; chi excludes ISO120: True  (15 s)

== 3. the thin instance (10,21,25) on (250,250,284)
    (m,k,j) = (2,5,2), N = 284: 10582 configurations, 5291 up to the mirror
    selftest of the B*/C* option tiles: 2290 configurations checked, all passed
[PASS] S8 thin instance: case list of F-520 and self-test: 10,582 configurations, 5,291 canonical, option-tile self-test passed: True  (15 s)

== parallel part: tiling files, ISO120 regeneration and certificate checks
      (word, L) skeleta: theirs 4917, mine 4917, equal: True
    coverage: 13131 configurations of mine, covered 13131 (direct 6570, mirror 6561), UNCOVERED 0
      canonical cases of w3x4_cases used as a cover: 5291 of 5291
[PASS] S13 thin instance: independent enumeration (w3r3_enum.py): 13,131 boundary configurations enumerated from the lemmas, every one covered by a case: True  (358 s)
    engine: status NONE, nodes 1922775, records 1510155, 132.065 s; certificate 1507011133 bytes, sha256 d12a5136aa1e5a9c8f4ff57683b3c6a76b284ad0ca92394ba6bdd23a2cd7e21c
    checker: VALID: tile (39, 16, 49), T (392, 392, 568), N = 284: no tiling.  1510155 records, 128500 distinct tiles, sha256 d12a5136aa1e5a9c8f4ff57683b3c6a76b284ad0ca92394ba6bdd23a2cd7e21c
[PASS] S7 284: ISO120 certificate regenerated and checked: accepted, bound to the instance: True; identical to the census certificate (SHA-256 d12a5136...): True  (691 s)
    provided checker: 50/391 certificates done (1961 s)
    independent checker: 50/391 certificates done (1962 s)
    provided checker: 100/391 certificates done (1988 s)
    independent checker: 100/391 certificates done (1988 s)
    provided checker: 150/391 certificates done (1996 s)
    independent checker: 150/391 certificates done (1996 s)
    provided checker: 200/391 certificates done (2003 s)
    independent checker: 200/391 certificates done (2003 s)
    provided checker: 250/391 certificates done (2007 s)
    independent checker: 250/391 certificates done (2007 s)
    provided checker: 300/391 certificates done (2012 s)
    independent checker: 300/391 certificates done (2012 s)
    independent checker: 350/391 certificates done (2016 s)
    provided checker: 350/391 certificates done (2016 s)
    provided checker: 391/391 certificates done (2020 s)
    independent checker: 391/391 certificates done (2021 s)
    N =  28 W      tile (2,3,4) on (14,12,16): a9_verify OK, w3e7_verify OK
    N =  44 Tbeta  tile (2,3,4) on (16,16,22): a9_verify OK, w3e7_verify OK
    N =  63 W      tile (2,3,4) on (21,18,24): a9_verify OK, w3e7_verify OK
    N =  77 P      tile (2,3,4) on (28,16,33): a9_verify OK, w3e7_verify OK
    N =  84 alpha  tile (2,3,4) on (24,24,42): a9_verify OK, w3e7_verify OK
    N =  88 F4     tile (3,5,7) on (21,55,56): a9_verify OK, w3e7_verify OK
    N =  99 Tbeta  tile (2,3,4) on (24,24,33): a9_verify OK, w3e7_verify OK
    N = 112 W      tile (2,3,4) on (28,24,32): a9_verify OK, w3e7_verify OK
    N = 126 W      tile (6,5,9) on (84,45,81): a9_verify OK, w3e7_verify OK
    N = 143 F2     tile (3,5,7) on (39,55,49): a9_verify OK, w3e7_verify OK
    N = 175 W      tile (2,3,4) on (35,30,40): a9_verify OK, w3e7_verify OK
    N = 176 Tbeta  tile (2,3,4) on (32,32,44): a9_verify OK, w3e7_verify OK
    N = 189 alpha  tile (2,3,4) on (36,36,63): a9_verify OK, w3e7_verify OK
    N = 207 Tbeta  tile (6,5,9) on (81,81,138): a9_verify OK, w3e7_verify OK
    N = 224 W      tile (6,5,9) on (112,60,108): a9_verify OK, w3e7_verify OK
    N = 240 E120   tile (3,5,7) on (60,60,60): a9_verify OK, w3e7_verify OK
    N = 252 W      tile (2,3,4) on (42,36,48): a9_verify OK, w3e7_verify OK
    N = 264 F3     tile (5,3,7) on (49,77,72): a9_verify OK, w3e7_verify OK
    N = 275 Tbeta  tile (2,3,4) on (40,40,55): a9_verify OK, w3e7_verify OK
    N = 280 alpha  tile (6,5,9) on (90,90,140): a9_verify OK, w3e7_verify OK
    N = 297 ISO120 tile (5,3,7) on (63,63,99): a9_verify OK, w3e7_verify OK
[PASS] S5 tiling files N <= 300 (21, incl. 297 = (63,63,99) by (5,3,7)): 21 files, accepted by both verifiers with the table's SHA-256: 21; failures []  (2025 s)
[PASS] S9 thin instance: provided checker on all 391 certificates: 391 of 391 accepted; certificate and case SHA-256 as computed here: 391; output identical to the logged checker line: 391  (2055 s)
[PASS] S11 thin instance: independent checker (w3r4_icheck.py): 391 of 391 certificates accepted with matching certificate and case SHA-256  (2084 s)
    lib_2bda511fd1b8d01d.txt.gz: error KeyError: '952430ef8a9ba916a19ca6c1d3ebfa4cbe41417b7081459fbc21bd93bab58b05'
[WARN] S14 thin instance: certificates regenerated from w3x4_cbj.c (informational): 9 of 10 regenerated byte for byte (engine is deterministic for a fixed compiler and input; a difference would not affect the proof, which rests on the checkers)  (2084 s)
    mirror equivariance: 10582 configurations (5291 canonical), failures 0
    independent enumeration: 10582 configurations; equal to the generator's list: True
    instance B_2_5_2: 5291 cases; VALID lines used 391 (nogood files 80); covered by own certificate 311, by a nogood 4980, vacuous 0 ; NOT covered 0
[PASS] S10 thin instance: coverage (w3x4_cover.py): all 5,291 canonical cases refuted (own certificate or certified nogood), mirror equivariance and brute-force re-enumeration agree: True  (157 s)
    [provided]
    accepted lines used: 391 (nogood 80, direct 311); not used: {}
    configurations: 10582 (canonical under the mirror: 5291)
      canonical refuted: direct: 311
      canonical refuted: nogood: 4980
    inconsistent (vacuous or self-contradictory) cases: 0 []
    case files on disk that differ from this construction: 0 []
    configurations NOT refuted: 0
[PASS] S12 thin instance: independent accounting on the provided checker's output: all 10,582 configurations refuted, 0 vacuous, 527 case files equal to an independent construction: True  (209 s)
    [independent]
    accepted lines used: 391 (nogood 80, direct 311); not used: {}
    configurations: 10582 (canonical under the mirror: 5291)
      canonical refuted: direct: 311
      canonical refuted: nogood: 4980
    inconsistent (vacuous or self-contradictory) cases: 0 []
    case files on disk that differ from this construction: 0 []
    configurations NOT refuted: 0
[PASS] S12 thin instance: independent accounting on the independent checker's output: all 10,582 configurations refuted, 0 vacuous, 527 case files equal to an independent construction: True  (190 s)

== summary (full mode, 42.4 min wall)
  PASS S0 SHA256SUMS
  PASS S1 candidate list (w3e4_enum.py)
  PASS S2 independent candidate list (w3r2_enum.py, w3r2_compare.py)
  PASS S3 census table (w3x1_census.py)
  PASS S4 the five candidates of 284; final census
  PASS S5 tiling files N <= 300 (21, incl. 297 = (63,63,99) by (5,3,7))
  PASS S6 284: G2a, W, theta certificates; ISO120 invariant
  PASS S7 284: ISO120 certificate regenerated and checked
  PASS S8 thin instance: case list of F-520 and self-test
  PASS S9 thin instance: provided checker on all 391 certificates
  PASS S10 thin instance: coverage (w3x4_cover.py)
  PASS S11 thin instance: independent checker (w3r4_icheck.py)
  PASS S12 thin instance: independent accounting on the provided checker's output
  PASS S12 thin instance: independent accounting on the independent checker's output
  PASS S13 thin instance: independent enumeration (w3r3_enum.py)
  WARN S14 thin instance: certificates regenerated from w3x4_cbj.c (informational)

ALL CHECKS PASSED (full mode)
```

## Earlier quick check under light load (step lines only)
An earlier copy of the package, with the same programs and data (`verify.py` differed only in
its usage text and in how step S14, which the quick check does not run, picks its sample), on
the same machine when it was lightly loaded; this is the source of the 3.6-minute figure.
```
$ python3 verify.py --quick --jobs 1
[PASS] S0 SHA256SUMS: 1101 files listed, 0 differ, 0 missing  (1 s)
[PASS] S1 candidate list (w3e4_enum.py): selftest passed: True; regenerated list identical to compute/out/w3e4_enum_instances.tsv: True  (10 s)
[PASS] S2 independent candidate list (w3r2_enum.py, w3r2_compare.py): list identical: True; every census instance found independently, verdicts recomputed with 0 disagreements: True  (19 s)
[PASS] S3 census table (w3x1_census.py): 130 classical / 21 tile counts / 148 not / 1 open (284): True; tables identical to the shipped ones: {'w3x1_census_300.tsv': True, 'w3x1_census_instances.tsv': True}  (5 s)
[PASS] S4 the five candidates of 284; final census: five candidates as stated: True; census_N_le_300.tsv: 130 classical, 21 tile counts, 149 not tile counts: True  (0 s)
[PASS] S6 284: G2a, W, theta certificates; ISO120 invariant: 3 stored certificates accepted, bound to the instance, SHA-256 = census table: True; chi excludes ISO120: True  (6 s)
[PASS] S8 thin instance: case list of F-520 and self-test: 10,582 configurations, 5,291 canonical, option-tile self-test passed: True  (6 s)
[PASS] S5 tiling files N <= 300 (21, incl. 297 = (63,63,99) by (5,3,7)): 21 files, accepted by both verifiers with the table's SHA-256: 21; failures []  (51 s)
[PASS] S9 thin instance: provided checker on the 348 smaller certificates (quick): 348 of 348 accepted; certificate and case SHA-256 as computed here: 348; output identical to the logged checker line: 348  (52 s)
[PASS] S10 thin instance: coverage (w3x4_cover.py) with the logged lines: all 5,291 canonical cases refuted (own certificate or certified nogood), mirror equivariance and brute-force re-enumeration agree: True  (120 s)
== summary (quick mode, 3.6 min wall)
ALL CHECKS PASSED (quick mode)
```

## Final run on the published code (8 Dec 2026)
A fresh copy of exactly this package (same files as SHA256SUMS, apart from this log and the README, which only changed in text), Python 3.12, run as `python3 verify.py --quick` and then `python3 verify.py --jobs 2` on a busy shared machine. This is the run that tests the corrected S14 sampler.
```
$ python3 verify.py --jobs 2
[PASS] S0 SHA256SUMS: 1106 files listed, 0 differ, 0 missing  (1 s)
[PASS] S1 candidate list (w3e4_enum.py): selftest passed: True; regenerated list identical to compute/out/w3e4_enum_instances.tsv: True  (15 s)
[PASS] S2 independent candidate list (w3r2_enum.py, w3r2_compare.py): list identical: True; every census instance found independently, verdicts recomputed with 0 disagreements: True  (29 s)
[PASS] S3 census table (w3x1_census.py): 130 classical / 21 tile counts / 148 not / 1 open (284): True; tables identical to the shipped ones: {'w3x1_census_300.tsv': True, 'w3x1_census_instances.tsv': True}  (7 s)
[PASS] S4 the five candidates of 284; final census: five candidates as stated: True; census_N_le_300.tsv: 130 classical, 21 tile counts, 149 not tile counts: True  (0 s)
[PASS] S6 284: G2a, W, theta certificates; ISO120 invariant: 3 stored certificates accepted, bound to the instance, SHA-256 = census table: True; chi excludes ISO120: True  (10 s)
[PASS] S8 thin instance: case list of F-520 and self-test: 10,582 configurations, 5,291 canonical, option-tile self-test passed: True  (8 s)
[PASS] S13 thin instance: independent enumeration (w3r3_enum.py): 13,131 boundary configurations enumerated from the lemmas, every one covered by a case: True  (190 s)
[PASS] S7 284: ISO120 certificate regenerated and checked: accepted, bound to the instance: True; identical to the census certificate (SHA-256 d12a5136...): True  (401 s)
[PASS] S5 tiling files N <= 300 (21, incl. 297 = (63,63,99) by (5,3,7)): 21 files, accepted by both verifiers with the table's SHA-256: 21; failures []  (1429 s)
[PASS] S9 thin instance: provided checker on all 391 certificates: 391 of 391 accepted; certificate and case SHA-256 as computed here: 391; output identical to the logged checker line: 391  (1460 s)
[PASS] S11 thin instance: independent checker (w3r4_icheck.py): 391 of 391 certificates accepted with matching certificate and case SHA-256  (1501 s)
[PASS] S14 thin instance: certificates regenerated from w3x4_cbj.c (informational): 10 of 10 regenerated byte for byte (engine is deterministic for a fixed compiler and input; a difference would not affect the proof, which rests on the checkers)  (1501 s)
[PASS] S10 thin instance: coverage (w3x4_cover.py): all 5,291 canonical cases refuted (own certificate or certified nogood), mirror equivariance and brute-force re-enumeration agree: True  (202 s)
[PASS] S12 thin instance: independent accounting on the provided checker's output: all 10,582 configurations refuted, 0 vacuous, 527 case files equal to an independent construction: True  (207 s)
[PASS] S12 thin instance: independent accounting on the independent checker's output: all 10,582 configurations refuted, 0 vacuous, 527 case files equal to an independent construction: True  (193 s)

ALL CHECKS PASSED (full mode)
```
The quick check on the same copy also ended with `ALL CHECKS PASSED (quick mode)`.
