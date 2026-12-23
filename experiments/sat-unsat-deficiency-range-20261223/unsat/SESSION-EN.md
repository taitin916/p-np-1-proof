# UNSAT across the whole deficiency range — the δmax line moves from 0 to 1, everything else stays fixed

*Date: 2026-12-23. Inputs: none outside this folder; every case is generated
inside the session by `run_session.py` from the declared seeds. Every number
in the result sections is produced by `run_session.py`; nothing is typed by
hand.*

**Reservation, first and in both directions:** this session does not prove or
disprove P = NP in either direction, and it does not prove that any
deficiency line is the right line for any other problem. It measures one
declared thing: where verified UNSAT cases enter as the permitted deficiency
line δmax sweeps the whole range from 0 to 1, and what a loose line lets
through when verification V is removed. A result here neither confirms nor
refutes the thesis; it is a measurement the reader can rerun.

---

## 1. Declaration (written before any result, then frozen)

- **Question (γ, goal):** As the shortfall line δmax moves across the full
  range 0 to 1 in steps of 0.01, where do exactly-referenced, independently
  verified UNSAT cases enter, where does the line stop distinguishing
  anything, and what does the same line admit when verification V is removed?
- **Inclination (μ):** toward the boundary: the sweep is read from the exact
  line δmax = 0 upward, and attention goes to the first line at which each
  case enters and to the line at which entry stops changing. No search order
  is directed toward success or failure; the exact reference enumerates the
  whole assignment space, so μ does not act inside the solver.
- **Archive (A):** generated cases only, no external files, no case read from
  any repository. Four fixed strata of random 3-SAT, n = 20 variables in
  every stratum, clause counts m = 86, 120, 200, 400 (clause ratios
  r = m/n = 4.3, 6, 10, 20). Each clause chooses 3 distinct variables
  uniformly without replacement and a sign for each uniformly; duplicate
  clauses are allowed and counted in m. Region declared: r = 4.3 is at the
  satisfiability threshold region, r = 6 above it, r = 10 and r = 20 dense.
  Exactly 100 UNSAT cases per stratum, 400 in total. Generation: attempts are
  drawn in order until 100 UNSAT cases are collected per stratum, with a cap
  of 10000 attempts per stratum; SAT attempts are discarded, counted, and
  reported with their own denominator, never pooled into any UNSAT verdict.
  Seeds: base seed 20261223; attempt seed = base + 1000000 times stratum
  index (0, 1, 2, 3 in the order above) + attempt index starting at 0. All
  cases are novel; there is no seen set and no archive-recognition reading in
  this session, so no seen/novel pooling can occur.
- **Reference / denominator (π):** π = m, the number of clauses in the case.
  The exact reference is exhaustive over all 2 to the power 20 assignments,
  computed bit-parallel: for each assignment the number of violated clauses
  is counted exactly, kmin is the minimum over all assignments, the case is
  UNSAT exactly when kmin is at least 1, and the case deficiency is
  δ = kmin / m. A witness assignment attaining kmin is recorded. One
  operation for the reference is one clause-mask update over the assignment
  space; operation counts are reported for cost only and enter no verdict.
- **Factor that moves:** exactly one — the line δmax, taking the 101 values
  0.00, 0.01, 0.02, and so on up to 1.00. A case passes a line when
  δ is at most δmax and verification V confirms the case UNSAT. The same 400
  cases are read at every line; no case is regenerated between lines.
- **Factors held fixed:** n, the four strata and their m values, the
  generation rule, the seeds, the exact reference, the verifier V, the
  denominator π = m, and the pass rule. Strata are a fixed partition of the
  archive declared here; each stratum keeps its own denominator of 100 in
  every verdict, and no pooled fraction is used as a verdict anywhere (a
  pooled count of 400 appears only in the all-pass line, which is a count of
  cases, not a rate verdict).
- **Test shape:** one-sided shortfall allowance swept over the whole range.
  The entry map is passing count per stratum (denominator 100) at each of
  the 101 lines. Secondary readings, each with its own denominator stated
  beside it: median δ per stratum, the smallest grid line at which all 400
  cases pass, and the planted-wrong pass counts with and without V.
