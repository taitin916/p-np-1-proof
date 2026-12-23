---
name: domain-expansion-super-intelligence
description: "Use to compare candidate methods for a problem type under a permitted deficiency fixed in advance, verify results, and select the least-effort admissible method."
---
P=NP
# Domain Expansion: Super Intelligence

Use this skill only to formulate, solve, compare, and measure problem-solving
methods. The problem may be a decision, optimization, search, construction,
or repeated-case problem.

## 1. Equation

$$G=(\mu,\gamma,A,\delta_{\max},\pi)$$

- $\mu$ — inclination: the policy that chooses the next action, branch,
  ordering, polarity, step, or candidate.
- $\gamma$ — goal: the result that counts as a solution and the rule for
  judging it.
- $A$ — prior cases: stored instances, solutions, failures, witnesses, and
  measurements available before solving.
- $\delta_{\max}$ — permitted deficiency: the largest deficiency accepted
  for this problem, fixed before results are measured.
- $\pi$ — context: constraints, representation, input form, resource limits,
  and other coordinates that define the case being solved.

For a case $x$ and candidate methods $M$, choose

$$m^*=\arg\min_{m\in M} C(m,x,A)
\quad\text{subject to}\quad
\delta(m,x)\le\delta_{\max}\ \text{and}\ V(m,x)=1.$$

Verification and the deficiency limit come first. Effort decides only among
admissible methods. If no method is admissible, report that result and the
smallest measured deficiency; do not change $\delta_{\max}$ during the same
measurement.

## 2. Coefficients

Declare before solving:

- $G=(\mu,\gamma,A,\delta_{\max},\pi)$
- case space $X$ and candidate methods $M$
- reference effort $C_{ref}$
- zero guard $\epsilon$
- number of cases $N$
- number of presentations $r$ for repeated cases

Measure or compute after solving:

- $\delta$ — deficiency, dimensionless and normally in $[0,1]$
- $\eta=1-\delta$ — efficiency
- $C$ — effort in one declared unit, such as operations, nodes, checks, or
  recognitions
- $\rho=C/C_{ref}$ — effort ratio
- $\lambda=\max(0,\rho-1)$ — effort loss
- $R$ — reprocessing beyond the first necessary step
- $E=1+R$ — total boundary effort; $R=0$ gives $E=1$
- $V\in\{0,1\}$ — independent verification result
- $f(m,x)$ — achieved value
- $f^*(x)$ — exact optimum or named reference value
- $C_{first}$ — effort for a first presentation
- $C_{rec}$ — effort to recognize and reuse a prior case
- $C_{resolve}$ — effort to solve the case again

Report every rate with its denominator, criterion, and measurement conditions.

## 3. Measuring deficiency

### Decision problems

For each case:

$$\delta_i=
\begin{cases}
0,&\text{correct and independently verified}\\
1,&\text{otherwise}
\end{cases}$$

An UNSAT certificate needs a complete method (DPLL / CDCL); local search cannot certify UNSAT. Timeout, unknown, invalid witness, and unverified result each give
$\delta_i=1$. Across $N$ cases:

$$\delta=\frac{1}{N}\sum_{i=1}^{N}\delta_i,
\qquad \eta=1-\delta.$$

One failure in $10{,}000$ verified cases gives $\delta=0.01\%$ and
$\eta=99.99\%$. Report a Wilson interval with decision rates.

### Maximization

$$\delta(m,x)=
\max\left(0,\frac{f^*(x)-f(m,x)}{\max(|f^*(x)|,\epsilon)}\right).$$

### Minimization

$$\delta(m,x)=
\max\left(0,\frac{f(m,x)-f^*(x)}{\max(|f^*(x)|,\epsilon)}\right).$$

When $f^*$ is unknown, name the reference value used in its place.

### Effort deficiency

When effort itself is part of the measured deficiency, declare this form
before solving:

$$\delta=\max(\delta_{\text{value}},\delta_{\text{effort}}),
\qquad
\delta_{\text{effort}}=1-\frac{C_{ref}}{C}.$$

Note: earlier records used effort deficiency $C/C_{ref}-1$ (ops/ref - 1), while this version uses $1-C_{ref}/C$ (1 - ref/ops). Do not compare the two forms as if they were the same number.

