# The Coefficients of the Deficiency Equation: Definitions, Lemmas, and Measurement

## Abstract

This paper defines every coefficient and variable of the deficiency equation in academic form. A governed system is $G=(\mu,\gamma,A,\delta_{\max},\pi)$, where $\mu$ is inclination, $\gamma$ is goal, $A$ is archive, $\delta_{\max}$ is the externally fixed permitted deficiency, and $\pi$ is envelope. For instance $x$ and candidate methods $M$, the equation selects the least-effort verified method whose measured deficiency does not exceed $\delta_{\max}$. The paper gives the type, domain, unit, time of fixing, and measurement rule of each coefficient; proves the selection, deficiency, archive, effort, and exact-gate lemmas; and states a reproducible measurement protocol by which other researchers can use, try, and measure the equation and its deficiency ratio.

One reservation is recorded here: measured results establish the equation inside the declared instances, effort model, and verification route; they do not by themselves transfer a rate to unmeasured instances.

*Abstract explanation.* The goal states what counts, the inclination states how the system moves, the archive remembers accepted and rejected records, the permitted deficiency draws the boundary before measurement, and effort is minimised only inside that boundary.

## 1. The governing equation

**Definition 1 (Governed system).** A governed system is the ordered tuple

$$G=(\mu,\gamma,A,\delta_{\max},\pi)$$

whose components are defined in Section 2. Changing any component produces a different governed system and must be recorded as such.

**Definition 2 (Selection).** Let $X$ be a declared instance space, $x\in X$ an instance, and $M$ a finite declared set of candidate methods. The deficiency equation selects

$$m^*=\arg\min_{m\in M} C(m,x,A)\quad\text{subject to}\quad \delta(m,x)\le\delta_{\max}\ \text{and}\ V(m,x)=1$$

where $C$ is declared effort, $\delta$ is measured deficiency, and $V$ is independent verification. If the admissible set is empty, the equation returns no admissible method; it does not relax $\delta_{\max}$ silently. Ties in effort are broken by a rule declared before measurement.

*Abstract explanation.* Verification and deficiency come first; speed is compared only among methods already inside the permitted boundary.

## 2. Coefficients and variables

| Symbol | Name | Type and domain | Fixed or measured | Definition |
|---|---|---|---|---|
| $G$ | Governed system | Tuple | Declared before trial | $G=(\mu,\gamma,A,\delta_{\max},\pi)$ |
| $\mu$ | Inclination | Policy from state to action | Declared before trial | The rule choosing the next action, branch, polarity, order, or step |
| $\gamma$ | Goal | Objective or judgment rule | Declared before trial | The result that counts: verdict, value, safety, delay, or declared combination |
| $A$ | Archive | Map from fingerprint to record | Updated by outcomes only | Accepted and rejected records with verdict, witness, state, and history |
| $\delta_{\max}$ | Permitted deficiency | Dimensionless, $[0,1]$ | Fixed externally before trial | Greatest deficiency accepted for selection |
| $\pi$ | Envelope | Licence and recognition format | Fixed by receiver | Wrapping coordinates by which a record or key is recognised |
| $X$ | Instance space | Declared set | Declared before trial | All instances or records admitted to the trial |
| $x$ | Instance | $x\in X$ | Supplied | One problem, record, key, or arriving case |
| $M$ | Candidate methods | Finite declared set | Declared before trial | Methods or equations compared on the same cases |
| $m$ | Method | $m\in M$ | Declared before trial | One algorithm, policy, or equation instance |
| $m^*$ | Selected method | $m^*\in M$ or none | Computed | Least-effort admissible verified method |
| $\delta$ | Deficiency | Dimensionless, normally $[0,1]$ | Measured after run | Distance from required result under $\gamma$ |
| $\eta$ | Efficiency | Dimensionless, $\eta=1-\delta$ | Computed | Complement of deficiency |
| $C$ | Effort | Non-negative declared unit | Counted during run | Operations, nodes, checks, recognitions, or declared priced unit |
| $C_{ref}$ | Reference effort | Same unit as $C$ | Declared before trial | Named baseline effort for ratio and loss |
| $\rho$ | Effort ratio | $\rho=C/C_{ref}$, non-negative | Computed | Relative effort against the named reference |
| $\lambda$ | Effort loss | $\lambda=\max(0,\rho-1)$ | Computed | Excess effort above the reference |
| $R$ | Reprocessing | Non-negative boundary-step units | Counted during run | Repeated work after the first closing act |
| $E$ | Boundary effort | $E=1+R$ | Computed | One sound boundary act plus reprocessing |
| $V$ | Verification | $V\in\{0,1\}$ | Checked independently | $1$ if verified, otherwise $0$ |
| $r$ | Presentations | Positive integer | Declared | Number of arrivals of the same record |
| $C_{first}$ | First-arrival effort | Same unit as $C$ | Counted | Full effort paid at first arrival |
| $C_{rec}$ | Recognition effort | Same unit as $C$ | Counted | Effort to recognise a registered record |
| $C_{resolve}$ | Re-solving effort | Same unit as $C$ | Counted | Effort to solve again without recognition |
| $f(m,x)$ | Achieved value | Real number | Measured | Objective value returned by method $m$ on $x$ |
| $f^*(x)$ | Exact optimum | Real number | Computed or named reference | Best attainable objective value on $x$ |
| $\epsilon$ | Zero guard | Small positive constant | Declared | Prevents division by zero in value deficiency |
| $N$ | Number of cases | Positive integer | Declared | Denominator of an aggregate decision rate |
| $i$ | Case index | $i=1,\ldots,N$ | Assigned | Index of one measured case |
| $\delta_i$ | Case deficiency | Dimensionless | Measured | Deficiency of case $i$ |
| $\bar{\delta}$ | Mean deficiency | Dimensionless | Computed | Arithmetic mean of case deficiencies |
| $k$ | Key | Declared key space | Supplied | Record or credential presented at a gate |
| $v(k)$ | Key value | $v(k)\in\{0,1\}$ | Checked at gate | $1$ exactly when every gate coordinate matches |
| $\operatorname{fingerprint}(x)$ | Fingerprint | Declared identifier | Computed | Recognition identifier of record $x$ |

