# SAT deficiency range 0..1 — session package

Session package, 2026-12-23.

- `SESSION.md` — full session report; section 1 is the frozen declaration.
- `REPORT-AR.md` — Arabic report.
- `TRY-AND-AVOID-EN.md`, `TRY-AND-AVOID-AR.md` — methods to try / avoid.
- `run_session.py` — self-contained; regenerates every case from the
  declared seeds and rewrites all outputs. Reads no input files.
- `freeze_declaration.py`, `DECLARATION.lock` — declaration freeze and check:
  `python3 freeze_declaration.py SESSION.md --check`
- `results.csv` — one row per case (denominator 200).
- `sweep.csv` — δmax 0.000 to 1.000 in 0.001 steps, pass counts.
- `cases.json` — clauses and keys, so anyone can recount δ by hand.
- `summary.json` — constants, denominators, controls, predictions.
- `chart.png`, `chart.svg` — pass fraction against δmax, axes labelled
  with denominators, zoom inset 0–0.05.
- `CHECKLIST.md` — MOOS checklist, item by item.
- `MANIFEST.sha256` — hashes of the package files.

Headline: 114 of 200 cases reached δ = 0 verified by
independent V; 200 of 200 pass by δmax = 0.03; planted
wrong keys rejected 114 of 114.
δ above 0 is not unsatisfiability. Try it yourself: rerun the script,
move one factor, declare your line first.
