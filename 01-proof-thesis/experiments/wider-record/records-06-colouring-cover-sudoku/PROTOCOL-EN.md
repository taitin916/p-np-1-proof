# Deficiency 0.01% measurement protocol

## The equation

**Equation = Goal + Inclination + Archive + Deficiency**

- **Goal:** an exact verdict on the problem at the least operations.
- **Inclination:** the rule choosing the next step (DSATUR in colouring, MRV in exact cover and Sudoku).
- **Archive:** the success archive built by this session, holding the equation, instance record-key, and verdict separately from failure cases, for reuse and for adding new success cases.
- **Deficiency:** measured per case as below, defined before running.

## Deficiency definition

- Result deficiency = 0 for a correct, complete verdict; 1 for a wrong, incomplete, or capped case.
- Effort deficiency = 1 - (operations of the best correct, complete method on the same instance / operations of the method).
- **Total deficiency = max(result deficiency, effort deficiency).**
- **Success case:** total deficiency <= 0.0001 (0.01%), efficiency >= 99.99%.
- **Retained equation:** median deficiency over its family <= 0.01%.

## Operation counting

Selection scans, trials, assignments, and neighbour/peer updates all count, so the price of the inclination itself is included. First-arrival solving is measured; archive recognition on repeats is not part of the operation count here.

## Problems and inclinations

- **Graph colouring:** five families (planted 3-colouring, dense 3-colouring, planted 4-colouring, interval/scheduling, uncolourable clique), 16 instances each. Inclinations: DSATUR, degree, input order, seeded random.
- **Exact cover:** four families (planted 30, planted 42 dense, random 30, counting-unsat), 20 each. Inclinations: MRV, first, max-degree, seeded random.
- **Sudoku:** four families (45, 32, and 26 clues, wrong given), 20 each. Inclinations: MRV, first empty cell, MRV with degree, seeded random.

Fixed seed 00000000, node cap 5,000 per method per instance, one-command rerun: `python3 experiments/run_experiment.py`.
