# Experiments beside the proof thesis

Scripts and data backing section 5 of PROOF-EN.md. Start with
`NUMBERS-AUDIT-EN.md`: it maps every section 5 number to the script or
data file that regenerates it and lists the numbers that do not
regenerate.

- `section5-examples/` — 5.1 knapsack, 5.2 delivery route, 5.3 archive
  recognition. `python3 run_examples.py` regenerates `results.csv` and
  `results.json`.
- `wider-record/` — 5.4: `sphere/` and `records-02/04/06` regenerate by
  running their scripts; `sat-methods/` carries its results (SATLIB
  tarballs not redistributed); `colouring-scheduling/`,
  `knapsack-subset-sum/`, and `exact-cover-sudoku/` are report-only.