**Definition 3 (Inclination $\mu$).** Inclination is a policy $\mu(s)$ assigning an action to a state $s$. In SAT it may assign branching variable and polarity; in routing it may assign next city; in an archive system it may assign recognition, rejection, audit, or human review. Inclination is not a comment after the result: it is part of the equation before the first step.

**Definition 4 (Goal $\gamma$).** Goal is the judgment rule by which a result is counted. A decision goal counts correct verdict; a maximisation goal counts achieved value; a minimisation goal counts cost, distance, delay, or another declared quantity. The same method under two goals is two measurements, not one.

**Definition 5 (Archive $A$).** Archive is the map

$$A:\operatorname{fingerprint}(x)\mapsto(\text{verdict},\text{witness},\text{state},\text{history})$$

storing accepted and rejected records together. A rejected record remains known as rejected. An unknown fingerprint is not accepted by default.

**Definition 6 (Permitted deficiency $\delta_{\max}$).** Permitted deficiency is the greatest deficiency accepted for selection. It is fixed from outside the method, before results are seen. The standard strict line in the accompanying experiments is $\delta_{\max}=0.01\%=0.0001$, with efficiency $\eta\ge99.99\%$. Other trials may fix $67\%$ or another declared value; the value is part of the experiment, not a property discovered afterward.

**Definition 7 (Envelope $\pi$).** Envelope is the agreed licence format and recognition coordinates carried by a record or key: sender, fingerprint, inclination, goal, archive state, gate licence, and any further coordinates fixed by the receiver. A fingerprint alone is not a licence to cross.

*Abstract explanation.* Every coefficient has a time: goal, inclination, archive rule, envelope, and permitted deficiency are declared before; deficiency, effort, and verification are measured after.

## 3. Deficiency coefficients

### 3.1 Decision deficiency

For decision case $i$, including SAT and UNSAT,

$$\delta_i=0\ \text{if the verdict is correct and verified; otherwise}\ \delta_i=1$$

Timeout, unknown verdict, invalid witness, and unverified claim each have $\delta_i=1$. Over $N$ cases,

$$\delta=\frac{1}{N}\sum_{i=1}^{N}\delta_i,\qquad \eta=1-\delta$$

Thus one failure in $10{,}000$ verified decision cases gives $\delta=0.0001=0.01\%$ and $\eta=99.99\%$.

### 3.2 Value deficiency

For maximisation,

$$\delta(m,x)=\max\left(0,\frac{f^*(x)-f(m,x)}{\max(|f^*(x)|,\epsilon)}\right)$$

For minimisation,

$$\delta(m,x)=\max\left(0,\frac{f(m,x)-f^*(x)}{\max(|f^*(x)|,\epsilon)}\right)$$

When $f^*(x)$ is unknown, the reference value used instead must be named, and the ratio must not be called exact-optimum deficiency.

### 3.3 Aggregate deficiency

$$\bar{\delta}=\frac{1}{N}\sum_{i=1}^{N}\delta_i$$

