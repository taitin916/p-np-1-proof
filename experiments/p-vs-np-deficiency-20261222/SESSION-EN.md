# P ≠ NP inside deficiency theory — size moves, with one added factor per sweep

*Date: 2026-12-22. Inputs: repository-generated SAT, knapsack/subset-sum,
graph-colouring, and exact-cover instances only. Every number in the later
sections will be produced by the session script; nothing will be typed by
hand.*

---

## 1. Declaration (written before any result, then frozen)

**Reservation, stated first:** this experiment is not a proof of P = NP and
not a proof of P ≠ NP, in either direction. It measures, at finite sizes and
under the declarations below, whether deficiency falls toward zero as factors
are added or remains above a floor. A finite measurement can support or weaken
a reading inside deficiency theory; it cannot settle the asymptotic question.

- **Question (γ, goal):** As instance size `n` grows and factors are added one
  at a time — archive size, inclination/search order, an independent
  verifier, then a transfer archive — does deficiency `δ` on archive-novel cases fall to zero, or does
  a floor remain that the added factors do not remove?
- **Inclination (μ):** Toward the reading that can lose: the search leans
  first toward archive-novel, hard-region cases, because those are the cases
  where a floor, if one exists, must appear. Seen cases are reported, but they
  are not allowed to carry the conclusion.
- **Archive (A):** Only data and generators already in the repository
  `p-np-1-proof`: generated SAT from
  `01-proof-thesis/experiments/wider-record/sat-methods/` and
  `02-deficiency-thesis/examples/sat/`; knapsack and subset-sum from
  `01-proof-thesis/experiments/wider-record/knapsack-subset-sum/` and the
  corresponding `02-deficiency-thesis/examples/` folders; graph colouring
  from `01-proof-thesis/experiments/wider-record/colouring-scheduling/` and
  `02-deficiency-thesis/examples/graph-colouring/`; exact cover from
  `01-proof-thesis/experiments/wider-record/exact-cover-sudoku/` and
  `02-deficiency-thesis/examples/exact-cover/`. No file from outside the
  repository is admitted, and SATLIB is explicitly excluded. Seeds, generator
  parameters, and the constants table are recorded by the script before any
  case is solved.
- **Reference / denominator (π):** Two denominators, declared beside every
  number. For deficiency, π is all cases in the same cell — same family, same
  `n`, same sweep level, and same seen/novel class — so seen and novel rates
  never share a denominator. For effort, π is `n²` declared operations, and
  raw declared operations are reported beside the normalized value. Effort is
  counted in declared operations, not wall-clock time.
- **Factor that moves:** Instance size `n` moves in every sweep. Exactly one
  additional factor moves per sweep: sweep 1 moves archive size
  `K ∈ {0, 1, 5, 20, 100}` prior presentations; sweep 2 moves
  inclination/search order between the declared undirected order and the
  declared directed order for each family; sweep 3 moves the independent
  verifier between absent and present; sweep 4, the **transfer archive**,
  moves `K ∈ {0, 1, 5, 20, 100}` solved training cases from the same
  distribution, from which a search order is learned by the declared method
  below and then applied to archive-novel test cases. No sweep moves two
  added factors at once. Sweep 1 remains the matching-only archive exactly
  as declared below; sweep 4 is a separate factor and does not change it.
- **Factors held fixed:** The four families; the generator distributions and
  seeds; the effort budget `B(n) = 25n²` declared operations per case; the
  definition of seen versus novel; the δ lines; and, inside each sweep, every
  added factor except the one named for that sweep. Fixed levels are named
  now: sweep 1 holds undirected order, transfer `K = 0`, and V present;
  sweep 2 holds matching-archive `K = 0`, transfer `K = 0`, and V present
  while order moves; sweep 3 holds matching-archive `K = 0`, undirected
  order, and transfer `K = 0` while V moves absent/present; sweep 4 holds
  matching-archive `K = 0` and V present while transfer `K` moves, with the
  learned order replacing undirected order (at `K = 0` it is undirected).
  "V absent" means no independent verifier rejects a returned certificate
  during the run; final scoring against the reference verdict still applies,
  so a wrong verdict is still incorrect in `δ`.
- **Seen / novel separation:** A case is *seen* only if it is an exact repeat,
  or a repeat under the family's declared canonical renaming, of a case already
  admitted to the archive. Every other case is *novel*, including cases from
  the same generator and distribution. Every result is reported separately for
  seen and novel cases; no pooled rate is used for any verdict. Canonical
  renaming means exactly these label changes and no others: SAT, permute
  variable labels, flip a variable's sign everywhere, and reorder clauses
  and literals; knapsack, permute items, preserving each `(weight, value)`
  pair and capacity; subset-sum, permute integers, preserving target;
  colouring, permute vertex labels, preserving adjacency and `k`; exact
  cover, permute universe elements and subsets, preserving subset size and
  count. Recognition requires an exact isomorphism under the family's
  renaming, verified element by element; a fingerprint match alone is not
  recognition, and lookup plus isomorphism-check operations are counted.
- **Sizes, and what `n` means in each family:** SAT: `n` is the number of
  Boolean variables, `n ∈ {40, 60, 80, 100}`, random 3-SAT at clause/variable
  ratio `4.26`, generated as in the repository's `gen_random`. Knapsack:
  `n` is the number of items, `n ∈ {30, 45, 60, 75}`. Subset-sum: `n` is
  the number of integers, `n ∈ {28, 40, 52, 64}`. Graph colouring: `n` is
  the number of vertices, `n ∈ {60, 90, 120, 150}`, random graphs at edge
  probability `p = 0.35` with `k = 3` colours, as in the repository's
  random family; this current setting has average degree
  `(n−1)p ∈ {20.65, 31.15, 41.65, 52.15}`, far above the 3-colourability
  threshold region near average degree `4.6`, so it is the deep
  uncolourable, easy-side region, not the hard threshold region, and its
  predictions are **[known before the run]**. A second colouring arm is
  added at the threshold, `p = 4.6/(n−1)` for the same `n` values and
  `k = 3`, so average degree is approximately `4.6` at every size; its
  predictions are **[open]**. Exact cover (X3C): `n` is the universe size,
  `n ∈ {36, 48, 60, 72}`, random 3-uniform subsets with subset count
  `m = n`, as in the repository's primary arm; this current setting has
  average element degree `3m/n = 3`, below the cover-emergence region, so
  it is the sparse no-cover, easy-side region, not the hard threshold
  region, and its predictions are **[known before the run]**. A second
  exact-cover arm is added at the threshold setting `m = 2n` subsets for
  the same `n` values, average element degree `6`; its predictions are
  **[open]**. Threshold-arm cells are reported separately from current-arm
  cells and never pooled with them. The largest tested `n` in
  every prediction and losing condition means the largest value in that
  family's list, per family, never pooled across families.
- **Why these sizes and this budget give both hypotheses a real chance:**
  This is declared scaling reasoning, not a measurement, and no case was run
  to choose it. At a phase/threshold region, exact search effort is expected
  to grow exponentially in `n` with an unknown family-and-order coefficient,
  while `B(n) = 25n²` grows only quadratically; enlarging the largest `n`
  therefore moves the threshold arms from the region where a quadratic budget
  is plausibly ample into the region where the unknown exponential coefficient
  decides whether most novel cases finish. A learned order can change that
  coefficient and the constant, so H= can still win if transfer brings novel
  `δ at most 0.01` at the largest `n`; H≠ can win if the coefficient remains large
  enough that novel `δ at least 0.10` for every `K at most 100`. Neither outcome is forced
  by construction at these sizes: the budget is not so large that finishing is
  guaranteed by the declared operation model, and not so small that even the
  smallest size is censored by definition. The known easy arms and the two
  DP-polynomial families are excluded from this justification and from
  hypothesis evidence, exactly as declared below.
- **Cases per cell:** Every cell — one family, one `n`, one sweep level,
  one seen/novel class — contains exactly `100` cases, generated with the
  exact seeds declared above. No verdict, rate, or median is reported from a
  cell with fewer than `100` cases; if generation or reference verdicts
  cannot fill a cell to exactly `100`, that cell is reported as unfilled,
  not merged with another and not topped up with another seed.
- **What the archive transfers to a novel case:** Nothing but the lookup
  itself. The archive stores exact and canonical-renaming fingerprints to
  verdict and certificate; a novel case, by the separation declared above,
  matches no stored fingerprint, so no verdict, certificate, ordering, or
  learned clause crosses to it. The only cost a novel case pays the archive
  is the fingerprint lookup, counted in its operations. Therefore every
  prediction about the effect of archive size `K` on novel cases is
  **[known before the run]**: novel `δ` and novel search effort are
  identical at every `K`, up to the counted lookup cost, by construction.
  The `K` sweep measures seen-case recognition and the lookup price; it is
  not evidence about novel cases for either hypothesis. This paragraph is
  sweep 1 only. In sweep 4 the archive transfers something else, declared
  next, and that transfer is **[open]**.
- **Transfer archive (sweep 4), declared learning method:** For each family,
  size `n`, arm, and `K`, the training archive is `K` cases solved exactly
  from the same generator distribution as the novel test cell, disjoint
  from every test case by seed and fingerprint. Only a search order is
  learned; no verdict, certificate, clause, subset, colouring, or solution
  crosses to a novel case. The learned order is frozen before the novel
  cell is solved, and its learning cost is reported separately, never
  hidden inside novel effort. Declared method per family: SAT learns one
  non-negative weight for occurrence count and one for polarity imbalance
  from the solved training cases, choosing the pair on the declared grid
  `{0, 0.5, 1, 2}²` that minimises median training operations, then orders
  novel variables by the resulting score with majority phase; knapsack
  learns the exponent `α ∈ {0, 0.5, 1, 1.5, 2}` in the item score
  `value/weight^α` minimising median training nodes; subset-sum learns the
  same exponent form on integer size relative to `target/n`, minimising
  median training nodes; graph colouring learns the coefficient
  `β ∈ {0, 0.5, 1, 2, 4}` weighting degree against saturation in the
  DSATUR score, minimising median training assignment attempts; exact
  cover learns the coefficient `β ∈ {0, 0.5, 1, 2, 4}` weighting element
  frequency against candidate count in the MRV branch score, minimising
  median training nodes. Ties take the smallest grid value. At `K = 0` the
  order is the family's undirected order. Whether this learned order
  transfers to novel cases is **[open]**; it is the only archive factor in
  this session that can change novel `δ` or novel effort.
- **Solver, operation, and directed order, per family:** One declared
  operation is one inspected unit in the family's own model, counted by the
  script, never wall-clock time; operations are comparable only inside a
  family. SAT: the repository's CDCL solver; one operation is one clause
  inspection during propagation or conflict analysis; undirected order is
  lowest-index unassigned variable, directed order is highest occurrence
  count with phase saving. Knapsack: exact branch-and-bound DFS; one
  operation is one DFS node; undirected order is input item order, directed
  order is descending value/weight density. Subset-sum: exact DFS decision;
  one operation is one DFS node; undirected order is ascending integers,
  directed order is descending integers. Graph colouring: exact
  backtracking; one operation is one assignment attempt (vertex-colour
  trial with its neighbour check); undirected order is input vertex order,
  directed order is DSATUR (highest saturation, tie-broken by degree).
  Exact cover: exact backtracking (Algorithm X form); one operation is one
  recursive node plus one per branch trial; undirected order branches on
  the smallest-index uncovered element (`first`), directed order branches
  on the uncovered element with fewest candidate subsets (`mrv`).
- **Knapsack/subset-sum weight ranges, and their known status:** Knapsack
  weights are integers in `1..50` and values integers in `1..100`, capacity
  `50%` of total weight, matching the repository example's ranges.
  Subset-sum integers are in `1..100`, target at half the total sum,
  matching the repository example's range. With these bounded ranges,
  capacity and total sum grow linearly in `n`, so exact dynamic
  programming is polynomial in `n` for both families: the optimum and the
  decision are reachable in `O(n²)` DP cells. **[known before the run]**
  These two families therefore cannot show a deficiency floor: any failure
  of the DFS solver inside the budget is a deficiency of that solver and
  its order, not of the problem, and their results are harness checks, not
  evidence for H≠. DP is the reference for their exact optimum/decision.
