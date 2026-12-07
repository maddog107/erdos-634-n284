---
id: F-470
title: Completion of the census N ≤ 300 (F-431) — 282 was already certified by E4 (its table on disk was stale); 299 certified (row B, j = 1); 291 decided (row-B instance excluded by F-301, row-α instance certified and also excluded by κ₁ of F-161); 284's ISO120 instance certified and also excluded by the character χ of F-160; only 284 stays open, through the single instance (10,21,25) on (250,250,284)
status: computed
evidence: new certificates in compute/out/w3x1_certify.jsonl (engine compute/w3e4_cbj*, driver compute/w3e4_one.py, checker compute/w3e4_certcheck.py, all unchanged); trial runs compute/w3x1_trial.py -> compute/out/w3x1_trials.jsonl; refereed exclusions implemented in compute/w3x1_rowb.py (F-301), compute/w3x1_character.py (F-160), compute/w3x1_kappa1.py (F-161) with outputs compute/out/w3x1_rowb.tsv, w3x1_character_census.tsv, w3x1_kappa1_census.tsv; table builder compute/w3x1_census.py -> compute/out/w3x1_census_300.tsv, w3x1_census_instances.tsv (and w3x1_census_300_w3e4only.tsv); F-431 data pieces compute/w3x1_fill431.py -> compute/out/w3x1_fill431.md
tags: [census, small-n, certificate, row-b, invariants, hadwiger, n-282, n-284, n-291, n-299, wave3]
related: [F-431, F-430, F-432, F-301, F-444, F-160, F-340, F-161, F-342, F-162, F-191, D-192, F-401, I-310]
---

# Result

| N | E4's table on disk (4 Dec 05:22) | now | by |
|---|---|---|---|
| 282 | open (1 undecided instance) | **not a tile count** | E4's own certificate of 05:55, never entered in the table (§1) |
| 284 | open (2 undecided) | **open (1 undecided)** | ISO120 (39,16,49) on (392,392,568) certified here (§5); also excluded by the character χ of F-160 (§3) |
| 291 | open (2 undecided) | **not a tile count** | Tβ (30,91,100) on (1000,1000,873) excluded by F-301, 2jm = 6 < 10 (§2); α (7,48,49) on (588,588,1164) certified here (§5), also excluded by κ₁ of F-161 (§4) |
| 299 | open (1 undecided) | **not a tile count** | Tβ (88,57,121) on (1331,1331,2392), (m,k,j) = (8,11,1), certified here (§5) |

After this, F-431's theorem reads (details in F-431, which I completed):

- **tile counts:** the 130 classical N and the 21 non-classical N 28, 44, 63, 77, 84, 88, 99, 112,
  126, 143, 175, 176, 189, 207, 224, 240, 252, 264, 275, 280, 297 (tiling files checked by
  `a9_verify.py`);
- **not tile counts:** the other non-classical N ≤ 300 except 284, 148 values, every
  candidate instance certified, except one instance of 291 that is excluded by F-301 (refereed in
  F-444); conditional on the cited assumptions A1–A4 of F-431 and on the soundness of the checker
  (F-430, unrefereed);
- **open: 284 only**, and exactly through (10,21,25) on (250,250,284): its other four candidates
  are certified (G2a, W, θ as before; ISO120 here).

# 1. 282 was decided by E4's own data; its table was stale

