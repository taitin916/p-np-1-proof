# The Deficiency Equation: A Complete Mathematical Proof

TaiTin — co-authored Humanity

## Abstract

This paper gives a complete mathematical formulation and proof of the
deficiency equation. A governed system is defined by a measure, a goal, a
set of admissible methods, an externally fixed maximum deficiency, and a
policy. Every method has a cost, a verifier value, and a deficiency in the
closed interval $[0,1]$. A method is feasible only when verification
succeeds and its deficiency does not exceed the fixed bound. Among feasible
methods, the selector chooses one of least cost. We prove existence of an
optimal selector under finite and compact assumptions, lexicographic
optimality, and monotonicity in the deficiency bound. We then formalize
archive repetition, an exact-value-$1$ acceptance gate, confirmation by
repeated trials with an exact sampling bound, direction of a highly capable
system by additional deficiency constraints, the deficiency of a
presupposed answer, the absolute system $E=1+R$ with $R=0$, the pricing of a
built system with $E>1$ by deficiency, and the next-experiment loop in
which human confirmation updates the archive, and the study of deficiency
ratios and coefficient sensitivities that identifies the governing factor. The central conclusion is
that verification and bounded deficiency come first, and least effort is
sought only inside the region that satisfies them.

## 1. The governed system

**Definition 1 (Governed system).** A governed system is a tuple
$$
G=(\mu,\gamma,A,\delta_{\max},\pi),
$$
where $\mu$ is a measure or evaluation rule, $\gamma$ is a stated goal,
$A$ is a nonempty set of admissible methods, $\delta_{\max}\in[0,1]$ is a
maximum permitted deficiency fixed before measurement, and $\pi$ is a
policy that maps states and available information to an admissible method
or to a distribution over admissible methods.

**Definition 2 (State, method, and cost).** A state $s$ is the complete
relevant condition of the system at a decision point, including the input,
the goal $\gamma$, the current archive, and the constraints in force. A
method $m\in A$ is a complete procedure applicable at a state. Its cost
is a number
$$
C(m,s)\in[0,\infty),
$$
representing total effort under a declared accounting rule. When the state
is fixed, we write $C(m)$ for $C(m,s)$. Cost may aggregate time, energy,
computation, human attention, and other declared resources, provided the
aggregation rule is fixed before methods are compared.

**Definition 3 (Verifier).** A verifier is a function
$$
V(m,s)\in\{0,1\},
$$
where $V(m,s)=1$ means that method $m$, applied at state $s$, produces an
output that passes the declared verification test for goal $\gamma$, and
$V(m,s)=0$ means that it does not. When the state is fixed, we write
$V(m)$.

**Definition 4 (Deficiency).** The deficiency of a method is a number
$$
\delta(m,s)\in[0,1],
$$
assigned by the measure $\mu$, representing the normalized shortfall of
$m$ at state $s$ relative to complete satisfaction of the declared
requirements. The value $\delta=0$ denotes no measured shortfall. The
value $\delta=1$ denotes complete measured shortfall. Intermediate values
denote partial shortfall under the declared measure. When the state is
fixed, we write $\delta(m)$.

**Definition 5 (Feasible set and selector).** For a governed system $G$
at a fixed state, the feasible set is
$$
F(G)=\{m\in A : V(m)=1\ \text{and}\ \delta(m)\le\delta_{\max}\}.
$$
When $F(G)$ is nonempty and a least-cost element exists, the selector is
$$
m^{*}=\arg\min_{m\in F(G)} C(m),
$$
that is, $m^{*}\in F(G)$ and $C(m^{*})\le C(m)$ for every $m\in F(G)$. If
several methods attain the same least cost, any one of them is a selector,
and a declared tie-breaking rule may choose among them.

Equation (1), the deficiency equation in selector form, is therefore
$$
m^{*}=\arg\min_{m\in A} C(m)
\quad\text{subject to}\quad
V(m)=1,\qquad \delta(m)\le\delta_{\max}.
\tag{1}
$$
The constraints precede the minimization. Least effort is not permitted to
purchase a violation of verification or of the deficiency bound.

