# UNSAT deficiency range 0 to 1 — session package (2026-12-23)

Verified UNSAT cases read at every permitted-deficiency line δmax from
0.00 to 1.00 (101 lines), exact reference, verification V before δ.

- `SESSION-EN.md` — declaration (section 1, frozen before the run) and
  full result: entry map, groups A/B/C/E/Edge, factor moved, reservations.
- `REPORT-AR.md` — Arabic report with the same numbers and denominators.
- `TRY-AND-AVOID-EN.md` / `TRY-AND-AVOID-AR.md` — methods to try and
  methods we do not recommend.
- `run_session.py` — self-contained; reads no sibling file, regenerates
  every case from the declared seeds, writes the six output files beside
  itself. A lone copy rerun in a temporary folder reproduced them
  byte-identically.
- `freeze_declaration.py`, `DECLARATION.lock` — declaration freeze and
  its fingerprint; `python3 freeze_declaration.py SESSION-EN.md --check`
  prints OK.
- `results.json`, `cases.csv`, `sweep.csv`, `controls.csv` — every number
  in the reports, with denominators.
- `chart.png`, `chart.svg` — entry map over the full 0 to 1 range plus a
  0 to 0.15 zoom, labelled axes and denominators.
- `MANIFEST.sha256` — sha256 of every file in this package except itself.

Headline, with denominators: all 400 verified cases (100 per stratum)
enter by δmax = 0.07; lines 0.08 to 1.00 distinguish nothing; 100 planted
wrong UNSAT claims pass the δ line alone at every line (100 of 100) and
pass after verification V at no line (0 of 100).

This package's own deficiency is plain: 400 small cases, one denominator,
no human confirmation yet — so try it yourself, rerun `run_session.py`,
move the line or the denominator, and return what you find.
