<div align="center">

# Domain Expansion: Super Intelligence

### Compare methods for a problem under a permitted deficiency fixed in advance.

[![Skill](https://img.shields.io/badge/skill-domain--expansion--super--intelligence-7c3aed)](#install) [![Examples](https://img.shields.io/badge/examples-runnable-16a34a)](#runnable-examples) ![License](https://img.shields.io/badge/license-CC0%201.0-lightgrey)

`SAT` · `UNSAT` · `Knapsack` · `Subset Sum` · `TSP` · `Graph Colouring` · `Exact Cover` · `Sudoku`

</div>

---

## What this skill does

Give it a problem type, candidate methods, and a permitted deficiency fixed
before measuring. It verifies each method's results, measures deficiency and
effort, and selects the least-effort admissible method. Success and failure
cases are kept in separate archives.

## The equation

$$G=(\mu,\gamma,A,\delta_{\max},\pi)$$

- $\mu$ — inclination: the policy that chooses the next action, branch,
  ordering, polarity, step, or candidate.
- $\gamma$ — goal: the result that counts as a solution and the rule for
  judging it.
- $A$ — prior cases: stored instances, solutions, failures, witnesses, and
  measurements available before solving.
- $\delta_{\max}$ — permitted deficiency: the largest deficiency accepted
  for this problem, fixed before results are measured.
- $\pi$ — context: constraints, representation, input form, resource limits,
  and other coordinates that define the case being solved.

For a case $x$ and candidate methods $M$, choose

$$m^*=\arg\min_{m\in M} C(m,x,A)
\quad\text{subject to}\quad
\delta(m,x)\le\delta_{\max}\ \text{and}\ V(m,x)=1.$$

That is: choose the least-effort verified method inside a permitted
deficiency. Verification and the deficiency limit come first; effort decides
only among admissible methods. If no method is admissible, report that and
the smallest measured deficiency; do not change $\delta_{\max}$ during the
same measurement.

`delta-max` has one meaning everywhere: the permitted deficiency, a fraction
in [0, 1] — `0.0001` = 0.01%, `0.01` = 1%, `0.67` = 67%. An effort budget,
when needed, is the separate `--budget` argument.

Effort deficiency in this version is $\delta_{effort}=1-C_{ref}/C$, where
$C_{ref}$ is the strongest known method for the problem type (e.g. CDCL for
SAT), not only the best of the tested set. Earlier records used
$C/C_{ref}-1$; the two forms are not the same number.

## Install

Install the packaged `domain-expansion-super-intelligence.skill` file from
the page above this folder, or copy this whole `skill/` folder into your
custom skills folder, keeping the name `SKILL.md` inside it.

## Guides by field

Ten guides map the same equation onto different fields — programming websites and features, algorithms, machine learning, scientific computing, physics, chemistry and materials, biology and genomics, medicine and health systems, robotics and engineering, and logistics, energy, and operations:

**[Read the guides](guides/README.md)**

## Runnable examples

The examples live in `examples/`, one folder per problem type, each with
`run.py` and `problem.txt`:

```bash
cd examples
python run_all.py
python test_examples.py
cd sat && python run.py problem.txt --delta-max 0.0001
```

`--delta-max` outside [0, 1] is rejected with an error. `--budget` sets an
optional effort budget in operations, separate from `delta-max`.

| Problem | Candidate methods compared |
| --- | --- |
| SAT / UNSAT | DPLL inclinations (majority, Jeroslow-Wang, first, random) |
| Knapsack | Greedy by density / value / weight vs exact optimum |
| Subset Sum | Greedy descending / ascending vs exact best possible |
| TSP | Nearest, savings, +2-opt, +Or-opt vs exact optimum |
| Graph Colouring | DSATUR, degree, input order, random |
| Exact Cover | MRV, first, max-degree |
| Sudoku | MRV vs first-cell |

An UNSAT certificate needs a complete method (DPLL / CDCL), which is what
the examples use. Local search cannot certify UNSAT.

## Reference implementation

`scripts/deficiency_equation.py` implements decision and objective
deficiency, aggregate deficiency, Wilson intervals, $E=1+R$, effort ratio
and loss, repeated-case mean effort and breakeven, constrained method
selection, and the success test $\delta\le\delta_{\max}$.

```bash
python -m unittest discover -s scripts
```

## Output package

- Selected method per case type, or a statement that none was admissible
- Comparison table: cases, failures, $\delta$, $\eta=1-\delta$, median and
  mean effort $C$, effort ratio and loss
- Separate success and failure tables with identical columns
- Measurement conditions: cases, sizes, effort unit, reference, verification
  rule; effort measured at three or more instance sizes

## Untested idea: local search by deficiency

A weighted sum of per-requirement shortfalls,
$D(x;G,w)=\sum_i w_i d_i(x,G)$, could guide local search toward a goal.
This idea has no experiments yet and is not part of the measured equation
above.

## Related work

- **Algorithm selection problem (Rice, 1976)** — choosing the best algorithm
  per instance; this skill adds a deficiency limit fixed from outside before
  measuring.
- **SAT portfolio solvers such as SATzilla** — predict the best solver per
  instance; this skill adds separate success and failure archives.
- **Memoization / caching** — reuse stored results; this skill adds an
  archive of rejected cases, kept and priced like accepted ones.
- **Oracle worlds (Baker–Gill–Solovay, 1975)** — relativized complexity
  separations; this skill adds losing tests that can retire its own
  selections.

## Repository contents

| File | What it is |
| --- | --- |
| [`SKILL.md`](SKILL.md) | The skill: equation, coefficients, procedure, losing tests |
| [`VERSION.md`](VERSION.md) | Skill name and `SKILL.md` sha256 |
| [`scripts/`](scripts/) | Reference implementation and its tests |
| [`examples/`](examples/) | Runnable famous-problem examples |
| [`guides/`](guides/) | Ten field guides: programming, science, engineering, operations |

## License

CC0 1.0 Universal — public domain. Use it, share it, build on it.
