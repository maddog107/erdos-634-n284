---
id: F-542
title: Priority check for N = 284 (the instance (250,250,284) by (10,21,25), F-521). On 6 Dec 2026 (fetches 2026-12-07 05:44–06:10 UTC, i.e. the evening of 6 Dec in US time) every public source I could reach lists 284 as undecided or says nothing about it; I found no public statement that 284 is or is not a tile count. erdosproblems.com itself refused automated access today (403 / timeout); its database mirror still lists problem 634 as open
status: cited
evidence: GET requests only, generic user agent, no login; raw files saved under ext/w3r4-priority/ (nothing executed); arXiv and web searches listed below with their URLs. Nothing here is re-verified mathematically; it records what the sources say.
tags: [prior-art, priority, n-284, census, sources, referee]
related: [F-521, F-520, F-463, F-375, F-470, F-541]
---

# Bottom line

As far as the sources below go, **284 was publicly open on 6 Dec 2026**: Paliy's census says
"Its next undecided count is 284" (current head, 2 Dec), Bonfioli's v6 census lists 284 as
undecided (current head, 1 Dec), the erdosproblems database lists problem 634 as open, and no
arXiv paper mentions it. A claim "284 is not a tile count" (F-521, if it survives refereeing,
together with F-520 and A1–A4 of F-431) would be, to my knowledge, new. Limits: erdosproblems.com
and its forum could not be read today (see §3); private work and unindexed preprints cannot be
excluded.

# 1. Public repositories (GitHub API and raw files, GET)

| source | state fetched | what it says about 284 |
|---|---|---|
| Paliy, `github.com/DenisUkranian/erdos-634-tilings` | head `ee5d170aa3cd` (2026-12-02T12:47:55Z, "Charge bank displacement to disjoint sectors…"); last push 2026-12-02T12:48:03Z | `README.md` l.47 and `STATUS.md` l.47 (identical to the copies of 3–4 Dec in `ext/paliy-erdos-634-tilings/`): "The census through 283 contains 141 positive and 142 negative decisions. Its next undecided count is 284." No other occurrence of 284 in README, STATUS, RESULTS_INDEX or CHANGELOG; none of the last 100 commit messages (6 Oct – 2 Dec) mentions 284; the tree (3,538 paths) has no path containing "284". The commits since 20 Nov concern the semiprimes 3431, 5063 and "F2 boards", not 284. Saved: `paliy_README.md`, `paliy_STATUS.md`, `paliy_RESULTS_INDEX.md`, `paliy_CHANGELOG.md`, `commits100_paliy.json`, `tree_paliy.json` |
| Bonfioli, `github.com/ElVec1o/erdos634_primes_and_N200` | head `1e7a8a83bc82` (2026-12-01T15:55:41Z), unchanged since F-463 | `data/census/undecided_6.0.txt` l.4: **284** (undecided; file identical to `ext/bonfioli-erdos634_primes_and_N200/data_census_undecided_6.0.txt`). Per F-463 the v6 main paper (same commit) l.540 lists 284 among the 27 open N ≤ 1000. README: no occurrence. Saved: `bonfioli_undecided_6.0.txt`, `bonfioli_README.md`, `commits_ElVec1o_erdos634_primes_and_N200.json` |
| Bonfioli, `github.com/ElVec1o/erdos_634_proof` | head `119bec0dd015` (2026-10-18) | no change since October |
| Bonfioli's other repositories (`api.github.com/users/ElVec1o/repos`, sorted by push) | pushes up to 2026-12-06T04:46Z | the recent pushes are lonely-runner repositories, `formal-conjectures` (fork), `erdos307`, `home`; no new Erdős-634 repository |
| Paliy's other repositories (`api.github.com/users/DenisUkranian/repos`) | | `erdos-708-research` (5 Dec), `erdos-506-circles` (4 Dec), `erdos-634-tilings` (2 Dec) |
| `github.com/google-deepmind/formal-conjectures` | 7 Dec | no commit history for `FormalConjectures/ErdosProblems/634.lean`; issues #8021 "add Erdős Problem 634" (open, updated 2026-11-20) and #843 (open); nothing on 284 |
| `github.com/teorth/erdosproblems` (`data/problems.yaml`, head `3c68f89625`, 2026-12-05) | | problem 634: `status: open`, `last_update: 2025-08-31`, OEIS A005792 "possible". Saved: `teorth_problems.yaml` |

# 2. arXiv

| query (GET) | result |
|---|---|
| `export.arxiv.org/api/query?search_query=all:"congruent triangles"&sortBy=submittedDate` | 21 results; the 2026 ones on triangle tiling are 2607.23453v4 (Beeson–Roşu, primes, updated 2026-11-10), 2607.19572v2 (withdrawn per Bonfioli's README), 2604.03609v4 (Erdős 633); none mentions 284 (`arxiv_q1.xml`) |
| `arxiv.org/search/?query=triangle+congruent+triangles+tiling&order=-announced_date_first` | 2026 results: 2609.08343, 2607.23453, 2607.19572, 2604.03609, 2604.01314, 2601.08250; no abstract mentions problem 634 or 284 |
| `arxiv.org/search/?query=Erdos+634` | no results |
| two further API queries (`abs:Erdos AND abs:triangle AND abs:congruent`, `ti:triangle AND ti:tiling`) | "Rate exceeded" (not retried) |

A general web search ("Erdős problem 634 triangle congruent triangles 284 tile count") returned
MathWorld (mathworld.wolfram.com/TriangleDissectionCongruentTriangles.html), arXiv 2604.03609,
1206.2229, 2607.23453, 2512.22696, 1206.2231; none was reported to mention 284.

# 3. erdosproblems.com (not readable today)

`https://www.erdosproblems.com/634` and `…/forum/thread/634`: HTTP 403 to the fetch tool, and a
60 s timeout with curl (the bare domain answers 301 → www). I did not try to get around the
refusal. The local copies of 3 Dec 2026 (`ext/a1-web/erdos634.html`, `forum634.html`) contain no
"284". So the state of the site and forum between 3 and 6 Dec is **not checked**; the database
mirror (§1) still says "open", last updated 2025-08-31.

# 4. What this does not cover

Private correspondence, the lefttosolve.com site (not queried in this task), conference talks,
preprints not on arXiv, and any change after the fetch time. Fetch time:
`ext/w3r4-priority/fetched_at_utc.txt` = 2026-12-07T05:44:14Z (6 Dec, local evening).
