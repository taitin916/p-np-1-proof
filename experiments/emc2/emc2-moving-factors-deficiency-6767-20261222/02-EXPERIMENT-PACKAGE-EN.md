# Experiment Package — Moving the Factors of E = mc²

Fixed for every experiment in this package, declared before any result:

$$\delta_{\max}=0.6767\ (67.67\%),\qquad
\delta=\max\left(0,1-\frac{f}{f^*}\right),\qquad
\text{success}\iff\delta\le\delta_{\max}\ \text{and}\ V=1$$

$V$ is independent verification: the result must be checked by a route that
does not assume the model being tested. A case with $\delta\le\delta_{\max}$
but $V=0$ is recorded as a failure of the model, not a success — Experiment B
of the research file is the standing example (the $c/n$ substitution for
water passes $\delta$ at 43.72% and is false).

Each experiment below names its losing condition in advance. If the losing
condition occurs, the named position is revised or dropped; $\delta_{\max}$
is not moved to rescue it.

---

## Experiment 1 — Annihilation line in a medium (discriminator)

- **Position:** rest energy uses vacuum $c$; the annihilation photon stays
  at ≈511 keV regardless of the medium the positron slows in.
- **Move:** substitute $c/n$ (water $n=1.333$, glass $n=1.52$) into
  $E=mc^2$. Predicted photons: 287.58 keV (water), 221.17 keV (glass),
  deficiencies 43.72% and 56.72% — both *pass* the 67.67% line.
- **Protocol:** positron source in water and in glass-equivalent material;
  calibrated gamma spectrometer; record the annihilation peak centroid and
  width; compare with 510.999 keV and with the $c/n$ predictions. Correct
  for Doppler broadening and detector calibration with a known line.
- **Losing condition:** a reproducible peak centroid near 288 keV or
  221 keV (within calibration uncertainty) instead of ≈511 keV. That would
  defeat the vacuum-$c$ position. Conversely, a peak at ≈511 keV defeats
  the claim "$\delta\le67.67\%$ is enough to accept a model," because the
  $c/n$ model passed $\delta$ and is wrong.
- **Record:** centroid, FWHM, calibration line, $\delta$ for both models,
  $V$ for both models, verdicts in separate success/failure tables.

## Experiment 2 — The α boundary as a model-selection test

- **Position:** at $\delta_{\max}=67.67\%$, deficiency-based selection
  cannot distinguish the true model ($\alpha=1$) from any model with
  $\alpha\ge0.568595$ on output distance alone.
- **Move:** generate synthetic cases with $\alpha$ drawn from
  $[0.4,1.4]$; present only achieved/reference ratios to the selection
  procedure (no $V$); record which $\alpha$ values are accepted.
- **Protocol:** fixed seed, at least 1,000 draws, acceptance rule
  $\delta\le0.6767$ only; then repeat with $V$ (exact-ratio check within a
  declared tolerance) switched on.
- **Losing condition:** if, without $V$, acceptance concentrates on
  $\alpha\approx1$ rather than covering $[0.568595,1.4]$, the position
  loses. If with $V$ the false acceptances do not collapse, the claimed
  role of $V$ loses.
- **Record:** acceptance rate by $\alpha$ band, with and without $V$.

## Experiment 3 — One energy stream, three goals

- **Position:** moving the goal (produce → store → transfer) flips verdicts
  at this line for one and the same energy stream, with production the
  failing stage.
- **Move:** hold the stream fixed (e.g. a metered solar array → battery →
  local load over a measured cable run); change only $\gamma$ and its
  reference (incident sunlight; energy into the battery; energy sent).
- **Protocol:** meter each stage boundary over the same days; compute
  $\delta$ per stage against its named reference; predeclare instrument
  uncertainty and propagate it into each $\delta$.
- **Losing condition:** if all three stages land on the same side of
  67.67% beyond instrument uncertainty, or production is not the largest
  deficiency, the position loses for this stream.
- **Record:** stage table with input, output, $\delta$, uncertainty,
  verdict; raw meter logs archived unchanged.

## Experiment 4 — Hydrogen operating-point flip

- **Position:** hydrogen round-trip storage crosses the 67.67% line between
  operating points (measured elsewhere: 35.1% round trip at low power,
  $\delta=64.90\%$ success; 28.3% at full power, $\delta=71.70\%$ failure).
- **Move:** hold the system and $\delta_{\max}$ fixed; move only the
  operating point $\pi$ (power level).
- **Protocol:** AC-to-AC metering at both boundaries, same state-of-charge
  window, at low and full rated power; at least three full cycles each;
  report mean and spread of $\delta$ per point.
- **Losing condition:** if both operating points give the same verdict
  beyond measurement spread, the flip claim loses for this system.
- **Record:** per-cycle table, not only averages; borderline cycles kept in
  both success and failure tables as measured.

## Experiment 5 — Extraction ceiling check

- **Position:** no non-annihilation route extracts ≥32.33% of the fuel's
  rest energy, so all of them fail this line against $f^*=mc^2$
  (fission 0.0914%, D–T fusion 0.3756% of rest energy).
- **Move:** hold the mass; move the extraction mechanism.
- **Protocol:** for any candidate mechanism, compute the Q-value from
  measured atomic masses (mass spectrometry tables) and divide by the
  reactant rest energy; independent check $V$ is the mass table itself,
  not the mechanism's own claim.
- **Losing condition:** a verified Q-value reaching 32.33% of reactant rest
  energy for any mechanism other than matter–antimatter annihilation.
  That single case defeats the position and would be a major physical
  result, which is what makes the experiment worth running.
- **Record:** mechanism, reactant masses, Q-value, ratio, $\delta$, verdict.

---

## Reporting rule for all five

Report success and failure cases in separate tables with identical columns
(case, reference, achieved ratio, $\delta$, $V$, verdict), state the
denominator and criterion with every rate, and keep $\delta_{\max}=67.67\%$
fixed from declaration to verdict. `run_experiments.py` in this package
reproduces the research file's tables and is the template for recording
new cases in the same columns.