## 2. Existence of an optimal method

**Theorem 1 (Existence in the finite case).** If $A$ is finite and
$F(G)$ is nonempty, then a selector $m^{*}$ satisfying (1) exists.

*Proof.* Since $F(G)$ is a nonempty subset of the finite set $A$, it is
itself finite and nonempty. The set of costs $\{C(m):m\in F(G)\}$ is a
finite nonempty set of real numbers. Every finite nonempty set of real
numbers has a least element. Choose $m^{*}\in F(G)$ whose cost equals that
least element. Then $V(m^{*})=1$, $\delta(m^{*})\le\delta_{\max}$, and
$C(m^{*})\le C(m)$ for all $m\in F(G)$. Hence $m^{*}$ is a selector.
QED.

**Theorem 2 (Existence in the compact case).** Suppose $A$ is a compact
metric space, $C:A\to[0,\infty)$ is lower semicontinuous, $\delta:A\to
[0,1]$ is lower semicontinuous, and the verified set
$\{m\in A:V(m)=1\}$ is closed. If $F(G)$ is nonempty, then a selector
$m^{*}$ satisfying (1) exists.

*Proof.* Lower semicontinuity of $\delta$ implies that the sublevel set
$\{m\in A:\delta(m)\le\delta_{\max}\}$ is closed. Indeed, if
$m_k\to m$ and $\delta(m_k)\le\delta_{\max}$ for all $k$, then lower
semicontinuity gives
$\delta(m)\le\liminf_{k\to\infty}\delta(m_k)\le\delta_{\max}$, so
$m$ belongs to the sublevel set. By assumption,
$\{m\in A:V(m)=1\}$ is also closed. Hence their intersection $F(G)$ is a
closed subset of the compact space $A$, and is therefore compact. By
assumption it is nonempty.

Let $c^{*}=\inf_{m\in F(G)}C(m)$. Choose a sequence $(m_k)$ in $F(G)$
with $C(m_k)\to c^{*}$. By compactness, some subsequence converges to a
point $m^{*}\in F(G)$. Lower semicontinuity of $C$ gives
$C(m^{*})\le\liminf C(m_k)=c^{*}$. But $m^{*}\in F(G)$, so
$C(m^{*})\ge c^{*}$ by the definition of infimum. Thus
$C(m^{*})=c^{*}$, and $m^{*}$ attains the minimum. Since
$m^{*}\in F(G)$, it also satisfies $V(m^{*})=1$ and
$\delta(m^{*})\le\delta_{\max}$. QED.

## 3. Lexicographic optimality

**Definition 6 (Lexicographic order).** For methods $m$ and $m'$, write
$m\prec m'$ when $m$ is strictly preferred to $m'$ under the following
order: first, a feasible method is preferred to an infeasible method;
second, among feasible methods, the one with smaller cost is preferred;
third, among feasible methods of equal cost, a declared tie-breaking rule
may apply. Infeasible methods are not ranked as acceptable substitutes for
feasible ones.

**Theorem 3 (Lexicographic optimality of the selector).** Let $m^{*}$ be
a selector for $G$. Then no method $m\in A$ is strictly preferred to
$m^{*}$ under the lexicographic order of Definition 6. In particular, no
cheaper method can displace $m^{*}$ unless that method is also feasible,
and no feasible method is cheaper than $m^{*}$.

*Proof.* By Definition 5, $m^{*}\in F(G)$, so $m^{*}$ is feasible. Let
$m\in A$ be arbitrary. If $m$ is infeasible, then by the first clause of
Definition 6, $m$ is not preferred to the feasible method $m^{*}$,
regardless of its cost. If $m$ is feasible, then $m\in F(G)$, and the
selector property gives $C(m^{*})\le C(m)$. Hence $m$ is not strictly
preferred to $m^{*}$ on cost. If $C(m)=C(m^{*})$, the two methods are
equal in the first two criteria, and only a tie-breaking rule can
distinguish them. Therefore no method is strictly preferred to $m^{*}$.
QED.

