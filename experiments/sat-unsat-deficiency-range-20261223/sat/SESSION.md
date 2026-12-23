# SAT deficiency across the full range 0 to 1 — one line moves, everything else fixed

*Date: 2026-12-23. Inputs: none; every case is generated inside
`run_session.py` from the declared seeds. Every number below is produced
by that script; nothing is typed by hand.*

## 1. Declaration (written before any result, then frozen)

Reservation, first and in both directions: a deficiency of exactly 0 with
independent verification proves only that this one generated case is
satisfiable by this one key; a deficiency above 0 proves nothing about
unsatisfiability, only that this solver, inside this budget, did not reach
0. The sweep itself is monotone by construction and is not evidence for
anything; what is measured is where the cases enter, and whether the
verification route catches planted wrong keys.

- **Question (γ, goal):** as the permitted-deficiency line δmax moves
  across the full range 0 to 1, where do generated threshold 3-SAT cases
  enter, under one fixed solver and one fixed budget, and can independent
  verification reject every planted wrong key that claims δ = 0?
- **Inclination (μ):** to completion. The solver leans toward satisfying
  the currently unsatisfied clauses: at each step it picks one unsatisfied
  clause and flips the variable in it whose flip leaves the fewest
  unsatisfied clauses, with a declared random-walk probability of 0.10 of
  flipping a random variable of that clause instead.
- **Archive (A):** no external data. Every case is generated inside the
  script from declared seeds. Constants, one table for the whole session:
  variables n = 50; clauses m = 213 per case (clause/variable ratio 4.26,
  the threshold region, hard); main cases N = 200, seeds 2026122301 to
  2026122500 in order; planted-SAT easy controls 50, seeds 2026122401 to
  2026122450; flip budget 20,000 flips per case, restart from a fresh
  seeded random assignment every 2,000 flips, best assignment kept; one
  operation is one variable flip. A clause is 3 distinct variables with
  independent random signs. The initial state of each case is the first
  restart assignment, before any flip.
- **Reference / denominator (π):** deficiency δ of an assignment is
  (unsatisfied clauses) divided by 213 clauses. Every pass fraction is
  divided by its own stated denominator: 200 main cases, 50 planted
  controls, or the exact number of planted-wrong keys constructed. No
  pooled ratio is used in any verdict. Seen and novel are not mixed:
  every main case is novel, generated once, never recognised from an
  archive.
- **Factor that moves:** δmax only, from 0.000 to 1.000 in steps of 0.001
  for the curve and 0.01 for the printed table. The two curves are two
  fixed states of the same cases (initial assignment; best assignment
  after the fixed budget), each swept over the same moving line.
- **Factors held fixed:** n, m, ratio, seeds, solver, walk probability,
  restart length, flip budget, and the definition of δ. Nothing is tuned
  after seeing a result.
- **Test shape:** one-sided shortfall allowance. A case passes a line
  when its δ is at most δmax. δmax = 0 is the exactness gate.
- **Sign convention:** δ is a shortfall fraction in the range 0 to 1;
  δ = 0 means every clause satisfied; excess below 0 is impossible by
  this definition and is declared as such, not hidden.
- **Line type:** shortfall allowance for δmax above 0; exactness gate at
  δmax = 0.
- **δmax:** the full range 0 to 1, swept as declared above; the named
  reading lines are 0, 0.01, 0.03, 0.10, 0.125 and 1.
- **Verification (V):** an independent evaluator, written separately from
  the solver, recomputes the unsatisfied-clause count directly from the
  clause list and the assignment bits. A SAT claim is accepted only when
  V counts 0 unsatisfied clauses. V can reject a case that passes any
  δmax line, and it is run on every reported assignment and every control.
- **Control:** four controls, each able to fail. (1) Planted wrong key:
  for every verified δ = 0 case, flip one variable so at least one clause
  breaks, keep the claim "SAT, δ = 0", and run V on that wrong key itself;
  V must reject every one. (2) False zero: for every case with δ above 0,
  claim δ = 0 for its best assignment; V must reject every one.
  (3) Shuffled archive: permute the variable labels in the clauses of
  every verified δ = 0 case while keeping the key unpermuted, claim SAT;
  V should reject at least 90 percent. (4) Easy planted SAT: 50 cases
  generated so a planted assignment satisfies all 213 clauses; V must
  accept the planted key 50 of 50, or the instrument itself is broken.
