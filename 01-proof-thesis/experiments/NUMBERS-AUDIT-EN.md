# Numbers audit — Proof thesis, section 5

Every number in PROOF-EN.md section 5, where it regenerates from, and the
numbers that do not regenerate. All scripts are deterministic (seed
20261222) and write their results beside themselves. Run from each folder:

    python3 section5-examples/run_examples.py          # 5.1-5.3, ~1 s
    python3 wider-record/sphere/run_simulation.py      # 5.4 sphere, ~1 s
    python3 wider-record/records-02-main-archive/experiments/run_benchmark.py
    python3 wider-record/records-04-knapsack-subsetsum/experiments/run_experiment.py
    python3 wider-record/records-06-colouring-cover-sudoku/experiments/run_experiment.py

The records-04 and records-06 scripts need numpy and matplotlib for their
graphs; everything else is the Python standard library.

## 5.1 Knapsack — fully backed

`section5-examples/run_examples.py` regenerates `results.csv` and
`results.json` byte-identical to the carried copies. 200 instances, 40
items, exact optimum by dynamic programming, budget delta = 0.01:
density 0.0030 / 91.5% / 80 ops; density + repair 0.0016 / 96.5% / 500;
balanced 0.0293 / 6.0% / 80; value first 0.0704 / 0.5% / 80; light first
0.2542 / 0.0% / 80. Selection coverage 96.5%, median deficiency 0.0012,
median 0.0039 of exact effort, remainder 3.5%: all in `results.json`
under `knapsack.selected_within_budget`.

## 5.2 Delivery route — fully backed

Same script and files. 60 routes, 11 stops, exact optimum by Held-Karp:
nearest 0.0936 / 13.3% / 55; nearest + 2-opt 0.0000 / 88.3% / 143;
multi-start + 2-opt 0.0000 / 100% / 1,683. Selection coverage 100%,
median deficiency 0, median 0.0072 of exact effort: `results.json` under
`delivery_route.selected_within_budget`.

## 5.3 Archive recognition — fully backed

Same script and files. 120 records, error deficiency 0 at every
presentation count; archive/resolving 1.000, 0.508, 0.212, 0.064, 0.025
at 1, 2, 5, 20, 100 presentations: `results.json` under
`archive_recognition`.

## 5.4 The wider measured record — partly backed, partly report-only

- **Archive met a warm CDCL baseline at the second presentation in all
  ten families.** Backed by carried data, not by re-running solvers:
  `wider-record/records-02-main-archive/data/sat_rows.json` holds the
  per-instance operation rows for the ten families (four SATLIB, three
  random50 ratios, planted75, pigeonhole, colouring3). At R = 2 the
  median archive/warm-CDCL effort ratio is below 1 in every family
  (0.52 to 0.88). `records-02-main-archive/experiments/run_benchmark.py`
  reclassifies those rows and regenerates the family summary exactly
  (3,432 cases, 1,421 successes, 157 equations, 62 archived, 95 failed).
  Re-solving the SATLIB families from scratch needs the SATLIB tarballs,
  which are not redistributed here; delete `data/sat_rows.json` only if
  they are supplied. `wider-record/sat-methods/prior-objectives-results.json`
  independently records break-even at 2 presentations for its eight
  families; its `run_benchmark.py` likewise needs the SATLIB tarballs for
  the four SATLIB families and regenerates the generated families alone
  without them.
- **Majority inclination won least effort.** Backed only in the narrow
  form: majority (tied with Jeroslow-Wang) is the least-effort archived
  inclination on the easy satisfiable family random50-ratio3.0
  (`records-02-main-archive/REPORT-EN.md` section 2, regenerated summary
  above). Across all families the least median effort is CDCL with phase
  saving, not majority. As stated without the family restriction, this
  clause is **unbacked** and should be narrowed to the easy family.
- **Archive polarity from unrelated problems lost.** Report-backed only
  in the source packages (deficiency records 07-sat-unsat-67pct:
  dpll-archive-polarity 10/131 successes); no script or data for that
  method is included here, so it is **not regenerable from this package**.
- **Colouring and scheduling: inclination moved effort by an order of
  magnitude; archive won from the fifth presentation in all 100 cases.**
  Report-backed: `wider-record/colouring-scheduling/REPORT-EN.md`
  section 3 (lost at 1 presentation in 100/100, won from presentation 5).
  No generating script for that report survives in the source packages,
  so these numbers are **not regenerable from this package**. The
  neighbouring records-06 experiment (colouring / exact cover / Sudoku
  at 0.01%) does regenerate in full and backs the inclination-effort
  shape, but it is a different experiment with different numbers.
- **Subset-sum: every inclination exact, effort differed 15.4-fold.**
  Report-backed: `wider-record/knapsack-subset-sum/REPORT-EN.md`
  (descending 225 median nodes, 15.4x cheaper than ascending, correctness
  complete). No generating script survives, so **not regenerable from
  this package**. Records-04 regenerates a neighbouring subset-sum
  measurement (exact DFS descending, deficiency 0 in 160/160, median
  effort 0.0418 of exact bitset DP) — same shape, different ratio.
- **Exact cover and Sudoku: gate rule S greater than F measured.**
  Report-backed: `wider-record/exact-cover-sudoku/REPORT-EN.md` and
  `PROTOCOL-EN.md`. No generating script survives, so **not regenerable
  from this package**. Records-06 regenerates exact-cover and Sudoku
  inclination measurements, not the S > F gate pricing.
- **Sphere: 120,000 threads, zero false crossing, zero false refusal at
  E = 1.** Fully backed: `wider-record/sphere/run_simulation.py`
  regenerates `results.json` identical to the carried copy
  (sphere_archive arm: mean E = 1.000, false_accept = 0,
  false_reject = 0 over 120,000 arrivals).

## Unbacked list (section 5)

1. 5.4 majority clause as stated (true only for random50-ratio3.0).
2. 5.4 archive-polarity clause (no script/data in package).
3. 5.4 colouring/scheduling fifth-presentation and order-of-magnitude
   numbers (report only, no script).
4. 5.4 subset-sum 15.4-fold (report only, no script).
5. 5.4 exact-cover/Sudoku S > F measurement (report only, no script).
6. 5.4 SATLIB solver rows themselves (carried data in `sat_rows.json`;
   re-solving needs the SATLIB tarballs, not redistributed).

## Provenance and repairs

`section5-examples/` and the wider-record reports come from an earlier package of the same date, not included in this repository; `sat-methods/` from
an earlier package of the same date, not included in this repository; `sphere/` from
an earlier package of the same date, not included in this repository; `records-02/04/06` from the
deficiency records package. The records copies had scrub damage repaired
before inclusion (`hashlib`/`fingerprint` identifiers and the seed
20261222 restored; a Python `hash()` seed in sat-methods replaced with a
stable SHA-256 seed), and their data files were regenerated by running
the repaired scripts, not copied, because the records data files carried
scrub-corrupted numbers. The one carried data file, `sat_rows.json`, was
verified valid and uncorrupted.
