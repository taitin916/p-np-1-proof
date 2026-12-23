# Try these ways / We do not recommend these ways

## Try these ways

- Declare goal, inclination, archive, δmax, denominator π, verifier and
  control before running; freeze the declaration.
- Separate seen from novel cases, with separate denominators.
- Use directed order and an independent verifier V before trusting a δ line.
- Test a transfer archive only against a shuffled-learned negative control.
- Report censored cells as censored; never drop budget-exhausted cases.

Measured here (goal: verified correct inside B(n)=25n²):
- sat: δ at K=100, largest n = 0 (π = 100 novel cases); H= loses at these sizes; floor reading stands.
- colouring-threshold: δ at K=100, largest n = 0 (π = 100 novel cases); H= loses at these sizes; floor reading stands.
- exact-cover-threshold: δ at K=100, largest n = 0 (π = 100 novel cases); both losing conditions triggered; reported as undecided.

## We do not recommend these ways

- Claiming archive size helps novel cases when the archive only matches
  fingerprints: by construction it cannot.
- Pooling seen and novel rates into one denominator.
- Reading a wide δ line as truth: the line measures distance, V rejects error.
- Treating DP-polynomial or easy-side arms as evidence of a floor.
- Writing failed cases as problems: they are solutions to avoid, recorded
  so the boundary stays visible.
