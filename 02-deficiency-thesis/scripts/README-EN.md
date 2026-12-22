# Deficiency Equation — Runnable Success/Failure Examples

Self-contained scripts anyone can run and re-run. No dependencies beyond Python 3.
Each folder holds only `run.py` (the script) and `problem.txt` (the problem text
to try it on). No experiment records or precomputed results are included: every
number you see is produced by your own run. Every run prints cases
(problem x inclination) labelled **SUCCESS** or **FAILURE** at the allowed
deficiency you set.

The equation: `G = (mu, gamma, A, delta_max, pi)` — inclination, goal, archive,
allowed deficiency fixed from outside before measuring, envelope. A case succeeds
when its measured deficiency `delta <= delta_max`; efficiency `eta = 1 - delta`.
Default `delta_max = 0.0001` (0.01%, efficiency 99.99%).

## Run everything

```bash
python3 run_all.py                 # all examples at delta_max = 0.01%
python3 run_all.py --delta-max 0.67   # same problems, deficiency line at 67%
python3 test_examples.py           # verify every script runs deterministically
```

## Run one example

| folder | problem type | command |
|---|---|---|
| sat | SAT (satisfiability) | `cd sat && python3 run.py` |
| unsat | UNSAT (unsatisfiability) | `cd unsat && python3 run.py` |
| knapsack | Knapsack | `cd knapsack && python3 run.py` |
| subset-sum | Subset-sum | `cd subset-sum && python3 run.py` |
| tsp | TSP (travelling salesman) | `cd tsp && python3 run.py` |
| graph-colouring | Graph colouring | `cd graph-colouring && python3 run.py` |
| exact-cover | Exact cover | `cd exact-cover && python3 run.py` |
| sudoku | Sudoku | `cd sudoku && python3 run.py` |

Options per script: `python3 run.py [problem.txt] [--delta-max X]`.
Try your own problem: copy a folder, replace `problem.txt` keeping the format
described in its header comment, and re-run. Try another line:
`python3 run.py --delta-max 0.01` (1%) or `--delta-max 0.67` (67%) and watch
optimisation cases move between FAILURE and SUCCESS. Decision cases do not
move with the line while their verdict is correct: their delta is 0 (below).

## How delta is measured here

- Optimisation types (knapsack, subset-sum, TSP): value deficiency against the
  exact optimum computed by the script's reference solver.
- Decision types (SAT, UNSAT, colouring, exact cover, Sudoku): delta is
  verdict correctness only (SPEC Section 3.1): `delta = 0` if the verdict is
  correct and verified, otherwise `delta = 1`. Effort is compared separately
  as effort loss `lambda = max(0, ops/reference_ops - 1)`, reference = fewest
  operations among the tested inclinations on the same problem. Lambda is
  printed beside delta; it is not delta and does not decide SUCCESS/FAILURE,
  so a correct but slower inclination is SUCCESS with lambda > 0.
- Operations are counted by the declared model in each script, not wall time.
