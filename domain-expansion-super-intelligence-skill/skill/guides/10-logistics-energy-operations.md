# Guide: Logistics, Energy, and Operations

Use this guide for routing, scheduling, inventory, maintenance, energy dispatch, and resource allocation. These problems reward repeated-case recognition, but stale stored plans can become the largest source of deficiency.

Back to the [guide index](README.md) · [Skill](../SKILL.md) · [Runnable examples](../examples/)

## 1. Put the problem in the equation

$$G=(\mu,\gamma,A,\delta_{\max},\pi)$$

| Term | In this field |
| --- | --- |
| $\mu$ — inclination | Route construction, dispatch order, inventory reorder policy, maintenance priority, charging schedule, or allocation heuristic. |
| $\gamma$ — goal | Service and cost goals fixed in advance, such as on-time fraction, unmet demand, emissions, reliability, and permitted deficiency from the reference plan. |
| $A$ — prior cases | Historical demand, routes, failures, weather, prices, rejected plans, and stored solutions for repeated days or customers. |
| $\delta_{\max}$ — permitted deficiency | A fraction in $[0,1]$, fixed before measuring: `0.0001` = 0.01%, `0.01` = 1%, `0.67` = 67%. Choose it from the cost of being wrong in this field, not from the results you hope to see. |
| $\pi$ — context | Demand level, geography, vehicle or asset state, weather, price regime, regulation, and data freshness. |

Choose the least-effort verified method inside the limit:

$$m^*=\arg\min_{m\in M} C(m,x,A)\quad\text{subject to}\quad \delta(m,x)\le\delta_{\max}\ \text{and}\ V(m,x)=1.$$

## 2. Candidate methods to compare

- Exact optimization reference
- Greedy dispatch
- Local improvement of routes
- Forecast-based planning
- Rolling-horizon re-optimization
- Stored plan for a repeated case
- Human planner baseline

Always include the strongest known reference method available for the problem, plus a weak or simple control that is allowed to win. A comparison in which the preferred method cannot lose is not a measurement.

## 3. What deficiency means here

Deficiency is unmet or late demand fraction, relative cost or emissions gap from the reference, reliability shortfall, or fraction of plans failing feasibility verification. Declare whether cost and service are separate limits or one aggregate fixed in advance.

Report mean, median, and maximum deficiency, plus success and failure counts with denominators. Keep success and failure cases in separate tables with identical columns.

## 4. Effort and reference

Distance, fuel or energy, driver and staff time, compute, inventory holding, emissions, or cost per verified served unit.

Name the reference effort $C_{ref}$ before running. Report effort ratio $\rho=C/C_{ref}$ and effort loss $\lambda=\max(0,\rho-1)$ beside deficiency, so a method cannot look efficient merely because its failures were cheap.

## 5. Verification

Feasibility checks for capacity, time windows, labor rules, safety, and network constraints; backtesting on fresh periods; and field outcome reconciliation.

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

Test low, expected, and peak demand; disrupted days; stale forecasts; renamed or reordered repeated cases; and at least three network sizes.

Every number in the final report must come from running the measurement, not from expectation. If a number is illustrative, label it as a setup choice, never as a result.

## 8. Losing test

A stored or heuristic plan meets the limit on ordinary days but exceeds it under peak demand, disruption, or stale data.

Write this test down before running. If it triggers, the selection is retired or restricted to the regime where it was verified; it is not defended by changing the limit afterward.

## 9. Invalid measurement in this field

Backtesting only calm periods, counting infeasible plans as cheap, hiding empty travel or overtime, or reusing a plan without checking current constraints.

## 10. Output package

- Declared equation $G$ and measurement conditions
- Selected method per case type, or a statement that none was admissible
- Comparison table: cases, failures, $\delta$, $\eta$, median and mean $C$, $\rho$, $\lambda$
- Separate success and failure tables
- Effort measured at three or more sizes or regimes, with growth reported
- Losing-test result and the regime where the selection remains valid
