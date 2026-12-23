# Deficiency in the Measurement Itself — E = mc²

**Session:** the measurement-deficiency research of the three E = mc² deficiency
sessions ordered 2026-12-22.
**Permitted deficiency, fixed before any result in this session:**
δmax = **6.767%** (0.06767) for every experiment/measurement below. It is not
moved after seeing results.

## The equation of this session

Governing form: **G = (μ, γ, A, δmax, π)**, applied as

- **γ (goal, held fixed):** decide whether a residual between measured energy
  and Δm·c² belongs to the instrument/archive or to a missing coefficient in
  the equation itself.
- **μ (inclination, held fixed):** toward separation with the least assumption —
  prefer κ = 1 in E = κ·m·c² unless a residual survives independent tools.
  This position can lose: it loses if the same signed residual, larger than
  δmax, persists across independent tool families whose uncertainties are far
  smaller than the residual.
- **A (archive/tools, the only thing varied):** mass tables, mass-measurement
  instruments, energy-measurement instruments, and bookkeeping conventions.
- **δ (measured deficiency):** δ = |E_pred − E_meas| / E_meas, with
  E_pred = Δm·c². Signed residual s = (E_pred − E_meas)/E_meas is kept,
  because its sign is the discriminating signal.
- **π (envelope):** a case succeeds iff δ ≤ 6.767%; κ is excluded outside
  [0.93233, 1.06767] by this session's threshold alone.

The two rival readings make opposite predictions when A alone is varied:

| Reading | Prediction as tools/archives improve |
|---|---|
| Instrument/archive deficiency | residual shrinks toward 0, may flip sign, tracks tool uncertainty |
| Missing coefficient κ ≠ 1 | residual stays at the same signed value (κ − 1) however good the tools get |

## Experiment A — one reaction, three archives, everything else frozen

Reaction: ⁷Li + ¹H → ⁴He + ⁴He (Cockcroft–Walton, 1932). The quoted measured
release, 17.2 MeV, is frozen. Only the mass archive changes. Atomic masses are
used so electrons balance (3 + 1 on the left, 2 + 2 on the right).

| Case | Archive A | Δm (u) | E_pred (MeV) | signed residual | δ | vs 6.767% |
|---|---|---:|---:|---:|---:|---|
| A1 | 1932 mass table | 0.0154 | 14.345 | −16.599% | 16.599% | **FAIL** |
| A2 | Bainbridge's revised ⁷Li mass | 0.0180 | 16.767 | −2.518% | 2.518% | PASS |
| A3 | AME2020/NIST masses + CODATA 2022 | 0.018621960570 | 17.346 | +0.850% | 0.850% | PASS |
| A4 | Deliberate bookkeeping error (atomic reactants − nuclear α masses) | 0.020816 | 19.390 | +12.733% | 12.733% | **FAIL (manufactured)** |

Reading of the table:

1. In 1932 the same equation, same reaction, same measured energy **failed**
   this session's threshold by a factor of 2.45. A reader who treated that
   residual as a missing coefficient would have written κ ≈ 1.199.
2. Remeasuring **one archive entry** (the ⁷Li mass) moved δ from 16.599% to
   2.518% — inside the threshold — without touching the equation, the goal,
   or the inclination. That movement is the signature of archive deficiency.
3. With the modern archive the residual **flips sign** (−2.518% → +0.850%).
   A true missing coefficient cannot flip sign when only the archive improves;
   an archive/tool residual crossing zero can and does.
4. The remaining +0.850% in A3 now indicts the frozen 1932 energy tool, not
   the mass archive: the modern Δm uncertainty is ±4.5×10⁻⁹ u, i.e.
   **0.000024%** of Δm, while 17.2 MeV quoted to three figures already carries
   a rounding floor of ±0.29%. The deficiency has been located, and it sits
   in the old energy measurement.
5. A4 is the control that can lose for us: breaking electron bookkeeping in
   the archive manufactures a 12.733% "missing coefficient" (κ ≈ 0.887) out of
   nothing. Archive inconsistency alone can produce a failure larger than
   δmax. Any future claim of a missing coefficient must first pass this
   bookkeeping audit.

## Experiment B — independent modern tool family

Rainville et al. (Nature, 2005) measured Δm with Penning-trap mass
comparisons and E from γ-ray wavelengths by crystal diffraction — two tool
families sharing no instrument with Experiment A and none with each other —
for neutron capture on silicon and sulphur:

