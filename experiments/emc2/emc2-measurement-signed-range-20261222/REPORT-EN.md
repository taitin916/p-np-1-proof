# Measurement Deficiency Re-Run — Signed Range −0.025 to 0.058

Re-run of the E = mc² measurement-deficiency session under Tai's ordered
range **−0.025 ~ 0.058** (fractions, i.e. −2.5% to +5.8%), applied to the
same seven cases, same data, recomputed by `calculate_signed_range.py` from
the previous session's `results.csv`. Nothing uploaded.

## What a negative deficiency means — three different objects

The range forces a distinction the earlier session did not need:

1. **δ = |s| ≥ 0, the magnitude.** A magnitude can never be negative, so a
   negative δmax is not a stricter gate, it is an impossible one: at
   δmax = −0.025 or −0.01, **0 of 6** primary cases pass, and even a perfect
   δ = 0 measurement would fail (0 ≤ −0.025 is false). Negative permitted
   deficiency has no meaning as a magnitude gate.
2. **d = (E_meas − E_pred)/E_meas, signed deficiency.** Positive d is a
   shortfall (prediction below measurement — deficiency in the literal
   sense); **negative d is an excess** (prediction above measurement). This
   is the natural signed extension: the range then reads "allow up to 5.8%
   shortfall and up to 2.5% excess."
3. **s = −d = (E_pred − E_meas)/E_meas, signed residual.** The same band on s
   reads the opposite way: "allow up to 2.5% shortfall and 5.8% excess."

Conventions 2 and 3 are mirror images, and the choice is not cosmetic — it
decides a real case below (A2). The sign convention must be fixed before
measurement, exactly as δmax must.

## Verdicts inside the band [−0.025, 0.058]

| Case | s (residual) | d (signed deficiency) | δ = \|s\| | Band on d | Band on s |
|---|---:|---:|---:|---|---|
| A1 1932 archive | −16.599% | +16.599% | 16.599% | FAIL | FAIL |
| A2 Bainbridge archive | −2.518% | +2.518% | 2.518% | **PASS** | **FAIL** |
| A3 modern archive | +0.850% | −0.850% | 0.850% | PASS | PASS |
| A4 mismatched archive (deliberate) | +12.733% | −12.733% | 12.733% | FAIL | FAIL |
| B1 Rainville sulphur | −0.000021% | +0.000021% | 0.000021% | PASS | PASS |
| B2 Rainville silicon | +0.000097% | −0.000097% | 0.000097% | PASS | PASS |
| B3 Rainville combined | +0.000014% | −0.000014% | 0.000014% | PASS | PASS |

Under the signed-deficiency reading (d), the band admits A2, A3, B1, B2, B3
and rejects A1 and A4 — the same partition as the earlier δmax = 6.767%
gate, reached with a tighter, asymmetric band. Under the residual reading
(s), A2 fails by **0.018 percentage points** (s = −0.025181 against the
−0.025 edge): Bainbridge's archive sits almost exactly on the −0.025 line,
so this range, on that convention, is a knife-edge test of a 1933 mass
measurement. That near-coincidence is itself information: −0.025 is where
the archive-deficiency trajectory crossed from failure toward zero.

In κ terms (E = κ·m·c²): the d-band admits κ ∈ [0.97561, 1.06157]; the
s-band admits κ ∈ [0.94518, 1.02564]. A2's implied κ = 1.02583 falls inside
the first and just outside the second — same knife-edge, seen from the
coefficient side.

## Sweep of the symmetric gate δmax across the range

Primary cases = A1–A4, B1, B2 (B3 is their combination, excluded from counts
to avoid double counting). A case flips exactly when δmax reaches its δ:

| δmax | −2.5% | −1% | 0 | 0.000021% | 0.000097% | 0.1% | 0.850% | 1% | 2.5% | 2.518% | 4% | 5.8% | 6.767% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Pass | 0/6 | 0/6 | 0/6 | 1/6 | 2/6 | 2/6 | 3/6 | 3/6 | 3/6 | 4/6 | 4/6 | 4/6 | 4/6 |

The whole interval from 2.518% to the top of Tai's range, 5.8%, and on to
the previous session's 6.767%, gives the identical partition: the two
archive failures (A1, A4) never enter, everything else is already in. The
range's upper end 0.058 therefore does not soften the earlier verdict, and
its lower end −0.025, read as signed deficiency, adds the excess allowance
that A3 (−0.850%) and B2 need in order to be described at all — a pure
magnitude gate cannot say "excess," it can only say "distance."

## What the signed range adds to the measurement reading

The trajectory in signed deficiency is d: **+16.599% → +2.518% → −0.850% →
−0.000014%**. It enters Tai's band at A2, crosses zero between A2 and A3
(shortfall becomes excess as the archive overshoots the frozen 1932 energy),
and settles at zero from the excess side. A missing coefficient would have
pinned d at one signed value; instead d walks through the band and through
zero as only the archive/tools change. The signed range makes that walk
visible in a way the magnitude gate hid: deficiency and excess are two
directions of the same archive error, and the band [−0.025, 0.058] is
asymmetric in exactly the direction the history travelled — large shortfall
first, small excess after.

## Reservations (last, as ordered)

1. Which sign convention Tai intends for the range is not stated in the
   order; both are reported, and they differ only on A2. If the intended
   reading is the residual s, A2's verdict flips to FAIL by 0.018 points.
2. The band was applied after these cases were already measured, so this is
   a reclassification of existing results under a new line, not a
   pre-registered test; the earlier session's δmax = 6.767% remains the
   pre-declared gate for those measurements.
3. A4 is a deliberate bookkeeping error kept as a control; counting it in
   pass fractions (4/6) describes the case set, not nature.
4. Historical-case reservations from the first session (17.2 MeV as quoted
   net release, era precision of Δm values) carry over unchanged.
