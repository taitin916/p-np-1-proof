# Guide: Chemistry and Materials Discovery

Use this guide when comparing synthesis routes, screening methods, computational chemistry levels, catalysts, formulations, or material candidates. It keeps predicted performance, measured performance, safety, and cost in one declared frame.

Back to the [guide index](README.md) · [Skill](../SKILL.md) · [Runnable examples](../examples/)

## 1. Put the problem in the equation

$$G=(\mu,\gamma,A,\delta_{\max},\pi)$$

| Term | In this field |
| --- | --- |
| $\mu$ — inclination | Candidate generation, screening order, reaction conditions, characterization sequence, or computational level of theory. |
| $\gamma$ — goal | Target property and constraints fixed in advance, such as yield, selectivity, stability, conductivity, purity, safety, and maximum acceptable deficiency from the reference. |
| $A$ — prior cases | Previous reactions, failed syntheses, spectra, property databases, computational results, and negative results. Failed routes are data, not waste. |
| $\delta_{\max}$ — permitted deficiency | A fraction in $[0,1]$, fixed before measuring: `0.0001` = 0.01%, `0.01` = 1%, `0.67` = 67%. Choose it from the cost of being wrong in this field, not from the results you hope to see. |
| $\pi$ — context | Temperature, pressure, solvent, scale, feedstock purity, environment, and measurement method. |

Choose the least-effort verified method inside the limit:

$$m^*=\arg\min_{m\in M} C(m,x,A)\quad\text{subject to}\quad \delta(m,x)\le\delta_{\max}\ \text{and}\ V(m,x)=1.$$

## 2. Candidate methods to compare

- High-accuracy reference calculation
- Fast approximate calculation
- High-throughput screening
- Expert-designed candidates
- Machine-learning ranking
- Literature route
- Stored result for a repeated compound

Always include the strongest known reference method available for the problem, plus a weak or simple control that is allowed to win. A comparison in which the preferred method cannot lose is not a measurement.

## 3. What deficiency means here

Deficiency is the relative shortfall from the target or reference property, the fraction of candidates failing verification, or prediction error against measured values. Safety failures are not averaged away; declare them as hard verification failures.

Report mean, median, and maximum deficiency, plus success and failure counts with denominators. Keep success and failure cases in separate tables with identical columns.

## 4. Effort and reference

Laboratory time, reagents, energy, instrument time, compute, waste, or cost per verified candidate.

Name the reference effort $C_{ref}$ before running. Report effort ratio $\rho=C/C_{ref}$ and effort loss $\lambda=\max(0,\rho-1)$ beside deficiency, so a method cannot look efficient merely because its failures were cheap.

## 5. Verification

Independent characterization, replication, purity checks, safety assessment, and comparison of predicted with measured properties. A computed candidate is not a discovered material until verified.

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

Test across composition, scale, temperature, and purity ranges, with at least three levels where scale matters. Include known failures and boundary compositions.

Every number in the final report must come from running the measurement, not from expectation. If a number is illustrative, label it as a setup choice, never as a result.

## 8. Losing test

The selected route works at small scale or in simulation but exceeds the deficiency or safety limit at production scale or with real feedstock.

Write this test down before running. If it triggers, the selection is retired or restricted to the regime where it was verified; it is not defended by changing the limit afterward.

## 9. Invalid measurement in this field

Reporting only successful syntheses, comparing predictions with predictions, hiding failed candidates, or moving the target property after measurement.

## 10. Output package

- Declared equation $G$ and measurement conditions
- Selected method per case type, or a statement that none was admissible
- Comparison table: cases, failures, $\delta$, $\eta$, median and mean $C$, $\rho$, $\lambda$
- Separate success and failure tables
- Effort measured at three or more sizes or regimes, with growth reported
- Losing-test result and the regime where the selection remains valid
