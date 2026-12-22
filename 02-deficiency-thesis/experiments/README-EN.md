# Experiments beside the deficiency thesis

Scripts and data backing SPEC-EN.md sections 7-9. Start with
`NUMBERS-AUDIT-EN.md`: it maps every number to the script or data file
that regenerates it and lists the one number that does not.

- `run_sat_example.py` — section 8 measured SAT comparison; regenerates
  `results.csv`, `results.json`, and `comparison-graph.png`.
- `cdcl_scaling.py` — CDCL baseline scaling at n = 25/35/45 against the
  DPLL-majority reference, with effort ratio rho, effort loss lambda,
  delta, and verdict; regenerates `cdcl-scaling.csv` and
  `cdcl-scaling-summary.json`.
- `../code/deficiency_equation.py` — section 9 reference implementation,
  tested by `../code/test_deficiency_equation.py`.
- `../examples/` — the 8 runnable examples, verified by
  `../scripts/run_all.py` and `../scripts/test_examples.py`.
