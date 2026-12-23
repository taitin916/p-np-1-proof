# Guide: Programming: Websites and New Features

Use this guide when choosing how to implement a website, page, API, or product feature: rendering strategy, caching, database access, search, queues, or a new user-facing capability. The skill does not write the feature for you; it governs the decision before code becomes production reality.

Back to the [guide index](README.md) · [Skill](../SKILL.md) · [Runnable examples](../examples/)

## 1. Put the problem in the equation

$$G=(\mu,\gamma,A,\delta_{\max},\pi)$$

| Term | In this field |
| --- | --- |
| $\mu$ — inclination | Implementation policy: server rendering, static generation, client rendering, cache-first, queue-first, index-first, or the order in which requests and jobs are handled. |
| $\gamma$ — goal | User-visible correctness plus service limits declared before testing, such as successful responses, freshness of data, accessibility checks, and a latency or error budget. |
| $A$ — prior cases | Previous releases, benchmark requests, production traces with private data removed, cached pages, failed deployments, and known slow endpoints. |
| $\delta_{\max}$ — permitted deficiency | A fraction in $[0,1]$, fixed before measuring: `0.0001` = 0.01%, `0.01` = 1%, `0.67` = 67%. Choose it from the cost of being wrong in this field, not from the results you hope to see. |
| $\pi$ — context | Traffic mix, data size, device class, region, browser, database state, and whether data may be stale. |

Choose the least-effort verified method inside the limit:

$$m^*=\arg\min_{m\in M} C(m,x,A)\quad\text{subject to}\quad \delta(m,x)\le\delta_{\max}\ \text{and}\ V(m,x)=1.$$

## 2. Candidate methods to compare

- Render every request on the server
- Pre-render static pages
- Client-side rendering with an API
- Cache with explicit invalidation
- Background queue for slow work
- Add or change a database index

Always include the strongest known reference method available for the problem, plus a weak or simple control that is allowed to win. A comparison in which the preferred method cannot lose is not a measurement.

## 3. What deficiency means here

For a decision view, deficiency is the fraction of verified requests that fail the declared goal: wrong content, stale content beyond the allowed age, failed checkout, broken accessibility check, or response outside the declared limit if latency is part of the goal. For an optimization view, compare achieved value with the reference, for example completed valid orders or successful searches.

Report mean, median, and maximum deficiency, plus success and failure counts with denominators. Keep success and failure cases in separate tables with identical columns.

## 4. Effort and reference

Milliseconds per verified request, database queries, CPU time, bytes transferred, or cost per 1,000 verified requests. Pick one primary unit before measuring.

Name the reference effort $C_{ref}$ before running. Report effort ratio $\rho=C/C_{ref}$ and effort loss $\lambda=\max(0,\rho-1)$ beside deficiency, so a method cannot look efficient merely because its failures were cheap.

## 5. Verification

Independent checks: end-to-end tests, contract tests, accessibility checks, data-freshness probes, and reconciliation of important writes. A page that merely loads is not verified.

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

Test at three or more scales: small, expected, and peak traffic or data size. Include cold cache, warm cache, empty states, large accounts, slow networks, and repeated requests separately.

Every number in the final report must come from running the measurement, not from expectation. If a number is illustrative, label it as a setup choice, never as a result.

## 8. Losing test

The selected implementation passes at expected traffic but exceeds the deficiency limit at peak traffic, with a cold cache, or for the largest accounts.

Write this test down before running. If it triggers, the selection is retired or restricted to the regime where it was verified; it is not defended by changing the limit afterward.

## 9. Invalid measurement in this field

Benchmarking only the home page, hiding cache warm-up, counting failed requests as fast responses, or changing the latency/error limit after seeing the results.

## 10. Output package

- Declared equation $G$ and measurement conditions
- Selected method per case type, or a statement that none was admissible
- Comparison table: cases, failures, $\delta$, $\eta$, median and mean $C$, $\rho$, $\lambda$
- Separate success and failure tables
- Effort measured at three or more sizes or regimes, with growth reported
- Losing-test result and the regime where the selection remains valid
