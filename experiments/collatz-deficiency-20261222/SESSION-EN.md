# Collatz under the deficiency equation — step cap, archive, and inclination, one factor at a time

*Date: 2026-12-22. Inputs: none external; every number below is produced by
`collatz_deficiency.py`; nothing is typed by hand. Raw tables:
`caps.csv`, `archive.csv`, `inclination.csv`, `records.csv`, `results.json`.*

---

## 1. Declaration (written before any result, then frozen)

- **Question (γ, goal):** For every integer n from 1 to 1,000,000, decide
  whether its Collatz trajectory (n/2 if even, 3n+1 if odd) reaches 1, and
  measure how the verdicts move when exactly one factor of the governing
  equation G = (μ, γ, A, δmax, π) moves at a time. This session tests the
  equation on Collatz; it does not claim a proof of the conjecture.
- **Inclination (μ):** Toward the hard cases — long total stopping times.
  In the inclination sweep the search order itself is the factor that moves,
  leaning toward large and odd starting values first.
- **Archive (A):** A_K is the set of values from 1 to K, each certified in
  the build phase to reach 1, with its total stopping time σ stored. A query
  that reaches a value in A_K within its step cap is resolved by recognition
  instead of by walking to 1. Archive sizes tested: K = 0, 10, 100, 1,000,
  10,000, 100,000, 500,000. Naive build cost is reported separately as the
  sum of σ over the archive, so recognition is never credited for free.
- **Reference / denominator (π):** π = 1,000,000 cases (n = 1 … 1,000,000)
  for the cap and archive sweeps. For the inclination sweep the denominator
  is π_hard, the total number of hard cases in the same range, where hard
  is fixed in advance as σ at least 200 steps; π_hard is computed by the
  script as ground truth for scoring only.
- **Factor that moves:** Exactly one per sweep. Sweep 1: the step cap C
  (0, 10, 20, 30, 40, 50, 60, 75, 100, 125, 150, 200, 250, 300, 400, 500,
  1,000), no archive. Sweep 2: the archive size K above, cap fixed at
  C = 50. Sweep 3: the search order (ascending; descending; odd values
  descending then even values descending; descending odd part of n, ties
  by descending n; seeded random, seed 20261222), with a fixed query budget
  of 100,000 starting values examined and no step cap.
- **Factors held fixed:** γ, the range 1 … 1,000,000, the Collatz rule, the
  hard threshold σ at least 200, and every factor not named as moving in
  its sweep.
- **Test shape:** One-sided shortfall test. A case passes a method if it is
  resolved (reaches 1, or reaches the archive) within the cap; otherwise it
  is unresolved and counts toward deficiency.
- **Sign convention:** δ = unresolved / π. δ = 0 means every case resolved;
  δ above 0 is shortfall. There is no excess side in this session.
- **Line type:** Shortfall allowance (δmax at least 0).
- **δmax:** Lines fixed in advance: 0, 0.0001 (0.01%), 0.001 (0.1%),
  0.01 (1%), 0.05 (5%), 0.10 (10%). For each sweep the script reports the
  smallest tested setting that enters each line.
- **Verification (V):** Independent recomputation by a second, naive
  implementation (no memoization, no shortcut step) of σ and of the peak
  value reached, for: every record holder, the 20 longest stopping times,
  every case with σ at least 400, and a seeded random sample of 1,000
  cases. V must agree exactly; any disagreement rejects the session result.
- **Control:** Three deliberate errors V must catch: (i) σ(27) claimed one
  less than computed; (ii) one archive entry corrupted by adding 1 to its
  stored σ, caught by the consistency check σ(n) = 1 + σ(next(n));
  (iii) a trajectory computed with the wrong rule 3n−1 for odd n, caught by
  recomputation under the declared rule. If any control passes, the session
  loses regardless of the sweep results.
- **Prediction:** (1) δ falls monotonically as the cap grows, is still
  above 0 at C = 300, and reaches 0 by C = 1,000. (2) At cap 50, growing
  the archive from K = 0 to K = 100,000 flips more verdicts from
  unresolved to resolved than raising the cap from 50 to 100 with no
  archive — recognition moves verdicts further than raw effort — but once
  the naive archive build cost is charged, the archive only wins on total
  effort after more than one full presentation of the million cases
  (breakeven presentations above 1). (3) In 100,000 queries, descending
  order finds more hard cases than ascending order.
- **Losing condition:** The position loses if any of these occurs: δ = 0
  already at C = 300, or δ still above 0 at C = 1,000; the archive flip
  count in prediction (2) is at most the cap flip count; archive breakeven
  is at most 1 presentation; ascending order finds at least as many hard
  cases as descending; or any deliberate-error control passes V.

