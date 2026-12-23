# Session C — Protocol (declared before running)

Problem family: constraint decision — exact cover (X3C, exact cover by
3-sets) and Sudoku (which is an exact-cover problem in disguise: every
cell, row-digit, column-digit and box-digit constraint covered once).

Thesis frame: a governing equation `E = 1 + R` with a declared
inclination (the branching rule that steers search), a declared goal
(the objective the run is judged by), an archive of truth (fingerprints
of decided records, accepted and rejected alike), and a deficiency ratio
specified from outside (permutation blindness, wrong records, cheap
records). Effort is 1 in the sound state: a recognised record is decided
in one boundary step. `R > 0` is reprocessing.

## Inclinations tried (branching rules)

Exact cover, choice of uncovered element to branch on:
`first` (smallest index), `mrv` (fewest candidate subsets),
`max` (most candidate subsets — the anti-inclination), `random` (seeded).

Sudoku, choice of empty cell to branch on:
`first` (row-major), `mrv` (fewest candidates),
`mrv_degree` (fewest candidates, then most empty peers),
`random` (seeded).

## Goals (objectives), each with a losable criterion

- **O1 — least search.** Criterion: `mrv` median nodes below `first`
  median nodes in each family, separately for SAT and UNSAT.
- **O2 — price of rejection.** Criterion: under `mrv`, median UNSAT
  nodes exceed median SAT nodes in each family (rejection is the
  expensive side, so remembering it is where the archive earns).
- **O3 — archive recognition under priced cost.** A repeat arrival is
  recognised by fingerprint. Two cost models: abstract (recognition =
  1 boundary step, `E = 1`) and priced (recognition = hashing every
  symbol of the record). Criterion: at 20 presentations the priced
  archive beats re-solving from zero on median for UNSAT records;
  SAT records are reported separately and may lose (cheap-record defect).
- **O4 — deficiency by permutation.** Criterion: canonical fingerprint
  recognises 100% of reorderings and 0% of relabellings (the archive is
  blind to isomorphism it was not built to see).
- **O5 — correctness.** Criterion: every inclination agrees on the
  verdict wherever it finishes under the node cap, and every returned
  certificate verifies. Zero false accepts.
- **O6 — wrong record in the archive.** Analytic model: blind
  recognition inherits archive error rate `q` at `E = 1`; auditing
  removes the error at `R > 0`; a human door with 90% alert sensitivity
  cuts error tenfold at a small expected `R`. Criterion: the three
  regimes separate exactly as `E = 1 + R` predicts — no regime gets
  `E = 1` and zero error when `q > 0`.

## Instances

- Exact cover: random 3-uniform instances, universe 18/24/30,
  subset counts at two densities each; collected stratified
  (target 8 SAT + 8 UNSAT per configuration, labelled by the `mrv`
  solver). Stratification is for comparison, not a prevalence estimate.
- Sudoku: planted solutions (pattern grid under row/column/digit
  permutations), clues removed to fixed counts; 4x4, 6x6, 9x9.
  UNSAT Sudoku by a locally-consistent wrong given, verified UNSAT by
  the `mrv` solver before admission.
- Node cap 100,000 per solve; capped runs are censored, reported as
  capped fractions, never silently dropped or treated as verdicts.

## Cost units

Nodes = recursive calls. Trials = branch attempts. Solve cost
`S = nodes + trials` under `mrv`. Fingerprint symbols `F`: exact cover
= total subset elements + subset count; Sudoku = cells (81 for 9x9).
Priced archive total at `k` presentations: `F + S + (k-1)·F`.
Re-solving total: `k·S`. Break-even exists only if `S > F`.

Seeds fixed in the script. One command reruns everything:
`python3 experiments/run_experiment.py`

## Amendment (declared after the primary pilot, before the hard arm ran)

The primary instances proved too easy under `mrv` (UNSAT median 2-3
nodes), so priced archive recognition could not be judged fairly.
A hard arm was added under the same objectives and criteria:
degree-regular exact cover (every element in exactly d subsets;
n=45,d=4 and n=60,d=4), planted exact cover (n=60, planted partition
plus 120 decoy triples), Sudoku 9x9 at 24 clues (SAT) and wrong-given
UNSAT at about 26 clues. Primary and hard arms are reported separately
and pooled. The amendment is recorded here rather than hidden: the
primary result stands as measured, the hard arm tests whether the
conclusions survive harder records.
