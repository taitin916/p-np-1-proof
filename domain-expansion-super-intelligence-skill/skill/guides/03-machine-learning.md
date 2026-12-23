# Guide: Machine Learning and Model Selection

Use this guide when comparing models, features, prompts, retrieval methods, thresholds, or training recipes. It separates model quality from serving effort and prevents a cheaper model from winning by silently lowering the standard.

Back to the [guide index](README.md) · [Skill](../SKILL.md) · [Runnable examples](../examples/)

## 1. Put the problem in the equation

$$G=(\mu,\gamma,A,\delta_{\max},\pi)$$

| Term | In this field |
| --- | --- |
| $\mu$ — inclination | Model family, feature set, retrieval policy, threshold policy, prompt or decoding policy, and the order in which candidates are ranked or filtered. |
| $\gamma$ — goal | The task metric and constraints fixed before evaluation, such as accuracy, recall at a fixed false-positive rate, calibration, latency, or cost per verified answer. |
| $A$ — prior cases | Training, validation, and test sets; prior model versions; error cases; rejected examples; and drift measurements. Keep the final test set out of selection. |
| $\delta_{\max}$ — permitted deficiency | A fraction in $[0,1]$, fixed before measuring: `0.0001` = 0.01%, `0.01` = 1%, `0.67` = 67%. Choose it from the cost of being wrong in this field, not from the results you hope to see. |
| $\pi$ — context | Population, language, device, time period, class balance, input quality, and deployment constraints. |

Choose the least-effort verified method inside the limit:

$$m^*=\arg\min_{m\in M} C(m,x,A)\quad\text{subject to}\quad \delta(m,x)\le\delta_{\max}\ \text{and}\ V(m,x)=1.$$

## 2. Candidate methods to compare

- Strong reference model
- Smaller distilled model
- Classical baseline
- Retrieval plus model
- Rule-based method
- Ensemble
- Cached or repeated-case recognition

Always include the strongest known reference method available for the problem, plus a weak or simple control that is allowed to win. A comparison in which the preferred method cannot lose is not a measurement.

## 3. What deficiency means here

For classification, deficiency can be the verified error rate or the relative shortfall from the reference metric. For ranking or generation, define the shortfall from the declared reference value and verify outputs with a rubric, tests, or human review sampled under a stated rule.

Report mean, median, and maximum deficiency, plus success and failure counts with denominators. Keep success and failure cases in separate tables with identical columns.

## 4. Effort and reference

Training compute, inference latency, tokens, memory, energy, or cost per verified correct result. Report training and serving effort separately.

Name the reference effort $C_{ref}$ before running. Report effort ratio $\rho=C/C_{ref}$ and effort loss $\lambda=\max(0,\rho-1)$ beside deficiency, so a method cannot look efficient merely because its failures were cheap.

## 5. Verification

Use a held-out test set, leakage checks, calibration checks, subgroup reporting where relevant, and independent labels or executable tests. Do not verify a model only with the same model family that produced the answer.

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

Evaluate at three or more data sizes or difficulty levels, on fresh time periods, and on shifted inputs. Report denominators and uncertainty intervals for rates.

Every number in the final report must come from running the measurement, not from expectation. If a number is illustrative, label it as a setup choice, never as a result.

## 8. Losing test

The selected model meets the limit on validation data but exceeds it on fresh, shifted, or larger-scale data.

Write this test down before running. If it triggers, the selection is retired or restricted to the regime where it was verified; it is not defended by changing the limit afterward.

## 9. Invalid measurement in this field

Tuning on the test set, reporting accuracy without class balance, hiding abstentions, or lowering the quality threshold after seeing cost results.

## 10. Output package

- Declared equation $G$ and measurement conditions
- Selected method per case type, or a statement that none was admissible
- Comparison table: cases, failures, $\delta$, $\eta$, median and mean $C$, $\rho$, $\lambda$
- Separate success and failure tables
- Effort measured at three or more sizes or regimes, with growth reported
- Losing-test result and the regime where the selection remains valid
