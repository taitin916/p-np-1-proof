# Try and avoid — SAT deficiency sweep 0 to 1

## Try these ways

- Declare γ, μ, A, δmax and π before you run, freeze the declaration,
  and only then measure. Here: δ = unsatisfied clauses / 213,
  δmax swept 0 to 1, everything else fixed.
- Sweep the whole range, not one line: the entry map shows where cases
  actually enter (114 of 200 at δmax = 0,
  200 of 200 by δmax = 0.03) and where nothing moves.
- Verify with a route that can say no: V recounts unsatisfied clauses
  from the clause list and the key, independently of the solver.
- Plant wrong keys on purpose and run V on the wrong key itself:
  114 of 114 planted wrong keys and
  86 of 86 false-zero claims were
  rejected here. A control that cannot fail proves nothing.
- Keep denominators separate and stated beside every number:
  200 main cases, 50 planted controls, exact control totals.
- Keep budget-exhausted cases in the denominator with their best δ;
  their satisfiability is unknown, and saying so is part of the result.

## We do not recommend these ways

- Reading δ above 0 as "unsatisfiable". It only says this solver, in
  this budget, did not reach 0. That reading is a method to avoid,
  not a result.
- Picking the δmax line after seeing where the cases landed, then
  reporting the pass rate at that line as if it were declared.
- Claiming SAT from the solver's own count without an independent
  recount; the false-zero control exists because that claim fails.
- Pooling main cases and controls into one percentage; the denominators
  mean different things.
- Dropping hard or budget-exhausted cases before computing the rate.
- Treating the monotone sweep shape as evidence; it is known before
  the run. The evidence is where the entries sit.