- **Sign convention:** δ = kmin / m is a shortfall fraction, δ at least 0;
  δ = 0 would be a satisfying assignment (excluded here by the UNSAT
  collection rule), δ = 1 would mean every clause violated by the best
  assignment. Passing is δ at most δmax. There is no excess side in this
  session; no negative δ can occur under this denominator.
- **Line type:** shortfall allowance, δmax in the closed range from 0 to 1.
  δmax = 0 is the exactness gate; δmax = 1 admits every case on δ alone.
- **δmax:** the 101 grid lines above; no other line is used for a verdict.
  Entry between grid lines is reported from the exact δ values in the case
  table, marked as exact δ, not as a grid verdict.
- **Verification (V):** an independent route that can reject a case that
  passes δ, run before any δ reading is accepted, in two parts. V1: a
  DPLL solver (unit propagation, pure-literal elimination, most-frequent
  variable branching, node cap 200000 nodes per case) decides SAT or UNSAT
  by search, a different algorithm from the bit-parallel exhaustive
  reference; a SAT answer must come with a satisfying assignment that is
  checked clause by clause, and an UNSAT answer must agree with kmin at
  least 1. V2: the recorded witness assignment is checked clause by clause
  to violate exactly kmin clauses, so kmin is attainable, not only a lower
  claim. A case counts as verified UNSAT only if V1 says UNSAT and V2
  passes. If V1 exceeds its node cap the case is marked V-censored, counted
  separately with denominator 100 in its stratum, and does not pass any
  line; if more than 5 of 100 in a stratum are V-censored, that stratum is
  reported as censored and its entry map is not used as evidence.
- **Control:** every control can fail, and each planted error sits in the
  data itself with V run on the planted object, not on a clean copy.
  C1 planted wrong UNSAT claims: 100 planted-SAT cases (n = 20, m = 86,
  every clause satisfied by a planted assignment, seeds base + 5000000 +
  case index) are claimed UNSAT; their true δ = 0 passes every δmax line on
  δ alone, so the δ-only pass count is expected 100 of 100 at every line,
  and V must reject 100 of 100 by finding and checking a satisfying
  assignment. If V accepts even one, the instrument is broken and no result
  is reported as evidence. C2 planted wrong satisfying keys: for the 100
  cases of the r = 4.3 stratum, the kmin witness is claimed to be a
  satisfying assignment; the clause-by-clause checker must reject 100 of
  100. C3 known-δ cases: 20 cases built from 6 disjoint variable triples,
  each triple carrying all 8 sign combinations as clauses (n = 18, m = 48,
  clause order shuffled, seeds base + 6000000 + case index), so kmin = 6 and
  δ = 6/48 = 0.125 by construction; the exact reference must return kmin = 6
  on 20 of 20 or the reference is broken. C4 easy cases that must pass: the
  same 100 planted-SAT cases of C1 must be decided SAT by V1 with a checked
  witness, and 20 easy UNSAT cases (clauses (x1) and (not x1) plus 84 random
  clauses over 20 variables, seeds base + 7000000 + case index) must be
  decided UNSAT by V1 and by the reference; any miss means the instrument,
  not the cases, has failed. C5 independent recount audit: the first 5
  collected cases of each stratum (20 cases, denominator 20) are recounted
  by a second exhaustive route that builds the explicit per-assignment
  violated-clause counts and takes the minimum; it must agree with kmin on
  20 of 20.