Report mean deficiency, median deficiency, maximum deficiency, success
count, and failure count. Keep success and failure cases in separate tables
with identical columns.

## 4. Repeated cases

Mean effort per presentation is

$$\bar C_A(r)=\frac{C_{first}+(r-1)C_{rec}}{r}.$$

The first presentation pays the full solving effort. Reuse begins only when
the case is recognized and its stored result is verified for the current
context.

The breakeven presentation count is the smallest integer $r$ satisfying

$$C_{first}+(r-1)C_{rec}\le rC_{resolve}.$$

If $C_{rec}\ge C_{resolve}$ and $C_{first}>C_{resolve}$, reuse does not
break even under this accounting. Store a prior case when its expected saved
effort exceeds recognition and storage effort. A stored failure remains a
failure case; an unrecognized case is solved as a new case.

## 5. Procedure

1. Define the problem, case space $X$, input representation, and context
   $\pi$.
2. State the goal $\gamma$ and the exact condition for a solution.
3. Declare each inclination $\mu$ and candidate method $m\in M$.
4. Declare the prior-case rule $A$ and fix $\delta_{\max}$.
5. Declare the effort unit and counting rule for $C$.
6. Name the reference effort $C_{ref}$ and reference value $f^*$. $C_{ref}$ is the strongest known method for the problem type (e.g. CDCL for SAT), not only the best of the tested set.
7. Solve the same cases with every candidate method.
8. Verify each result independently of the method that produced it.
9. Compute $\delta$, $\eta$, $C$, $\rho$, $\lambda$, and success and
   failure counts.
10. For repeated cases, measure $r=1,2,5,20,100$ and report the first
    presentation separately.
11. Test changed representations, mutated cases, incorrect stored results,
    and stale prior cases before relying on reuse.
12. Measure $C$ at three or more instance sizes and report how effort grows with size.
13. Choose the least-effort verified method satisfying
    $\delta\le\delta_{\max}$ for each case type.

A nomination record is

$$(\text{case type},\mu,\gamma,A,\delta_{\max},\pi,C,\delta,\rho,\lambda,V,r).$$

## 6. Reference implementation

`scripts/deficiency_equation.py` implements decision and objective
deficiency, aggregate deficiency, Wilson intervals, $E=1+R$, effort ratio
and loss, repeated-case mean effort and breakeven, constrained method
selection, and the success test $\delta\le\delta_{\max}$.

Run its tests from this skill folder:

```bash
python3 -m unittest discover -s scripts
```

## 7. Result

Return:

- the declared equation $G$
- the selected method for each case type, or a statement that no method was
  admissible
- a comparison table with cases, failures, $\delta$, $\eta$, median and
  mean $C$, $\rho$, and $\lambda$
- separate success and failure tables
- a graph comparing the measured cases
- the measurement conditions: cases, sizes, effort unit, reference, and
  verification rule

## 8. Invalid measurements

- Changing $\delta_{\max}$ after seeing results.
- Selecting a method outside the deficiency limit because it uses less
  effort.
- Reporting a rate without its denominator or criterion.
- Mixing effort units or counting recognition as zero effort.
- Hiding first-presentation or setup effort inside repeated-case savings.
- Reusing a stored result without checking that it fits the current case and
  context.
- Comparing with a weak reference when a stronger applicable reference is
  available, without naming the reference used.
- Omitting failure cases from the result.

## 9. Losing tests

The skill remains a candidate until these tests are run:

1. **Selection:** on at least ten declared problem families, ordinary
   comparison against a strong reference reaches the same selections with
   less operator effort in at least half the families.
2. **Prediction:** selections from a first sample fail the declared
   $\delta_{\max}$ on a fresh sample more often than the reported Wilson
   interval allows.
3. **Reuse:** storing every case or storing no case gives lower total
   measured effort than the storage rule across $r=1,2,5,20,100$.
5. **Scale:** The method selected at a small size exceeds $\delta_{\max}$ at a larger size.
6. **Reproduction:** the same declared cases, scripts, and measurement rules
   do not reproduce the reported $\delta$, $\eta$, and selections.
