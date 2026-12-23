# The Deficiency Equation: A Mathematical Specification for Use, Trial, and Measurement

This specification presents the equation in a form another researcher can implement, run, and measure. It defines every variable, fixes the order of judgment, gives the deficiency ratio for decision and optimization problems, prices effort and archive recognition, and states a complete measurement protocol. The worked SAT example reaches the 0.01% line arithmetically and reports a measured exact-SAT comparison beside it.

*Abstract explanation.* Declare the goal before the trial, declare the inclination that chooses each step, keep the archive of accepted and rejected records, fix the permitted deficiency from outside, and select the least-effort method that does not cross that deficiency. That is the whole usable equation.

## 1. The governing equation

A governed system is the tuple

$$G=(\mu,\gamma,A,\delta_{\max},\pi)$$

where mu is the inclination, gamma is the goal, A is the archive, delta_max is the maximum permitted deficiency fixed from outside before measurement, and pi is the envelope or licence format by which a record or key is recognised.

For an instance x and a set of candidate methods M, the equation selects

$$m^*=\arg\min_{m\in M} C(m,x,A)\quad\text{subject to}\quad \delta(m,x)\le\delta_{\max}\ \text{and}\ V(m,x)=1$$

where C is declared effort, delta is measured deficiency, and V is independent verification. If no method satisfies the constraint, the equation returns no admissible method; it does not silently relax delta_max.

The order is lexicographic. First the result must be inside the permitted deficiency and verified. Only then is effort compared. A faster method outside the deficiency limit is not more effective under this equation, because effectiveness is least effort loss at the same permitted result.

*Abstract explanation.* The goal says what counts, the inclination says how to move, the archive remembers, the deficiency draws the boundary, and effort is minimised only inside that boundary.

## 2. Variables

| Symbol | Name | Mathematical type | How it is fixed |
|---|---|---|---|
| x | Instance or arriving record | Element of a declared instance space X | Supplied to the trial |
| m | Method | Algorithm or policy in candidate set M | Declared before running |
| mu | Inclination | Policy mu(a or s) choosing the next action a in state s | Declared before running |
| gamma | Goal | Objective, verdict rule, or utility used for judgment | Declared before running |
| A | Archive | Map from fingerprint to verdict, witness, state, and history | Updated only by recorded outcomes |
| delta | Deficiency | Dimensionless number, normally in [0,1] | Measured after the run |
| delta_max | Permitted deficiency | Dimensionless limit in [0,1] | Fixed from outside before the run |
| pi | Envelope | Agreed wrapping, licence, and recognition coordinates | Fixed by the receiving system |
| C | Effort | Declared operation count, nodes, checks, or another priced unit | Counted during the run |
| R | Reprocessing | Repeated work in boundary-step units | Counted during the run |
| E | Boundary effort | E = 1 + R | Computed from R |
| V | Verification | 1 if independently verified, otherwise 0 | Checked after solving |
| r | Presentations | Positive integer count of arrivals of a record | Declared in the trial |

The inclination may be a branching rule, phase rule, ordering, heuristic, learned policy, or human instruction. The goal may be a decision verdict, maximum value, minimum cost, minimum delay, maximum safety, or a declared combination. Changing either one creates a different equation instance and must be recorded as such.

## 3. Deficiency ratio

### 3.1 Decision problems

For one decision case, including SAT and UNSAT,

$$\delta_i=0\ \text{if the verdict is correct and verified; otherwise}\ \delta_i=1$$

A timeout, unknown verdict, invalid witness, or unverified claim has deficiency 1 for that case. Over N cases,

$$\delta=\frac{1}{N}\sum_{i=1}^{N}\delta_i=\frac{\text{failed or unverified cases}}{N}$$

and efficiency is

$$\eta=1-\delta$$

The standard success line used in this specification is

$$\delta\le 0.01\%=0.0001,\qquad \eta\ge 99.99\%$$

### 3.2 Maximization problems

If f(m,x) is achieved value and f*(x) is the exact optimum,

$$\delta(m,x)=\max\left(0,\frac{f^*(x)-f(m,x)}{\max(|f^*(x)|,\epsilon)}\right)$$

### 3.3 Minimization problems

$$\delta(m,x)=\max\left(0,\frac{f(m,x)-f^*(x)}{\max(|f^*(x)|,\epsilon)}\right)$$

Here epsilon is a tiny declared constant preventing division by zero. When the optimum is unknown, the report must name the reference value used instead of f* and must not call the resulting ratio exact-optimum deficiency.

### 3.4 Aggregate deficiency

For case deficiencies delta_1 to delta_N,

$$\bar{\delta}=\frac{1}{N}\sum_{i=1}^{N}\delta_i$$

Report also the median, maximum, number of successes at delta_max, and number of failures. A mean alone can hide a catastrophic case; the archive therefore stores success cases and failure cases separately.

*Abstract explanation.* Deficiency is the measured distance from the required result. Zero is exact. One is complete failure for a decision case. The 0.01% line permits one failure in ten thousand decision cases.

