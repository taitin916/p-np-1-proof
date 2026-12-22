# Comparison Report — Knapsack / Subset-Sum at Deficiency 0.01%

## Equation and definition

Equation = goal + inclination + archive + deficiency. A success case in
this report reaches at least 99.99% efficiency, i.e. deficiency at most
0.01%, with deficiency defined before running:

- **Knapsack:** deficiency = (optimum − value) / optimum.
- **Subset-sum:** deficiency = (best achievable sum ≤ target − best sum
  found) / target.
- **Repeated records:** deficiency is zero when recognition matches the
  registered record; effort per presentation is the first-arrival solve
  plus recognition on repeats, divided by the number of presentations.

Declared effort model: one inspected item, DP cell, search node, record-keyed
item, or bitset word operation each count as one operation. Rerun with
`python3 experiments/run_experiment.py`, seed 00000000.

## Cases

- Knapsack: 300 instances, five families (uncorrelated, correlated,
  strongly correlated, inverse, subset-like), n = 40/80, capacity 25%/50%
  of total weight, eight equations each: 2,400 rows.
- Subset-sum: 160 instances, four families (planted, random target,
  near-miss by one, large values), n = 28/40, six equations
  (meet-in-the-middle at n = 28 only): 880 rows.
- Repeated records: 120 records at 1/2/5/20/100 presentations: 600 rows.
- Total 3,880 rows: 2,909 success cases and 971 cases that did not reach
  the ratio. Successes are in `experiments/success_cases.csv`, non-reaching
  cases in `experiments/failure_cases.csv`, and the successful equations
  are kept separately in `SUCCESS-ARCHIVE.md` and `success_archive.json`.

## Knapsack equations compared

| Equation | Success/cases | Success rate | Median deficiency % | Max deficiency % | Median effort/exact |
|---|---:|---:|---:|---:|---:|
| branch-and-bound, density inclination | 300/300 | 100% | 0 | 0 | 0.0049 |
| exact DP | 300/300 | 100% | 0 | 0 | 1.0000 |
| density + exact core ±28 | 298/300 | 99.3% | 0 | 0.043 | 0.7889 |
| density + exact core ±16 | 291/300 | 97.0% | 0 | 0.183 | 0.4631 |
| density + deep local exchange | 245/300 | 81.7% | 0 | 1.100 | 0.1861 |
| density greedy + swap | 220/300 | 73.3% | 0 | 2.008 | 0.0203 |
| balanced greedy | 108/300 | 36.0% | 1.087 | 22.796 | 0.0121 |
| value-first greedy | 100/300 | 33.3% | 6.405 | 26.469 | 0.0114 |

Abstract explanation. The density inclination serves the maximum-value
goal, and organised search around it raises the cases reaching 99.99%:
greedy alone 73.3%, deep local exchange 81.7%, exact core ±16 97.0%,
±28 99.3%, and branch-and-bound with the density inclination 100% at a
median effort of 0.49% of exact DP. Completing the branch-and-bound proof
inside the 200,000-node cap happened in 96% of cases; the twelve
uncompleted proofs are all strongly correlated at n = 80, and in each of
them the value found was already the optimum, so success in value was
complete while proof completion remained inside the node cap.

By family, correlated instances are hardest for the greedy equations:
density greedy 30.0%, deep exchange 50.0%, core ±16 86.7%, core ±28
96.7%. Uncorrelated: 58.3%, 80.0%, 98.3%, 100%. Inverse and subset-like
sit at a discrimination ceiling: density greedy itself reaches 98.3%
and 100%.

## Subset-sum equations compared

| Equation | Success/cases | Success rate | Median deficiency % | Max deficiency % | Median effort/exact |
|---|---:|---:|---:|---:|---:|
| exact DFS, descending inclination | 160/160 | 100% | 0 | 0 | 0.0418 |
| exact bitset DP | 160/160 | 100% | 0 | 0 | 1.0000 |
| meet-in-the-middle (n = 28) | 80/80 | 100% | 0 | 0 | 16.9611 |
| target-fit greedy | 18/160 | 11.2% | 0.085 | 1.026 | 0.0784 |
| ascending greedy | 17/160 | 10.6% | 0.077 | 1.189 | 0.1298 |
| descending greedy | 12/160 | 7.5% | 0.135 | 1.480 | 0.0678 |

Abstract explanation. The greedy equations approach the target with median
deficiency between 0.077% and 0.135% — close to the correct one, but
above the 0.01% line in most cases, so their success at this limit is
7.5–11.2%. Exact DFS with the descending inclination reaches deficiency
zero in every case at a median effort of 4.18% of exact bitset DP;
meet-in-the-middle also reaches zero at n = 28 at much higher effort in
the declared model.

## Repeated records compared

| Presentations | Knapsack effort/resolving | Subset-sum effort/resolving | Deficiency |
|---:|---:|---:|---:|
| 1 | 1.0000 | 1.0000 | 0 |
| 2 | 0.5031 | 0.5316 | 0 |
| 5 | 0.2050 | 0.2506 | 0 |
| 20 | 0.0559 | 0.1100 | 0 |
| 100 | 0.0162 | 0.0726 | 0 |

Abstract explanation. The first arrival pays the exact solve in full and
registers the record; from the second presentation record-key recognition
is the act, so deficiency stays zero and effort per presentation falls
with repetition. The archive holds accepted and rejected records together.

## Nomination by case

- **New knapsack, maximum value:** branch-and-bound with the density
  inclination first; exact DP when proof completion inside a declared node
  cap is required; exact core ±28 between them at 99.3%.
- **Correlated knapsack:** exact core or branch-and-bound, since greedy
  and local exchange stand at 30.0% and 50.0% at the 0.01% limit.
- **New subset-sum:** exact DFS with the descending inclination; bitset DP
  when the target size makes the bitset word model the cheaper one.
- **Repeated record:** archive recognition by canonical record-key,
  deficiency zero from the first repeat, effort per presentation 0.0559
  and 0.1100 of resolving at twenty presentations for knapsack and
  subset-sum respectively.

The graph of the different cases is `experiments/comparison-graph.png`:
success rates and median deficiency per equation in both problems, with
the 0.01% line.

## Measurement conditions

Instances are generated with the recorded seed; effort is the declared
operation count, not wall-clock time; branch-and-bound is capped at
200,000 nodes; meet-in-the-middle runs at n = 28; repeated records match
the registered record exactly. New success cases enter the archive by
adding their rows with the same columns and rerunning the script.

Sources include the knapsack and subset-sum problems and their exact, greedy,
core, and branch-and-bound methods (Garey & Johnson; Kellerer, Pferschy
& Pisinger), and recognition by record-key and archive.