---

## 2. Result: the map of entry points

Ground truth for the range: mean σ = 131.43 steps, median
125; longest stopping time σ = 524 at n =
837,799; highest peak 56,991,483,520 at n = 704,511;
125,604 cases are hard (σ at least 200). Every case in the range
reaches 1 — that is a computation over a finite range, not a proof.

Sweep 1 — step cap moves, no archive:

| Cap C | Resolved | Unresolved | δ | Mean effort (steps) |
|---:|---:|---:|---:|---:|
| 0 | 1 / 1,000,000 | 999,999 | 99.9999% | 0.00 |
| 10 | 29 / 1,000,000 | 999,971 | 99.9971% | 10.00 |
| 20 | 341 / 1,000,000 | 999,659 | 99.9659% | 20.00 |
| 30 | 2,882 / 1,000,000 | 997,118 | 99.7118% | 29.99 |
| 40 | 13,885 / 1,000,000 | 986,115 | 98.6115% | 39.92 |
| 50 | 39,408 / 1,000,000 | 960,592 | 96.0592% | 49.68 |
| 60 | 82,699 / 1,000,000 | 917,301 | 91.7301% | 59.10 |
| 75 | 176,270 / 1,000,000 | 823,730 | 82.3730% | 72.21 |
| 100 | 355,811 / 1,000,000 | 644,189 | 64.4189% | 90.65 |
| 125 | 500,643 / 1,000,000 | 499,357 | 49.9357% | 104.99 |
| 150 | 639,394 / 1,000,000 | 360,606 | 36.0606% | 115.78 |
| 200 | 877,727 / 1,000,000 | 122,273 | 12.2273% | 127.36 |
| 250 | 972,873 / 1,000,000 | 27,127 | 2.7127% | 130.57 |
| 300 | 994,383 / 1,000,000 | 5,617 | 0.5617% | 131.28 |
| 400 | 999,899 / 1,000,000 | 101 | 0.0101% | 131.43 |
| 500 | 999,996 / 1,000,000 | 4 | 0.0004% | 131.43 |
| 1000 | 1,000,000 / 1,000,000 | 0 | 0.0000% | 131.43 |

Entry points: δ ≤ 0.0000% first at C = 1000; δ ≤ 0.0100% first at C = 500; δ ≤ 0.1000% first at C = 400; δ ≤ 1.0000% first at C = 300; δ ≤ 5.0000% first at C = 250; δ ≤ 10.0000% first at C = 250. The smallest cap with δ = 0 is C =
524, exactly the longest stopping time in the range; the
verdict map is the stopping-time distribution read backwards.

Sweep 2 — archive size moves, cap fixed at 50:

| Archive K | Resolved | Unresolved | δ | Mean query effort | Naive build effort |
|---:|---:|---:|---:|---:|---:|
| 0 | 39,408 / 1,000,000 | 960,592 | 96.0592% | 49.68 | 0 |
| 10 | 75,976 / 1,000,000 | 924,024 | 92.4024% | 49.28 | 67 |
| 100 | 218,876 / 1,000,000 | 781,124 | 78.1124% | 47.23 | 3,142 |
| 1,000 | 451,651 / 1,000,000 | 548,349 | 54.8349% | 42.01 | 59,542 |
| 10,000 | 727,933 / 1,000,000 | 272,067 | 27.2067% | 31.45 | 849,666 |
| 100,000 | 926,428 / 1,000,000 | 73,572 | 7.3572% | 15.27 | 10,753,840 |
| 500,000 | 990,488 / 1,000,000 | 9,512 | 0.9512% | 3.32 | 62,134,795 |

Entry points: δ ≤ 0.0000% never at cap 50; δ ≤ 0.0100% never at cap 50; δ ≤ 0.1000% never at cap 50; δ ≤ 1.0000% first at K = 500,000; δ ≤ 5.0000% first at K = 500,000; δ ≤ 10.0000% first at K = 100,000. At the same cap, recognition resolves
cases that raw walking cannot, because a trajectory only has to fall into
known territory, not all the way to 1.

Sweep 3 — inclination (search order) moves, 100,000 queries, hard =
σ at least 200 (125,604 hard cases in the range):

| Order | Hard found | δ (discovery) | Longest σ seen |
|---|---:|---:|---:|
| ascending | 4,341 | 96.5439% | 350 |
| descending | 19,113 | 84.7831% | 506 |
| odd descending, then even descending | 20,681 | 83.5348% | 524 |
| descending odd part | 20,681 | 83.5348% | 524 |
| seeded random | 12,595 | 89.9725% | 524 |