- **Prediction:** P1 [open]: at the line δmax = 0.05, at least 80 of 100
  verified cases of the threshold stratum r = 4.3 pass. Losing condition:
  fewer than 50 of 100 pass at δmax = 0.05 in that stratum. Between 50 and
  79 is the undecided zone. P2 [open]: median δ of the dense stratum
  r = 20 exceeds median δ of the threshold stratum r = 4.3 by at least
  0.03, denominators 100 cases each. Losing condition: the difference is
  below 0.01. Between 0.01 and 0.03 is undecided. P3 [open]: the smallest
  grid line at which all 400 verified cases pass is at most 0.10. Losing
  condition: that line is 0.12 or higher. Exactly 0.11 is undecided.
  P4 [known before the run]: no case can have δ above 0.125, because a
  uniformly random assignment satisfies each 3-variable clause with
  probability 7/8, so some assignment violates at most m/8 clauses; hence
  every line from 0.13 to 1.00 admits exactly the same verified cases as
  the line 0.13, and the sweep above 0.125 distinguishes nothing. This is
  arithmetic, marked known, and is not counted as evidence. P5 [known
  before the run]: passing counts are non-decreasing as δmax grows, by the
  pass rule alone; monotonicity is not evidence. The controls C1 to C5 are
  gates that must pass, not predictions, and their passing is not evidence
  for P1 to P3.
- **Losing condition:** the position of this session — that verified UNSAT
  deficiency under π = m lives in a narrow band near 0, enters early in the
  0 to 1 sweep, and that the wide upper range of lines adds admission
  without discrimination, which is exactly where V must carry the verdict —
  loses if any of P1, P2, P3 meets its losing condition above. If a control
  gate fails, the session reports instrument failure instead of a result.
  Undecided zones are reported as undecided, not rounded into wins.
- **Budget and censoring:** no solver budget censors the exact reference; it
  always finishes by exhaustion. The only caps are the generation cap of
  10000 attempts per stratum (if reached before 100 UNSAT cases, the
  stratum is reported incomplete with its collected denominator and no
  verdict is drawn from it) and the V1 node cap with the censoring rule
  above. Confirmation κ: no human sample is claimed in this session; the
  closing line asks a human to try the package, and until a human returns a
  result, κ remains open with denominator zero.

---

## 2. Result: the map of entry points

All 400 collected cases (100 per stratum, denominator 100 each) were
verified UNSAT by V: DPLL agreed UNSAT on 400 of 400, the witness violated
exactly kmin clauses on 400 of 400, and no case was V-censored (DPLL nodes,
median/max per stratum: r = 4.3: 20/37; r = 6: 13/27; r = 10: 9/15;
r = 20: 7/11; cap 200000). Generation attempts and discarded SAT attempts,
with attempts as denominator: r = 4.3: 166 SAT discarded of 266 attempts;
r = 6: 7 of 107; r = 10: 0 of 100; r = 20: 0 of 100. Discarded cases enter
no verdict.

Exact δ = kmin / m (π = m clauses) per stratum, denominator 100 cases each:
r = 4.3 (m = 86): kmin = 1 on 100 of 100, δ = 1/86 = 0.0116 for every case.
r = 6 (m = 120): kmin 1 to 3, median 2, δ median 0.0167, δ range
0.0083 to 0.0250. r = 10 (m = 200): kmin 4 to 10, median 7, δ median
0.0350, δ range 0.0200 to 0.0500. r = 20 (m = 400): kmin 19 to 28,
median 23, δ median 0.0575, δ range 0.0475 to 0.0700. Over all 400 cases
(count, not a pooled rate verdict): δ median 0.0250, δ maximum 0.0700.

Entry map — passing verified cases per stratum (denominator 100 each), and
the planted wrong UNSAT claims (denominator 100 claims) read two ways.
The full 101-line map is in `sweep.csv`; the chart is `chart.png` /
`chart.svg` with labelled axes and denominators.

| δmax line | r = 4.3 /100 | r = 6 /100 | r = 10 /100 | r = 20 /100 | planted wrong, δ only /100 | planted wrong, after V /100 |
|---:|---:|---:|---:|---:|---:|---:|
| 0.00 | 0 | 0 | 0 | 0 | 100 | 0 |
| 0.01 | 0 | 27 | 0 | 0 | 100 | 0 |
| 0.02 | 100 | 80 | 4 | 0 | 100 | 0 |
| 0.03 | 100 | 100 | 35 | 0 | 100 | 0 |
| 0.04 | 100 | 100 | 88 | 0 | 100 | 0 |
| 0.05 | 100 | 100 | 100 | 16 | 100 | 0 |
| 0.06 | 100 | 100 | 100 | 65 | 100 | 0 |
| 0.07 | 100 | 100 | 100 | 100 | 100 | 0 |
| 0.08 | 100 | 100 | 100 | 100 | 100 | 0 |
| 0.10 | 100 | 100 | 100 | 100 | 100 | 0 |
| 0.13 | 100 | 100 | 100 | 100 | 100 | 0 |
| 0.20 | 100 | 100 | 100 | 100 | 100 | 0 |
| 0.50 | 100 | 100 | 100 | 100 | 100 | 0 |
| 1.00 | 100 | 100 | 100 | 100 | 100 | 0 |