- **Prediction:** [known before the run] pass counts never decrease as
  δmax grows, and reach 200 of 200 at δmax = 1; the initial δ sits near
  0.125, since a random assignment leaves about one clause in eight
  unsatisfied. [known before the run] controls 1, 2 and 4 behave as
  stated if V is correct; they test the instrument, not the world.
  [open] the solver reaches δ = 0, verified by V, in 30 to 60 percent of
  the 200 cases. [open] the median solver δ is at most 0.01.
  [open] at least 90 percent of cases pass by δmax = 0.03.
  [open] control 3 rejects at least 90 percent of shuffled-archive keys.
- **Losing condition:** each open prediction loses on its own: the
  δ = 0 fraction outside 30 to 60 percent loses the first; a median δ
  above 0.01 loses the second; fewer than 90 percent passing at
  δmax = 0.03 loses the third; shuffled-archive rejection below
  90 percent loses the fourth. Any control 1, 2 or 4 failure loses the
  instrument claim entirely and the session reports that first.
  Budget-exhausted cases are never dropped or censored out: their best δ
  inside the budget enters every denominator, and their satisfiability
  stays unknown, stated as unknown.

---

## 2. Result: the map of entry points

Solver state, exact entry lines (δ = unsatisfied clauses / 213;
pass denominator 200 cases):

| Line δmax | Passing | What entered at this line |
|---:|---:|---|
| 0.000000 (0 unsat / 213) | 114 / 200 | 114 case(s) enter here |
| 0.004695 (1 unsat / 213) | 197 / 200 | 83 case(s) enter here |
| 0.009390 (2 unsat / 213) | 200 / 200 | 3 case(s) enter here |

Printed sweep table (initial state and solver state; full 0.001-step
curve in `sweep.csv`, denominator 200 cases throughout):

| δmax | Initial passing | Solver passing |
|---:|---:|---:|
| 0.00 | 0 / 200 | 114 / 200 |
| 0.01 | 0 / 200 | 200 / 200 |
| 0.02 | 0 / 200 | 200 / 200 |
| 0.03 | 0 / 200 | 200 / 200 |
| 0.04 | 0 / 200 | 200 / 200 |
| 0.05 | 0 / 200 | 200 / 200 |
| 0.06 | 0 / 200 | 200 / 200 |
| 0.07 | 0 / 200 | 200 / 200 |
| 0.08 | 3 / 200 | 200 / 200 |
| 0.09 | 10 / 200 | 200 / 200 |
| 0.10 | 23 / 200 | 200 / 200 |
| 0.11 | 44 / 200 | 200 / 200 |
| 0.12 | 81 / 200 | 200 / 200 |
| 0.13 | 107 / 200 | 200 / 200 |
| 0.14 | 138 / 200 | 200 / 200 |
| 0.15 | 164 / 200 | 200 / 200 |
| 0.20 | 199 / 200 | 200 / 200 |
| 0.25 | 200 / 200 | 200 / 200 |
| 0.30 | 200 / 200 | 200 / 200 |
| 0.35 | 200 / 200 | 200 / 200 |
| 0.40 | 200 / 200 | 200 / 200 |
| 0.45 | 200 / 200 | 200 / 200 |
| 0.50 | 200 / 200 | 200 / 200 |
| 0.55 | 200 / 200 | 200 / 200 |
| 0.60 | 200 / 200 | 200 / 200 |
| 0.65 | 200 / 200 | 200 / 200 |
| 0.70 | 200 / 200 | 200 / 200 |
| 0.75 | 200 / 200 | 200 / 200 |
| 0.80 | 200 / 200 | 200 / 200 |
| 0.85 | 200 / 200 | 200 / 200 |
| 0.90 | 200 / 200 | 200 / 200 |
| 0.95 | 200 / 200 | 200 / 200 |
| 1.00 | 200 / 200 | 200 / 200 |

