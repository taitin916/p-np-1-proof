# Protocol — deficiency 0.01% (efficiency 99.99%)

Declared before reading the results of this run.

## Equation

An equation here is one complete, reusable choice:

**goal + inclination (method) + archive policy**, applied to one problem family.

## Deficiency, defined precisely

Two deficiencies are measured separately and never mixed silently:

- **Value deficiency** `delta_value`: error against the exact verdict, or
  value gap against the exact optimum.
  - Decision problems (SAT, UNSAT, subset-sum, Sudoku, exact cover):
    `0` if the verdict is exact and verified, `1` if wrong or capped.
  - Knapsack: `1 - value/optimum`.
  - TSP / delivery route: `tour/optimum - 1`.
  - Graph colouring: `colours/chromatic_number - 1`.
- **Effort deficiency** `delta_effort = max(0, ops/reference_ops - 1)`.
  - SAT/UNSAT and other decision problems: the reference is the best tested
    complete method on the same instance, so the best method has effort
    deficiency `0` on that instance by construction.
  - Optimisation problems: the reference is the exact solver's operation
    count under the declared operation model.
  - Archive equations over `R` presentations: the reference is warm CDCL
    resolving every presentation; the archive pays the first solve once and
    exact recognition for each repeat, rejected records included.

Overall deficiency: **`delta = max(delta_value, delta_effort)`**.
Efficiency: **`100 x (1 - delta)` percent**, capped at 100.

## Success

- A **case** succeeds iff `delta <= 0.0001`, i.e. deficiency at most
  **0.01%** and efficiency at least **99.99%**, with an exact verdict.
- An **equation is archived** in the separate success archive iff its case
  success rate is at least 50% **and** its median delta is at most 0.01%.
- Every other equation enters the failure register with its success rate,
  median/mean/worst delta, and whether value or effort kept it out.

## Order of presentation

Success cases first, then the archived equations, then failures by equation,
then UNSAT and the famous problems. Reservations last.

## Operation model

Operations are counted, not wall-clock time: clause inspections for DPLL,
propagations plus decisions for CDCL, recognition price from the canonical
record length, DP cells for exact knapsack, Held-Karp transitions for exact
TSP, search nodes for subset-sum/Sudoku/exact cover, edge checks for
colouring. The model is declared so every number can be re-run; it is not a
claim about production solvers.