Mean deficiency is reported with median, maximum, success count at $\delta_{\max}$, and failure count. Success cases and failure cases are archived separately under the same columns.

## 4. Effort coefficients

Boundary effort is

$$E=1+R$$

The sound state is $R=0$, hence $E=1$. Reprocessing $R$ counts work repeated because rejected or unauthorised material continued to move, a wrong archive record was inherited and repaired, or a result had to be produced and verified again.

Effort ratio and effort loss against named reference $C_{ref}$ are

$$\rho=\frac{C}{C_{ref}},\qquad \lambda=\max(0,\rho-1)$$

A method is more effective under the equation when it reaches the same permitted deficiency and verification with smaller effort loss. A faster method outside $\delta_{\max}$ is not selected.

For a record presented $r$ times, mean archive effort per presentation is

$$\bar{C}_A(r)=\frac{C_{first}+(r-1)C_{rec}}{r}$$

Archive breakeven against re-solving is the smallest integer $r$ satisfying

$$C_{first}+(r-1)C_{rec}\le rC_{resolve}$$

*Abstract explanation.* The archive does not abolish the first cost. It converts repetition into recognition, and the coefficients $C_{first}$, $C_{rec}$, and $r$ state exactly when that conversion pays.

## 5. Exact gate coefficient

Experimental tolerance and gate acceptance are different coordinates. A trial may select a method at $\delta\le\delta_{\max}$. A key crosses a gate only at exact value one:

$$v(k)=1\ \text{if every declared gate coordinate matches; otherwise}\ v(k)=0$$

$$\text{cross}(k)=1\iff v(k)=1$$

A value below one does not cross. A value above the declared form does not cross. At the first gate the $\pi$ layer is recorded and consumed or replaced by the first gate licence; at the second gate the same key therefore lacks part of its original equation and its fingerprint is recognised in a place it is not permitted to reach. Crossing one gate does not inherit crossing the next.

## 6. Lemmas

**Lemma 1 (Lexicographic selection).** If $m^*$ is selected by Definition 2, then $V(m^*,x)=1$, $\delta(m^*,x)\le\delta_{\max}$, and no verified method inside $\delta_{\max}$ has smaller declared effort.

*Proof.* The admissible set contains exactly the methods satisfying verification and deficiency. Selection minimises $C$ over that set. Therefore the selected method satisfies both constraints and has least effort among admissible methods. ∎

**Lemma 2 (No silent relaxation).** If no candidate satisfies $V=1$ and $\delta\le\delta_{\max}$, the equation selects no method.

*Proof.* The admissible set is empty, and minimisation over an empty set returns no element. Changing $\delta_{\max}$ would define a different governed system by Definition 1. ∎

**Lemma 3 (Decision deficiency bounds).** For $N$ decision cases, $0\le\delta\le1$ and $\eta=1-\delta$. If $k$ is the number of failures, the line $\delta\le0.0001$ holds exactly when $k\le\lfloor N/10000\rfloor$: for example $N<10{,}000$ permits no failure, and $N=10{,}000$ permits at most one.

*Proof.* Each $\delta_i$ is $0$ or $1$, so their mean $\delta=k/N$ lies in $[0,1]$, where $k$ is the integer failure count. Then $\delta\le0.0001$ is $k/N\le1/10000$, i.e. $k\le N/10000$; since $k$ is an integer, this is $k\le\lfloor N/10000\rfloor$. ∎

**Lemma 4 (Threshold monotonicity).** If $\delta_{\max}^{(1)}\le\delta_{\max}^{(2)}$, every method admissible at the first threshold is admissible at the second, and selected effort at the second threshold is no greater than selected effort at the first when both selections exist.

*Proof.* The first admissible set is contained in the second. Minimising the same effort function over a larger set cannot increase the minimum. ∎

**Lemma 5 (Archive mean effort).** If $C_{rec}<C_{first}$, then $\bar{C}_A(r)$ decreases as $r$ increases and approaches $C_{rec}$.

*Proof.* $\bar{C}_A(r)=C_{rec}+(C_{first}-C_{rec})/r$. The second term is positive and decreases with $r$, approaching zero. ∎

**Lemma 6 (Archive breakeven).** If $C_{rec}<C_{resolve}$, archive recognition eventually breaks even against re-solving. If $C_{rec}\ge C_{resolve}$ and $C_{first}>C_{resolve}$, it never breaks even.

*Proof.* Breakeven inequality rearranges to $(C_{resolve}-C_{rec})r\ge C_{first}-C_{rec}$. With positive coefficient on $r$, a sufficiently large integer $r$ satisfies it. With non-positive coefficient and $C_{first}>C_{resolve}$, the left side cannot reach the required positive gap. ∎

