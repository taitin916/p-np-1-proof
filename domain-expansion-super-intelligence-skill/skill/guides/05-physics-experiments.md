# Guide: Physics: Experiments and Measurement Design

Use this guide when designing measurements, detector settings, calibration procedures, or analysis pipelines. It helps decide where additional effort actually reduces deficiency and where it only adds cost.

Back to the [guide index](README.md) · [Skill](../SKILL.md) · [Runnable examples](../examples/)

## 1. Put the problem in the equation

$$G=(\mu,\gamma,A,\delta_{\max},\pi)$$

| Term | In this field |
| --- | --- |
| $\mu$ — inclination | Measurement order, detector threshold, calibration policy, event selection, fitting method, or allocation of observation time. |
| $\gamma$ — goal | The quantity to estimate or hypothesis to test, with the required uncertainty, false-positive control, and decision rule declared before analysis. |
| $A$ — prior cases | Calibration runs, background measurements, prior datasets, rejected events, simulations, and previous systematic-error studies. |
| $\delta_{\max}$ — permitted deficiency | A fraction in $[0,1]$, fixed before measuring: `0.0001` = 0.01%, `0.01` = 1%, `0.67` = 67%. Choose it from the cost of being wrong in this field, not from the results you hope to see. |
| $\pi$ — context | Instrument state, environment, sample, energy or frequency range, background level, and analysis blinding status. |

Choose the least-effort verified method inside the limit:

$$m^*=\arg\min_{m\in M} C(m,x,A)\quad\text{subject to}\quad \delta(m,x)\le\delta_{\max}\ \text{and}\ V(m,x)=1.$$

## 2. Candidate methods to compare

- Reference instrument setting
- Longer observation
- Higher threshold
- Alternative calibration
- Simulation-assisted correction
- Machine-learning event selection
- Repeated-measurement reuse

Always include the strongest known reference method available for the problem, plus a weak or simple control that is allowed to win. A comparison in which the preferred method cannot lose is not a measurement.

## 3. What deficiency means here

Deficiency may be relative bias, uncertainty above the declared target, false-discovery proportion, or the fraction of verified events misclassified. Statistical and systematic components must be named separately before they are combined.

Report mean, median, and maximum deficiency, plus success and failure counts with denominators. Keep success and failure cases in separate tables with identical columns.

## 4. Effort and reference

Observation time, beam or facility time, detector wear, compute, personnel time, or cost per verified measurement.

Name the reference effort $C_{ref}$ before running. Report effort ratio $\rho=C/C_{ref}$ and effort loss $\lambda=\max(0,\rho-1)$ beside deficiency, so a method cannot look efficient merely because its failures were cheap.

## 5. Verification

Blind analysis where appropriate, calibration standards, closure tests on simulation, independent analysis code, and pre-declared significance or interval rules.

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

Vary intensity, background, sample size, and instrument state across at least three regimes. Include null cases and known-signal injections.

Every number in the final report must come from running the measurement, not from expectation. If a number is illustrative, label it as a setup choice, never as a result.

## 8. Losing test

A setting that meets the limit in calibration exceeds it when background rises, the instrument drifts, or the sample changes.

Write this test down before running. If it triggers, the selection is retired or restricted to the regime where it was verified; it is not defended by changing the limit afterward.

## 9. Invalid measurement in this field

Choosing cuts after seeing the signal region, reporting statistical uncertainty while omitting systematics, or treating simulation agreement as experimental proof.

## 10. Output package

- Declared equation $G$ and measurement conditions
- Selected method per case type, or a statement that none was admissible
- Comparison table: cases, failures, $\delta$, $\eta$, median and mean $C$, $\rho$, $\lambda$
- Separate success and failure tables
- Effort measured at three or more sizes or regimes, with growth reported
- Losing-test result and the regime where the selection remains valid