## 4. Monotonicity in the deficiency bound

**Theorem 4 (Monotonicity as $\delta_{\max}$ increases).** Fix $\mu$,
$\gamma$, $A$, $\pi$, the state, $C$, $V$, and $\delta$. Let
$0\le d_1\le d_2\le 1$, and let $F_1$ and $F_2$ be the feasible sets for
bounds $d_1$ and $d_2$ respectively. Then $F_1\subseteq F_2$. If both
feasible sets admit selectors $m_1^{*}$ and $m_2^{*}$, then
$$
C(m_2^{*})\le C(m_1^{*}).
$$
Thus relaxing the deficiency bound cannot increase optimal cost, and
tightening it cannot decrease optimal cost.

*Proof.* If $m\in F_1$, then $V(m)=1$ and $\delta(m)\le d_1$. Since
$d_1\le d_2$, also $\delta(m)\le d_2$, so $m\in F_2$. Hence
$F_1\subseteq F_2$. In particular, $m_1^{*}\in F_2$. Since $m_2^{*}$ has
least cost in $F_2$,
$C(m_2^{*})\le C(m_1^{*})$. QED.

## 5. Archive repetition: cost and deficiency

**Definition 7 (Archive).** An archive $\mathcal{R}$ is a stored collection
of records. Each record contains at least an identified problem or claim,
a method or output, its verification result, its measured deficiency, and
the conditions under which those values were obtained. A record is
admissible for reuse at a state when its identifying conditions match the
state under the declared matching rule and its verification result was
$1$.

Repetition changes both cost and deficiency. The first time a problem is
solved, the system pays the cost of search, construction, and
verification. When the same identified problem recurs and an admissible
record is recognized, the system pays recognition and retrieval cost
instead. Recognition is itself a method and must be verified; an archive
match that has not been checked is a candidate, not a result.

**Theorem 5 (Archive repetition).** Suppose a problem recurs $n$ times.
The first occurrence is solved and verified at cost $C_0$ and stored in
the archive. Each subsequent occurrence is recognized and retrieved at
cost $c_r$, with $0\le c_r<C_0$, and the retrieved record is re-verified
before use. Then total cost over $n$ occurrences is
$$
C_{\mathrm{total}}(n)=C_0+(n-1)c_r,
$$
and average cost per occurrence,
$\bar C(n)=C_{\mathrm{total}}(n)/n$, satisfies
$\bar C(n)\to c_r$ as $n\to\infty$. Moreover, if the stored record has
deficiency $\delta_0\le\delta_{\max}$ and re-verification confirms the
same conditions, then each reuse is feasible with deficiency
$\delta_0$.

*Proof.* The first occurrence contributes $C_0$. Each of the remaining
$n-1$ occurrences contributes $c_r$. Addition gives
$C_{\mathrm{total}}(n)=C_0+(n-1)c_r$. Dividing by $n$ gives
$\bar C(n)=c_r+(C_0-c_r)/n$, which tends to $c_r$ as $n\to\infty$ since
$(C_0-c_r)/n\to 0$. For feasibility, the stored record passed verification
with deficiency $\delta_0\le\delta_{\max}$, and re-verification under the
same conditions confirms $V=1$ for the reuse. Hence each reuse lies in the
feasible set. QED.

## 6. The exact-value-$1$ acceptance gate

**Definition 8 (Value and acceptance gate).** Each claim or record $x$
carries a value $v(x)\in[0,1]$ under the declared measure, where $v(x)=1$
means complete verified satisfaction of the acceptance requirements. The
acceptance gate admits $x$ into the archive of accepted knowledge if and
only if
$$
v(x)=1.
$$
A claim with $v(x)<1$ remains in research, rejection, or revision records,
together with the reason it did not cross the gate.

**Theorem 6 (No partial value crosses the gate).** Under Definition 8, no
claim with $v(x)<1$ is accepted, and no claim with $v(x)>1$ exists.
Acceptance is decided claim by claim: if a compound record consists of
claims $x_1,\ldots,x_k$, then exactly those $x_i$ with $v(x_i)=1$ are
accepted, regardless of the values of the others.

