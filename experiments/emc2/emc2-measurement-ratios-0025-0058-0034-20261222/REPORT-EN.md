# Measurement Deficiency at δmax = 0.025, 0.058, 0.034

Each ratio tried separately on the same seven measurement cases
(δ = |E_pred − E_meas|/E_meas), recomputed by `calculate_ratios.py` from the
first session's data. Primary count excludes B3 (the Rainville combination
of B1+B2) to avoid double counting. Nothing uploaded.

| Case | δ | 0.025 (2.5%) | 0.034 (3.4%) | 0.058 (5.8%) |
|---|---:|---|---|---|
| A1 1932 archive | 16.599% | FAIL | FAIL | FAIL |
| A2 Bainbridge archive | 2.518% | **FAIL** (−0.018 pp) | PASS (+0.882 pp) | PASS (+3.282 pp) |
| A3 modern archive | 0.850% | PASS | PASS | PASS |
| A4 mismatched archive (deliberate) | 12.733% | FAIL | FAIL | FAIL |
| B1 Rainville sulphur | 0.000021% | PASS | PASS | PASS |
| B2 Rainville silicon | 0.000097% | PASS | PASS | PASS |
| B3 Rainville combined | 0.000014% | PASS | PASS | PASS |
| **Primary count** | | **3/6** | **4/6** | **4/6** |

Margins in percentage points relative to each line. In κ terms
(E = κ·m·c²), the three gates admit κ ∈ [0.97561, 1.02564] at 0.025,
[0.96712, 1.03520] at 0.034, and [0.94518, 1.06157] at 0.058.

## Reading

Only one verdict in the whole table moves: **A2, the Bainbridge archive**.
At 0.025 it fails by 0.018 percentage points — its δ = 2.518% sits almost
exactly on the 2.5% line, the same knife-edge found in the signed-range
run. At 0.034 it passes with 0.882 points to spare, and 0.058 adds nothing
new over 0.034: the partition at 3.4% and 5.8% is identical, and identical
again to the first session's 6.767%. Everything else is decided far from
all three lines — A3 and the Rainville cases pass by orders of magnitude,
A1 and the deliberate A4 fail by 7–14 points at every ratio.

So among the three ratios, 0.025 is the only discriminating one for this
issue, and what it discriminates is a 1933 archive entry, not the equation:
the modern archive (0.850%) and the independent modern tools (≤0.000097%)
pass the strictest of the three lines with room to spare. The measurement
reading is unchanged at every ratio — the failures are exactly the two
archive failures, and no ratio in this set lets a missing-coefficient
reading in, because the residual already walked through zero as the
archive improved.

## Reservations (last, as ordered)

1. These lines are applied to cases measured earlier under a pre-declared
   6.767% gate; this is reclassification under new lines, not three new
   pre-registered tests.
2. A2's verdict at 0.025 rests on Δm = 0.0180 u quoted at era precision;
   a fourth significant figure in that archive entry could move δ across
   the 2.5% line either way. The knife-edge is real, and it is an archive
   knife-edge.
3. A4 is a deliberate bookkeeping control; counts including it describe
   the case set, not nature. Historical-case reservations from the first
   session carry over unchanged.