- **Pigeonhole status:** **[known before the run]** Pigeonhole UNSAT
  (`p ∈ {6, 8, 10, 12}` pigeons, `p−1` holes, `100` cases at each `p`, as in the repository's `gen_php`) is hard for
  resolution-based solvers by known lower bounds, and its verdict is UNSAT
  by construction. It is a control on the harness and on budget censoring,
  not an open measurement, and it is reported separately from the random
  SAT cells.
- **Budget-exhausted cases, medians, and slopes:** A case that exhausts
  `B(n)` is censored: it counts as a failure in `δ`, and its effort enters
  the cell median as `B(n)`, explicitly a lower bound on its true effort,
  never as a finished solve and never dropped. The censored fraction of
  every cell is reported beside its median. If more than `50%` of the
  novel cases at any tested `n` are censored, the median at that `n` is
  reported as **censored**, no log–log effort slope is computed across a
  censored median, and any prediction or losing condition depending on
  that slope is reported as **censored**, not as won or lost.
- **UNSAT reference verdicts:** The reference verdict for a generated SAT
  case comes from the repository's exact CDCL solver run without the
  session budget, cross-checked by DPLL on the same instance; planted cases
  carry their planted assignment, verified clause by clause, and
  pigeonhole cases are UNSAT by construction. If the reference itself does
  not finish under the declared reference cap of `100,000,000` declared operations per case, applied separately to the exact CDCL reference and to the DPLL cross-check, the case has no
  reference verdict: it is excluded from every cell before solving begins,
  counted and reported as reference-undecided, and never counted as a
  success, a failure, or a censored case in `δ`. The same rule applies to
  uncolourable and no-cover reference verdicts in their families.
- **Test shape:** Efficiency under a fixed budget, one-sided. A case succeeds
  only if a correct verdict or optimum is produced within `B(n)` and, where a
  certificate exists, the certificate verifies. Failure to finish inside the
  budget is a failure, recorded as such, not removed.
- **Sign convention:** `δ = 1 − (verified correct cases / cases in the cell)`.
  `δ = 0` means every case in the cell was solved and verified inside the
  budget. `δ greater than 0` is shortfall. `δ less than 0` is impossible under this definition;
  if it appears, it is an accounting error and the session stops for repair.
  Effort deficiency is reported separately as median declared operations per
  query divided by `n²`; it is never averaged into δ.
- **Line type:** Shortfall allowance for `δmax greater than 0`, with `δmax = 0` as the
  exactness gate.
- **δmax:** Lines `0`, `0.001`, `0.01`, `0.05`, `0.10`, and `0.25`, applied
  separately to seen and novel cells. The decisive predeclared line for the
  hypotheses is `δmax = 0.01` on novel cases at the largest tested `n`.
- **Verification (V):** An independent route per family: SAT assignments are
  checked clause by clause and UNSAT claims require the declared exact
  reference verdict; knapsack/subset-sum solutions are re-summed and compared
  with the exact optimum; colourings are checked edge by edge; exact covers
  are checked for every element covered exactly once. V can reject a case that
  passes a δ line, and a rejected case counts as incorrect.
- **Control:** Controls, each able to fail. (1) Known-easy planted cases:
  `100` planted cases per family at each tested `n`, reported as separate
  control cells and never pooled with random cells — planted-assignment
  SAT, planted-optimum knapsack, planted-target subset-sum,
  planted-3-colouring, and planted exact cover. They must succeed; if they
  do not, the harness is broken. (2) Known-hard cases —
  phase-transition generated SAT, pigeonhole UNSAT at
  `p ∈ {6, 8, 10, 12}`, and the threshold arms of colouring and exact
  cover — are included and may fail; their failure is data, not a harness
  error. (3) A deliberate error is planted in the data itself: a corrupted
  certificate and a wrong recorded verdict are inserted into the archive,
  and V is run on both. If V accepts either, the session is invalid and no
  hypothesis verdict is reported. (4) The label-shuffled archive negative
  control runs on **seen** cases: verdicts and certificates are deranged
  among seen cases so no case receives its own record. The true archive
  must win on seen cases — seen `δ = 0` at lookup cost — and V must reject
  every shuffled verdict or certificate that is wrong for the case it is
  attached to; if V accepts a wrong shuffled record, or the shuffled
  archive matches the true archive's seen success rate, the session is
  invalid and no hypothesis verdict is reported. (5) In sweep 4, a
  shuffled-learned order is the negative control: the same `K` training
  cases and the same learning grid, but with the learned scores permuted
  before application to the novel cell. Transfer is counted only if the
  true learned order beats the shuffled-learned order at the largest `n`
  by at least `0.05` in novel `δ` or at least `20%` in median novel
  effort; otherwise the transfer claim is reported as not separated from
  its negative control, whatever either hypothesis predicted.
- **Hypotheses and numeric predictions:** Each prediction is marked
  **[known before the run]** or **[open]**. Only open predictions are measured
  as evidence; known ones are checks on the harness.
  - **H= — the equality reading inside the system:** after the archive is
    built, effort per new query approaches a constant and δ falls to zero.
    Predictions: **[open]** at the largest tested `n` and transfer-archive `K = 100` in sweep 4, novel
    `δ at most 0.01`; **[open]** median declared operations per novel query at the
    largest `n` are at most twice those at the smallest `n`, with log–log
    slope of effort against `n` at most `0.25`; **[open]** moving transfer-archive `K` from 20 to 100 either reduces novel δ by at least 50% relative or brings it to `δ at most 0.01`, and beats the shuffled-learned control by the margin declared in the controls; **[known before the run]** exact seen repeats are recognised
    from the archive at lookup cost, so seen `δ = 0` is expected by
    construction and proves nothing about novel cases.
  - **H≠ — the floor reading:** effort on archive-novel cases grows faster
    than any polynomial in `n`, however large the archive grows, and a
    deficiency floor remains. Predictions: **[open]** at the largest tested
    `n`, novel `δ at least 0.10` for every transfer-archive `K at most 100` in sweep 4; **[open]** the effort needed
    to reach novel `δ at most 0.01` has log–log slope at least `3` against `n`, or
    is censored by the budget `B(n)` in at least 50% of novel cases at the
    largest `n`; **[open]** moving transfer-archive `K` from 20 to 100 improves novel δ by less than 20% relative, and the true learned order does not beat the shuffled-learned control by the declared margin at the largest `n`; **[known before the run]** seen cases may still
    reach `δ = 0`, because archive recognition of repeats is compatible with
    both hypotheses and decides neither.
  - **[known before the run]** Current-arm colouring (`p = 0.35`) and
    current-arm exact cover (`m = n`) sit on the easy side of their
    thresholds, as declared with the sizes; their `δ` values are harness
    checks and are not evidence for either hypothesis. **[open]** The
    threshold arms — colouring at average degree approximately `4.6` and
    exact cover at `m = 2n` — are where H= and H≠ predictions above are
    measured for those two families.
  - **[known before the run]** The verifier sweep cannot reduce search effort;
    it can only add checking cost and reject wrong cases. Any apparent effort
    reduction from adding V is an accounting error.
  - **[open]** Whether directed inclination changes novel δ by more than
    `0.05` at fixed `n`, `K`, and budget.
- **Losing conditions:** H= loses if, at the two largest tested sizes and
  transfer-archive `K = 100` in sweep 4, novel `δ greater than 0.05`, or if the log–log slope of median novel effort
  against `n` exceeds `1`. H≠ loses if, at the largest tested `n` and
  transfer-archive `K = 100` in sweep 4, novel `δ at most 0.01` with effort slope at most `1`, or if median
  novel effort grows by no more than a factor of `4` across the full tested
  size range while novel `δ at most 0.01`. Results between these conditions are
  reported as undecided at these sizes, not rounded toward either hypothesis.
  If any control fails in the way declared above, the session reports the
  control failure first and gives no hypothesis verdict.

---

## 2. Result: the map of entry points

Goal beside every number: verified correct verdict/optimum inside
`B(n) = 25n²` declared operations. Denominator π for δ is the 100 cases of
the same cell (same arm, n, sweep level, seen/novel class); effort π is n².
Seen and novel are never pooled. Controls valid: True.
Planted easy cases all succeed: True.
Deliberate/shuffled wrong records accepted by V:
0 /
0.

| Arm (π = 100 novel cases per cell) | δ K=20, largest n | δ K=100, largest n | shuffled δ | slope | verdict |
|---|---:|---:|---:|---:|---|
| sat | 0 | 0 | 0.51 | 3.876 | H= loses at these sizes; floor reading stands |
| colouring-threshold | 0 | 0 | 0.33 | 3.1 | H= loses at these sizes; floor reading stands |
| exact-cover-threshold | 0 | 0 | 0 | 1.298 | both losing conditions triggered; reported as undecided |

Entry points (novel cells passing each δmax line, of the filled novel cells
in that sweep):

| Sweep | δmax | passing | filled novel cells |
|---:|---:|---:|---:|
| 1 | 0 | 75 | 140 |
| 1 | 0.001 | 75 | 140 |
| 1 | 0.01 | 75 | 140 |
| 1 | 0.05 | 90 | 140 |
| 1 | 0.1 | 95 | 140 |
| 1 | 0.25 | 100 | 140 |
| 2 | 0 | 43 | 56 |
| 2 | 0.001 | 43 | 56 |
| 2 | 0.01 | 43 | 56 |
| 2 | 0.05 | 46 | 56 |
| 2 | 0.1 | 47 | 56 |
| 2 | 0.25 | 48 | 56 |
| 3 | 0 | 30 | 56 |
| 3 | 0.001 | 30 | 56 |
| 3 | 0.01 | 30 | 56 |
| 3 | 0.05 | 36 | 56 |
| 3 | 0.1 | 38 | 56 |
| 3 | 0.25 | 40 | 56 |
| 4 | 0 | 128 | 147 |
| 4 | 0.001 | 128 | 147 |
| 4 | 0.01 | 128 | 147 |
| 4 | 0.05 | 133 | 147 |
| 4 | 0.1 | 134 | 147 |
| 4 | 0.25 | 136 | 147 |

## 3. Groups

| Group | Meaning | Cases |
|---|---|---|
| **A — use** | directed order and V present, verified | see sweep 2/3 directed and V-present cells in cells.csv |
| **B — test in reality first** | transfer archive where it separates from its shuffled control | see hypothesis table above |
| **C — avoid** | shuffled/wrong records and any order that passes a line but fails V | controls: wrong records rejected by V, counted above |
| **E — boundary** | censored cells at the largest n | censored fractions in cells.csv |
| **Edge** | cells with δ within 0.05 of the decisive 0.01 line | cells.csv, novel, largest n |

## 4. The factor that moved

| Factor moved | Reading |
|---|---|
| matching archive K (sweep 1) | novel δ unchanged by construction [known]; seen recognition at lookup cost |
| inclination/order (sweep 2) | directed vs undirected novel δ per arm in cells.csv |
| verifier V (sweep 3) | V adds checking cost, rejects wrong records; cannot reduce search effort [known] |
| transfer archive K (sweep 4) | the only archive factor that can move novel δ [open]; judged against shuffled-learned control |

Hypothesis verdicts per evidence arm are in the table in section 2.
Known arms (knapsack, subset-sum, current colouring, current exact cover)
are harness checks, not evidence, exactly as declared.

Decomposition of the flipped numbers: at the largest n, directed order
alone (sweep 2) already brings novel δ to the same value as transfer
K=100 in every evidence arm (cells.csv), because the declared transfer
grids contain directed-equivalent orders (SAT occurrence/polarity score,
colouring DSATUR weighting, exact-cover MRV at β=0). The transfer sweep
therefore measures parameter selection from training cases plus that
directed-order effect, not learning separated from inclination, except
where the shuffled-learned control separates it: SAT and
colouring-threshold separate by the declared margin, exact-cover-threshold
does not. H≠'s δ prediction (novel δ at least 0.10 at largest n for every
K) failed in all three evidence arms; its slope prediction (at least 3 or
censored) held for SAT and colouring-threshold and failed for
exact-cover-threshold. H= loses by its declared slope condition (slope
greater than 1) in all three arms, not by δ. Pigeonhole control: p=6
solved inside budget; p=8, 10, 12 censored by budget (results.json).