*Proof.* The gate admits $x$ if and only if $v(x)=1$. If $v(x)<1$, the
condition fails, so $x$ is not admitted. The codomain of $v$ is $[0,1]$,
so $v(x)>1$ is impossible; excess beyond complete satisfaction has no
representation as a value above $1$ and cannot compensate for a deficiency
elsewhere. For a compound record, the gate is applied to each component
claim separately by definition, so component $x_i$ is accepted exactly
when $v(x_i)=1$. QED.

## 7. Confirmation and the sampling bound

**Definition 9 (Confirmation).** Confirmation is a repeated-trial
procedure. A method or claim is tested in $n$ trials under declared
conditions. Let $\kappa$ denote the confirmation state, consisting of the
number of trials $n$, the number of failures observed, the conditions of
the trials, and the resulting bound on the failure probability. Trials
count toward the same $\kappa$ only when their conditions match the
declared conditions; a trial under different conditions begins or joins a
different confirmation state.

**Theorem 7 (Zero-failure sampling bound).** Suppose trials are
independent, each trial fails with the same unknown probability $p$, and
zero failures are observed in $n\ge 1$ trials. For a chosen
$\alpha\in(0,1)$, the exact one-sided upper confidence bound for $p$ at
confidence level $1-\alpha$ is
$$
p\le 1-\alpha^{1/n}.
\tag{2}
$$
In particular, the bound decreases to $0$ as $n$ increases.

*Proof.* If the true failure probability is $p$, independence implies that
the probability of zero failures in $n$ trials is $(1-p)^n$. The boundary
value $p_u$ of the one-sided confidence bound is the value of $p$ at which
observing zero failures would have probability exactly $\alpha$:
$$
(1-p_u)^n=\alpha.
$$
Taking the $n$-th root gives $1-p_u=\alpha^{1/n}$, hence
$p_u=1-\alpha^{1/n}$. For any $p>p_u$, the probability of the observed
outcome, zero failures, is $(1-p)^n<\alpha$; such values of $p$ are
excluded at confidence level $1-\alpha$. Therefore the confidence bound
is $p\le 1-\alpha^{1/n}$. Finally, $\alpha^{1/n}\to 1$ as
$n\to\infty$ for fixed $\alpha\in(0,1)$, so $1-\alpha^{1/n}\to 0$.
QED.

This is the zero-failure case of the exact binomial confidence bound of
Clopper-Pearson type; it plays the same role as a Wilson-style interval
bound, namely converting an observed count into a disciplined statement
about an unknown rate, but in the zero-failure case it has the closed form
derived above. Two cautions are part of the theorem, not additions to it.
First, zero failures in $n$ trials never proves $p=0$ for finite $n$,
because $1-\alpha^{1/n}>0$. Second, the bound is only as good as the
independence and identical-conditions assumptions. Confirmation therefore
raises justified confidence by a measured amount; it does not replace the
acceptance gate of Section 6, and a claim still crosses that gate only at
value exactly $1$ under its declared requirements.

## 8. Scaling and directing a highly capable system

Greater capability enlarges the method set $A$. Enlarging $A$ under fixed
constraints cannot increase optimal cost, since every previously feasible
method remains feasible and minimization over a larger set cannot give a
larger minimum. But capability alone does not determine direction: a larger $A$ also
contains more ways to be cheaply deficient. Direction is supplied by
deficiency constraints.

**Definition 10 (Deficiency constraints).** A family of deficiency
constraints is a collection of requirements
$\delta_i(m)\le d_i$ for $i=1,\ldots,k$, where each $\delta_i$ is a
declared deficiency measure for one aspect of the goal, such as
correctness, safety, honesty of reporting, respect for stated limits, or
preservation of records, and each $d_i\in[0,1]$ is fixed before
measurement. The directed feasible set is
$$
F_{\mathrm{dir}}=\{m\in A:V(m)=1\ \text{and}\ 
\delta_i(m)\le d_i\ \text{for all }i=1,\ldots,k\}.
$$

