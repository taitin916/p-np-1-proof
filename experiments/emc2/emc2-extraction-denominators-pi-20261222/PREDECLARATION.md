# Predeclaration — written before running, not changed after the result

*Extraction issue, denominator (π) experiment. 22 December 2026.
Written and hashed before `sweep.py` was run. The hash is recorded in the
report so this file can be checked unchanged.*

## Fixed before the run

- **Methods:** the same ten canonical extraction methods as the prior
  sessions. The proton–antiproton lower estimate and the
  fission-electricity layer remain variants and are excluded, as before.
- **Usable energy:** unchanged from the prior sessions — non-neutrino
  energy capturable as heat/radiation, before turbine/electrical
  conversion. Only the denominator π changes.
- **δmax lines:** the same sweep as the 0.01–99.99% run — round lines
  1%, 5%, 10%, 25%, 50%, 75%, 90%, 99%, 99.99%, plus entry points. Because
  entry points are what is being measured under each denominator, the
  threshold set is the union of the round lines and every method's entry
  point under each of the three denominators inside the range, and that
  one identical set is applied to all three ladders.
- **Sign convention:** δ = 1 − η, with η = E_usable / denominator.
  Negative δ means usable energy exceeds the denominator — a surplus over
  π, i.e. the denominator excludes an input that supplied energy.
  Success iff δ ≤ δmax, as before.
- **The three denominators:**
  - **(A) Total reactant rest energy** — as in all prior sessions.
  - **(B) Total released energy** Q = Δm·c², neutrinos included: of the
    energy actually released, how much is usable? For accretion rows Q is
    the radiated energy; for the iron-peak bound Q is the binding energy
    released forming the nucleus; for methane Q is the combustion
    enthalpy; where neutrinos/antineutrinos carry part of Q (pp chain,
    fission, proton–antiproton), that part stays in the denominator and
    out of the numerator.
  - **(C) Fuel mass only** — methane without its oxygen (CH₄ alone);
    annihilation without the antimatter (electron alone, proton alone,
    as if the antimatter were a ready battery); fission without the
    incident neutron (U-235 alone). Every other method's reactants are
    all fuel, so its denominator is unchanged from (A).

## Prediction, before running

- **(A)** reproduces the known ladder exactly: 1/10 until 46.28%, then
  entry points at 46.28, 57.74, 94.28, and five nuclear entries pressed
  between 99.06% and 99.91%, ending 9/10 at 99.99% with methane outside.
- **(B)** collapses the ladder. Most methods release energy that is
  almost entirely capturable, so their δ should fall to zero or near it:
  I expect most of the ten already inside at the 1% line, only the
  neutrino-losing methods (pp chain, fission, proton–antiproton) left
  with real deficiency, and the full 10/10 reached by proton–antiproton's
  entry. The empty band and the far-wall crowd should both disappear,
  because they were features of the rest-mass denominator, not of the
  methods.
- **(C)** moves only the annihilation pair and methane. Excluding the
  antimatter should push both annihilation rows to negative δ (usable
  energy larger than the fuel-only denominator), methane's δ should stay
  effectively 100% (fivefold more η, still ~10⁻⁷%), and every other entry
  point should sit where (A) put it. I expect 2/10 at the 1% line, the
  same later steps as (A), and methane still outside at 99.99%.
- **Negative δ** should appear only under (C), only for the two
  annihilation rows, and its size should measure exactly the excluded
  antimatter's contribution.

## Losing condition

If the ladder does not change between denominators, then π is not an
influential factor in this issue, and that is the result to report.