`compute/out/w3e4_census_300.tsv` (written 4 Dec 05:22) lists 282 as open. The certificate for its
only candidate, Tβ (99,40,121) on (1331,1331,2538), (m,k,j) = (9,11,1), is in
`compute/out/w3e4_certify_long.jsonl`, written at 05:55: 1,998,118 records, checker line
`VALID: tile (99, 40, 121), T (1331, 1331, 2538), N = 282: no tiling. … sha256 e77a65d8…aa1f63`
(K = 9, corner rule 1, sweep long_rev, 128-bit build; certificate streamed, not stored). The E4
builder was simply not re-run. `w3x1_census.py --w3e4-only` (E4's selection and verdict logic,
E4's data only) reproduces `w3e4_census_300.tsv` and `w3e4_census_instances.tsv` **line for line
except 282**, which becomes "not a tile count". So the brief's "282 open" is an artefact of the
stale table; nothing new was needed for 282.

**Reproduction of the 282 certificate.** Because 282's verdict rests on one streamed certificate
checked once, I re-ran it with E4's configuration (`w3e4_one.py 282 99,40,121 1331,1331,2538 1
long_rev 0 9 3600 out/w3x1_certify_repro282.jsonl`): engine 301 s, wall 739 s, again `VALID`,
**2,536,467 nodes, 1,998,118 records, 21,253 distinct tiles and the same SHA-256
e77a65d8a711f943688a24aaa0c7c85335ed19bdf7264dd7871e30bc01aa1f63** as E4's run. So the engine is
deterministic for a fixed binary and input, and a streamed certificate can be regenerated and
identified by its hash (F-431 §8 had left this untested). The same holds for my 291 and 284 runs
(trial and checked run with identical node and record counts).

# 2. F-301 on every row-B and row-W instance (Task 1a)

F-301 (confirmed in F-444, relative to the long-run lemma of Beeson–Roşu arXiv:2607.23453v4, read
line by line by both author and referee): a tiling of B_j by (mk, k²−m², k²) needs **2jm ≥ k**;
a tiling of W_j needs **jm ≥ k**. `w3x1_rowb.py` recovers (m, k, j) from the sides of every row-B
(Tβ) and row-W instance of the census list, re-checks T = j·(k³, k³, m(3k²−m²)) resp.
T = j·(m(b+c), kb, kc) and N = j²(3k²−m²) resp. j²(2k²−m²) exactly, and applies the inequality.
Output `compute/out/w3x1_rowb.tsv` (88 instances, 0 mismatches of the formulas).

- **49 instances excluded** (11 row B, 38 row W). 48 of them already had a certificate (so the
  certificates and the theorem agree 48 times); **the 49th is 291's Tβ (30,91,100) on
  (1000,1000,873), (m,k,j) = (3,10,1), 2jm = 6 < 10** — no certificate exists (E4: all 18 trial
  configurations timed out at 3 s and 30 s), so 291's verdict uses F-301 for this instance.
- **0 verified tilings violate it** (5 row-B and 7 row-W instances with tiling files).
- The other open row-B instances: 282 (9,11,1): 18 ≥ 11; 299 (8,11,1): 16 ≥ 11;
  284 (2,5,2): 8 ≥ 5; 264 (3,5,2) (a tile count anyway): 12 ≥ 5. F-301 does not reach them.

# 3. The character test for 2π/3 tiles (Task 1b), as a consequence of refereed theorems

**Statement.** Let R = (a, b, c), c² = a² + ab + b², gcd(a, b) = 1, angles α, β, γ = 2π/3 opposite
a, b, c, and let T be an integer triangle whose angles are non-negative combinations of α, β.
Place T counterclockwise with one side on direction 1 and write each side direction as
±ω^j τ^k (τ = e^{iβ}), i.e. as a monomial ±w^j t^k; J(T) = Σ length·monomial ∈
A = Z[w, t, t⁻¹]/(w³ − 1). Put x = (a − b)·c⁻¹ in Z/(3ab) and χ(J) = J(1, x) mod 3ab.
**If T is tiled by R then χ(J(T)) = 0.**

**Proof from refereed statements.** F-160 Theorem 1 (additivity; its proof checked in F-340): a
tiling gives, after a rotation by an element of the direction group D, J(T) = n₊r + n₋r̄ ∈ I =
(r, r̄). F-160 Theorem 2 part 4 (checked in F-340): χ (w ↦ 1, t ↦ x) is a ring homomorphism
A → Z/(3ab) with χ(r) = χ(r̄) = 0, so χ(I) = 0. My placement differs from the one in Theorem 1 by
a rotation g ∈ D (T's sides are unions of tile sides, so the side on direction 1 had a direction
g ∈ D); χ(g) = ±x^k is a unit (x² = 1), and the mirror image has χ(−conj J) = −χ(J) because
χ ∘ conj = χ when x² = 1. So χ(J(T)) = 0 in every placement. ∎ This uses Theorems 1 and 2(4)
only; it does not use F-162's shape formulas (status computed, Bonfioli's spectra cited) or D-192
(unrefereed). F-160 Corollary 5 (also confirmed) says χ(J) = 0 iff M_α = φ₂(J)/(c+a−b) and
M_β = φ₁(J)/(c+b−a) are integers of equal parity; the script asserts this equivalence on every
instance as an internal check.

**Implementation.** `compute/w3x1_character.py` (own code, exact arithmetic in Q(√−3), no import
from the workspace): angle type of T by exact search (each angle pα + qβ matched as a unit complex
number and as a real number), side monomials from the turning rule u ← −u·e^{−iθ} with
e^{−iα} = −wt, e^{−iβ} = t⁻¹, then a check that the monomials evaluated at ω, τ close T up
exactly. Reproduces F-162's worked example (tile (3,5,7), T = (39,55,49): J = 49 − 39t⁻² − 55wt⁻²,
χ = 0, M_α = −9, M_β = −5).

**284's instance.** Tile (39,16,49), T = (392,392,568) = 8·(49,49,71), angles (α, α, α+3β):

    J(T) = 568 + 392·w t + 392·w² t⁻¹,   3ab = 1872,   x = 23·49⁻¹ = 1223 (x² ≡ 1),
    χ(J(T)) = 568 + 784·1223 ≡ 936 (mod 1872) ≠ 0       (κ = 312 = ab/2 in Z/(ab)),
    M_α = −216/72 = −3, M_β = 1352/26 = 52 (different parity; also N = 284 ≢ M_α mod 2).

So **(39,16,49) does not tile (392,392,568)**, by F-160 Thm 1 + Thm 2(4). (F-191's "Φ = −216,
v = 72, parity wrong" is the φ₂ part of the same computation.)

**On the whole census list** (`compute/out/w3x1_character_census.tsv`): 35 instances with a 2π/3
tile; χ ≠ 0 for 15 (12 F1, 3 ISO120 — exactly the 15 instances that F-120/F-432 flag by
Bonfioli's "admissibility" / "M" conditions); 14 of the 15 were already certified by search (no
disagreement), the 15th is 284's. None of the 5 instances with a verified tiling fails.

The instance was in addition **certified by search** (§5), so the census does not depend on this
section; it is a second, independent exclusion.

# 4. The analogous invariant κ₁ for 3α + 2β = π tiles (F-161, refereed in F-342)

Not asked for in the brief, but it decides 291's row-α instance independently of the search.
F-161 Thm 1 (additivity), Thm 2 (structure; J(T) = P·h for a closed polygon, P = kt² − mt + k,
class h(x)·[P] with x = −m/k in Z/b, b = k² − m²) and Thm 3 (parity), all confirmed in F-342:
**a tiling forces κ₁ = h(x) = 0 in Z/b and N ≡ J(1)/(a+b+c) (mod 2).** `compute/w3x1_kappa1.py`
computes J from the side monomials (±t^j, e^{−iα} = −t², e^{−iβ} = −t⁻³), divides by P exactly,
evaluates, and re-checks closure in Q(√−(4k²−m²)). Reproduces F-161's 234 and 207 examples (up to
a unit monomial).

291's row-α instance, tile (7,48,49), (m,k) = (1,7), T = (588,588,1164) = 12·(49,49,97), angles
(α, α, α+2β):

    J(T) = 1164 + 588 t² + 588 t⁻² = (7t² − t + 7)·(84 t⁻² + 12 t⁻¹ + 84),
    x = −1/7 ≡ 41 (mod 48), x² ≡ 1,  κ₁ = h(x) = 84x⁻² + 12x⁻¹ + 84 = 168 + 12·41 ≡ 36 (mod 48) ≠ 0;
    J(1)/(a+b+c) = 2340/104 = 45/2 is not even an integer.

So (7,48,49) does not tile (588,588,1164). On the census list (`w3x1_kappa1_census.tsv`, 363
Group-1 instances) κ₁ ≠ 0 for exactly the 11 instances outside the published row forms (10 θ, 1 α);
the 10 θ were certified by E4, none of the 16 tiled Group-1 instances fails. The instance was also
certified by search (§5).

# 5. New certificates (Task 2)

All with the unchanged E4 engine and checker: `python3 -I compute/w3e4_one.py N a,b,c A,B,C rule
sweep sym K seconds compute/out/w3x1_certify.jsonl tag`, environment `W3E4_CPUS=18-21`,
`W3E4_WORK=<scratch>`. The configuration was chosen by engine-only trials
(`compute/w3x1_trial.py`, log `compute/out/w3x1_trials.jsonl`): for 291 α and 284 ISO120 the 64-bit
build with symmetry images (K = 5 and K = 8 fit in 64 bits and caused no direction-table
overflow; for 291 α E4's driver had chosen K = 10, which needs the 128-bit build and so no
symmetry images); for 299 the configuration that had certified 282.

| N | instance | trial (engine only, certificate discarded) | certified run | nodes | records | distinct tiles | engine s | wall s | SHA-256 of the certificate text |
|---|---|---|---|---|---|---|---|---|---|
| 299 | Tβ (88,57,121) on (1331,1331,2392) | none (the configuration that had certified 282) | K = 9, 128-bit, rule 1, sweep long_rev, no symmetry | 2,850,747 | 2,277,510 | 42,794 | 312 | 829 | 87667238b30345e6…9885594b1e |
| 291 | α (7,48,49) on (588,588,1164) | K = 5, 64-bit, symmetry: rule 1 long_rev NONE in 320 s; rule 1 long stopped at about 350 s as redundant | K = 5, 64-bit, symmetry images, rule 1, long_rev | 4,720,666 | 3,891,993 | 26,221 | 385 | 1,202 | 7918c372190550f7…b632fe1a3 |
| 284 | ISO120 (39,16,49) on (392,392,568) | K = 8, 64-bit, symmetry: rule 1 long_rev NONE in 85 s | K = 8, 64-bit, symmetry images, rule 1, long_rev | 1,922,775 | 1,510,155 | 128,500 | 89 | 349 | d12a5136aa1e5a9c…a2cd7e21c |

All three were streamed into `w3e4_certcheck.py --tile … --tri … --angles …` (instance and angle
type passed from the command line, never from the certificate) and are not stored (more than
400,000 records; E4's rule); the checker's `VALID` line with the full SHA-256 is in
`compute/out/w3x1_certify.jsonl`. Full hashes: 299
`87667238b30345e6941108c72c25db3ee86408d64a05a8258d305a9885594b1e`, 291
`7918c372190550f7bf3507d736e627b5280a3beca9c6862dce19212b632fe1a3`, 284
`d12a5136aa1e5a9c8f4ff57683b3c6a76b284ad0ca92394ba6bdd23a2cd7e21c`. For 291 and 284 the
checked run had exactly the node and record counts of the engine-only trial (the engine is
deterministic for a fixed input). 20-second trials of two orders each for 291 and 284 (all
TIMEOUT) are also in `w3x1_trials.jsonl`.

Within the 2-hour CPU budget per instance: 299 about 0.3 h (engine plus checker, including a first
run that I killed by mistake and restarted under a larger memory limit), 291 α about 0.55 h
(including trials), 284 ISO120 about 0.15 h; the 282 reproduction 0.2 h.

# 6. Final table

`python3 -I compute/w3x1_census.py` → `compute/out/w3x1_census_300.tsv`,
`compute/out/w3x1_census_instances.tsv` (E4's columns plus "F-301", "chi (F-160)",
"kappa1 (F-161)" per instance, and per N the number of instances decided by each theorem without
a certificate). Every tiling file used is re-verified by `a9_verify.py` during the build.

| verdict | number of N |
|---|---|
| classical | 130 |
| tile count (non-classical, verified tiling file) | 21 |
| not a tile count (every instance certified or, once, excluded by F-301) | 148 |
| not a tile count (uncertified) | 0 |
| open | 1 (284) |

Instances: 450 for the 170 non-classical N — 21 with a tiling file, 419 certified (416 by E4,
3 here), 1 excluded by F-301 without certificate (291's Tβ), 9 undecided (284's Tβ, and eight in N
that are tile counts: 175, 224, 252 ×2, 264 ×2, 275, 297). Through 283: 141 tile counts and 142
not, the numbers of Paliy's census (F-431 §6 item 6).

**Dependencies of the verdicts** (beyond A1–A4 of F-431 and the checker F-430, which every
negative verdict uses):

- 291: F-301 (refereed in F-444; rests on Beeson–Roşu's Lemma "longrun", arXiv, read by two
  referees here) for Tβ (30,91,100) on (1000,1000,873). Its α instance is certified; F-161/F-342
  excludes it as well.
- 284 (open): if (250,250,284) has no tiling by (10,21,25), 284 is not a tile count — its four
  other candidates are certified (the ISO120 one also excluded by F-160/F-340).
- No other N uses a theorem in place of a certificate.

# 7. Errors and corrections

1. **Stale table** (§1): `w3e4_census_300.tsv` / `w3e4_census_instances.tsv` predate E4's 282
   certificate. Left unchanged (E4's files); the current table is `w3x1_census_300.tsv`.
2. **F-432 §3** says the α instance (7,48,49) on (588,588,1164) "is in the census list and is
   certified there". It was not: E4's run ended with "no configuration finished"
   (`w3e4_certify.jsonl`, also `w3e4_certify_rest.log`). It is certified now (§5).
3. **F-432 §2** points to "F-431 §3" for the instances left undone above 283; that section was a
   placeholder. Filled now: after this file, the only undone instance with a bearing on a verdict
   is 284's Tβ.
4. **E4's 284 ISO120 job** (`w3e4_certify_284iso.log`: "instances to do: 1", nothing after)
   never finished; there was no JSON line, so no wrong data. Its certificate is in §5.
5. **Bookkeeping slip in `w3e4_one.py`** (harmless for soundness): when K is given on the
   command line, the JSON line records the `wide` flag of the *automatically* chosen K, not of the
   build actually run (`w3e4_lib.run_checked` recomputes it). Affected: only my 291 record
   (`"wide": true`, but K = 5 fits 64 bits and the 64-bit build with symmetry images ran — the
   record's `sym: 1` is consistent with that). `w3x1_census.py` recomputes the build from K and T
   for every certificate and reports differences: this one only; all 416 E4 records agree.
6. No contradiction: no instance has both a tiling file and a certificate or a theorem exclusion
   (the builder marks `CONTRADICTION` / `CONTRADICTION-THEOREM`; none occurs).

I found no error in E4's certificates, tilings or verdict logic: my builder (written from E4's
code) reproduces E4's table exactly on E4's data.

# 8. Reproduction

    cd compute
    python3 -I w3x1_rowb.py out/w3e4_census_instances.tsv > out/w3x1_rowb.tsv
    python3 -I w3x1_character.py 39 16 49 392 392 568
    python3 -I w3x1_character.py --census out/w3e4_census_instances.tsv > out/w3x1_character_census.tsv
    python3 -I w3x1_kappa1.py 7 48 49 588 588 1164
    python3 -I w3x1_kappa1.py --census out/w3e4_census_instances.tsv > out/w3x1_kappa1_census.tsv
    export W3E4_CPUS=18-21 W3E4_WORK=/path/to/scratch
    python3 -I w3x1_trial.py 291 7,48,49 588,588,1164 1200 out/w3x1_trials.jsonl 1:long_rev:1 1:long:1 --K 5 --jobs 2
    python3 -I w3x1_trial.py 284 39,16,49 392,392,568 1500 out/w3x1_trials.jsonl 1:long_rev:1 --K 8 --jobs 1
    python3 -I w3e4_one.py 299 88,57,121 1331,1331,2392 1 long_rev 0 0 3600 out/w3x1_certify.jsonl w3x1-Tbeta-299-j1
    python3 -I w3e4_one.py 291 7,48,49 588,588,1164 1 long_rev 1 5 1800 out/w3x1_certify.jsonl w3x1-alpha-291
    python3 -I w3e4_one.py 284 39,16,49 392,392,568 1 long_rev 1 8 1500 out/w3x1_certify.jsonl w3x1-ISO120-284
    python3 -I w3e4_one.py 282 99,40,121 1331,1331,2538 1 long_rev 0 9 3600 out/w3x1_certify_repro282.jsonl w3x1-repro-282
    python3 -I w3x1_census.py --w3e4-only --no-verify     # E4 logic on E4 data: equals w3e4_census_300.tsv except 282
    python3 -I w3x1_census.py                             # the final table; re-verifies the 21 tiling files
    python3 -I w3x1_fill431.py > out/w3x1_fill431.md

Each job was run under `timeout` and `ulimit -v`, on four cores.

# 9. Unsure

- Every negative verdict rests on `w3e4_certcheck.py` and its soundness proof F-430, which is
  **unrefereed**. I used the checker; I did not referee it.
- The two invariant exclusions are only as good as my encoding of side directions; the exact
  closure check and the agreement with all certified and tiled instances (0 disagreements in 35
  and 363 instances) are the evidence. They are not needed for any verdict now.
- F-301 is refereed relative to an arXiv lemma; 291's verdict depends on it.
- CPU time was not logged per process; the budget figures in §5 are engine time plus wall time
  of the checker pipe, read from the JSON lines and logs.
- 284's Tβ instance (10,21,25) on (250,250,284) was not attempted (Task 4); "open" means only that
  no certificate and no tiling exist here.