| Case | 1 − Δm·c²/E | δ | vs 6.767% |
|---|---:|---:|---|
| B1 sulphur | (+2.1 ± 5.2)×10⁻⁷ | 0.000021% | PASS |
| B2 silicon | (−9.7 ± 8.0)×10⁻⁷ | 0.000097% | PASS |
| B3 combined | (−1.4 ± 4.4)×10⁻⁷ | 0.000014% | PASS |

The two isotopes give residuals of **opposite sign**, each consistent with
zero inside its own uncertainty — again the archive/tool signature, now at a
scale ~10⁵ times smaller. Even |residual| + 1σ = 0.000058% sits a factor of
**116,672** inside this session's δmax. A missing coefficient anywhere near
the 6.767% scale (κ outside [0.93233, 1.06767]) is excluded; the measured
κ = 0.99999986 ± 0.00000044.

## Verdict against δmax = 6.767%

- **Success:** with any archive from Bainbridge onward, and with the modern
  independent tools, δ ≤ 6.767% — by margins from 2.7× (A2) to 116,672× (B3).
- **Failure, and it is the informative one:** the 1932 archive (A1, δ =
  16.599%) and the deliberately mismatched archive (A4, δ = 12.733%) fail.
  Both failures are cured by fixing the archive alone. No failure survives an
  archive/tool change, which is exactly what the missing-coefficient reading
  required to win.
- The discriminating evidence is not the pass itself — 6.767% is a wide gate
  for modern tools — it is the **trajectory**: 16.599% → 2.518% → +0.850%
  (sign flip) → 0.000014%, shrinking with tool quality at every step while
  γ and μ never moved. Deficiency lives in the measurement and the archive,
  not in a missing coefficient of E = mc², at any scale this session can see.

## The reusable rule this session leaves behind

Before a residual may be promoted to a coefficient of the equation, it must:
(1) keep its sign and size when the archive is replaced, (2) keep them across
two tool families that share no instrument, (3) exceed the combined tool
uncertainty, not merely a permitted-deficiency gate, and (4) survive the
bookkeeping audit of A4 (units, electrons, incident energy, recoil). A
residual that shrinks, flips, or tracks uncertainty is registered as
instrument/archive deficiency and the archive entry — not the equation — is
what gets revised.

## Sources and reproduction

- Cockcroft–Walton reaction and the 17.2 MeV / 0.0154 u / 0.0180 u sequence as
  recalled in Cockcroft's Nobel lecture account:
  https://www.nobelprize.org/prizes/physics/1951/cockcroft/lecture/
- Modern atomic masses (¹H 1.00782503223(9), ⁴He 4.00260325413(6),
  ⁷Li 7.0160034366(45) u), NIST:
  https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=&all=all&ascii=ascii&isotype=some
- 1 u·c² = 931.49410372(29) MeV, CODATA 2022, NIST:
  https://physics.nist.gov/cgi-bin/cuu/Value?muc2mev
- Rainville et al., "A direct test of E = mc²", Nature 438, 1096 (2005):
  https://www.nature.com/articles/4381096a
- Every number above is recomputed by `calculate.py` in this folder;
  `results.csv` and `results.json` hold its output.

## Reservations (last, as ordered)

1. The 17.2 MeV historical figure is taken as the net release as quoted in the
   Nobel-lecture account; incident-proton kinetic energy and α range–energy
   calibration are themselves archive entries of 1932, and re-deriving them
   from primary 1932 data was outside this session. This affects A3's +0.850%
   attribution in size, not the sign-flip argument, which needs only A1→A2→A3
   ordering.
2. δmax = 6.767% is far too wide to test κ at modern precision; passing it is
   weak evidence by itself. The session's conclusion rests on the residual
   trajectory and sign behaviour, stated above, not on the pass.
3. Nothing here excludes a coefficient deviation below ~10⁻⁶, or one that
   appears only outside the tested regimes (different energies, fields, or
   scales). The losing condition remains open at finer δmax: a same-signed
   residual, above tool uncertainty, across independent tool families would
   reopen the missing-coefficient reading.
4. Historical Δm values (0.0154, 0.0180 u) are quoted to the precision of
   their era; their own uncertainties are not propagated, because the
   archive-swap comparison uses them as the archive entries they were.