Every verified case has entered by δmax = 0.07. From 0.07 to 1.00 — 93 of
the 101 grid lines — nothing enters and nothing is distinguished: the
upper 93% of the declared range is admission without discrimination under
this denominator. The known ceiling δ at most 0.125 (P4, arithmetic, not
evidence) already forced lines 0.13 to 1.00 to be identical; the measured
fact is stronger, identity from 0.07 upward, because the observed δ
maximum is 0.0700 (denominator 400 cases). At the other end, the exactness
gate δmax = 0 admits no true UNSAT case (0 of 100 in every stratum, as it
must, since kmin is at least 1) and admits all 100 planted wrong claims on
δ alone, because their true δ = 0. The δ line by itself therefore ranks
the wrong claims above every true case at tight lines; only V, run first,
separates them, and after V the wrong claims pass at no line (0 of 100 at
every δmax from 0 to 1).

One entry is a cliff, and it is named as such: the r = 4.3 stratum goes
from 0 of 100 at δmax = 0.01 to 100 of 100 at δmax = 0.02, because every
case has the same exact δ = 1/86 = 0.0116, between the two grid lines.
That cliff is denominator quantisation (kmin is an integer, the grid step
0.01 is finer than 1/86 only just) plus a threshold stratum that is
barely UNSAT at n = 20, not a sudden change in the cases.

Control gates, all of which could have failed and none of which is
evidence for the predictions: C1 planted SAT claimed UNSAT — V rejected
100 of 100, δ-only pass 100 of 100 at δmax = 0.00, 0.05 and 1.00.
C2 witness claimed satisfying — checker rejected 100 of 100. C3 known
δ = 0.125 cases — reference returned kmin = 6 exactly on 20 of 20.
C4 easy cases — planted SAT decided SAT with checked witness 100 of 100,
easy UNSAT decided UNSAT 20 of 20. C5 recount audit — second exhaustive
route agreed with kmin on 20 of 20 (denominator 20 audited cases).

## 3. Groups

| Group | Meaning | Cases |
|---|---|---|
| **A — use** | verified UNSAT, entered by δmax = 0.02 | 184 of 400 cases: r = 4.3 all 100, r = 6: 80 of 100, r = 10: 4 of 100 |
| **B — test in reality first** | verified UNSAT, entered at δmax 0.03 to 0.05; use only under a line at least this loose, stated with the case | 132 of 400: r = 6: 20, r = 10: 96, r = 20: 16 (each of denominator 100 in its stratum) |
| **C — avoid** | passed the δ line, but wrong; caught by V | 100 planted SAT claims of UNSAT (δ-only pass 100 of 100 at every line, V pass 0 of 100); 100 witnesses claimed satisfying (checker rejected 100 of 100) |
| **E — boundary** | honest late entry; marks where the map ends | 84 of 400 entered at δmax 0.06 to 0.07, all r = 20 (49 at 0.06, 35 at 0.07, denominator 100); lines 0.08 to 1.00 admit nothing new |
| **Edge** | within 0.01 of a deciding line; the unknown is decided here | the 35 r = 20 cases with δ in (0.06, 0.07] that set the all-pass line; and the whole r = 4.3 stratum at exact δ = 0.0116, between grid lines 0.01 and 0.02 |

## 4. The factor that moved