The verdicts move almost entirely at the left edge of the range. The
solver reaches the exactness gate δmax = 0 in 114 of 200
cases (57.0%), each verified independently by V; by
δmax = 0.03, 200 of 200 pass (100.0%); the largest
solver δ in the whole set is 0.009390
(2 unsatisfied of 213 clauses),
so from there to δmax = 1 nothing moves at all. The initial random
assignments sit where the declaration said they would: median initial
δ = 0.126761 against the known one-in-eight expectation, and
they enter around δmax = 0.125 (91 of 200 passing there).
Median solver δ = 0.000000; median flips executed =
6396 of the 20,000 budget
(cases that reach δ = 0 stop early; budget-exhausted cases keep their
best δ and stay in every denominator).

## 3. Groups

| Group | Meaning | Cases |
|---|---|---|
| **A — use** | δ = 0, verified by V; a real key for that case | 114 of 200 |
| **B — test in reality first** | 0 below δ at most 0.01; near the gate, worth more budget or another solver before any claim | 86 of 200 |
| **C — avoid** | passed a claim, but wrong, caught by V | planted wrong keys 114 of 114 rejected; false-zero claims 86 of 86 rejected; shuffled-archive keys 114 of 114 rejected |
| **E — boundary** | honest failure inside the budget, δ above 0.03; marks the map, proves nothing about unsatisfiability | 0 of 200 |
| **Edge** | within 0.01 of the exactness gate without crossing it; the unknown is decided here | 86 of 200 (same cases as B, read from the gate side) |

## 4. The factor that moved

| Factor moved | Verdicts flipped | Reading |
|---|---:|---|
| δmax 0 → 1 (solver state) | 86 of 200 | every case that missed the gate enters by δmax = 0.0094; the rest of the range to 1 is empty |
| δmax 0 → 1 (initial state) | 200 of 200 | initial assignments enter around δmax = 0.125, as declared known |

Against the declaration: [open] δ = 0 fraction 57.0% inside
30–60 percent — held. [open] median solver δ
0.000000 at most 0.01 — held. [open] passing by
δmax = 0.03 is 100.0%, at least 90 percent — held.
[open] shuffled-archive rejection 100.0% of 114,
at least 90 percent — held. Instrument controls: planted
wrong keys rejected 114 of 114, false-zero
claims rejected 86 of 86, planted-SAT
keys accepted 50 of 50 (solver also solved
50 of 50 planted cases inside the same
budget, separate denominator). Instrument claim:
held.

## 5. New, fixed, still open

- **New:** the full-range entry map for threshold SAT under one fixed
  solver: where cases enter between δmax = 0 and δmax = 1, with the
  initial state swept on the same lines, and planted-wrong controls run
  through V itself.
- **Fixed:** no earlier problem is repaired here; this session adds the
  0-to-1 sweep reading beside the earlier single-line readings.
- **Still open:** the satisfiability of every case with δ above 0
  (86 of 200); whether more budget, a different
  inclination, or an exact solver moves them to the gate; and whether
  the same entry shape holds at other ratios and sizes.

## 6. Reservations, last

These are generated cases at one size and one ratio, solved by one
local-search inclination inside one budget; the entry map describes that
declared operation, not SAT in general and not a proof in either
direction. δ above 0 is a statement about the search, never about the
case. The monotone sweep shape is known before the run and carries no
evidence; the measured content is the entry positions, the δ = 0 count,
and the control rejections. A different solver or budget would draw a
different map, and that difference is itself worth measuring.

*The thesis awaits the world's acceptance.*

**Deficiency sentence:** the deficiency here is δ = unsatisfied clauses /
213, the line δmax was swept from 0 to 1 with everything else
fixed, and 114 of 200 keys crossed the exactness gate
under independent verification while every planted wrong key was
rejected — now try it yourself: rerun `run_session.py`, move one factor
(the budget, the ratio, the inclination), declare your line before you
run, and send back where your cases enter.
