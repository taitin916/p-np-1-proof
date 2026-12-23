# Collatz under the deficiency equation: what to try, what we don't recommend

*Session: collatz-deficiency-20261222. Every number below comes from
`collatz_deficiency.py`. A rerun in a fresh copy reproduced all 11 files
byte for byte in 29 seconds.*

## Try these methods

| # | Method | Why we recommend it | Measured here |
|---|---|---|---|
| 1 | Freeze the declaration before running (`freeze_declaration.py`) | Predictions cannot be bent to fit the results | `--check`: OK, unchanged since 2026-12-22T20:16:30Z |
| 2 | Move one factor at a time | Each change in the verdicts points to exactly one cause | 3 sweeps: cap, archive and search order |
| 3 | Report the smallest setting that enters each δ line | Gives a map of entry points, not one verdict | δ ≤ 1% first at C = 300; at cap 50, first at K = 500,000 |
| 4 | Charge the archive its build cost | Recognition is never credited for free | Breakeven 0.31 presentations at the same cap |
| 5 | Verify with a second, naive implementation | Checks the fast code with code that shares none of its shortcuts | 1,149 cases, 0 mismatches |
| 6 | Keep discovery and resolution apart | Search order changes what is found early, not what resolves | Order moved hard cases found from 4,341 to 20,681 |
| 7 | Search the odd values first, from the top down | The best order tested for finding hard cases | 20,681 hard cases in 100,000 queries; ascending order found 4,341 |
| 8 | Say when two results are really one | Stops one finding being counted twice | The two orders examine the same 100,000 values |
| 9 | Rerun in a fresh copy and compare bytes | Shows the result is reproducible | 11 of 11 files identical |

## We don't recommend these

| # | Method | What happened here | Do this instead |
|---|---|---|---|
| 1 | A control that cannot fail | The three controls were expressions that are always true, and the deliberate errors were never fed to V | Put each deliberate error into the data itself and run V on it |
| 2 | A flip count without its split | 86,896 of the 887,020 archive flips are archive members, resolved at step 0 | Report recognition (800,124) and membership (86,896) separately |
| 3 | A prediction whose answer is known before the run | "δ = 0 by C = 1,000" and "descending beats ascending" were settled in advance | Mark each prediction as known or open, and score only the open ones |
| 4 | A derived value written as if it were run | C = 524 was not a tested cap | Write "derived" beside any value that was not run |
| 5 | A step limit reported as a result | "σ(27) = 100001 under 3n−1" is the code's stopping limit: 27 enters the cycle 5 → 14 → 7 → 20 → 10 → 5 | Write "does not reach 1; enters a cycle" |

*Nothing here is claimed 100% right. Try it, and come back with what breaks.*
