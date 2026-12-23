# Guide: Scientific Computing and Simulation

Use this guide when choosing numerical methods, meshes, time steps, solvers, surrogate models, or simulation settings. The central question is how much numerical deficiency is permitted for the decision the simulation must support.

Back to the [guide index](README.md) · [Skill](../SKILL.md) · [Runnable examples](../examples/)

## 1. Put the problem in the equation

$$G=(\mu,\gamma,A,\delta_{\max},\pi)$$

| Term | In this field |
| --- | --- |
| $\mu$ — inclination | Discretization, mesh refinement, solver tolerance, time-stepping, sampling, or surrogate-model policy. |
| $\gamma$ — goal | The physical or mathematical quantity to predict and the accuracy needed for the decision, fixed before comparing methods. |
| $A$ — prior cases | Previous simulations, convergence studies, benchmark problems, experimental data, failed runs, and stored solutions for repeated parameters. |
| $\delta_{\max}$ — permitted deficiency | A fraction in $[0,1]$, fixed before measuring: `0.0001` = 0.01%, `0.01` = 1%, `0.67` = 67%. Choose it from the cost of being wrong in this field, not from the results you hope to see. |
| $\pi$ — context | Geometry, boundary conditions, parameter regime, resolution, hardware, and whether the regime is interpolation or extrapolation. |

Choose the least-effort verified method inside the limit:

$$m^*=\arg\min_{m\in M} C(m,x,A)\quad\text{subject to}\quad \delta(m,x)\le\delta_{\max}\ \text{and}\ V(m,x)=1.$$

## 2. Candidate methods to compare

- High-fidelity reference simulation
- Coarser mesh or larger time step
- Adaptive refinement
- Reduced-order model
- Surrogate model
- Analytical approximation
- Reuse of a stored solution

Always include the strongest known reference method available for the problem, plus a weak or simple control that is allowed to win. A comparison in which the preferred method cannot lose is not a measurement.

## 3. What deficiency means here

Deficiency is the relative error in the declared quantity against a converged reference, analytical solution, or experimental value. If several quantities matter, declare whether deficiency is the maximum, a weighted aggregate fixed in advance, or separate limits for each.

Report mean, median, and maximum deficiency, plus success and failure counts with denominators. Keep success and failure cases in separate tables with identical columns.

## 4. Effort and reference

CPU/GPU hours, solver iterations, memory, energy, or wall time on named hardware. Include setup and mesh generation.

Name the reference effort $C_{ref}$ before running. Report effort ratio $\rho=C/C_{ref}$ and effort loss $\lambda=\max(0,\rho-1)$ beside deficiency, so a method cannot look efficient merely because its failures were cheap.

## 5. Verification

Convergence checks, conservation laws, residual norms, benchmark cases, and comparison with independent codes or measurements. A smooth plot is not verification.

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

Refine at three or more resolutions and test across the parameter regime, including boundaries and stiff or extreme cases.

Every number in the final report must come from running the measurement, not from expectation. If a number is illustrative, label it as a setup choice, never as a result.

## 8. Losing test

The cheap method is inside the limit in the calibration regime but exceeds it near a boundary, at finer resolution, or under extrapolation.

Write this test down before running. If it triggers, the selection is retired or restricted to the regime where it was verified; it is not defended by changing the limit afterward.

## 9. Invalid measurement in this field

Comparing a coarse simulation with itself, reporting only a favorable quantity, hiding non-converged runs, or changing tolerance after seeing runtime.

## 10. Output package

- Declared equation $G$ and measurement conditions
- Selected method per case type, or a statement that none was admissible
- Comparison table: cases, failures, $\delta$, $\eta$, median and mean $C$, $\rho$, $\lambda$
- Separate success and failure tables
- Effort measured at three or more sizes or regimes, with growth reported
- Losing-test result and the regime where the selection remains valid
