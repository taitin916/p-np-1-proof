# Deficiency 0.01% in colouring, exact cover, and Sudoku

## Success cases first

Of 240 instances and 960 cases (instance x inclination), **241 cases** reached deficiency <= 0.01% at efficiency >= 99.99%, and the success archive retained **12 equations** whose median deficiency on their family is <= 0.01%. Failure cases number 719: 285 capped at the 5,000-node limit and 434 with a correct verdict but effort deficiency above 0.01%; wrong verdicts are zero. Near misses above 0.01% and at most 1% number 6.

| Problem | Family | Retained inclination | Success cases | Median deficiency | Median ops |
|---|---|---|---:|---:|---:|
| colouring | clique-unsat | dsatur | 14/16 | 0% | 2,224 |
| colouring | dense-3col | degree | 12/16 | 0% | 726 |
| colouring | planted-3col | degree | 12/16 | 0% | 852 |
| colouring | planted-4col | dsatur | 16/16 | 0% | 3,621 |
| exact-cover | counting-unsat | mrv | 19/20 | 0% | 16,940 |
| exact-cover | planted-30 | mrv | 18/20 | 0% | 1,694 |
| exact-cover | planted-42-dense | mrv | 18/20 | 0% | 20,034 |
| exact-cover | random-30 | mrv | 14/20 | 0% | 6,688 |
| sudoku | clues-26 | mrv | 20/20 | 0% | 2,226 |
| sudoku | clues-32 | mrv | 20/20 | 0% | 1,633 |
| sudoku | clues-45 | mrv | 20/20 | 0% | 955 |
| sudoku | wrong-given | mrv | 20/20 | 0% | 1,555 |

## Overall comparison by inclination

| Problem | Inclination | Success cases | Success rate | Median deficiency | Median ops | Capped |
|---|---|---:|---:|---:|---:|---:|
| colouring | dsatur | 37/80 | 46.2% | 18.54% | 1,468 | 0 |
| colouring | degree | 29/80 | 36.2% | 14.7% | 1,594 | 15 |
| colouring | input | 7/80 | 8.8% | 98.14% | 80,838 | 39 |
| colouring | random | 8/80 | 10.0% | 98.01% | 39,268 | 35 |
| exact-cover | mrv | 69/80 | 86.2% | 0% | 8,262 | 0 |
| exact-cover | first | 7/80 | 8.8% | 78.85% | 33,444 | 24 |
| exact-cover | max-degree | 0/80 | 0.0% | 100% | 378,920 | 75 |
| exact-cover | random | 4/80 | 5.0% | 85.74% | 62,768 | 25 |
| sudoku | mrv | 80/80 | 100.0% | 0% | 1,610 | 0 |
| sudoku | first | 0/80 | 0.0% | 89.68% | 15,604 | 12 |
| sudoku | mrv-degree | 0/80 | 0.0% | 93.51% | 26,116 | 0 |
| sudoku | random | 0/80 | 0.0% | 100% | 243,367 | 60 |

![Success rate by family and inclination](figures/success-rate-heatmap.png)

![Median deficiency by inclination](figures/median-deficiency-by-method.png)

![Distribution of per-case deficiency](figures/deficiency-distribution.png)

## Reading the current results

- **Sudoku:** the MRV equation succeeded in 80/80 cases across all four families and is retained in every family. Adding degree to MRV left median nodes unchanged (49 in both) but peer-scan pricing raised median operations from 1,611 to 26,117, for a median deficiency of 93.51%: the stronger inclination by nodes is not the least deficient once priced.
- **Exact cover:** the MRV equation succeeded in 69/80 cases and is retained in all four families. Max-degree, the anti-inclination, succeeded in no case and was capped in 75/80.
- **Graph colouring:** no single inclination is retained across all families. Degree is retained on planted 3-colouring and dense 3-colouring (12/16 each) because the DSATUR scan is priced into operations; DSATUR is retained on planted 4-colouring (16/16) and the uncolourable clique (14/16). No equation is retained on the interval/scheduling family; its highest success count is random at 7/16.
- Verdict distribution: colouring 64 colourable and 16 uncolourable; exact cover 50 satisfiable and 30 unsatisfiable; Sudoku 71 satisfiable and 9 unsatisfiable.

## Files

- Separate success archive: `SUCCESS-ARCHIVE.md` and `experiments/success_cases.csv`
- Failure records: `FAILURE-RECORDS.md` and `experiments/failure_cases.csv`
- Full comparison tables: `COMPARISON-EN.md`
- All cases: `experiments/results.csv`; summary: `experiments/summary.json`
- Rerun: `python3 experiments/run_experiment.py`

The deficiency definition and equation form are in `PROTOCOL-EN.md`. A new success case joins the archive by running the same equation on a new instance and recording its record-key, verdict, and operations in `experiments/success_cases.csv` when its deficiency is <= 0.01%.