## 4. Effort, effort loss, and the archive

Boundary effort is

$$E=1+R$$

In the sound state R = 0 and E = 1. Reprocessing appears when rejected or unauthorised material continues to move and is handled again, when a wrong archive record is inherited and repaired, or when a result must be produced and verified again because the first act did not close.

For method effort C_m and reference effort C_ref, the effort ratio and effort loss are

$$\rho=\frac{C_m}{C_{ref}},\qquad \lambda=\max(0,\rho-1)$$

A ratio below 1 is an effort saving. A ratio above 1 is effort loss. The reference must be named: exact solver, warm solver, previous method, or another declared baseline.

For a record presented r times, with first-arrival effort C_first and recognition effort C_rec, mean archive effort per presentation is

$$\bar{C}_A(r)=\frac{C_{first}+(r-1)C_{rec}}{r}$$

The first arrival pays in full. Recognition begins only after registration. Archive breakeven against resolving effort C_resolve is the smallest integer r satisfying

$$C_{first}+(r-1)C_{rec}\le rC_{resolve}$$

If C_rec is not below C_resolve, recognition never breaks even on effort. Register a record for recognition when the expected saved solving effort exceeds recognition and storage cost under the declared accounting model.

The archive stores accepted and rejected records together:

$$A:\operatorname{fingerprint}(x)\mapsto(\text{verdict},\text{witness},\text{state},\text{history})$$

A rejected record remains known as rejected. An unknown fingerprint is not treated as accepted. A structurally verified match is required before reusing a verdict when renaming or canonicalization is used; the hash alone is not the verdict.

*Abstract explanation.* The archive does not abolish the first cost. It converts repetition into recognition, and its value is measured by how quickly the mean effort falls.

## 5. The exact key gate

Experimental tolerance and gate acceptance are different coordinates. A trial may accept a method at delta at most 0.0001. A key at a gate crosses only at exact value one.

Let the declared gate coordinates be fingerprint, inclination, goal, envelope, archive state, and any further coordinates fixed by the receiver. Then

$$v(k)=1\ \text{if every coordinate matches; otherwise}\ v(k)=0$$

$$\text{cross}(k)=1\iff v(k)=1$$

A value below one does not cross. A value above the declared form does not cross. At the first gate the pi layer is recorded and consumed or replaced by the first gate licence; at the second gate the same key is therefore missing part of its original equation and its fingerprint is recognised in a place it is not permitted to reach. Different gates may carry different inclinations and deficiencies, so crossing one gate does not inherit crossing the next.

*Abstract explanation.* Measurement may permit a small declared deficiency. Crossing permits none. The first is how methods are compared; the second is how doors remain doors.

## 6. Measurement protocol

Another researcher can apply the equation by the following protocol.

1. Declare the problem, instance space, dataset or generator, sizes, distributions, and seed.
2. Declare the goal gamma and the exact result that counts as success.
3. Declare every inclination mu and method m before running, including a weak or random control where useful.
4. Fix delta_max from outside before seeing results. The default line is 0.0001.
5. Declare the effort unit and counting rule. Operation counts, search nodes, clause inspections, recognition operations, and wall-clock time must not be mixed without conversion.
6. Declare the reference method for effort ratio and effort loss.
7. Run every method on the same cases. Record verdict or value, witness, verification, deficiency, effort, timeout state, and archive state for each case.
8. Verify independently. For SAT, check the witness clause by clause. For UNSAT, retain the exact solver exhaustion, proof certificate, or named verification route. For optimization, compare with the exact optimum or named reference.
9. Compute delta, efficiency, success count, failure count, median effort, mean effort, effort ratio, and effort loss for every method.
10. For decision rates, report a Wilson confidence interval. A small sample with zero failures does not by itself establish a population rate at or below 0.01%.
11. Store success equations and failure cases in separate archives with the same columns, so new cases can be added without changing the definition.
12. Nominate by case type: among methods satisfying delta at most delta_max, choose least effort; where none satisfies it, report that result and the closest measured deficiency.

The minimum record for each case is: case identifier, problem family, size, method, inclination, goal, delta_max, verdict or value, reference value, deficiency, effort, verification state, presentations, and archive state.

## 7. Worked SAT example at 0.01%

Suppose a researcher predeclares delta_max = 0.0001 and runs a SAT method on 10,000 independently verified cases. The method returns the correct verified verdict on 9,999 cases and fails or remains unverified on 1 case. Then

$$\delta=\frac{1}{10000}=0.0001=0.01\%$$

$$\eta=1-\delta=0.9999=99.99\%$$

The method meets the success line exactly. Two failures would give delta = 0.0002 = 0.02% and would not meet it. The 95% Wilson interval for 1 failure in 10,000 cases is approximately 0.0000177 to 0.0005663, so the observed rate meets the line while the population rate remains an estimate, not a certainty.