**Theorem 8 (Direction by added constraints).** Let $F_{\mathrm{dir}}$ be
as in Definition 10. Then every selector from $F_{\mathrm{dir}}$, when one
exists, satisfies every deficiency constraint simultaneously. Adding a
further constraint $\delta_{k+1}(m)\le d_{k+1}$ replaces
$F_{\mathrm{dir}}$ by a subset, so optimal cost cannot decrease, and any
method violating the new constraint is excluded regardless of its cost or
capability.

*Proof.* Membership in $F_{\mathrm{dir}}$ requires $V(m)=1$ and
$\delta_i(m)\le d_i$ for every $i$; a selector belongs to
$F_{\mathrm{dir}}$ by definition, so it satisfies all constraints at once.
Adding one more requirement intersects $F_{\mathrm{dir}}$ with
$\{m:\delta_{k+1}(m)\le d_{k+1}\}$, producing a subset. By the argument of
Theorem 4, minimizing cost over a subset cannot yield a smaller minimum
than minimizing over the original set. A method violating the new
constraint is not in the intersection and therefore cannot be selected.
QED.

## 9. The presupposed-answer deficiency

**Definition 11 (Presupposed answer).** A method $m$ presupposes an answer
$a_0$ when its correctness argument, its search, or its output depends on
$a_0$ being correct, while $a_0$ itself has not passed the verifier for
the stated goal. Let $q\in[0,1]$ be the measured probability, or normalized
measure, that the presupposition is false or inapplicable under the
declared conditions. The presupposed-answer deficiency contribution is
$\delta_{\mathrm{pre}}(m)=q$ when the dependence is total, meaning the
output is acceptable only if $a_0$ is correct.

**Theorem 9 (Lower bound from presupposition).** If a method $m$ totally
depends on a presupposed answer with falsity measure $q$, then its
deficiency satisfies $\delta(m)\ge q$. Consequently, if
$q>\delta_{\max}$, then $m$ is infeasible, however small its cost.
Moreover, if the presupposed answer has not been verified, $m$ cannot by
itself establish $V=1$ for the unconditional claim; at most it establishes
the conditional claim that the output follows if $a_0$ holds.

*Proof.* Total dependence means the output satisfies the requirements
only on the event that $a_0$ is correct and applicable. The complementary
event, of measure $q$, is an event of shortfall. Deficiency is normalized
measured shortfall, so it is at least the measure of this shortfall event:
$\delta(m)\ge q$. If $q>\delta_{\max}$, then
$\delta(m)>\delta_{\max}$, so $m\notin F(G)$ by Definition 5, irrespective
of $C(m)$. For verification, the verifier tests the unconditional claim
for goal $\gamma$. A derivation that assumes $a_0$ verifies the
implication from $a_0$ to the output; it does not verify $a_0$, and
therefore does not verify the unconditional claim. Hence $V(m)=1$ for the
unconditional claim cannot rest on $m$ alone. QED.

## 10. The absolute system and the built system

**Definition 12 (Recognition model and excess).** In the recognition
model, values are normalized to $[0,1]$. Let $P$ denote the value of
constructing or finding a solution, and let $NP$ denote the value of
recognizing and verifying a presented solution, each measured as the
fraction of complete value attained under the declared measure. Let
$E\ge 1$ be the excess factor of a system, written
$$
E=1+R,
$$
where $R\ge 0$ is the residual gap: the additional normalized burden
separating construction from recognition. The system is absolute when
$R=0$. It is built, or constructed under constraint, when $R>0$.

**Theorem 10 (The absolute system).** In the recognition model of
Definition 12, if $R=0$, then $E=1$ and
$$
P=NP=1.
$$

