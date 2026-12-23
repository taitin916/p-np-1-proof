# Guide: Medicine and Health Systems

Use this guide for evaluating diagnostic pathways, triage rules, scheduling, monitoring, and health-system operations. It supports measurement and governance; it does not replace clinical judgment, ethics review, or regulatory approval.

Back to the [guide index](README.md) · [Skill](../SKILL.md) · [Runnable examples](../examples/)

## 1. Put the problem in the equation

$$G=(\mu,\gamma,A,\delta_{\max},\pi)$$

| Term | In this field |
| --- | --- |
| $\mu$ — inclination | Triage order, test sequence, referral threshold, monitoring frequency, scheduling policy, or model-assisted prioritization. |
| $\gamma$ — goal | Patient-safety and outcome goals fixed in advance, including acceptable missed-case deficiency, waiting time, equity constraints, and escalation rules. |
| $A$ — prior cases | Prior cases, audits, guidelines, validation cohorts, adverse events, rejected referrals, and waiting-list data, handled under applicable privacy rules. |
| $\delta_{\max}$ — permitted deficiency | A fraction in $[0,1]$, fixed before measuring: `0.0001` = 0.01%, `0.01` = 1%, `0.67` = 67%. Choose it from the cost of being wrong in this field, not from the results you hope to see. |
| $\pi$ — context | Population, prevalence, care setting, staffing, equipment, language, comorbidities, and time period. |

Choose the least-effort verified method inside the limit:

$$m^*=\arg\min_{m\in M} C(m,x,A)\quad\text{subject to}\quad \delta(m,x)\le\delta_{\max}\ \text{and}\ V(m,x)=1.$$

## 2. Candidate methods to compare

- Standard care pathway
- Additional confirmatory test
- Risk-score triage
- Telemedicine follow-up
- Changed appointment scheduling
- Model-assisted prioritization with human review
- Reuse of a recent verified result

Always include the strongest known reference method available for the problem, plus a weak or simple control that is allowed to win. A comparison in which the preferred method cannot lose is not a measurement.

## 3. What deficiency means here

Deficiency may be missed urgent cases, false referrals, relative shortfall in a declared outcome, or fraction breaching a waiting-time limit. Safety-critical misses must have their own hard limit and must not be hidden inside an average.

Report mean, median, and maximum deficiency, plus success and failure counts with denominators. Keep success and failure cases in separate tables with identical columns.

## 4. Effort and reference

Clinician time, tests, beds, patient travel, waiting time, or cost per verified safe outcome.

Name the reference effort $C_{ref}$ before running. Report effort ratio $\rho=C/C_{ref}$ and effort loss $\lambda=\max(0,\rho-1)$ beside deficiency, so a method cannot look efficient merely because its failures were cheap.

## 5. Verification

Prospective validation, independent outcome adjudication, subgroup and equity analysis, safety monitoring, and governance approval. Retrospective accuracy alone is not deployment verification.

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

Validate across sites, prevalence levels, staffing levels, and patient subgroups, at three or more volumes where capacity matters.

Every number in the final report must come from running the measurement, not from expectation. If a number is illustrative, label it as a setup choice, never as a result.

## 8. Losing test

A pathway that meets the limit in one site or prevalence regime exceeds it under higher volume, different prevalence, or a subgroup not represented in development.

Write this test down before running. If it triggers, the selection is retired or restricted to the regime where it was verified; it is not defended by changing the limit afterward.

## 9. Invalid measurement in this field

Averaging away rare severe misses, validating only retrospectively, omitting patients who never reached care, or changing thresholds after seeing workload.

## 10. Output package

- Declared equation $G$ and measurement conditions
- Selected method per case type, or a statement that none was admissible
- Comparison table: cases, failures, $\delta$, $\eta$, median and mean $C$, $\rho$, $\lambda$
- Separate success and failure tables
- Effort measured at three or more sizes or regimes, with growth reported
- Losing-test result and the regime where the selection remains valid
