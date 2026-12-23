# Guide: Algorithms and Data Structures

Use this guide when choosing an algorithm or data structure for search, sorting, graph problems, constraint solving, scheduling, compression, or repeated queries. It is the closest guide to the runnable examples in this repository.

Back to the [guide index](README.md) · [Skill](../SKILL.md) · [Runnable examples](../examples/)

## 1. Put the problem in the equation

$$G=(\mu,\gamma,A,\delta_{\max},\pi)$$

| Term | In this field |
| --- | --- |
| $\mu$ — inclination | Branching, ordering, pivot, heuristic, polarity, traversal, or candidate-generation policy. |
| $\gamma$ — goal | The exact result required: a verified solution, an optimum, a proof of no solution, or a value within the declared deficiency of the reference. |
| $A$ — prior cases | Stored instances, witnesses, rejected cases, learned clauses, indexes, memo tables, and previous measurements. |
| $\delta_{\max}$ — permitted deficiency | A fraction in $[0,1]$, fixed before measuring: `0.0001` = 0.01%, `0.01` = 1%, `0.67` = 67%. Choose it from the cost of being wrong in this field, not from the results you hope to see. |
| $\pi$ — context | Instance family, size, density, representation, memory limit, and whether repeated or renamed cases occur. |

Choose the least-effort verified method inside the limit:

$$m^*=\arg\min_{m\in M} C(m,x,A)\quad\text{subject to}\quad \delta(m,x)\le\delta_{\max}\ \text{and}\ V(m,x)=1.$$

## 2. Candidate methods to compare

- Exact complete method
- Strong known reference method
- Greedy construction
- Local improvement
- Branch and bound
- Memoization or archive recognition
- Randomized method with a fixed seed

Always include the strongest known reference method available for the problem, plus a weak or simple control that is allowed to win. A comparison in which the preferred method cannot lose is not a measurement.

## 3. What deficiency means here

Decision deficiency is the fraction of cases with a wrong, missing, or unverified verdict. Optimization deficiency is the relative gap from the exact optimum or named reference value. If effort is part of the goal, declare effort deficiency before running.

Report mean, median, and maximum deficiency, plus success and failure counts with denominators. Keep success and failure cases in separate tables with identical columns.

## 4. Effort and reference

Operations, nodes, comparisons, checks, memory accesses, or recognitions. State the counting rule; do not mix units.

Name the reference effort $C_{ref}$ before running. Report effort ratio $\rho=C/C_{ref}$ and effort loss $\lambda=\max(0,\rho-1)$ beside deficiency, so a method cannot look efficient merely because its failures were cheap.

## 5. Verification

Check witnesses independently, compare verdicts with a complete method where possible, and verify optimality claims against an exact solver or bound.

Verification and the deficiency limit come first. Effort decides only among admissible methods. If no method is admissible, report that and the smallest measured deficiency; do not move $\delta_{\max}$ inside the same measurement.

## 6. Workflow

1. Declare the case space, context $\pi$, and goal $\gamma$ in writing.
2. Fix $\delta_{\max}$ before seeing comparative results.
3. Declare every candidate method and its inclination $\mu$.
4. Declare the prior-case rule $A$: what may be reused, and how reuse is checked against the current context.
5. Run every candidate on the same cases.
6. Verify every result independently of the method that produced it.
7. Compute $\delta$, $\eta=1-\delta$, $C$, $\rho$, and $\lambda$ for each case type.
8. For repeated cases, report presentations $r=1,2,5,20,100$ and keep the first presentation separate.
9. Select the least-effort admissible method per case type, or state that none was admissible.

## 7. Cases to measure

Use at least three instance sizes and more than one family. Include easy, hard, unsatisfiable or infeasible, mutated, renamed, and repeated cases.

Every number in the final report must come from running the measurement, not from expectation. If a number is illustrative, label it as a setup choice, never as a result.

## 8. Losing test

The method selected at a small size exceeds the deficiency limit at a larger size or on a fresh family.

Write this test down before running. If it triggers, the selection is retired or restricted to the regime where it was verified; it is not defended by changing the limit afterward.

## 9. Invalid measurement in this field

Comparing only with a weak baseline, omitting timeouts, treating a heuristic failure to find a solution as proof that none exists, or reporting speed without correctness.

## 10. Output package

- Declared equation $G$ and measurement conditions
- Selected method per case type, or a statement that none was admissible
- Comparison table: cases, failures, $\delta$, $\eta$, median and mean $C$, $\rho$, $\lambda$
- Separate success and failure tables
- Effort measured at three or more sizes or regimes, with growth reported
- Losing-test result and the regime where the selection remains valid