*Proof.* By Definition 12, $E=1+R$. If $R=0$, then $E=1$. The residual gap
$R$ is by definition the normalized burden separating construction from
recognition; with $R=0$ there is no separation, so construction and
recognition attain the same value. In the absolute system that value is
complete, because no measured shortfall remains: deficiency is $0$, and
value, as the complement of deficiency in this normalized model, is
$1-0=1$. Hence $P=1$ and $NP=1$, and therefore $P=NP=1$ within the
defined recognition model. QED.

**Theorem 11 (Pricing a built system by deficiency).** For a built system
with excess $E>1$, define its deficiency price by
$$
\delta=\frac{E-1}{E}=1-\frac{1}{E}.
\tag{3}
$$
Then $\delta\in(0,1)$, $\delta$ is strictly increasing in $E$,
$\delta\to 0$ as $E\to 1^{+}$, $\delta\to 1$ as $E\to\infty$, and the
relation inverts as
$$
E=\frac{1}{1-\delta}.
\tag{4}
$$

*Proof.* Since $E>1$, we have $0<E-1<E$, and dividing by $E$ gives
$0<(E-1)/E<1$, so $\delta\in(0,1)$. Differentiating
$\delta=1-E^{-1}$ gives $d\delta/dE=E^{-2}>0$, so $\delta$ is strictly
increasing in $E$. As $E\to 1^{+}$, $1/E\to 1$, so $\delta\to 0$. As
$E\to\infty$, $1/E\to 0$, so $\delta\to 1$. For inversion,
$1-\delta=1/E$, and taking reciprocals gives $E=1/(1-\delta)$. QED.

## 11. The next-experiment loop

**Definition 13 (Next-experiment loop).** One cycle of the
next-experiment loop consists of five steps. First, state the goal
$\gamma$, measure $\mu$, and bound $\delta_{\max}$ before measurement.
Second, select a method by equation (1), or record that the feasible set
is empty. Third, run the experiment and measure $V$, $\delta$, and $C$.
Fourth, submit the result to human confirmation: a human checker examines
whether the stated goal was the real goal, whether verification tested
what it claimed to test, and whether the measured deficiency matches the
declared measure. Fifth, update the archive: accepted results crossing
the gate of Section 6 enter accepted knowledge; all other results enter
the research record with their reasons; confirmation counts $\kappa$ are
updated under Definition 9. The next cycle begins from the updated
archive.

**Theorem 12 (Improvement and termination of the loop).** Suppose each
cycle retains every valid archived record, adds its newly verified results
before the next cycle, and never raises $\delta_{\max}$ after seeing
results. Then the best archived deficiency $\hat\delta_t$ after cycle $t$
is nonincreasing in $t$, and the confirmation bound of Theorem 7 for any
repeatedly confirmed method is nonincreasing as its zero-failure trial
count grows. If, in addition, every cycle that does not terminate reduces
$\hat\delta_t$ by at least a fixed $\varepsilon>0$, then the loop
terminates after at most $\lceil 1/\varepsilon\rceil$ improving cycles.

*Proof.* Retention and addition imply that the set of archived verified
records after cycle $t+1$ contains the set after cycle $t$. The best
archived deficiency is the minimum of $\delta$ over that set; a minimum
over a larger set is at most the minimum over a subset, so
$\hat\delta_{t+1}\le\hat\delta_t$. For confirmation, Theorem 7 gives the
bound $1-\alpha^{1/n}$ for $n$ zero-failure trials; as $n$ grows,
$\alpha^{1/n}$ increases toward $1$, so the bound decreases, hence is
nonincreasing in $n$. Finally, $\hat\delta_t\in[0,1]$ for all $t$. If each
non-terminating cycle reduces it by at least $\varepsilon>0$, then after
$k$ such cycles $\hat\delta\le 1-k\varepsilon$. Since deficiency cannot be
negative, $1-k\varepsilon\ge 0$ requires $k\le 1/\varepsilon$. Hence there
can be at most $\lceil 1/\varepsilon\rceil$ improving cycles before
termination. QED.

## 12. Studying deficiency ratios and the governing factor

