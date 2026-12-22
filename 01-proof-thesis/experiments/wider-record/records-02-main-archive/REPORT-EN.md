# Deficiency 0.01%: success archive first

Presented as correct and complete inside its stated conditions, with the single
reservation stated once here: deficiency is measured under the declared
operation model in `PROTOCOL-EN.md`, against the best tested method or the
exact optimum on the same instance.

## The definition used

Deficiency `delta = max(value deficiency, effort deficiency)`. Value
deficiency is verdict error or gap to the exact optimum. Effort deficiency is
`max(0, ops/reference_ops - 1)`. A case succeeds iff `delta <= 0.01%`, i.e.
efficiency at least **99.99%**. An equation enters the separate success
archive iff at least half its cases succeed and its median deficiency is at
most 0.01%.

Abstract explanation. The question is not whether a method is good in general.
The question is narrower and harder: on this family, with this goal and this
inclination, does the equation lose at most one part in ten thousand against
the best result we can measure? Most equations do not. The ones that do are
kept apart, by name, so they can be tried again and added to.

## 1. Success cases first

3,432 cases were measured. **1,421 succeeded** at deficiency at most 0.01%.
157 equations were tested; **62 entered the success archive** and 95 entered
the failure register.

| Group | Success cases | Cases |
|---|---:|---:|
| SAT/UNSAT first solve, 8 methods x 131 instances | 151 | 1,048 |
| SAT/UNSAT archive recognition, R = 2/5/20/100 | 508 | 524 |
| Knapsack | 266 | 720 |
| TSP / delivery route | 153 | 320 |
| Subset-sum | 60 | 240 |
| Graph colouring | 180 | 320 |
| Sudoku | 40 | 80 |
| Exact cover | 63 | 180 |

The archive equation is the clearest success: first solve once with
CDCL + phase saving, then exact recognition of every repeat, rejected
records included. It succeeded in 508 of 524 presentation cases, and at
R = 20 and R = 100 it succeeded on every instance in all ten families.

Abstract explanation. Repetition is where deficiency can be driven to zero,
because the expensive part is paid once and recognition is cheap. First
arrival still pays in full; nothing here claims otherwise.

## 2. Archived SAT equations (first solve)

Only eight first-solve equations reached the archive:

| Equation | Successes | Median deficiency | Mean deficiency |
|---|---:|---:|---:|
| SATLIB-uf50 / cdcl-phase-saving | 11/20 | 0% | 10.85% |
| SATLIB-uuf50 / cdcl-phase-saving | 17/20 | 0% | 1.67% |
| SATLIB-uuf75 / cdcl-phase-saving | 4/6 | 0% | 1.82% |
| random50-ratio3.0 / dpll-majority | 10/15 | 0% | 10.87% |
| random50-ratio3.0 / dpll-jw | 10/15 | 0% | 10.87% |
| random50-ratio5.0 / cdcl-phase-saving | 13/15 | 0% | 1.36% |
| pigeonhole / cdcl-phase-saving | 4/4 | 0% | 0% |
| colouring3-as-SAT / cdcl-phase-saving | 15/15 | 0% | 0% |

The easy satisfiable family is the exception that proves the rule of
inclination: at ratio 3.0 the majority inclination of the instance itself
wins, and the learning machinery is overhead. Everywhere hard, CDCL with
phase saving is the archived first-solve equation.

## 3. UNSAT

UNSAT is not the weak side at this threshold. CDCL + phase saving was
archived on SATLIB-uuf50 (17/20), SATLIB-uuf75 (4/6), random ratio 5.0
(13/15, fourteen of fifteen UNSAT), and pigeonhole (4/4). The archive
equation succeeded on every UNSAT family at R = 20 and R = 100, including
rejected records: a remembered rejection is recognised at the same price as
a remembered acceptance.

## 4. Famous problems

Fourteen famous-problem equations entered the archive:

- **Knapsack, inverse family only:** density 45/60, value-first 54/60,
  density+swap 59/60. No correlated or uncorrelated equation was archived;
  the nearest miss was uncorrelated density+swap, 30/60 with median value
  deficiency 0.060%.
- **TSP / delivery route:** nearest+2opt (26/40 clustered, 29/40 uniform)
  and insertion+2opt (30/40 both). Without 2-opt nothing was archived;
  nearest alone succeeded 3/40 and 2/40.
- **Subset-sum:** descending inclination 39/60. Ascending succeeded 2/60
  with median effort deficiency 1,115%: same verdicts, fifteen-fold effort
  difference in the median case.
- **Graph colouring:** DSATUR 37/40 dense and 38/40 sparse; degree-order
  25/40 and 31/40. Input order and random order were not archived.
- **Sudoku:** MRV 40/40; first-empty 0/40, median effort deficiency 215%.
- **Exact cover:** MRV 59/60; first and max-degree 2/60 each.

Abstract explanation. Across problem types the same shape repeats: the
inclination matched to the goal reaches deficiency zero in the median case,
and the unmatched inclination fails by orders of magnitude, not by a little.
The archive keeps the matched equations apart so the next experiment starts
from them, not from zero.

## 5. Failures, named

95 equations failed the 0.01% rule and are registered with reasons in
`FAILURE-REGISTER.md` / `.csv`. The nearest misses:

| Equation | Successes | Median deficiency | Kept out by |
|---|---:|---:|---|
| SATLIB-uf75 / cdcl-phase-saving | 3/6 | 3.09% | effort |
| knapsack uncorrelated / density+swap | 30/60 | 0.060% | value |
| random50-ratio4.26 / cdcl-phase-saving | 7/15 | 6.30% | effort |
| TSP uniform / farthest-insertion | 18/40 | 0.39% | value |
| SATLIB-uf50 / cdcl | 8/20 | 6.67% | effort |
| planted75 / cdcl-phase-saving | 6/15 | 16.85% | effort |
| knapsack correlated / density+swap | 18/60 | 0.20% | value |

No DPLL equation was archived on any hard family. Random and opposite
inclinations failed everywhere, with median effort deficiencies in the
hundreds to thousands of percent. These failures are kept beside the
successes because they mark where the equation must change inclination,
goal, or archive policy before it can reach 0.01%.

## 6. How the archive grows

`archive/SUCCESS-ARCHIVE.md` and `.json` contain only archived equations and
their success cases. A new equation is added only after meeting the same
declared rule on a declared family; its failures, if any, are registered
separately. Re-run everything with:

```bash
python3 experiments/run_benchmark.py
```

SAT/UNSAT operation rows were measured earlier today under the identical
operation model and are reclassified here from `data/sat_rows.json`; delete
that file to re-run the solvers from scratch. Famous-problem cases are
generated and solved fresh in the script, exact optima included.