### sat (open)
| n | sweep | level | class | δ (π=100) | median ops | median/n² | censored |
|---:|---:|---|---|---:|---:|---:|---:|
| 40 | 1 | K=0 | novel | 0 | 1464 | 0.9147 | 0 |
| 40 | 1 | K=0 | seen | 0 | 1464 | 0.9147 | 0 |
| 40 | 1 | K=1 | novel | 0 | 1464 | 0.9153 | 0 |
| 40 | 1 | K=1 | seen | 0 | 340 | 0.2125 | 0 |
| 40 | 1 | K=5 | novel | 0 | 1464 | 0.9153 | 0 |
| 40 | 1 | K=5 | seen | 0 | 340 | 0.2125 | 0 |
| 40 | 1 | K=20 | novel | 0 | 1464 | 0.9153 | 0 |
| 40 | 1 | K=20 | seen | 0 | 340 | 0.2125 | 0 |
| 40 | 1 | K=100 | novel | 0 | 1464 | 0.9153 | 0 |
| 40 | 1 | K=100 | seen | 0 | 340 | 0.2125 | 0 |
| 40 | 2 | undirected | novel | 0 | 1464 | 0.9147 | 0 |
| 40 | 2 | undirected | seen | 0 | 1464 | 0.9147 | 0 |
| 40 | 2 | directed | novel | 0 | 1142 | 0.7141 | 0 |
| 40 | 2 | directed | seen | 0 | 1142 | 0.7141 | 0 |
| 40 | 3 | V-absent | novel | 0 | 1294 | 0.8084 | 0 |
| 40 | 3 | V-absent | seen | 0 | 1294 | 0.8084 | 0 |
| 40 | 3 | V-present | novel | 0 | 1464 | 0.9147 | 0 |
| 40 | 3 | V-present | seen | 0 | 1464 | 0.9147 | 0 |
| 40 | 4 | K=0 | novel | 0 | 1464 | 0.9147 | 0 |
| 40 | 4 | K=0 | seen | 0 | 1464 | 0.9147 | 0 |
| 40 | 4 | K=1 | novel | 0 | 1464 | 0.9147 | 0 |
| 40 | 4 | K=1 | seen | 0 | 1464 | 0.9147 | 0 |
| 40 | 4 | K=5 | novel | 0 | 1084 | 0.6772 | 0 |
| 40 | 4 | K=5 | seen | 0 | 1084 | 0.6772 | 0 |
| 40 | 4 | K=20 | novel | 0 | 839.5 | 0.5247 | 0 |
| 40 | 4 | K=20 | seen | 0 | 839.5 | 0.5247 | 0 |
| 40 | 4 | K=100 | novel | 0 | 1060 | 0.6625 | 0 |
| 40 | 4 | K=100 | seen | 0 | 1060 | 0.6625 | 0 |
| 60 | 1 | K=0 | novel | 0 | 6053 | 1.681 | 0 |
| 60 | 1 | K=0 | seen | 0 | 6053 | 1.681 | 0 |
| 60 | 1 | K=1 | novel | 0 | 6054 | 1.682 | 0 |
| 60 | 1 | K=1 | seen | 0 | 510 | 0.1417 | 0 |
| 60 | 1 | K=5 | novel | 0 | 6054 | 1.682 | 0 |
| 60 | 1 | K=5 | seen | 0 | 510 | 0.1417 | 0 |
| 60 | 1 | K=20 | novel | 0 | 6054 | 1.682 | 0 |
| 60 | 1 | K=20 | seen | 0 | 510 | 0.1417 | 0 |
| 60 | 1 | K=100 | novel | 0 | 6054 | 1.682 | 0 |
| 60 | 1 | K=100 | seen | 0 | 510 | 0.1417 | 0 |
| 60 | 2 | undirected | novel | 0 | 6053 | 1.681 | 0 |
| 60 | 2 | undirected | seen | 0 | 6053 | 1.681 | 0 |
| 60 | 2 | directed | novel | 0 | 3275 | 0.9097 | 0 |
| 60 | 2 | directed | seen | 0 | 3275 | 0.9097 | 0 |
| 60 | 3 | V-absent | novel | 0 | 5798 | 1.611 | 0 |
| 60 | 3 | V-absent | seen | 0 | 5798 | 1.611 | 0 |
| 60 | 3 | V-present | novel | 0 | 6053 | 1.681 | 0 |
| 60 | 3 | V-present | seen | 0 | 6053 | 1.681 | 0 |
| 60 | 4 | K=0 | novel | 0 | 6053 | 1.681 | 0 |
| 60 | 4 | K=0 | seen | 0 | 6053 | 1.681 | 0 |
| 60 | 4 | K=1 | novel | 0.02 | 5975 | 1.66 | 0.02 |
| 60 | 4 | K=1 | seen | 0.02 | 5975 | 1.66 | 0.02 |
| 60 | 4 | K=5 | novel | 0 | 2626 | 0.7293 | 0 |
| 60 | 4 | K=5 | seen | 0 | 2626 | 0.7293 | 0 |
| 60 | 4 | K=20 | novel | 0 | 3674 | 1.021 | 0 |
| 60 | 4 | K=20 | seen | 0 | 3674 | 1.021 | 0 |
| 60 | 4 | K=100 | novel | 0 | 3512 | 0.9757 | 0 |
| 60 | 4 | K=100 | seen | 0 | 3512 | 0.9757 | 0 |
| 80 | 1 | K=0 | novel | 0.14 | 4.054e+04 | 6.334 | 0.14 |
| 80 | 1 | K=0 | seen | 0.14 | 4.054e+04 | 6.334 | 0.14 |
| 80 | 1 | K=1 | novel | 0.14 | 4.054e+04 | 6.335 | 0.14 |
| 80 | 1 | K=1 | seen | 0 | 680 | 0.1062 | 0 |
| 80 | 1 | K=5 | novel | 0.14 | 4.054e+04 | 6.335 | 0.14 |
| 80 | 1 | K=5 | seen | 0 | 680 | 0.1062 | 0 |
| 80 | 1 | K=20 | novel | 0.14 | 4.054e+04 | 6.335 | 0.14 |
| 80 | 1 | K=20 | seen | 0 | 680 | 0.1062 | 0 |
| 80 | 1 | K=100 | novel | 0.14 | 4.054e+04 | 6.335 | 0.14 |
| 80 | 1 | K=100 | seen | 0 | 680 | 0.1062 | 0 |
| 80 | 2 | undirected | novel | 0.14 | 4.054e+04 | 6.334 | 0.14 |
| 80 | 2 | undirected | seen | 0.14 | 4.054e+04 | 6.334 | 0.14 |
| 80 | 2 | directed | novel | 0 | 1.012e+04 | 1.582 | 0 |
| 80 | 2 | directed | seen | 0 | 1.012e+04 | 1.582 | 0 |
| 80 | 3 | V-absent | novel | 0.14 | 4.02e+04 | 6.281 | 0.14 |
| 80 | 3 | V-absent | seen | 0.14 | 4.02e+04 | 6.281 | 0.14 |
| 80 | 3 | V-present | novel | 0.14 | 4.054e+04 | 6.334 | 0.14 |
| 80 | 3 | V-present | seen | 0.14 | 4.054e+04 | 6.334 | 0.14 |
| 80 | 4 | K=0 | novel | 0.14 | 4.054e+04 | 6.334 | 0.14 |
| 80 | 4 | K=0 | seen | 0.14 | 4.054e+04 | 6.334 | 0.14 |
| 80 | 4 | K=1 | novel | 0 | 1.343e+04 | 2.098 | 0 |
| 80 | 4 | K=1 | seen | 0 | 1.343e+04 | 2.098 | 0 |
| 80 | 4 | K=5 | novel | 0 | 9118 | 1.425 | 0 |
| 80 | 4 | K=5 | seen | 0 | 9118 | 1.425 | 0 |
| 80 | 4 | K=20 | novel | 0 | 9118 | 1.425 | 0 |
| 80 | 4 | K=20 | seen | 0 | 9118 | 1.425 | 0 |
| 80 | 4 | K=100 | novel | 0 | 9118 | 1.425 | 0 |
| 80 | 4 | K=100 | seen | 0 | 9118 | 1.425 | 0 |
| 100 | 1 | K=0 | novel | 0.52 | 2.5e+05 | 25 | 0.52 |
| 100 | 1 | K=0 | seen | 0.52 | 2.5e+05 | 25 | 0.52 |
| 100 | 1 | K=1 | novel | 0.52 | 2.5e+05 | 25 | 0.52 |
| 100 | 1 | K=1 | seen | 0 | 852 | 0.0852 | 0 |
| 100 | 1 | K=5 | novel | 0.52 | 2.5e+05 | 25 | 0.52 |
| 100 | 1 | K=5 | seen | 0 | 852 | 0.0852 | 0 |
| 100 | 1 | K=20 | novel | 0.52 | 2.5e+05 | 25 | 0.52 |
| 100 | 1 | K=20 | seen | 0 | 852 | 0.0852 | 0 |
| 100 | 1 | K=100 | novel | 0.52 | 2.5e+05 | 25 | 0.52 |
| 100 | 1 | K=100 | seen | 0 | 852 | 0.0852 | 0 |
| 100 | 2 | undirected | novel | 0.52 | 2.5e+05 | 25 | 0.52 |
| 100 | 2 | undirected | seen | 0.52 | 2.5e+05 | 25 | 0.52 |
| 100 | 2 | directed | novel | 0 | 2.941e+04 | 2.941 | 0 |
| 100 | 2 | directed | seen | 0 | 2.941e+04 | 2.941 | 0 |
| 100 | 3 | V-absent | novel | 0.52 | 2.5e+05 | 25 | 0.52 |
| 100 | 3 | V-absent | seen | 0.52 | 2.5e+05 | 25 | 0.52 |
| 100 | 3 | V-present | novel | 0.52 | 2.5e+05 | 25 | 0.52 |
| 100 | 3 | V-present | seen | 0.52 | 2.5e+05 | 25 | 0.52 |
| 100 | 4 | K=0 | novel | 0.52 | 2.5e+05 | 25 | 0.52 |
| 100 | 4 | K=0 | seen | 0.52 | 2.5e+05 | 25 | 0.52 |
| 100 | 4 | K=1 | novel | 0.52 | 2.5e+05 | 25 | 0.52 |
| 100 | 4 | K=1 | seen | 0.52 | 2.5e+05 | 25 | 0.52 |
| 100 | 4 | K=5 | novel | 0.23 | 8.194e+04 | 8.194 | 0.23 |
| 100 | 4 | K=5 | seen | 0.23 | 8.194e+04 | 8.194 | 0.23 |
| 100 | 4 | K=20 | novel | 0 | 4.32e+04 | 4.32 | 0 |
| 100 | 4 | K=20 | seen | 0 | 4.32e+04 | 4.32 | 0 |
| 100 | 4 | K=100 | novel | 0 | 4.32e+04 | 4.32 | 0 |
| 100 | 4 | K=100 | seen | 0 | 4.32e+04 | 4.32 | 0 |
| 100 | 4 | K=100-shuffled | novel | 0.51 | 2.5e+05 | 25 | 0.51 |
### knapsack (known)
| n | sweep | level | class | δ (π=100) | median ops | median/n² | censored |
|---:|---:|---|---|---:|---:|---:|---:|
| 30 | 1 | K=0 | novel | 0 | 2168 | 2.409 | 0 |
| 30 | 1 | K=0 | seen | 0 | 2168 | 2.409 | 0 |
| 30 | 1 | K=1 | novel | 0 | 2169 | 2.41 | 0 |
| 30 | 1 | K=1 | seen | 0 | 60 | 0.06667 | 0 |
| 30 | 1 | K=5 | novel | 0 | 2169 | 2.41 | 0 |
| 30 | 1 | K=5 | seen | 0 | 60 | 0.06667 | 0 |
| 30 | 1 | K=20 | novel | 0 | 2169 | 2.41 | 0 |
| 30 | 1 | K=20 | seen | 0 | 60 | 0.06667 | 0 |
| 30 | 1 | K=100 | novel | 0 | 2169 | 2.41 | 0 |
| 30 | 1 | K=100 | seen | 0 | 60 | 0.06667 | 0 |
| 30 | 2 | undirected | novel | 0 | 2168 | 2.409 | 0 |
| 30 | 2 | undirected | seen | 0 | 2168 | 2.409 | 0 |
| 30 | 2 | directed | novel | 0 | 112.5 | 0.125 | 0 |
| 30 | 2 | directed | seen | 0 | 112.5 | 0.125 | 0 |
| 30 | 3 | V-absent | novel | 0 | 2138 | 2.376 | 0 |
| 30 | 3 | V-absent | seen | 0 | 2138 | 2.376 | 0 |
| 30 | 3 | V-present | novel | 0 | 2168 | 2.409 | 0 |
| 30 | 3 | V-present | seen | 0 | 2168 | 2.409 | 0 |
| 30 | 4 | K=0 | novel | 0 | 2168 | 2.409 | 0 |
| 30 | 4 | K=0 | seen | 0 | 2168 | 2.409 | 0 |
| 30 | 4 | K=1 | novel | 0 | 99 | 0.11 | 0 |
| 30 | 4 | K=1 | seen | 0 | 99 | 0.11 | 0 |
| 30 | 4 | K=5 | novel | 0 | 99 | 0.11 | 0 |
| 30 | 4 | K=5 | seen | 0 | 99 | 0.11 | 0 |
| 30 | 4 | K=20 | novel | 0 | 99 | 0.11 | 0 |
| 30 | 4 | K=20 | seen | 0 | 99 | 0.11 | 0 |
| 30 | 4 | K=100 | novel | 0 | 99 | 0.11 | 0 |
| 30 | 4 | K=100 | seen | 0 | 99 | 0.11 | 0 |
| 45 | 1 | K=0 | novel | 0 | 8740 | 4.316 | 0 |
| 45 | 1 | K=0 | seen | 0 | 8740 | 4.316 | 0 |
| 45 | 1 | K=1 | novel | 0 | 8741 | 4.317 | 0 |
| 45 | 1 | K=1 | seen | 0 | 90 | 0.04444 | 0 |
| 45 | 1 | K=5 | novel | 0 | 8741 | 4.317 | 0 |
| 45 | 1 | K=5 | seen | 0 | 90 | 0.04444 | 0 |
| 45 | 1 | K=20 | novel | 0 | 8741 | 4.317 | 0 |
| 45 | 1 | K=20 | seen | 0 | 90 | 0.04444 | 0 |
| 45 | 1 | K=100 | novel | 0 | 8741 | 4.317 | 0 |
| 45 | 1 | K=100 | seen | 0 | 90 | 0.04444 | 0 |
| 45 | 2 | undirected | novel | 0 | 8740 | 4.316 | 0 |
| 45 | 2 | undirected | seen | 0 | 8740 | 4.316 | 0 |
| 45 | 2 | directed | novel | 0 | 167 | 0.08247 | 0 |
| 45 | 2 | directed | seen | 0 | 167 | 0.08247 | 0 |
| 45 | 3 | V-absent | novel | 0 | 8695 | 4.294 | 0 |
| 45 | 3 | V-absent | seen | 0 | 8695 | 4.294 | 0 |
| 45 | 3 | V-present | novel | 0 | 8740 | 4.316 | 0 |
| 45 | 3 | V-present | seen | 0 | 8740 | 4.316 | 0 |
| 45 | 4 | K=0 | novel | 0 | 8740 | 4.316 | 0 |
| 45 | 4 | K=0 | seen | 0 | 8740 | 4.316 | 0 |
| 45 | 4 | K=1 | novel | 0 | 163.5 | 0.08074 | 0 |
| 45 | 4 | K=1 | seen | 0 | 163.5 | 0.08074 | 0 |
| 45 | 4 | K=5 | novel | 0 | 167 | 0.08247 | 0 |
| 45 | 4 | K=5 | seen | 0 | 167 | 0.08247 | 0 |
| 45 | 4 | K=20 | novel | 0 | 163.5 | 0.08074 | 0 |
| 45 | 4 | K=20 | seen | 0 | 163.5 | 0.08074 | 0 |
| 45 | 4 | K=100 | novel | 0 | 163.5 | 0.08074 | 0 |
| 45 | 4 | K=100 | seen | 0 | 163.5 | 0.08074 | 0 |
| 60 | 1 | K=0 | novel | 0 | 2.219e+04 | 6.164 | 0 |
| 60 | 1 | K=0 | seen | 0 | 2.219e+04 | 6.164 | 0 |
| 60 | 1 | K=1 | novel | 0 | 2.219e+04 | 6.164 | 0 |
| 60 | 1 | K=1 | seen | 0 | 120 | 0.03333 | 0 |
| 60 | 1 | K=5 | novel | 0 | 2.219e+04 | 6.164 | 0 |
| 60 | 1 | K=5 | seen | 0 | 120 | 0.03333 | 0 |
| 60 | 1 | K=20 | novel | 0 | 2.219e+04 | 6.164 | 0 |
| 60 | 1 | K=20 | seen | 0 | 120 | 0.03333 | 0 |
| 60 | 1 | K=100 | novel | 0 | 2.219e+04 | 6.164 | 0 |
| 60 | 1 | K=100 | seen | 0 | 120 | 0.03333 | 0 |
| 60 | 2 | undirected | novel | 0 | 2.219e+04 | 6.164 | 0 |
| 60 | 2 | undirected | seen | 0 | 2.219e+04 | 6.164 | 0 |
| 60 | 2 | directed | novel | 0 | 214.5 | 0.05958 | 0 |
| 60 | 2 | directed | seen | 0 | 214.5 | 0.05958 | 0 |
| 60 | 3 | V-absent | novel | 0 | 2.213e+04 | 6.147 | 0 |
| 60 | 3 | V-absent | seen | 0 | 2.213e+04 | 6.147 | 0 |
| 60 | 3 | V-present | novel | 0 | 2.219e+04 | 6.164 | 0 |
| 60 | 3 | V-present | seen | 0 | 2.219e+04 | 6.164 | 0 |
| 60 | 4 | K=0 | novel | 0 | 2.219e+04 | 6.164 | 0 |
| 60 | 4 | K=0 | seen | 0 | 2.219e+04 | 6.164 | 0 |
| 60 | 4 | K=1 | novel | 0 | 214.5 | 0.05958 | 0 |
| 60 | 4 | K=1 | seen | 0 | 214.5 | 0.05958 | 0 |
| 60 | 4 | K=5 | novel | 0 | 214.5 | 0.05958 | 0 |
| 60 | 4 | K=5 | seen | 0 | 214.5 | 0.05958 | 0 |
| 60 | 4 | K=20 | novel | 0 | 214.5 | 0.05958 | 0 |
| 60 | 4 | K=20 | seen | 0 | 214.5 | 0.05958 | 0 |
| 60 | 4 | K=100 | novel | 0 | 214.5 | 0.05958 | 0 |
| 60 | 4 | K=100 | seen | 0 | 214.5 | 0.05958 | 0 |
| 75 | 1 | K=0 | novel | 0.01 | 5.315e+04 | 9.45 | 0.01 |
| 75 | 1 | K=0 | seen | 0.01 | 5.315e+04 | 9.45 | 0.01 |
| 75 | 1 | K=1 | novel | 0.01 | 5.316e+04 | 9.45 | 0.01 |
| 75 | 1 | K=1 | seen | 0 | 150 | 0.02667 | 0 |
| 75 | 1 | K=5 | novel | 0.01 | 5.316e+04 | 9.45 | 0.01 |
| 75 | 1 | K=5 | seen | 0 | 150 | 0.02667 | 0 |
| 75 | 1 | K=20 | novel | 0.01 | 5.316e+04 | 9.45 | 0.01 |
| 75 | 1 | K=20 | seen | 0 | 150 | 0.02667 | 0 |
| 75 | 1 | K=100 | novel | 0.01 | 5.316e+04 | 9.45 | 0.01 |
| 75 | 1 | K=100 | seen | 0 | 150 | 0.02667 | 0 |
| 75 | 2 | undirected | novel | 0.01 | 5.315e+04 | 9.45 | 0.01 |
| 75 | 2 | undirected | seen | 0.01 | 5.315e+04 | 9.45 | 0.01 |
| 75 | 2 | directed | novel | 0 | 292.5 | 0.052 | 0 |
| 75 | 2 | directed | seen | 0 | 292.5 | 0.052 | 0 |
| 75 | 3 | V-absent | novel | 0.01 | 5.308e+04 | 9.436 | 0.01 |
| 75 | 3 | V-absent | seen | 0.01 | 5.308e+04 | 9.436 | 0.01 |
| 75 | 3 | V-present | novel | 0.01 | 5.315e+04 | 9.45 | 0.01 |
| 75 | 3 | V-present | seen | 0.01 | 5.315e+04 | 9.45 | 0.01 |
| 75 | 4 | K=0 | novel | 0.01 | 5.315e+04 | 9.45 | 0.01 |
| 75 | 4 | K=0 | seen | 0.01 | 5.315e+04 | 9.45 | 0.01 |
| 75 | 4 | K=1 | novel | 0 | 387.5 | 0.06889 | 0 |
| 75 | 4 | K=1 | seen | 0 | 387.5 | 0.06889 | 0 |
| 75 | 4 | K=5 | novel | 0 | 292.5 | 0.052 | 0 |
| 75 | 4 | K=5 | seen | 0 | 292.5 | 0.052 | 0 |
| 75 | 4 | K=20 | novel | 0 | 292.5 | 0.052 | 0 |
| 75 | 4 | K=20 | seen | 0 | 292.5 | 0.052 | 0 |
| 75 | 4 | K=100 | novel | 0 | 292.5 | 0.052 | 0 |
| 75 | 4 | K=100 | seen | 0 | 292.5 | 0.052 | 0 |
| 75 | 4 | K=100-shuffled | novel | 0.02 | 5.906e+04 | 10.5 | 0.02 |
### subset-sum (known)
| n | sweep | level | class | δ (π=100) | median ops | median/n² | censored |
|---:|---:|---|---|---:|---:|---:|---:|
| 28 | 1 | K=0 | novel | 0 | 433 | 0.5523 | 0 |
| 28 | 1 | K=0 | seen | 0 | 433 | 0.5523 | 0 |
| 28 | 1 | K=1 | novel | 0 | 434 | 0.5536 | 0 |
| 28 | 1 | K=1 | seen | 0 | 56 | 0.07143 | 0 |
| 28 | 1 | K=5 | novel | 0 | 434 | 0.5536 | 0 |
| 28 | 1 | K=5 | seen | 0 | 56 | 0.07143 | 0 |
| 28 | 1 | K=20 | novel | 0 | 434 | 0.5536 | 0 |
| 28 | 1 | K=20 | seen | 0 | 56 | 0.07143 | 0 |
| 28 | 1 | K=100 | novel | 0 | 434 | 0.5536 | 0 |
| 28 | 1 | K=100 | seen | 0 | 56 | 0.07143 | 0 |
| 28 | 2 | undirected | novel | 0 | 433 | 0.5523 | 0 |
| 28 | 2 | undirected | seen | 0 | 433 | 0.5523 | 0 |
| 28 | 2 | directed | novel | 0 | 89 | 0.1135 | 0 |
| 28 | 2 | directed | seen | 0 | 89 | 0.1135 | 0 |
| 28 | 3 | V-absent | novel | 0 | 405 | 0.5166 | 0 |
| 28 | 3 | V-absent | seen | 0 | 405 | 0.5166 | 0 |
| 28 | 3 | V-present | novel | 0 | 433 | 0.5523 | 0 |
| 28 | 3 | V-present | seen | 0 | 433 | 0.5523 | 0 |
| 28 | 4 | K=0 | novel | 0 | 433 | 0.5523 | 0 |
| 28 | 4 | K=0 | seen | 0 | 433 | 0.5523 | 0 |
| 28 | 4 | K=1 | novel | 0 | 89 | 0.1135 | 0 |
| 28 | 4 | K=1 | seen | 0 | 89 | 0.1135 | 0 |
| 28 | 4 | K=5 | novel | 0 | 89 | 0.1135 | 0 |
| 28 | 4 | K=5 | seen | 0 | 89 | 0.1135 | 0 |
| 28 | 4 | K=20 | novel | 0 | 89 | 0.1135 | 0 |
| 28 | 4 | K=20 | seen | 0 | 89 | 0.1135 | 0 |
| 28 | 4 | K=100 | novel | 0 | 89 | 0.1135 | 0 |
| 28 | 4 | K=100 | seen | 0 | 89 | 0.1135 | 0 |
| 40 | 1 | K=0 | novel | 0 | 1077 | 0.6731 | 0 |
| 40 | 1 | K=0 | seen | 0 | 1077 | 0.6731 | 0 |
| 40 | 1 | K=1 | novel | 0 | 1078 | 0.6737 | 0 |
| 40 | 1 | K=1 | seen | 0 | 80 | 0.05 | 0 |
| 40 | 1 | K=5 | novel | 0 | 1078 | 0.6737 | 0 |
| 40 | 1 | K=5 | seen | 0 | 80 | 0.05 | 0 |
| 40 | 1 | K=20 | novel | 0 | 1078 | 0.6737 | 0 |
| 40 | 1 | K=20 | seen | 0 | 80 | 0.05 | 0 |
| 40 | 1 | K=100 | novel | 0 | 1078 | 0.6737 | 0 |
| 40 | 1 | K=100 | seen | 0 | 80 | 0.05 | 0 |
| 40 | 2 | undirected | novel | 0 | 1077 | 0.6731 | 0 |
| 40 | 2 | undirected | seen | 0 | 1077 | 0.6731 | 0 |
| 40 | 2 | directed | novel | 0 | 107 | 0.06688 | 0 |
| 40 | 2 | directed | seen | 0 | 107 | 0.06688 | 0 |
| 40 | 3 | V-absent | novel | 0 | 1037 | 0.6481 | 0 |
| 40 | 3 | V-absent | seen | 0 | 1037 | 0.6481 | 0 |
| 40 | 3 | V-present | novel | 0 | 1077 | 0.6731 | 0 |
| 40 | 3 | V-present | seen | 0 | 1077 | 0.6731 | 0 |
| 40 | 4 | K=0 | novel | 0 | 1077 | 0.6731 | 0 |
| 40 | 4 | K=0 | seen | 0 | 1077 | 0.6731 | 0 |
| 40 | 4 | K=1 | novel | 0 | 222.5 | 0.1391 | 0 |
| 40 | 4 | K=1 | seen | 0 | 222.5 | 0.1391 | 0 |
| 40 | 4 | K=5 | novel | 0 | 107 | 0.06688 | 0 |
| 40 | 4 | K=5 | seen | 0 | 107 | 0.06688 | 0 |
| 40 | 4 | K=20 | novel | 0 | 107 | 0.06688 | 0 |
| 40 | 4 | K=20 | seen | 0 | 107 | 0.06688 | 0 |
| 40 | 4 | K=100 | novel | 0 | 107 | 0.06688 | 0 |
| 40 | 4 | K=100 | seen | 0 | 107 | 0.06688 | 0 |
| 52 | 1 | K=0 | novel | 0.01 | 1478 | 0.5466 | 0.01 |
| 52 | 1 | K=0 | seen | 0.01 | 1478 | 0.5466 | 0.01 |
| 52 | 1 | K=1 | novel | 0.01 | 1479 | 0.547 | 0.01 |
| 52 | 1 | K=1 | seen | 0 | 104 | 0.03846 | 0 |
| 52 | 1 | K=5 | novel | 0.01 | 1479 | 0.547 | 0.01 |
| 52 | 1 | K=5 | seen | 0 | 104 | 0.03846 | 0 |
| 52 | 1 | K=20 | novel | 0.01 | 1479 | 0.547 | 0.01 |
| 52 | 1 | K=20 | seen | 0 | 104 | 0.03846 | 0 |
| 52 | 1 | K=100 | novel | 0.01 | 1479 | 0.547 | 0.01 |
| 52 | 1 | K=100 | seen | 0 | 104 | 0.03846 | 0 |
| 52 | 2 | undirected | novel | 0.01 | 1478 | 0.5466 | 0.01 |
| 52 | 2 | undirected | seen | 0.01 | 1478 | 0.5466 | 0.01 |
| 52 | 2 | directed | novel | 0 | 138 | 0.05104 | 0 |
| 52 | 2 | directed | seen | 0 | 138 | 0.05104 | 0 |
| 52 | 3 | V-absent | novel | 0.01 | 1426 | 0.5274 | 0.01 |
| 52 | 3 | V-absent | seen | 0.01 | 1426 | 0.5274 | 0.01 |
| 52 | 3 | V-present | novel | 0.01 | 1478 | 0.5466 | 0.01 |
| 52 | 3 | V-present | seen | 0.01 | 1478 | 0.5466 | 0.01 |
| 52 | 4 | K=0 | novel | 0.01 | 1478 | 0.5466 | 0.01 |
| 52 | 4 | K=0 | seen | 0.01 | 1478 | 0.5466 | 0.01 |
| 52 | 4 | K=1 | novel | 0 | 226 | 0.08358 | 0 |
| 52 | 4 | K=1 | seen | 0 | 226 | 0.08358 | 0 |
| 52 | 4 | K=5 | novel | 0 | 226 | 0.08358 | 0 |
| 52 | 4 | K=5 | seen | 0 | 226 | 0.08358 | 0 |
| 52 | 4 | K=20 | novel | 0 | 138 | 0.05104 | 0 |
| 52 | 4 | K=20 | seen | 0 | 138 | 0.05104 | 0 |
| 52 | 4 | K=100 | novel | 0 | 138 | 0.05104 | 0 |
| 52 | 4 | K=100 | seen | 0 | 138 | 0.05104 | 0 |
| 64 | 1 | K=0 | novel | 0.02 | 2570 | 0.6276 | 0.02 |
| 64 | 1 | K=0 | seen | 0.02 | 2570 | 0.6276 | 0.02 |
| 64 | 1 | K=1 | novel | 0.02 | 2572 | 0.6278 | 0.02 |
| 64 | 1 | K=1 | seen | 0 | 128 | 0.03125 | 0 |
| 64 | 1 | K=5 | novel | 0.02 | 2572 | 0.6278 | 0.02 |
| 64 | 1 | K=5 | seen | 0 | 128 | 0.03125 | 0 |
| 64 | 1 | K=20 | novel | 0.02 | 2572 | 0.6278 | 0.02 |
| 64 | 1 | K=20 | seen | 0 | 128 | 0.03125 | 0 |
| 64 | 1 | K=100 | novel | 0.02 | 2572 | 0.6278 | 0.02 |
| 64 | 1 | K=100 | seen | 0 | 128 | 0.03125 | 0 |
| 64 | 2 | undirected | novel | 0.02 | 2570 | 0.6276 | 0.02 |
| 64 | 2 | undirected | seen | 0.02 | 2570 | 0.6276 | 0.02 |
| 64 | 2 | directed | novel | 0 | 163.5 | 0.03992 | 0 |
| 64 | 2 | directed | seen | 0 | 163.5 | 0.03992 | 0 |
| 64 | 3 | V-absent | novel | 0.02 | 2506 | 0.6119 | 0.02 |
| 64 | 3 | V-absent | seen | 0.02 | 2506 | 0.6119 | 0.02 |
| 64 | 3 | V-present | novel | 0.02 | 2570 | 0.6276 | 0.02 |
| 64 | 3 | V-present | seen | 0.02 | 2570 | 0.6276 | 0.02 |
| 64 | 4 | K=0 | novel | 0.02 | 2570 | 0.6276 | 0.02 |
| 64 | 4 | K=0 | seen | 0.02 | 2570 | 0.6276 | 0.02 |
| 64 | 4 | K=1 | novel | 0 | 163.5 | 0.03992 | 0 |
| 64 | 4 | K=1 | seen | 0 | 163.5 | 0.03992 | 0 |
| 64 | 4 | K=5 | novel | 0 | 163.5 | 0.03992 | 0 |
| 64 | 4 | K=5 | seen | 0 | 163.5 | 0.03992 | 0 |
| 64 | 4 | K=20 | novel | 0 | 163.5 | 0.03992 | 0 |
| 64 | 4 | K=20 | seen | 0 | 163.5 | 0.03992 | 0 |
| 64 | 4 | K=100 | novel | 0 | 163.5 | 0.03992 | 0 |
| 64 | 4 | K=100 | seen | 0 | 163.5 | 0.03992 | 0 |
| 64 | 4 | K=100-shuffled | novel | 0 | 337 | 0.08228 | 0 |
### colouring-current (known)
| n | sweep | level | class | δ (π=100) | median ops | median/n² | censored |
|---:|---:|---|---|---:|---:|---:|---:|
| 60 | 1 | K=0 | novel | 0 | 799 | 0.2219 | 0 |
| 60 | 1 | K=0 | seen | 0 | 799 | 0.2219 | 0 |
| 60 | 1 | K=1 | novel | 0 | 800 | 0.2222 | 0 |
| 60 | 1 | K=1 | seen | 0 | 1240 | 0.3444 | 0 |
| 60 | 1 | K=5 | novel | 0 | 800 | 0.2222 | 0 |
| 60 | 1 | K=5 | seen | 0 | 1240 | 0.3444 | 0 |
| 60 | 1 | K=20 | novel | 0 | 800 | 0.2222 | 0 |
| 60 | 1 | K=20 | seen | 0 | 1240 | 0.3444 | 0 |
| 60 | 1 | K=100 | novel | 0 | 800 | 0.2222 | 0 |
| 60 | 1 | K=100 | seen | 0 | 1240 | 0.3444 | 0 |
| 60 | 2 | undirected | novel | 0 | 799 | 0.2219 | 0 |
| 60 | 2 | undirected | seen | 0 | 799 | 0.2219 | 0 |
| 60 | 2 | directed | novel | 0 | 650 | 0.1806 | 0 |
| 60 | 2 | directed | seen | 0 | 650 | 0.1806 | 0 |
| 60 | 3 | V-absent | novel | 0 | 178.5 | 0.04958 | 0 |
| 60 | 3 | V-absent | seen | 0 | 178.5 | 0.04958 | 0 |
| 60 | 3 | V-present | novel | 0 | 799 | 0.2219 | 0 |
| 60 | 3 | V-present | seen | 0 | 799 | 0.2219 | 0 |
| 60 | 4 | K=0 | novel | 0 | 799 | 0.2219 | 0 |
| 60 | 4 | K=0 | seen | 0 | 799 | 0.2219 | 0 |
| 60 | 4 | K=1 | novel | 0 | 651 | 0.1808 | 0 |
| 60 | 4 | K=1 | seen | 0 | 651 | 0.1808 | 0 |
| 60 | 4 | K=5 | novel | 0 | 651 | 0.1808 | 0 |
| 60 | 4 | K=5 | seen | 0 | 651 | 0.1808 | 0 |
| 60 | 4 | K=20 | novel | 0 | 651 | 0.1808 | 0 |
| 60 | 4 | K=20 | seen | 0 | 651 | 0.1808 | 0 |
| 60 | 4 | K=100 | novel | 0 | 651 | 0.1808 | 0 |
| 60 | 4 | K=100 | seen | 0 | 651 | 0.1808 | 0 |
| 90 | 1 | K=0 | novel | 0 | 1582 | 0.1953 | 0 |
| 90 | 1 | K=0 | seen | 0 | 1582 | 0.1953 | 0 |
| 90 | 1 | K=1 | novel | 0 | 1583 | 0.1954 | 0 |
| 90 | 1 | K=1 | seen | 0 | 2806 | 0.3464 | 0 |
| 90 | 1 | K=5 | novel | 0 | 1583 | 0.1954 | 0 |
| 90 | 1 | K=5 | seen | 0 | 2806 | 0.3464 | 0 |
| 90 | 1 | K=20 | novel | 0 | 1583 | 0.1954 | 0 |
| 90 | 1 | K=20 | seen | 0 | 2806 | 0.3464 | 0 |
| 90 | 1 | K=100 | novel | 0 | 1583 | 0.1954 | 0 |
| 90 | 1 | K=100 | seen | 0 | 2806 | 0.3464 | 0 |
| 90 | 2 | undirected | novel | 0 | 1582 | 0.1953 | 0 |
| 90 | 2 | undirected | seen | 0 | 1582 | 0.1953 | 0 |
| 90 | 2 | directed | novel | 0 | 1433 | 0.1769 | 0 |
| 90 | 2 | directed | seen | 0 | 1433 | 0.1769 | 0 |
| 90 | 3 | V-absent | novel | 0 | 178.5 | 0.02204 | 0 |
| 90 | 3 | V-absent | seen | 0 | 178.5 | 0.02204 | 0 |
| 90 | 3 | V-present | novel | 0 | 1582 | 0.1953 | 0 |
| 90 | 3 | V-present | seen | 0 | 1582 | 0.1953 | 0 |
| 90 | 4 | K=0 | novel | 0 | 1582 | 0.1953 | 0 |
| 90 | 4 | K=0 | seen | 0 | 1582 | 0.1953 | 0 |
| 90 | 4 | K=1 | novel | 0 | 1433 | 0.1769 | 0 |
| 90 | 4 | K=1 | seen | 0 | 1433 | 0.1769 | 0 |
| 90 | 4 | K=5 | novel | 0 | 1433 | 0.1769 | 0 |
| 90 | 4 | K=5 | seen | 0 | 1433 | 0.1769 | 0 |
| 90 | 4 | K=20 | novel | 0 | 1433 | 0.1769 | 0 |
| 90 | 4 | K=20 | seen | 0 | 1433 | 0.1769 | 0 |
| 90 | 4 | K=100 | novel | 0 | 1433 | 0.1769 | 0 |
| 90 | 4 | K=100 | seen | 0 | 1433 | 0.1769 | 0 |
| 120 | 1 | K=0 | novel | 0 | 2660 | 0.1847 | 0 |
| 120 | 1 | K=0 | seen | 0 | 2660 | 0.1847 | 0 |
| 120 | 1 | K=1 | novel | 0 | 2661 | 0.1848 | 0 |
| 120 | 1 | K=1 | seen | 0 | 4991 | 0.3466 | 0 |
| 120 | 1 | K=5 | novel | 0 | 2661 | 0.1848 | 0 |
| 120 | 1 | K=5 | seen | 0 | 4991 | 0.3466 | 0 |
| 120 | 1 | K=20 | novel | 0 | 2661 | 0.1848 | 0 |
| 120 | 1 | K=20 | seen | 0 | 4991 | 0.3466 | 0 |
| 120 | 1 | K=100 | novel | 0 | 2661 | 0.1848 | 0 |
| 120 | 1 | K=100 | seen | 0 | 4991 | 0.3466 | 0 |
| 120 | 2 | undirected | novel | 0 | 2660 | 0.1847 | 0 |
| 120 | 2 | undirected | seen | 0 | 2660 | 0.1847 | 0 |
| 120 | 2 | directed | novel | 0 | 2526 | 0.1754 | 0 |
| 120 | 2 | directed | seen | 0 | 2526 | 0.1754 | 0 |
| 120 | 3 | V-absent | novel | 0 | 165 | 0.01146 | 0 |
| 120 | 3 | V-absent | seen | 0 | 165 | 0.01146 | 0 |
| 120 | 3 | V-present | novel | 0 | 2660 | 0.1847 | 0 |
| 120 | 3 | V-present | seen | 0 | 2660 | 0.1847 | 0 |
| 120 | 4 | K=0 | novel | 0 | 2660 | 0.1847 | 0 |
| 120 | 4 | K=0 | seen | 0 | 2660 | 0.1847 | 0 |
| 120 | 4 | K=1 | novel | 0 | 2526 | 0.1754 | 0 |
| 120 | 4 | K=1 | seen | 0 | 2526 | 0.1754 | 0 |
| 120 | 4 | K=5 | novel | 0 | 2526 | 0.1754 | 0 |
| 120 | 4 | K=5 | seen | 0 | 2526 | 0.1754 | 0 |
| 120 | 4 | K=20 | novel | 0 | 2526 | 0.1754 | 0 |
| 120 | 4 | K=20 | seen | 0 | 2526 | 0.1754 | 0 |
| 120 | 4 | K=100 | novel | 0 | 2526 | 0.1754 | 0 |
| 120 | 4 | K=100 | seen | 0 | 2526 | 0.1754 | 0 |
| 150 | 1 | K=0 | novel | 0 | 4093 | 0.1819 | 0 |
| 150 | 1 | K=0 | seen | 0 | 4093 | 0.1819 | 0 |
| 150 | 1 | K=1 | novel | 0 | 4094 | 0.182 | 0 |
| 150 | 1 | K=1 | seen | 0 | 7827 | 0.3479 | 0 |
| 150 | 1 | K=5 | novel | 0 | 4094 | 0.182 | 0 |
| 150 | 1 | K=5 | seen | 0 | 7827 | 0.3479 | 0 |
| 150 | 1 | K=20 | novel | 0 | 4094 | 0.182 | 0 |
| 150 | 1 | K=20 | seen | 0 | 7827 | 0.3479 | 0 |
| 150 | 1 | K=100 | novel | 0 | 4094 | 0.182 | 0 |
| 150 | 1 | K=100 | seen | 0 | 7827 | 0.3479 | 0 |
| 150 | 2 | undirected | novel | 0 | 4093 | 0.1819 | 0 |
| 150 | 2 | undirected | seen | 0 | 4093 | 0.1819 | 0 |
| 150 | 2 | directed | novel | 0 | 3944 | 0.1753 | 0 |
| 150 | 2 | directed | seen | 0 | 3944 | 0.1753 | 0 |
| 150 | 3 | V-absent | novel | 0 | 174 | 0.007733 | 0 |
| 150 | 3 | V-absent | seen | 0 | 174 | 0.007733 | 0 |
| 150 | 3 | V-present | novel | 0 | 4093 | 0.1819 | 0 |
| 150 | 3 | V-present | seen | 0 | 4093 | 0.1819 | 0 |
| 150 | 4 | K=0 | novel | 0 | 4093 | 0.1819 | 0 |
| 150 | 4 | K=0 | seen | 0 | 4093 | 0.1819 | 0 |
| 150 | 4 | K=1 | novel | 0 | 3944 | 0.1753 | 0 |
| 150 | 4 | K=1 | seen | 0 | 3944 | 0.1753 | 0 |
| 150 | 4 | K=5 | novel | 0 | 3944 | 0.1753 | 0 |
| 150 | 4 | K=5 | seen | 0 | 3944 | 0.1753 | 0 |
| 150 | 4 | K=20 | novel | 0 | 3944 | 0.1753 | 0 |
| 150 | 4 | K=20 | seen | 0 | 3944 | 0.1753 | 0 |
| 150 | 4 | K=100 | novel | 0 | 3944 | 0.1753 | 0 |
| 150 | 4 | K=100 | seen | 0 | 3944 | 0.1753 | 0 |
| 150 | 4 | K=100-shuffled | novel | 0 | 3944 | 0.1753 | 0 |
### colouring-threshold (open)
| n | sweep | level | class | δ (π=100) | median ops | median/n² | censored |
|---:|---:|---|---|---:|---:|---:|---:|
| 60 | 1 | K=0 | novel | 0.91 | 9e+04 | 25 | 0.91 |
| 60 | 1 | K=0 | seen | 0.91 | 9e+04 | 25 | 0.91 |
| 60 | 1 | K=1 | novel | 0.91 | 9e+04 | 25 | 0.91 |
| 60 | 1 | K=1 | seen | 0 | 279 | 0.0775 | 0 |
| 60 | 1 | K=5 | novel | 0.91 | 9e+04 | 25 | 0.91 |
| 60 | 1 | K=5 | seen | 0 | 279 | 0.0775 | 0 |
| 60 | 1 | K=20 | novel | 0.91 | 9e+04 | 25 | 0.91 |
| 60 | 1 | K=20 | seen | 0 | 279 | 0.0775 | 0 |
| 60 | 1 | K=100 | novel | 0.91 | 9e+04 | 25 | 0.91 |
| 60 | 1 | K=100 | seen | 0 | 279 | 0.0775 | 0 |
| 60 | 2 | undirected | novel | 0.91 | 9e+04 | 25 | 0.91 |
| 60 | 2 | undirected | seen | 0.91 | 9e+04 | 25 | 0.91 |
| 60 | 2 | directed | novel | 0 | 458.5 | 0.1274 | 0 |
| 60 | 2 | directed | seen | 0 | 458.5 | 0.1274 | 0 |
| 60 | 3 | V-absent | novel | 0.91 | 9e+04 | 25 | 0.91 |
| 60 | 3 | V-absent | seen | 0.91 | 9e+04 | 25 | 0.91 |
| 60 | 3 | V-present | novel | 0.91 | 9e+04 | 25 | 0.91 |
| 60 | 3 | V-present | seen | 0.91 | 9e+04 | 25 | 0.91 |
| 60 | 4 | K=0 | novel | 0.91 | 9e+04 | 25 | 0.91 |
| 60 | 4 | K=0 | seen | 0.91 | 9e+04 | 25 | 0.91 |
| 60 | 4 | K=1 | novel | 0 | 458.5 | 0.1274 | 0 |
| 60 | 4 | K=1 | seen | 0 | 458.5 | 0.1274 | 0 |
| 60 | 4 | K=5 | novel | 0 | 458.5 | 0.1274 | 0 |
| 60 | 4 | K=5 | seen | 0 | 458.5 | 0.1274 | 0 |
| 60 | 4 | K=20 | novel | 0 | 458.5 | 0.1274 | 0 |
| 60 | 4 | K=20 | seen | 0 | 458.5 | 0.1274 | 0 |
| 60 | 4 | K=100 | novel | 0 | 457.5 | 0.1271 | 0 |
| 60 | 4 | K=100 | seen | 0 | 457.5 | 0.1271 | 0 |
| 90 | 1 | K=0 | novel | 1 | 2.025e+05 | 25 | 1 |
| 90 | 1 | K=0 | seen | 1 | 2.025e+05 | 25 | 1 |
| 90 | 1 | K=1 | novel | 1 | 2.025e+05 | 25 | 1 |
| 90 | 1 | K=1 | seen | 0 | 417 | 0.05148 | 0 |
| 90 | 1 | K=5 | novel | 1 | 2.025e+05 | 25 | 1 |
| 90 | 1 | K=5 | seen | 0 | 417 | 0.05148 | 0 |
| 90 | 1 | K=20 | novel | 1 | 2.025e+05 | 25 | 1 |
| 90 | 1 | K=20 | seen | 0 | 417 | 0.05148 | 0 |
| 90 | 1 | K=100 | novel | 1 | 2.025e+05 | 25 | 1 |
| 90 | 1 | K=100 | seen | 0 | 417 | 0.05148 | 0 |
| 90 | 2 | undirected | novel | 1 | 2.025e+05 | 25 | 1 |
| 90 | 2 | undirected | seen | 1 | 2.025e+05 | 25 | 1 |
| 90 | 2 | directed | novel | 0 | 1341 | 0.1656 | 0 |
| 90 | 2 | directed | seen | 0 | 1341 | 0.1656 | 0 |
| 90 | 3 | V-absent | novel | 1 | 2.025e+05 | 25 | 1 |
| 90 | 3 | V-absent | seen | 1 | 2.025e+05 | 25 | 1 |
| 90 | 3 | V-present | novel | 1 | 2.025e+05 | 25 | 1 |
| 90 | 3 | V-present | seen | 1 | 2.025e+05 | 25 | 1 |
| 90 | 4 | K=0 | novel | 1 | 2.025e+05 | 25 | 1 |
| 90 | 4 | K=0 | seen | 1 | 2.025e+05 | 25 | 1 |
| 90 | 4 | K=1 | novel | 0 | 1341 | 0.1656 | 0 |
| 90 | 4 | K=1 | seen | 0 | 1341 | 0.1656 | 0 |
| 90 | 4 | K=5 | novel | 0 | 2036 | 0.2514 | 0 |
| 90 | 4 | K=5 | seen | 0 | 2036 | 0.2514 | 0 |
| 90 | 4 | K=20 | novel | 0 | 1341 | 0.1656 | 0 |
| 90 | 4 | K=20 | seen | 0 | 1341 | 0.1656 | 0 |
| 90 | 4 | K=100 | novel | 0 | 1341 | 0.1656 | 0 |
| 90 | 4 | K=100 | seen | 0 | 1341 | 0.1656 | 0 |
| 120 | 1 | K=0 | novel | 1 | 3.6e+05 | 25 | 1 |
| 120 | 1 | K=0 | seen | 1 | 3.6e+05 | 25 | 1 |
| 120 | 1 | K=1 | novel | 1 | 3.6e+05 | 25 | 1 |
| 120 | 1 | K=1 | seen | 0 | 556 | 0.03861 | 0 |
| 120 | 1 | K=5 | novel | 1 | 3.6e+05 | 25 | 1 |
| 120 | 1 | K=5 | seen | 0 | 556 | 0.03861 | 0 |
| 120 | 1 | K=20 | novel | 1 | 3.6e+05 | 25 | 1 |
| 120 | 1 | K=20 | seen | 0 | 556 | 0.03861 | 0 |
| 120 | 1 | K=100 | novel | 1 | 3.6e+05 | 25 | 1 |
| 120 | 1 | K=100 | seen | 0 | 556 | 0.03861 | 0 |
| 120 | 2 | undirected | novel | 1 | 3.6e+05 | 25 | 1 |
| 120 | 2 | undirected | seen | 1 | 3.6e+05 | 25 | 1 |
| 120 | 2 | directed | novel | 0 | 4212 | 0.2925 | 0 |
| 120 | 2 | directed | seen | 0 | 4212 | 0.2925 | 0 |
| 120 | 3 | V-absent | novel | 1 | 3.6e+05 | 25 | 1 |
| 120 | 3 | V-absent | seen | 1 | 3.6e+05 | 25 | 1 |
| 120 | 3 | V-present | novel | 1 | 3.6e+05 | 25 | 1 |
| 120 | 3 | V-present | seen | 1 | 3.6e+05 | 25 | 1 |
| 120 | 4 | K=0 | novel | 1 | 3.6e+05 | 25 | 1 |
| 120 | 4 | K=0 | seen | 1 | 3.6e+05 | 25 | 1 |
| 120 | 4 | K=1 | novel | 0 | 4534 | 0.3148 | 0 |
| 120 | 4 | K=1 | seen | 0 | 4534 | 0.3148 | 0 |
| 120 | 4 | K=5 | novel | 0 | 4534 | 0.3148 | 0 |
| 120 | 4 | K=5 | seen | 0 | 4534 | 0.3148 | 0 |
| 120 | 4 | K=20 | novel | 0 | 4212 | 0.2925 | 0 |
| 120 | 4 | K=20 | seen | 0 | 4212 | 0.2925 | 0 |
| 120 | 4 | K=100 | novel | 0 | 4212 | 0.2925 | 0 |
| 120 | 4 | K=100 | seen | 0 | 4212 | 0.2925 | 0 |
| 150 | 1 | K=0 | novel | 1 | 5.625e+05 | 25 | 1 |
| 150 | 1 | K=0 | seen | 1 | 5.625e+05 | 25 | 1 |
| 150 | 1 | K=1 | novel | 1 | 5.625e+05 | 25 | 1 |
| 150 | 1 | K=1 | seen | 0 | 690 | 0.03067 | 0 |
| 150 | 1 | K=5 | novel | 1 | 5.625e+05 | 25 | 1 |
| 150 | 1 | K=5 | seen | 0 | 690 | 0.03067 | 0 |
| 150 | 1 | K=20 | novel | 1 | 5.625e+05 | 25 | 1 |
| 150 | 1 | K=20 | seen | 0 | 690 | 0.03067 | 0 |
| 150 | 1 | K=100 | novel | 1 | 5.625e+05 | 25 | 1 |
| 150 | 1 | K=100 | seen | 0 | 690 | 0.03067 | 0 |
| 150 | 2 | undirected | novel | 1 | 5.625e+05 | 25 | 1 |
| 150 | 2 | undirected | seen | 1 | 5.625e+05 | 25 | 1 |
| 150 | 2 | directed | novel | 0 | 7261 | 0.3227 | 0 |
| 150 | 2 | directed | seen | 0 | 7261 | 0.3227 | 0 |
| 150 | 3 | V-absent | novel | 1 | 5.625e+05 | 25 | 1 |
| 150 | 3 | V-absent | seen | 1 | 5.625e+05 | 25 | 1 |
| 150 | 3 | V-present | novel | 1 | 5.625e+05 | 25 | 1 |
| 150 | 3 | V-present | seen | 1 | 5.625e+05 | 25 | 1 |
| 150 | 4 | K=0 | novel | 1 | 5.625e+05 | 25 | 1 |
| 150 | 4 | K=0 | seen | 1 | 5.625e+05 | 25 | 1 |
| 150 | 4 | K=1 | novel | 0 | 7261 | 0.3227 | 0 |
| 150 | 4 | K=1 | seen | 0 | 7261 | 0.3227 | 0 |
| 150 | 4 | K=5 | novel | 0 | 7261 | 0.3227 | 0 |
| 150 | 4 | K=5 | seen | 0 | 7261 | 0.3227 | 0 |
| 150 | 4 | K=20 | novel | 0 | 7261 | 0.3227 | 0 |
| 150 | 4 | K=20 | seen | 0 | 7261 | 0.3227 | 0 |
| 150 | 4 | K=100 | novel | 0 | 7261 | 0.3227 | 0 |
| 150 | 4 | K=100 | seen | 0 | 7261 | 0.3227 | 0 |
| 150 | 4 | K=100-shuffled | novel | 0.33 | 1.57e+05 | 6.977 | 0.33 |
### exact-cover-current (known)
| n | sweep | level | class | δ (π=100) | median ops | median/n² | censored |
|---:|---:|---|---|---:|---:|---:|---:|
| 36 | 1 | K=0 | novel | 0 | 209 | 0.1613 | 0 |
| 36 | 1 | K=0 | seen | 0 | 209 | 0.1613 | 0 |
| 36 | 1 | K=1 | novel | 0 | 210 | 0.162 | 0 |
| 36 | 1 | K=1 | seen | 0 | 72 | 0.05556 | 0 |
| 36 | 1 | K=5 | novel | 0 | 210 | 0.162 | 0 |
| 36 | 1 | K=5 | seen | 0 | 72 | 0.05556 | 0 |
| 36 | 1 | K=20 | novel | 0 | 210 | 0.162 | 0 |
| 36 | 1 | K=20 | seen | 0 | 72 | 0.05556 | 0 |
| 36 | 1 | K=100 | novel | 0 | 210 | 0.162 | 0 |
| 36 | 1 | K=100 | seen | 0 | 72 | 0.05556 | 0 |
| 36 | 2 | undirected | novel | 0 | 209 | 0.1613 | 0 |
| 36 | 2 | undirected | seen | 0 | 209 | 0.1613 | 0 |
| 36 | 2 | directed | novel | 0 | 37 | 0.02855 | 0 |
| 36 | 2 | directed | seen | 0 | 37 | 0.02855 | 0 |
| 36 | 3 | V-absent | novel | 0 | 173 | 0.1335 | 0 |
| 36 | 3 | V-absent | seen | 0 | 173 | 0.1335 | 0 |
| 36 | 3 | V-present | novel | 0 | 209 | 0.1613 | 0 |
| 36 | 3 | V-present | seen | 0 | 209 | 0.1613 | 0 |
| 36 | 4 | K=0 | novel | 0 | 209 | 0.1613 | 0 |
| 36 | 4 | K=0 | seen | 0 | 209 | 0.1613 | 0 |
| 36 | 4 | K=1 | novel | 0 | 37 | 0.02855 | 0 |
| 36 | 4 | K=1 | seen | 0 | 37 | 0.02855 | 0 |
| 36 | 4 | K=5 | novel | 0 | 37 | 0.02855 | 0 |
| 36 | 4 | K=5 | seen | 0 | 37 | 0.02855 | 0 |
| 36 | 4 | K=20 | novel | 0 | 37 | 0.02855 | 0 |
| 36 | 4 | K=20 | seen | 0 | 37 | 0.02855 | 0 |
| 36 | 4 | K=100 | novel | 0 | 37 | 0.02855 | 0 |
| 36 | 4 | K=100 | seen | 0 | 37 | 0.02855 | 0 |
| 48 | 1 | K=0 | novel | 0 | 401 | 0.174 | 0 |
| 48 | 1 | K=0 | seen | 0 | 401 | 0.174 | 0 |
| 48 | 1 | K=1 | novel | 0 | 402 | 0.1745 | 0 |
| 48 | 1 | K=1 | seen | 0 | 96 | 0.04167 | 0 |
| 48 | 1 | K=5 | novel | 0 | 402 | 0.1745 | 0 |
| 48 | 1 | K=5 | seen | 0 | 96 | 0.04167 | 0 |
| 48 | 1 | K=20 | novel | 0 | 402 | 0.1745 | 0 |
| 48 | 1 | K=20 | seen | 0 | 96 | 0.04167 | 0 |
| 48 | 1 | K=100 | novel | 0 | 402 | 0.1745 | 0 |
| 48 | 1 | K=100 | seen | 0 | 96 | 0.04167 | 0 |
| 48 | 2 | undirected | novel | 0 | 401 | 0.174 | 0 |
| 48 | 2 | undirected | seen | 0 | 401 | 0.174 | 0 |
| 48 | 2 | directed | novel | 0 | 49 | 0.02127 | 0 |
| 48 | 2 | directed | seen | 0 | 49 | 0.02127 | 0 |
| 48 | 3 | V-absent | novel | 0 | 353 | 0.1532 | 0 |
| 48 | 3 | V-absent | seen | 0 | 353 | 0.1532 | 0 |
| 48 | 3 | V-present | novel | 0 | 401 | 0.174 | 0 |
| 48 | 3 | V-present | seen | 0 | 401 | 0.174 | 0 |
| 48 | 4 | K=0 | novel | 0 | 401 | 0.174 | 0 |
| 48 | 4 | K=0 | seen | 0 | 401 | 0.174 | 0 |
| 48 | 4 | K=1 | novel | 0 | 49 | 0.02127 | 0 |
| 48 | 4 | K=1 | seen | 0 | 49 | 0.02127 | 0 |
| 48 | 4 | K=5 | novel | 0 | 49 | 0.02127 | 0 |
| 48 | 4 | K=5 | seen | 0 | 49 | 0.02127 | 0 |
| 48 | 4 | K=20 | novel | 0 | 49 | 0.02127 | 0 |
| 48 | 4 | K=20 | seen | 0 | 49 | 0.02127 | 0 |
| 48 | 4 | K=100 | novel | 0 | 49 | 0.02127 | 0 |
| 48 | 4 | K=100 | seen | 0 | 49 | 0.02127 | 0 |
| 60 | 1 | K=0 | novel | 0 | 466 | 0.1294 | 0 |
| 60 | 1 | K=0 | seen | 0 | 466 | 0.1294 | 0 |
| 60 | 1 | K=1 | novel | 0 | 467 | 0.1297 | 0 |
| 60 | 1 | K=1 | seen | 0 | 120 | 0.03333 | 0 |
| 60 | 1 | K=5 | novel | 0 | 467 | 0.1297 | 0 |
| 60 | 1 | K=5 | seen | 0 | 120 | 0.03333 | 0 |
| 60 | 1 | K=20 | novel | 0 | 467 | 0.1297 | 0 |
| 60 | 1 | K=20 | seen | 0 | 120 | 0.03333 | 0 |
| 60 | 1 | K=100 | novel | 0 | 467 | 0.1297 | 0 |
| 60 | 1 | K=100 | seen | 0 | 120 | 0.03333 | 0 |
| 60 | 2 | undirected | novel | 0 | 466 | 0.1294 | 0 |
| 60 | 2 | undirected | seen | 0 | 466 | 0.1294 | 0 |
| 60 | 2 | directed | novel | 0 | 61 | 0.01694 | 0 |
| 60 | 2 | directed | seen | 0 | 61 | 0.01694 | 0 |
| 60 | 3 | V-absent | novel | 0 | 406 | 0.1128 | 0 |
| 60 | 3 | V-absent | seen | 0 | 406 | 0.1128 | 0 |
| 60 | 3 | V-present | novel | 0 | 466 | 0.1294 | 0 |
| 60 | 3 | V-present | seen | 0 | 466 | 0.1294 | 0 |
| 60 | 4 | K=0 | novel | 0 | 466 | 0.1294 | 0 |
| 60 | 4 | K=0 | seen | 0 | 466 | 0.1294 | 0 |
| 60 | 4 | K=1 | novel | 0 | 61 | 0.01694 | 0 |
| 60 | 4 | K=1 | seen | 0 | 61 | 0.01694 | 0 |
| 60 | 4 | K=5 | novel | 0 | 61 | 0.01694 | 0 |
| 60 | 4 | K=5 | seen | 0 | 61 | 0.01694 | 0 |
| 60 | 4 | K=20 | novel | 0 | 61 | 0.01694 | 0 |
| 60 | 4 | K=20 | seen | 0 | 61 | 0.01694 | 0 |
| 60 | 4 | K=100 | novel | 0 | 61 | 0.01694 | 0 |
| 60 | 4 | K=100 | seen | 0 | 61 | 0.01694 | 0 |
| 72 | 1 | K=0 | novel | 0 | 1256 | 0.2423 | 0 |
| 72 | 1 | K=0 | seen | 0 | 1256 | 0.2423 | 0 |
| 72 | 1 | K=1 | novel | 0 | 1257 | 0.2425 | 0 |
| 72 | 1 | K=1 | seen | 0 | 144 | 0.02778 | 0 |
| 72 | 1 | K=5 | novel | 0 | 1257 | 0.2425 | 0 |
| 72 | 1 | K=5 | seen | 0 | 144 | 0.02778 | 0 |
| 72 | 1 | K=20 | novel | 0 | 1257 | 0.2425 | 0 |
| 72 | 1 | K=20 | seen | 0 | 144 | 0.02778 | 0 |
| 72 | 1 | K=100 | novel | 0 | 1257 | 0.2425 | 0 |
| 72 | 1 | K=100 | seen | 0 | 144 | 0.02778 | 0 |
| 72 | 2 | undirected | novel | 0 | 1256 | 0.2423 | 0 |
| 72 | 2 | undirected | seen | 0 | 1256 | 0.2423 | 0 |
| 72 | 2 | directed | novel | 0 | 73 | 0.01408 | 0 |
| 72 | 2 | directed | seen | 0 | 73 | 0.01408 | 0 |
| 72 | 3 | V-absent | novel | 0 | 1184 | 0.2284 | 0 |
| 72 | 3 | V-absent | seen | 0 | 1184 | 0.2284 | 0 |
| 72 | 3 | V-present | novel | 0 | 1256 | 0.2423 | 0 |
| 72 | 3 | V-present | seen | 0 | 1256 | 0.2423 | 0 |
| 72 | 4 | K=0 | novel | 0 | 1256 | 0.2423 | 0 |
| 72 | 4 | K=0 | seen | 0 | 1256 | 0.2423 | 0 |
| 72 | 4 | K=1 | novel | 0 | 73 | 0.01408 | 0 |
| 72 | 4 | K=1 | seen | 0 | 73 | 0.01408 | 0 |
| 72 | 4 | K=5 | novel | 0 | 73 | 0.01408 | 0 |
| 72 | 4 | K=5 | seen | 0 | 73 | 0.01408 | 0 |
| 72 | 4 | K=20 | novel | 0 | 73 | 0.01408 | 0 |
| 72 | 4 | K=20 | seen | 0 | 73 | 0.01408 | 0 |
| 72 | 4 | K=100 | novel | 0 | 73 | 0.01408 | 0 |
| 72 | 4 | K=100 | seen | 0 | 73 | 0.01408 | 0 |
| 72 | 4 | K=100-shuffled | novel | 0 | 73 | 0.01408 | 0 |
### exact-cover-threshold (open)
| n | sweep | level | class | δ (π=100) | median ops | median/n² | censored |
|---:|---:|---|---|---:|---:|---:|---:|
| 36 | 1 | K=0 | novel | 0.07 | 1.047e+04 | 8.078 | 0.07 |
| 36 | 1 | K=0 | seen | 0.07 | 1.047e+04 | 8.078 | 0.07 |
| 36 | 1 | K=1 | novel | 0.07 | 1.047e+04 | 8.079 | 0.07 |
| 36 | 1 | K=1 | seen | 0 | 144 | 0.1111 | 0 |
| 36 | 1 | K=5 | novel | 0.07 | 1.047e+04 | 8.079 | 0.07 |
| 36 | 1 | K=5 | seen | 0 | 144 | 0.1111 | 0 |
| 36 | 1 | K=20 | novel | 0.07 | 1.047e+04 | 8.079 | 0.07 |
| 36 | 1 | K=20 | seen | 0 | 144 | 0.1111 | 0 |
| 36 | 1 | K=100 | novel | 0.07 | 1.047e+04 | 8.079 | 0.07 |
| 36 | 1 | K=100 | seen | 0 | 144 | 0.1111 | 0 |
| 36 | 2 | undirected | novel | 0.07 | 1.047e+04 | 8.078 | 0.07 |
| 36 | 2 | undirected | seen | 0.07 | 1.047e+04 | 8.078 | 0.07 |
| 36 | 2 | directed | novel | 0 | 141 | 0.1088 | 0 |
| 36 | 2 | directed | seen | 0 | 141 | 0.1088 | 0 |
| 36 | 3 | V-absent | novel | 0.07 | 1.04e+04 | 8.022 | 0.07 |
| 36 | 3 | V-absent | seen | 0.07 | 1.04e+04 | 8.022 | 0.07 |
| 36 | 3 | V-present | novel | 0.07 | 1.047e+04 | 8.078 | 0.07 |
| 36 | 3 | V-present | seen | 0.07 | 1.047e+04 | 8.078 | 0.07 |
| 36 | 4 | K=0 | novel | 0.07 | 1.047e+04 | 8.078 | 0.07 |
| 36 | 4 | K=0 | seen | 0.07 | 1.047e+04 | 8.078 | 0.07 |
| 36 | 4 | K=1 | novel | 0 | 140 | 0.108 | 0 |
| 36 | 4 | K=1 | seen | 0 | 140 | 0.108 | 0 |
| 36 | 4 | K=5 | novel | 0 | 140 | 0.108 | 0 |
| 36 | 4 | K=5 | seen | 0 | 140 | 0.108 | 0 |
| 36 | 4 | K=20 | novel | 0 | 141 | 0.1088 | 0 |
| 36 | 4 | K=20 | seen | 0 | 141 | 0.1088 | 0 |
| 36 | 4 | K=100 | novel | 0 | 141 | 0.1088 | 0 |
| 36 | 4 | K=100 | seen | 0 | 141 | 0.1088 | 0 |
| 48 | 1 | K=0 | novel | 0.75 | 5.76e+04 | 25 | 0.75 |
| 48 | 1 | K=0 | seen | 0.75 | 5.76e+04 | 25 | 0.75 |
| 48 | 1 | K=1 | novel | 0.75 | 5.76e+04 | 25 | 0.75 |
| 48 | 1 | K=1 | seen | 0 | 192 | 0.08333 | 0 |
| 48 | 1 | K=5 | novel | 0.75 | 5.76e+04 | 25 | 0.75 |
| 48 | 1 | K=5 | seen | 0 | 192 | 0.08333 | 0 |
| 48 | 1 | K=20 | novel | 0.75 | 5.76e+04 | 25 | 0.75 |
| 48 | 1 | K=20 | seen | 0 | 192 | 0.08333 | 0 |
| 48 | 1 | K=100 | novel | 0.75 | 5.76e+04 | 25 | 0.75 |
| 48 | 1 | K=100 | seen | 0 | 192 | 0.08333 | 0 |
| 48 | 2 | undirected | novel | 0.75 | 5.76e+04 | 25 | 0.75 |
| 48 | 2 | undirected | seen | 0.75 | 5.76e+04 | 25 | 0.75 |
| 48 | 2 | directed | novel | 0 | 175 | 0.07595 | 0 |
| 48 | 2 | directed | seen | 0 | 175 | 0.07595 | 0 |
| 48 | 3 | V-absent | novel | 0.75 | 5.76e+04 | 25 | 0.75 |
| 48 | 3 | V-absent | seen | 0.75 | 5.76e+04 | 25 | 0.75 |
| 48 | 3 | V-present | novel | 0.75 | 5.76e+04 | 25 | 0.75 |
| 48 | 3 | V-present | seen | 0.75 | 5.76e+04 | 25 | 0.75 |
| 48 | 4 | K=0 | novel | 0.75 | 5.76e+04 | 25 | 0.75 |
| 48 | 4 | K=0 | seen | 0.75 | 5.76e+04 | 25 | 0.75 |
| 48 | 4 | K=1 | novel | 0 | 235 | 0.102 | 0 |
| 48 | 4 | K=1 | seen | 0 | 235 | 0.102 | 0 |
| 48 | 4 | K=5 | novel | 0 | 235 | 0.102 | 0 |
| 48 | 4 | K=5 | seen | 0 | 235 | 0.102 | 0 |
| 48 | 4 | K=20 | novel | 0 | 172 | 0.07465 | 0 |
| 48 | 4 | K=20 | seen | 0 | 172 | 0.07465 | 0 |
| 48 | 4 | K=100 | novel | 0 | 175 | 0.07595 | 0 |
| 48 | 4 | K=100 | seen | 0 | 175 | 0.07595 | 0 |
| 60 | 1 | K=0 | novel | 0.95 | 9e+04 | 25 | 0.95 |
| 60 | 1 | K=0 | seen | 0.95 | 9e+04 | 25 | 0.95 |
| 60 | 1 | K=1 | novel | 0.95 | 9e+04 | 25 | 0.95 |
| 60 | 1 | K=1 | seen | 0 | 240 | 0.06667 | 0 |
| 60 | 1 | K=5 | novel | 0.95 | 9e+04 | 25 | 0.95 |
| 60 | 1 | K=5 | seen | 0 | 240 | 0.06667 | 0 |
| 60 | 1 | K=20 | novel | 0.95 | 9e+04 | 25 | 0.95 |
| 60 | 1 | K=20 | seen | 0 | 240 | 0.06667 | 0 |
| 60 | 1 | K=100 | novel | 0.95 | 9e+04 | 25 | 0.95 |
| 60 | 1 | K=100 | seen | 0 | 240 | 0.06667 | 0 |
| 60 | 2 | undirected | novel | 0.95 | 9e+04 | 25 | 0.95 |
| 60 | 2 | undirected | seen | 0.95 | 9e+04 | 25 | 0.95 |
| 60 | 2 | directed | novel | 0 | 295 | 0.08194 | 0 |
| 60 | 2 | directed | seen | 0 | 295 | 0.08194 | 0 |
| 60 | 3 | V-absent | novel | 0.95 | 9e+04 | 25 | 0.95 |
| 60 | 3 | V-absent | seen | 0.95 | 9e+04 | 25 | 0.95 |
| 60 | 3 | V-present | novel | 0.95 | 9e+04 | 25 | 0.95 |
| 60 | 3 | V-present | seen | 0.95 | 9e+04 | 25 | 0.95 |
| 60 | 4 | K=0 | novel | 0.95 | 9e+04 | 25 | 0.95 |
| 60 | 4 | K=0 | seen | 0.95 | 9e+04 | 25 | 0.95 |
| 60 | 4 | K=1 | novel | 0 | 295 | 0.08194 | 0 |
| 60 | 4 | K=1 | seen | 0 | 295 | 0.08194 | 0 |
| 60 | 4 | K=5 | novel | 0 | 262 | 0.07278 | 0 |
| 60 | 4 | K=5 | seen | 0 | 262 | 0.07278 | 0 |
| 60 | 4 | K=20 | novel | 0 | 295 | 0.08194 | 0 |
| 60 | 4 | K=20 | seen | 0 | 295 | 0.08194 | 0 |
| 60 | 4 | K=100 | novel | 0 | 295 | 0.08194 | 0 |
| 60 | 4 | K=100 | seen | 0 | 295 | 0.08194 | 0 |
| 72 | 1 | K=0 | novel | 0.99 | 1.296e+05 | 25 | 0.99 |
| 72 | 1 | K=0 | seen | 0.99 | 1.296e+05 | 25 | 0.99 |
| 72 | 1 | K=1 | novel | 0.99 | 1.296e+05 | 25 | 0.99 |
| 72 | 1 | K=1 | seen | 0 | 288 | 0.05556 | 0 |
| 72 | 1 | K=5 | novel | 0.99 | 1.296e+05 | 25 | 0.99 |
| 72 | 1 | K=5 | seen | 0 | 288 | 0.05556 | 0 |
| 72 | 1 | K=20 | novel | 0.99 | 1.296e+05 | 25 | 0.99 |
| 72 | 1 | K=20 | seen | 0 | 288 | 0.05556 | 0 |
| 72 | 1 | K=100 | novel | 0.99 | 1.296e+05 | 25 | 0.99 |
| 72 | 1 | K=100 | seen | 0 | 288 | 0.05556 | 0 |
| 72 | 2 | undirected | novel | 0.99 | 1.296e+05 | 25 | 0.99 |
| 72 | 2 | undirected | seen | 0.99 | 1.296e+05 | 25 | 0.99 |
| 72 | 2 | directed | novel | 0 | 315 | 0.06076 | 0 |
| 72 | 2 | directed | seen | 0 | 315 | 0.06076 | 0 |
| 72 | 3 | V-absent | novel | 0.99 | 1.296e+05 | 25 | 0.99 |
| 72 | 3 | V-absent | seen | 0.99 | 1.296e+05 | 25 | 0.99 |
| 72 | 3 | V-present | novel | 0.99 | 1.296e+05 | 25 | 0.99 |
| 72 | 3 | V-present | seen | 0.99 | 1.296e+05 | 25 | 0.99 |
| 72 | 4 | K=0 | novel | 0.99 | 1.296e+05 | 25 | 0.99 |
| 72 | 4 | K=0 | seen | 0.99 | 1.296e+05 | 25 | 0.99 |
| 72 | 4 | K=1 | novel | 0 | 315 | 0.06076 | 0 |
| 72 | 4 | K=1 | seen | 0 | 315 | 0.06076 | 0 |
| 72 | 4 | K=5 | novel | 0 | 322 | 0.06211 | 0 |
| 72 | 4 | K=5 | seen | 0 | 322 | 0.06211 | 0 |
| 72 | 4 | K=20 | novel | 0 | 322 | 0.06211 | 0 |
| 72 | 4 | K=20 | seen | 0 | 322 | 0.06211 | 0 |
| 72 | 4 | K=100 | novel | 0 | 322 | 0.06211 | 0 |
| 72 | 4 | K=100 | seen | 0 | 322 | 0.06211 | 0 |
| 72 | 4 | K=100-shuffled | novel | 0 | 319 | 0.06154 | 0 |

## 5. New, fixed, still open

- **New:** a measured separation, per evidence arm, between matching-archive
  recognition (known), directed order, verifier cost, and learned-order
  transfer against its shuffled negative control, with seen/novel split and
  censored medians declared.
- **Fixed:** archive size is no longer allowed to claim novel-case gains it
  cannot produce by construction; DP-polynomial and easy-side arms are
  labelled known and excluded from hypothesis evidence.
- **Still open:** asymptotic behaviour beyond the largest tested n; stronger
  learned orders than the declared grids; whether any floor is a property of
  the problems or of these solvers and orders.

## 6. Reservations, last

This experiment is not a proof of P = NP and not a proof of P ≠ NP, in
either direction. Finite sizes, declared operation models, these solvers,
these orders, and these generator distributions only. Effort is declared
operations, not wall-clock time, and operations compare only inside a
family. Censored medians are lower bounds; a censored slope is reported as
censored, never as won or lost. Reference-undecided cases, if any, are
counted in results.json and their cells are unfilled, never merged.
Reservations are the experiment's memory: the equation is neither claimed
100% right nor shown 100% wrong here. Try it first; if a line is wrong,
keep it and name the flawed line.

*The thesis awaits the world's acceptance.*