If the same method uses median effort 40,000 declared operations against a named reference median of 50,000, then rho = 0.8 and effort loss lambda = 0. It is admissible at the deficiency line and saves 20% median effort against that reference. If another method uses 10,000 operations but fails 20 cases in 10,000, its delta is 0.002, so the equation does not select it at delta_max = 0.0001 despite its speed.

*Abstract explanation.* One failure in ten thousand is the arithmetic heart of the 0.01% line. Speed enters only after that line is met.

## 8. Measured SAT comparison included with this specification

The accompanying experiment generated 100 random 3-SAT instances at clause-to-variable ratio 4.26: 60 instances with 30 variables and 40 with 40 variables, seed 20261222. Four exact DPLL inclinations were run on the same instances: majority polarity, Jeroslow-Wang, first variable, and random. Effort is declared literal inspections in the included implementation, not wall-clock time. A declared cap of 20,000 search nodes applied; no method reached it. SAT witnesses were checked clause by clause, all verdicts agreed, and UNSAT verdicts rest on exact DPLL exhaustion in this implementation.

| Method | Cases | Failures | Deficiency | Median effort |
|---|---:|---:|---:|---:|
| DPLL majority | 100 | 0 | 0 | 42,912 |
| DPLL Jeroslow-Wang | 100 | 0 | 0 | 35,985 |
| DPLL first | 100 | 0 | 0 | 142,020 |
| DPLL random | 100 | 0 | 0 | 192,837 |
| Archive majority, r = 20 | 100 | 0 | 0 | 2,545 |
| Archive majority, r = 100 | 100 | 0 | 0 | 828 |

At the measured deficiency line, Jeroslow-Wang is the least median-effort new-instance inclination in this sample, at 0.839 of majority median effort. Archive recognition at twenty presentations has median mean effort 0.059 of first-arrival majority effort; at one hundred presentations the ratio is 0.019. Zero failures in 100 cases gives a 95% Wilson upper bound near 3.70%, so this sample compares effort at exact observed results and does not establish a population deficiency at or below 0.01%. Establishing that rate requires the larger predeclared trial illustrated above.

The graph is `experiments/comparison-graph.png`. The script is `experiments/run_sat_example.py`; raw rows are `experiments/results.csv`; the summary is `experiments/results.json`.

### 8.1 CDCL baseline and scaling

The baseline is a CDCL (conflict-driven clause learning) solver with watched literals, 1-UIP learning, VSIDS, phase saving, and Luby restarts, brute-force-checked on 500 small instances. It was run on random 3-SAT at clause-to-variable ratio 4.26 at three sizes, against the named DPLL-majority reference. Correctness is judged as in Section 3.1: $\delta=0$ for a correct verified verdict, $\delta=1$ otherwise. Effort is declared literal inspections; the counting asymmetry (watched literals for CDCL, full scan for DPLL) is declared and the ratios must not be read as wall-clock ratios. Effort loss is $\lambda=\max(0,\,C/C_{ref}-1)$; $\lambda$ is not $\delta$.

| Variables $n$ | Cases | CDCL median effort | DPLL-majority median effort | $\rho$ (CDCL/DPLL) | $\lambda$ (CDCL) | $\delta$ observed |
|---:|---:|---:|---:|---:|---:|---:|
| 25 | 40 | 905 | 20,718 | 0.0437 | 0 | 0 |
| 35 | 40 | 1,555 | 43,725 | 0.0356 | 0 | 0 |
| 45 | 30 | 3,622 | 195,612 | 0.0185 | 0 | 0 |

Zero failures in these samples gives 95% Wilson upper bounds of 0.088, 0.088, and 0.114 respectively, so a population deficiency at or below 0.01% is not established by this table. Regenerate with `python3 experiments/cdcl_scaling.py`, which writes `experiments/cdcl-scaling.csv`.

## 9. Reference implementation

The included Python module `code/deficiency_equation.py` implements decision deficiency, maximization and minimization deficiency, aggregate deficiency, Wilson intervals, E = 1 + R, effort ratio and loss, archive mean effort and breakeven, exact key value, constrained method selection, and the default 0.01% success test. The tests in `code/test_deficiency_equation.py` check the SAT arithmetic, archive formula, exact gate, and constrained selection.

A researcher using another language needs only preserve the definitions and order of judgment: verify first, enforce delta_max, then minimise declared effort.

## 10. Nomination rule

For each problem family and case type, archive the equation that succeeds:

$$(\text{family},\mu,\gamma,A,\delta_{\max},\pi,C,\delta,\rho)$$

Add new success cases to the success archive and new failures to the failure archive under the same columns. When a later method reaches the same deficiency line with lower effort on the same declared cases, it replaces the nomination for that case type; the earlier record remains in history.

Determine the goal, incline the equation, update the archive, fix the deficiency from outside, experiment, compare, and choose for each case until the correct 1 is approached with no extra effort and no extra instantaneous time.

Sources include SAT and UNSAT, DPLL, Jeroslow-Wang branching, exact verification, archive recognition by fingerprint, binomial rate intervals, and the measured experiments accompanying this specification.