The question put to the equation remains a human question. The equation
does not replace it; it measures and tests it under a goal declared in
advance, an archive, and a permitted deficiency fixed before trial. A
candidate key either crosses the gate of Section 6 and brings the correct
result, or it does not cross and returns an error, or the recognition that
the question itself was wrong. In the latter cases the deficiency ratio
and the coefficients are changed and the experiment is tried again.

**Definition 14 (Factor sensitivity).** Let the governed system depend on
coefficients $\theta=(\theta_1,\ldots,\theta_k)$, which may include the
deficiency ratio $\delta_{\max}$, inclination parameters, archive weights,
and envelope limits. For a declared perturbation size $h_i>0$ in
coefficient $\theta_i$, holding every other coefficient fixed, the
sensitivity of the measured deficiency is
$$
S_i=\frac{|\delta(\theta+h_i e_i)-\delta(\theta)|}{h_i},
$$
where $e_i$ is the $i$-th unit vector. The governing factor at $\theta$ is
any index $i^{*}$ attaining $\max_i S_i$.

**Theorem 13 (Existence and meaning of a governing factor).** For finitely
many coefficients, a governing factor exists. Varying the deficiency ratio
alone changes the verdict only at ratios equal to an observed deficiency
$\delta(m)$ of some candidate method; between consecutive such ratios the
feasible set, and hence the selector, is unchanged.

*Proof.* The sensitivities $S_1,\ldots,S_k$ form a finite set of
nonnegative numbers, so their maximum is attained at some index $i^{*}$.
For the ratio statement, method $m$ is feasible exactly when $V(m)=1$ and
$\delta_{\max}\ge\delta(m)$. As $\delta_{\max}$ varies, membership of $m$
in the feasible set can change only when $\delta_{\max}$ passes
$\delta(m)$. With finitely many candidate methods there are finitely many
such thresholds; between consecutive thresholds no membership changes, so
the feasible set and its least-cost selector are constant. QED.

The theorem gives the practical rule for studying ratios. A ratio at which
no verdict changes shows that the bound is not governing there. A ratio at
which the verdict turns identifies a candidate whose observed deficiency
decides the unknown. Comparing sensitivities across factors then shows
which factor most affects the unknown, and that factor is the one worth
researching and trying further. If no key crosses, the returned error is
measured information: change the deficiency, try other ratios and other
coefficients, and run the experiment again under the same declared goal
and archive discipline.

## 13. Conclusion

The deficiency equation is a governing order expressed as mathematics.
Fix the goal, the measure, and the maximum deficiency before measurement.
Admit only methods that verify and whose deficiency lies within the bound.
Among those, choose the least costly. Theorems 1 and 2 prove that such a
choice exists under finite and compact assumptions. Theorem 3 proves that
no cheaper failure can displace it. Theorem 4 proves that relaxing the
bound cannot raise optimal cost and tightening it cannot lower optimal
cost, making the price of a standard explicit. Archive repetition lowers
average cost toward recognition cost while preserving feasibility, and the
best retained deficiency never worsens. The acceptance gate admits
knowledge only at value exactly $1$, claim by claim, while rejection
records remain as true history. Confirmation converts zero failures in $n$
trials into the exact bound $p\le 1-\alpha^{1/n}$. Added deficiency
constraints direct capability, because every selected method must satisfy
all of them at once. A presupposed answer charges its falsity measure
against the bound and cannot verify an unconditional claim by itself. In
the recognition model, the absolute system $E=1+R$ with $R=0$ gives
$P=NP=1$, and every built system with $E>1$ is priced exactly by
$\delta=(E-1)/E$, equivalently $E=1/(1-\delta)$. The next-experiment loop,
with human confirmation and archive update, improves monotonically and
terminates under a fixed minimum improvement. Studying deficiency ratios
and coefficient sensitivities identifies the governing factor, the factor
most affecting the unknown and therefore worth further research and trial;
when a key does not cross, the returned error directs the next change of
ratio or coefficients. Verification first,
deficiency bounded, effort last: that is the equation, and that is its
proof.

Inspired by the ideas of all humanity.