| Factor moved | Verdicts flipped | Reading |
|---|---:|---|
| δmax from 0.00 to 0.07 | 400 of 400 verified cases enter | all discrimination in this sweep lives in the lowest 7 grid steps of the 0 to 1 range |
| δmax from 0.07 to 1.00 | 0 of 400 | loosening the line further admits nothing and distinguishes nothing under π = m |
| V removed (δ line only), planted wrong claims | 100 of 100 wrong claims pass at every line | the line alone cannot carry the verdict; V first, then δ |
| V applied, planted wrong claims | 0 of 100 pass at any line | verification, not the line, is what rejects the wrong key |

Against the frozen predictions: P1 [open] **win** — at δmax = 0.05,
100 of 100 r = 4.3 cases pass (predicted at least 80, losing below 50).
The win is wider than the prediction: every threshold case sits at
δ = 0.0116, so the 0.05 line was not a sharp test for this stratum, and
that weakness is recorded rather than celebrated. P2 [open] **win** —
median δ r = 20 is 0.0575 against median δ r = 4.3 of 0.0116, difference
0.0459 (predicted at least 0.03, losing below 0.01; denominators 100
cases each). P3 [open] **win** — smallest grid line at which all 400
verified cases pass is 0.07 (predicted at most 0.10, losing at 0.12 or
higher). P4 [known] held as arithmetic: observed δ maximum 0.0700, below
the 0.125 ceiling, lines 0.13 to 1.00 identical. P5 [known] monotonicity
held by construction. No losing condition occurred, and no undecided zone
was entered. The position stated in the declaration — verified UNSAT
deficiency under π = m lives in a narrow band near 0, enters early, and
the wide upper range adds admission without discrimination, where V must
carry the verdict — survives this session at n = 20, under this
denominator, and nowhere wider than that.

## 5. New, fixed, still open

- **New:** a full-range entry map for verified UNSAT deficiency: the whole
  0 to 1 line swept in 101 steps on the same 400 exactly-referenced cases,
  showing entry complete by δmax = 0.07 and 93 identical lines above it,
  with the planted-wrong reading on the same axes so the δ-only failure
  and the V correction are visible in one chart.
- **Fixed:** earlier sessions read single δ lines or the two ends; this
  session fixes the missing middle by measuring every line, and separates
  what was known before the run (ceiling 0.125, monotonicity) from what
  was open (entry by 0.05, median separation, all-pass line).
- **Still open:** larger n, where exact exhaustion is no longer the
  reference; other denominators π, under which the same cases would enter
  at different lines; clause widths other than 3, whose known ceilings
  differ; and κ, human confirmation, denominator still zero.

## 6. Reservations, last

n = 20 is small, chosen because the exact reference must exhaust
2 to the power 20 assignments; nothing here is measured at sizes where
UNSAT is hard for a solver, and DPLL node counts (max 37) confirm these
cases are easy for search even though their kmin is exact. The strata
move clause ratio and clause count together (r = m/n with n fixed), so
the median-δ separation in P2 mixes density with denominator granularity
1/m; it is a separation between declared strata, not an isolated density
effect. Collection was conditioned on UNSAT: at r = 4.3, 166 of 266
attempts were SAT and discarded, so the threshold stratum describes
barely-UNSAT cases only, which is why kmin = 1 on 100 of 100 there.
V1 (DPLL) proves UNSAT by an independent route but does not prove kmin
optimal; optimality rests on the exhaustive reference, supported by the
known-δ control (20 of 20) and the recount audit (20 of 20), not by V.
The planted wrong claims are one extreme type (true δ = 0 claimed UNSAT);
wrong claims with small positive δ were not planted. The grid step 0.01
is coarser than the exact δ spacing 1/m in the dense stratum and finer
than the cliff it creates at r = 4.3; exact δ values are in `cases.csv`
for any reader who wants a finer line. Lines above 0.125 were known
before the run to distinguish nothing and are reported as known, not as
a finding. No human has tried this package yet; κ denominator is zero.

This session's own deficiency is declared plainly: it measured 400 small
cases under one denominator and cannot speak for larger cases or other
denominators — so try it yourself, rerun `run_session.py`, move the line
or the denominator, and return what you find, whether it agrees or not.

*The thesis awaits the world's acceptance.*