Where the verdicts change: the cap sweep changes verdicts everywhere along
the distribution; the archive sweep changes them fastest at the first
orders of magnitude of K; the inclination sweep changes only which hard
cases are *found* early, never whether a case resolves.

## 3. Groups

| Group | Meaning | Cases |
|---|---|---|
| **A — use** | passed every lens, verified | Cap C = 524 (δ = 0 over the whole range), verified by independent recomputation of 1,149 cases with 0 mismatches |
| **B — test in reality first** | passed, under a stated condition | Archive recognition at cap 50: δ = 7.3572% at K = 100,000, conditional on the archive being certified and its build cost charged — breakeven against resolving everything from scratch is 0.09 presentations |
| **C — avoid** | passed at least once, but wrong | The three deliberate errors: σ(27) claimed as 110 (true 111), a corrupted archive entry, and the 3n−1 rule (σ(27) = 100001 under it). All three were caught by V; a method that skips V would have admitted them |
| **E — boundary** | honest failure; marks the map | 5,617 cases unresolved at C = 300; the record holder n = 837,799 (σ = 524) is the last case to enter as the cap grows |
| **Edge** | within 5 steps of a line | σ within 5 of C = 50: 37,250 cases; of C = 100: 75,458; of C = 200: 35,548 — near a cap line, small cap changes flip many verdicts |

## 4. The factor that moved

| Factor moved | Verdicts flipped | Reading |
|---|---:|---|
| Cap 50 → 100, no archive | 316,403 | raw effort buys verdicts one step at a time |
| Archive K = 0 → 100,000 at cap 50 | 887,020 | recognition buys verdicts by falling into known territory |
| Inclination ascending → descending (100,000 queries) | 14,772 more hard cases found | order changes discovery, not resolution; best order tested: odd descending, then even descending (20,681 hard found) |

Against the frozen prediction: monotone δ in the cap sweep
(True); δ above 0 at C = 300
(True, 5,617 unresolved) and 0 by
C = 1,000 (True); archive flips more verdicts
than the cap raise (True,
887,020 against 316,403); archive breakeven above 1
presentation (False, 0.09);
descending finds more hard cases than ascending
(True, 19,113 against
4,341); all controls caught
(True); verification exact
(True). Losing condition occurred: True.

The loss is specific and instructive: it is the breakeven clause alone.
The archive build cost (sum of σ to 100,000 = 10,753,840
steps) is small next to what recognition saves in a single presentation
(query effort 15,269,153 steps at cap 50 against
49,683,173 without the archive), so breakeven is
0.09 presentations against resolving everything from
scratch and 0.31 against the same cap with no archive —
below 1 either way, against the prediction. Note the first comparison
mixes verdicts (δ = 7.3572% against δ = 0); the second holds
the cap fixed and the archive still wins inside the first presentation.
Also note: odd-descending and descending-odd-part orders examine the same
first 100,000 values (the largest odd starting values), so their equal
hard counts are one result, not two independent ones.

## 5. New, fixed, still open

- **New:** A first Collatz session under the deficiency equation with a
  frozen declaration: the entry-point map of δ against cap, archive size,
  and search order over the first million starting values, with the archive
  charged its build cost and a measured breakeven of
  0.09 presentations.
- **Fixed:** Nothing earlier; this is the first session on this problem.
- **Still open:** The conjecture itself. Nothing here touches starting
  values beyond 1,000,000, and δ = 0 over a finite range is a measurement, not
  a proof. Whether an inclination exists that finds hard cases faster than
  odd descending, then even descending order, and whether archive recognition has a
  breakeven below 0.09 presentations under a smarter build,
  are the next movable factors.

## 6. Reservations, last

The range is finite and already known to satisfy the conjecture far beyond
it, so δ reaching 0 was never in doubt — what the session measures is how
the verdicts move, not whether Collatz is true. Effort is counted in
trajectory steps, not wall-clock or bit-size; peak values grow far beyond
the starting range (highest 56,991,483,520), and a step-count effort
model ignores the cost of arithmetic on large integers. The naive archive
build cost (sum of σ) overcharges a memoized build, so the breakeven of
0.09 presentations is an upper bound, not the archive's
best case. The inclination sweep's denominator π_hard is ground truth the
searcher would not have in reality; it scores discovery, it is not
available during search. Reservations are the experiment's memory: the
equation is neither claimed 100% right nor shown wrong here — try it,
discuss it, and return with what breaks.

*The thesis awaits the world's acceptance.*