**Lemma 7 (Effort loss).** $\lambda=0$ exactly when $C\le C_{ref}$, and $\lambda>0$ exactly when $C>C_{ref}$.

*Proof.* $\rho=C/C_{ref}$ for positive reference effort. Thus $\rho\le1$ exactly when $C\le C_{ref}$, and $\lambda=\max(0,\rho-1)$ is zero exactly in that case. ∎

**Lemma 8 (Exact gate).** A key crosses exactly when $v(k)=1$. In particular, experimental deficiency tolerance $\delta_{\max}>0$ does not authorise a deficient key to cross.

*Proof.* Crossing is defined by $v(k)=1$, and $v(k)=0$ when any coordinate differs. The selection threshold $\delta_{\max}$ does not occur in the gate definition. ∎

*Abstract explanation.* The lemmas separate three acts that are often confused: selecting a method, measuring its deficiency, and permitting a key to cross.

## 7. Measurement protocol

1. Declare problem family, instance space $X$, dataset or generator, sizes, distributions, and seed.
2. Declare goal $\gamma$ and the exact result counted as success.
3. Declare every inclination $\mu$, method $m\in M$, archive rule $A$, and envelope $\pi$ before running.
4. Fix $\delta_{\max}$ from outside before seeing results.
5. Declare effort unit and counting rule for $C$; do not mix operations, nodes, checks, recognitions, and wall-clock time without conversion.
6. Name reference effort $C_{ref}$ for $\rho$ and $\lambda$.
7. Run every method on the same cases; record verdict or value, witness, $V$, $\delta$, $C$, timeout state, presentations $r$, and archive state.
8. Verify independently: SAT witness clause by clause; UNSAT by exact exhaustion, proof certificate, or named route; optimisation against exact optimum or named reference.
9. Compute $\delta$, $\eta$, success and failure counts, median and mean effort, $\rho$, and $\lambda$ for every method.
10. For decision rates report a Wilson confidence interval; zero failures in a small sample does not establish a population rate at or below $0.01\%$.
11. Archive success equations and failure cases separately under identical columns.
12. Nominate by case type: among verified methods with $\delta\le\delta_{\max}$, choose least effort; if none qualifies, report that result and the closest measured deficiency.

The minimum record for each case is case identifier, family, size, method, inclination, goal, $\delta_{\max}$, verdict or value, reference value, $\delta$, $C$, $V$, $r$, and archive state.

## 8. Worked measurement

Predeclare $\delta_{\max}=0.0001$. Run a SAT method on $10{,}000$ independently verified cases. If $9{,}999$ verdicts are correct and verified and one fails, then

$$\delta=\frac{1}{10000}=0.01\%,\qquad \eta=99.99\%$$

The method meets the line exactly. If its median effort is $40{,}000$ declared operations against named reference $50{,}000$, then $\rho=0.8$ and $\lambda=0$. A second method using $10{,}000$ operations but failing $20$ cases has $\delta=0.002$ and is not selected at this threshold despite its speed.

In the accompanying measured SAT comparison, $100$ random 3-SAT instances at ratio $4.26$ gave zero observed failures for four exact DPLL inclinations; Jeroslow-Wang median effort was $35{,}985$ declared operations against majority $42{,}912$, first-variable $142{,}020$, and random $172{,}004$. Archive recognition median mean effort was $2{,}545$ at $r=20$ and $828$ at $r=100$. Zero failures in $100$ cases compares effort at exact observed results; it does not establish a population deficiency at or below $0.01\%$. A CDCL-baseline scaling table over three or more sizes is stated as a design with placeholder cells in SPEC-EN.md Section 8.1, to be filled verbatim from `code/scaling.csv` (not included in this repository yet); no scaling numbers are claimed here until that file is generated.

## 9. Nomination record

For each family and case type, archive the successful equation as

$$(\text{family},\mu,\gamma,A,\delta_{\max},\pi,C,\delta,\rho,\lambda,V,r)$$

Add new success cases to the success archive and new failures to the failure archive under the same columns. A later method reaching the same deficiency line with lower effort on the same declared cases replaces the nomination for that case type; the earlier record remains in history.

Determine the goal, incline the equation, update the archive, fix the deficiency from outside, experiment, compare, and choose for each case until the correct $1$ is approached with no extra effort and no extra instantaneous time.

Sources include SAT and UNSAT, DPLL, Jeroslow-Wang branching, exact verification, archive recognition by fingerprint, binomial rate intervals, and the measured experiments accompanying the deficiency equation.


