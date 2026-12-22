# Deep Examples — Greatest Value at Deficiency at Most 1%

Rule: declare the goal, compete the inclinations, measure deficiency against the exact value, keep only deficiency at most 0.01, take the greatest value and, among equal value, the least effort. Seed 20261222; rerun with `python3 run_examples.py`.

## Knapsack (200 instances, 40 items, exact DP optimum)
Density median deficiency 0.0030, within 1% in 91.5%, 80 median operations. Density with one-swap repair: 0.0016, 96.5%, 500 operations. Balanced 0.0293 (6.0% within), value-first 0.0704 (0.5%), light-first 0.2542 (0.0%). Selection inside the budget covered 96.5% of instances at median deficiency 0.0012 and median 0.0039 of exact effort. The uncovered 3.5% are named: no available inclination met the budget there.

## Delivery route (60 routes, 11 stops, exact Held–Karp optimum)
Nearest median deficiency 0.0936, within 1% in 13.3%. Nearest + 2-opt: median deficiency 0, within 1% in 88.3%. Multi-start + 2-opt: median deficiency 0, within 1% in 100%. Selection covered every route at median deficiency 0 and median 0.0072 of exact effort.

## Archive recognition (120 records, exact fingerprint)
Error deficiency zero at every presentation count. Archive/resolving ratio: 1.000 at 1 presentation, 0.508 at 2, 0.212 at 5, 0.064 at 20, 0.025 at 100. The first arrival pays in full; recognition pays from the second.

These examples are applications of the centre equation: the declared deficiency decides what counts as success, and the inclination decides what value is obtained inside it.
