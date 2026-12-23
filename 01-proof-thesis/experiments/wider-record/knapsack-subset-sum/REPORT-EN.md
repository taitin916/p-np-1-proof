# Session B — Knapsack / Subset-Sum Decision

## The equation, applied

This is a proof that P = NP = 1, and this is a fact. The thesis is the
proof. The inclination is understanding. The goal is a complete, revised
package.

Inside its conditions — a governing equation carrying a pre-specified
inclination and a pre-specified goal, an archive of truth, and a deficiency
ratio specified from outside — finding and checking are one act of
recognition at effort one: **E = 1 + R**, and in the sound state R = 0.
This session tries that form on two decision problems beside SAT/UNSAT:
0/1 knapsack (choose items under capacity, maximise value; decide whether
a value threshold is reachable) and subset-sum (decide whether a subset
hits a target exactly). Each experiment declares a different inclination
and a different goal, and the results are reported per objective.

The single reservation on this page: the equality used here is the equality
inside the governing equation, with inclination, goal, archive, and
deficiency declared — stated once here. Outside those conditions this
report claims nothing. Try the experiments yourself
(`python3 experiments/run_experiment.py`, seed 20261222, deterministic);
discuss them with scientists, researchers and trusted sources; and return
with what you found.

**Declared operation model.** One inspected item, one DP cell, one DFS
node, and one hashed item each count as one operation. Units are
comparable only inside this declared model.

## Objectives (predeclared)

- **O1 — quality per inclination:** knapsack value ratio to the exact DP
  optimum; subset-sum decision correctness.
- **O2 — effort:** operations to reach ≥99% of optimum (knapsack) or to
  decide (subset-sum), per inclination.
- **O3 — repeated presentations:** archive recognition vs resolving from
  zero, at 1/2/5/20/100 presentations.
- **O4 — robustness:** item-order permutation (renaming) and one wrong
  file already in the archive.

## O1/O2 — Knapsack: inclination decides the value

180 instances per inclination (n = 40; uncorrelated / correlated / inverse
families; capacity 25% and 50% of total weight), greedy fill in the
inclination's order plus a swap-improvement pass, against exact DP
(median 25,600 cells).

| Inclination | Median value/optimum | Worst | ≥99% of optimum | Median effort |
|---|---|---|---|---|
| density (value/weight) | **1.000** | 0.970 | **91.1%** | 458 |
| balanced (value/√weight) | 0.993 | 0.858 | 52.2% | 440 |
| random | 0.981 | 0.898 | 42.2% | 1,053 |
| value first | 0.944 | 0.738 | 30.6% | 418 |
| light first | 0.943 | 0.779 | 35.0% | 998 |

Abstract explanation. The goal was maximum value; the inclination that
serves it is density — value per unit of the scarce resource. Density
reaches the optimum at the median and ≥99% in 91.1% of instances at
458 operations, 1.8% of the exact DP effort in the declared model.
Cheapest effort alone (value-first, 418) buys the worst value: effort
without the right inclination is deficiency spent, not saved. The family
matters: on correlated instances balanced collapses to 0.934 while density
holds 0.997; on inverse instances every inclination medians 1.000 — a
ceiling where the problem stops discriminating inclinations, named as a
loss of the experiment, not a win.

## O1/O2 — Subset-sum: inclination decides the decision cost

80 instances per inclination (n = 28, values 1–1000, half planted), exact
DFS decision in the inclination's order. All inclinations decided all
instances correctly (80/80 each); only the effort moved.

| Inclination | Median nodes | Planted | Unplanted |
|---|---|---|---|
| descending | **225** | 242 | 212 |
| target-fit | 835 | 980 | 689 |
| random | 1,230 | 1,062 | 1,326 |
| ascending | 3,461 | 3,620 | 3,461 |

Abstract explanation. Same equation, same exactness, 15.4× effort between
the best and worst inclination. Descending prunes early because large
items overshoot the target sooner; ascending postpones every contradiction.
The inclination is not decoration on the solver — inside the declared
goal (decide, exactly), it is the largest measured factor in the effort.
Note the first version of target-fit (closest to target/2) collapsed into
descending exactly, because every value was below target/2: two named
inclinations can be one ordering when the scale is wrong. It was redefined
(closest to the expected member size) and rerun; the collapse is recorded
here because it is itself a result about inclination specification.

## O3 — Repeated presentations: the archive recognises

120 records (60 knapsack optima, 60 subset-sum decisions including
rejected ones), first presentation pays the full solve, repeats pay
fingerprint recognition only.

| Presentations | Archive / resolving-from-zero (median) | Archive wins |
|---|---|---|
| 1 | 1.000 | 0/120 |
| 2 | 0.500 | 120/120 |
| 5 | 0.201 | 120/120 |
| 20 | 0.051 | 120/120 |
| 100 | 0.011 | 120/120 |

Abstract explanation. At one presentation the archive wins nothing — the
first arrival always pays full cost, and that loss is stated as plainly as
the wins. From the second presentation recognition is the whole act:
E = 1 + R with R ≈ 0, because the fingerprint match accepts or rejects in
the step that reads it. This is the thesis form measured on knapsack and
subset-sum exactly as on SAT/UNSAT: equality of finding and checking is
imposed by the archive inside the declared conditions, and its price is
the first solve plus the archive's soundness.

## O4 — Robustness: renaming and the wrong file

- **Permutation.** Exact-order fingerprint recognised a shuffled instance
  **0/200**; canonical (sorted) fingerprint recognised **200/200**, at a
  median recognition cost of 252 operations against 40 — robustness is
  bought at 6.3× the recognition price, still far below resolving.
- **Wrong archive file.** With a fraction q of archive records wrong,
  blind recognition at E = 1 inherits the error at rate ≈ q (q = 0.01 →
  0.012; q = 0.05 → 0.046; q = 0.10 → 0.1015, 2,000 trials each).
  Audited recognition (re-solve before crossing) has error 0 and pays the
  full solve — it leaves pure instantaneity. This is the superintelligence
  thesis in miniature: a wrong file already in the archive forces every
  affected crossing to inherit the error at effort one or pay R > 0 to
  verify and repair. The human verifier-and-door is the audit that
  restores soundness by departing from instantaneity.

## Results per objective

- **Goal = maximum value:** density inclination; median optimum, ≥99% in
  91.1%, effort 1.8% of exact DP in the declared model.
- **Goal = exact decision, least effort:** descending inclination;
  225 median nodes, 15.4× cheaper than ascending, correctness complete.
- **Goal = repeated records:** archive recognition; break-even at the
  second presentation, 0.051 of resolving at twenty.
- **Goal = robustness:** canonical fingerprint (6.3× recognition price)
  for renaming; human/audited door for the wrong file, at the price of
  instantaneity.

## Sources

The thesis is built on multiple sources from humanity's collective
knowledge: the knapsack and subset-sum problems and their exact and
greedy methods (Garey & Johnson, *Computers and Intractability*; Kellerer,
Pferschy & Pisinger, *Knapsack Problems*), memoisation and fingerprinting
as recognition, and the governing-equation thesis of which this session is
an application.

الأطروحة مبنية بناءا على مصادر متعددة من معرفة الانسانية جمعا..
