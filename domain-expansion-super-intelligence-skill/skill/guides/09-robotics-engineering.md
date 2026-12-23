# Guide: Robotics and Engineering Systems

Use this guide when comparing controllers, planners, sensors, mechanical designs, manufacturing settings, or maintenance policies. It connects performance deficiency with energy, wear, safety, and verification in the physical world.

Back to the [guide index](README.md) · [Skill](../SKILL.md) · [Runnable examples](../examples/)

## 1. Put the problem in the equation

$$G=(\mu,\gamma,A,\delta_{\max},\pi)$$

| Term | In this field |
| --- | --- |
| $\mu$ — inclination | Control policy, path-planning heuristic, sensor fusion order, inspection sequence, design parameter search, or maintenance trigger. |
| $\gamma$ — goal | Task success and limits fixed before testing, such as position error, cycle time, energy, defect rate, safety margin, and permitted deficiency from the reference design. |
| $A$ — prior cases | Simulation runs, prototype tests, failure logs, sensor records, maintenance history, and rejected designs. |
| $\delta_{\max}$ — permitted deficiency | A fraction in $[0,1]$, fixed before measuring: `0.0001` = 0.01%, `0.01` = 1%, `0.67` = 67%. Choose it from the cost of being wrong in this field, not from the results you hope to see. |
| $\pi$ — context | Payload, surface, temperature, lighting, wear state, operator skill, production volume, and disturbance level. |

Choose the least-effort verified method inside the limit:

$$m^*=\arg\min_{m\in M} C(m,x,A)\quad\text{subject to}\quad \delta(m,x)\le\delta_{\max}\ \text{and}\ V(m,x)=1.$$

## 2. Candidate methods to compare

- Reference controller or design
- Model-predictive control
- Heuristic planner
- Additional sensor
- Simulation-only screening
- Prototype iteration
- Stored plan for a repeated task

Always include the strongest known reference method available for the problem, plus a weak or simple control that is allowed to win. A comparison in which the preferred method cannot lose is not a measurement.

## 3. What deficiency means here

Deficiency is relative shortfall in the declared performance quantity, fraction of tasks failing verification, defect rate, or error above the permitted tolerance. Safety violations are hard failures, not tradeable deficiency.

Report mean, median, and maximum deficiency, plus success and failure counts with denominators. Keep success and failure cases in separate tables with identical columns.

## 4. Effort and reference

Energy, cycle time, compute, material, tool wear, maintenance, or cost per verified successful task.

Name the reference effort $C_{ref}$ before running. Report effort ratio $\rho=C/C_{ref}$ and effort loss $\lambda=\max(0,\rho-1)$ beside deficiency, so a method cannot look efficient merely because its failures were cheap.

## 5. Verification

Physical tests, independent metrology, safety cases, fault injection, and comparison with simulation. Passing in simulation is a screening result, not physical verification.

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

Test at three or more payloads, speeds, volumes, or disturbance levels. Include worn equipment, sensor dropout, edge geometry, and repeated tasks.

Every number in the final report must come from running the measurement, not from expectation. If a number is illustrative, label it as a setup choice, never as a result.

## 8. Losing test

The selected design meets the limit when new and unloaded but exceeds it with wear, payload, disturbance, or production volume.

Write this test down before running. If it triggers, the selection is retired or restricted to the regime where it was verified; it is not defended by changing the limit afterward.

## 9. Invalid measurement in this field

Reporting simulation as field performance, excluding failed trials, hiding setup and calibration effort, or relaxing tolerance after seeing defects.

## 10. Output package

- Declared equation $G$ and measurement conditions
- Selected method per case type, or a statement that none was admissible
- Comparison table: cases, failures, $\delta$, $\eta$, median and mean $C$, $\rho$, $\lambda$
- Separate success and failure tables
- Effort measured at three or more sizes or regimes, with growth reported
- Losing-test result and the regime where the selection remains valid
