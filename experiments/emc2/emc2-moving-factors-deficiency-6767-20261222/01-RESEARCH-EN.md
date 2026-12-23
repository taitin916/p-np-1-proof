# Moving the Factors of E = mc² under One Deficiency Line

## Session declaration

This session studies one move only: **moving the factors of $E=mc^2$** —
holding $E$ and moving $c$, and holding the mass while moving the goal
between producing, storing, and transferring energy.

The permitted deficiency was fixed before every calculation and measurement
in this session and was not moved afterwards:

$$\delta_{\max}=0.6767\qquad(67.67\%)$$

For an output case with achieved value $f$ and named reference $f^*$,

$$\delta=\max\left(0,\,1-\frac{f}{f^*}\right),\qquad
\text{success}\iff \delta\le 0.6767\iff \frac{f}{f^*}\ge 0.3233.$$

So a case succeeds at this line if it reaches at least **32.33%** of its
named reference. Excess above the reference is reported separately; it is
not folded into $\delta$.

*Reservation, stated once here: this is a complete measurement at the
declared 67.67% line, not a claim that passing this line proves a model
true — Experiment B below shows a wrong model passing it. Try the
experiments in the accompanying package, discuss them with scientists,
researchers, or other trusted sources, and return with what you find.*

## The governing equation for this session

$$G=(\mu,\gamma,A,\delta_{\max},\pi)$$

- $\mu$ (inclination): move one factor at a time — first $c$, then the goal —
  while holding the others fixed, and look for the point where the verdict flips.
- $\gamma$ (goal): classify each case success/failure at $\delta_{\max}=67.67\%$
  and generate experiments that can lose.
- $A$ (archive): the measured constants and efficiencies cited below.
- $\delta_{\max}=0.6767$, fixed externally before results.
- $\pi$ (context): rest energy $E=mc^2$ with $c=299\,792\,458\ \text{m/s}$
  exactly; each experiment names its own reference $f^*$.

The reference changes between experiments on purpose — that is the factor
being moved — so the 26 cases are **not** one pooled population. Counts are
reported per experiment.

## Experiment A — Hold E, move c

Let $c'=\alpha c$. For the same mass, $E'/E=\alpha^2$, so
$\delta=\max(0,1-\alpha^2)$. Holding $E$ fixed instead, the mass required
scales as $m'=m/\alpha^2$.

The boundary is exact:

$$\alpha_{\min}=\sqrt{1-0.6767}=\sqrt{0.3233}=0.568595$$

$c$ can fall by **43.14%** before the case fails at this line; at the
boundary the same energy needs **3.0931×** the mass. For reference,
$E$ for 1 kg is $c^2=8.9875517873681764\times10^{16}$ J.

| $\alpha=c'/c$ | $E'/E=\alpha^2$ | $\delta$ | mass for same $E$ | verdict |
|---:|---:|---:|---:|---|
| 0.10 | 0.0100 | 99.00% | 100 kg | FAILURE |
| 0.25 | 0.0625 | 93.75% | 16 kg | FAILURE |
| 0.50 | 0.2500 | 75.00% | 4 kg | FAILURE |
| 0.568595 | 0.3233 | 67.67% | 3.0931 kg | SUCCESS (boundary) |
| 0.75 | 0.5625 | 43.75% | 1.7778 kg | SUCCESS |
| 0.90 | 0.8100 | 19.00% | 1.2346 kg | SUCCESS |
| 1.00 | 1.0000 | 0% | 1 kg | SUCCESS |
| 1.10 | 1.2100 | 0% (excess 21%) | 0.8264 kg | SUCCESS |
| 1.50 | 2.2500 | 0% (excess 125%) | 0.4444 kg | SUCCESS |
| 2.00 | 4.0000 | 0% (excess 300%) | 0.25 kg | SUCCESS |

**7 successes, 3 failures of 10.** This is a counterfactual sensitivity
result, not a measurement of a changing $c$: in the SI, $c$ is exact by
definition, and no experiment here moves the vacuum constant. What the
calculation gives is the *shape* of the loss — quadratic in $\alpha$ — and
the exact point where this session's line is crossed.

## Experiment B — The wrong model that passes

A real way to "move $c$" on paper is to substitute the phase speed of light
in a medium, $c/n$, into the rest-energy formula. That substitution is
physically wrong — rest energy uses the vacuum $c$ — which makes it a clean
discriminator: a good judging line should reject it.

| medium | $n$ | $(1/n^2)$ | $\delta$ | predicted annihilation photon | verdict at 67.67% |
|---|---:|---:|---:|---:|---|
| air | 1.0003 | 0.99940 | 0.06% | 510.69 keV | SUCCESS |
| water | 1.333 | 0.56278 | 43.72% | 287.58 keV | SUCCESS |
| crown glass | 1.52 | 0.43283 | 56.72% | 221.17 keV | SUCCESS |
| diamond | 2.42 | 0.17075 | 82.92% | 87.25 keV | FAILURE |

The observed electron–positron annihilation line is at the electron rest
energy, **510.99895069 keV** (≈511 keV), not at 287.58 keV or 221.17 keV.
So the water and glass substitutions are *false models that pass the
67.67% line*. **3 successes, 1 failure of 4 — and two of the successes are
wrong.**

This is the session's sharpest result: at $\delta_{\max}=67.67\%$, the
deficiency line alone does not discriminate truth. The independent
verification gate $V$ in the deficiency equation is what rejects these
cases; $\delta$ only measures distance from the reference. Any use of a
loose line without $V$ will archive wrong equations as successes.

## Experiment C — Hold the mass, goal = extract the rest energy

Reference $f^*=mc^2$ for the fuel mass itself.

| case | extracted / $mc^2$ | $\delta$ | verdict |
|---|---:|---:|---|
| TNT chemical energy (4.184 MJ/kg) | $4.66\times10^{-11}$ | ≈100% | FAILURE |
| U-235 fission (≈200 MeV / 235 u) | 0.0914% | 99.91% | FAILURE |
| D–T fusion (17.6 MeV / 5.030151 u) | 0.3756% | 99.62% | FAILURE |
| $e^+e^-$ annihilation (ideal, at rest) | 100% | 0% | SUCCESS |

**1 success, 3 failures of 4.** Against the full rest-energy reference,
every practical extraction fails this line by a wide margin; only complete
annihilation passes. The equation $E=mc^2$ states the ceiling; the
deficiency measures how far each real route sits below it — here, more
than 99.6% below for fission and fusion.

## Experiment D — Hold the energy, move the goal

Now the reference is the energy *entering the stage*, and the goal moves:
produce, store, transfer. Same line, different $\gamma$, different verdicts.

| goal / case | achieved / input | $\delta$ | verdict |
|---|---:|---:|---|
| Produce electricity — nuclear plant (heat rate 10,443 Btu/kWh → 3,412/10,443) | 32.67% | 67.33% | SUCCESS, by 0.34 points |
| Produce electricity — commercial solar panel (≈20%) | 20% | 80.00% | FAILURE |
| Produce motion — gasoline vehicle (upper end of 12–30%) | 30% | 70.00% | FAILURE |
| Store — pumped hydro round trip | 80% | 20.00% | SUCCESS |
| Store — lithium-ion round trip | 83% | 17.00% | SUCCESS |
| Store — hydrogen round trip, low power (measured) | 35.1% | 64.90% | SUCCESS |
| Store — hydrogen round trip, full power (measured) | 28.3% | 71.70% | FAILURE |
| Transfer — electricity transmission & distribution (≈5% loss) | 95% | 5.00% | SUCCESS |

**5 successes, 3 failures of 8.** Three findings:

1. **The goal moves the verdict, not the physics.** The same joule that
   fails against $mc^2$ (Experiment C) passes easily when the goal is
   transfer (5% deficiency) and passes for most storage routes.
2. **Borderline cases cluster at this line.** Nuclear electricity passes
   by 0.34 percentage points; hydrogen storage passes at low power and
   fails at full power — the operating point, a context factor $\pi$,
   flips the verdict with $\delta_{\max}$ unmoved.
3. **Production is where this line bites.** Solar panels and gasoline
   vehicles fail even at their favourable representative values, while
   storage and transfer mostly pass. At 67.67%, the deficiency is
   concentrated in conversion, not in keeping or moving energy.

## Synthesis — what moving the factors generated

- Moving $c$ gives an exact boundary ($\alpha_{\min}=0.568595$) and a
  quadratic loss shape, but at this line it also lets a *wrong* substitution
  ($c/n$ for water or glass) succeed. The line measures distance, not truth;
  verification $V$ must stay lexicographically first.
- Moving the goal changes the reference, and with it the verdict, for the
  same physical energy. A deficiency number without its named goal and
  reference says nothing.
- The informative cases are the borderline ones — nuclear electricity,
  hydrogen at two operating points — because there a small move in a factor
  flips success to failure. That flip point is where an experiment can lose,
  and the accompanying package builds five such experiments.

Total across the four separate experiments: **16 successes, 10 failures of
26 cases**, each judged at the one predeclared line $\delta_{\max}=67.67\%$.

## Sources

- Electron rest energy 510.99895069 keV and the 511 keV annihilation line:
  https://en.wikipedia.org/wiki/Annihilation_radiation
- U-235 fission ≈200 MeV, ≈0.09% of mass converted:
  https://www.vedantu.com/jee-main/in-the-fission-of-u235-the-percentage-of-mass-physics-question-answer
- D–T fusion 17.6 MeV, ≈0.4% of nuclei mass:
  https://educationalgames.nobelprize.org/educational/physics/energy/fusion_1.html
- Refractive indices (air 1.0003, water 1.333, crown glass 1.52, diamond 2.42):
  https://www.thecodex.expert/physics/optics-photonics/refraction/
- Nuclear heat rate 10,443 Btu/kWh (EIA table):
  https://www.eia.gov/electricity/annual/html/epa_08_01.html
- Commercial solar panels ≈20% efficient (DOE):
  https://www.energy.gov/sites/default/files/2023-11/Press%20Release%20Examples_0.pdf
- Gasoline vehicles convert 12–30% of fuel energy to the wheels:
  https://www.fueleconomy.gov/feg/atv.shtml
- Pumped hydro efficiency 76–85% (DOE):
  https://stage.energy.gov/sites/default/files/2015/09/f26/QTR2015-3C-Electric-Energy-Storage.pdf
- Lithium-ion round trip ≈83%, PNNL reference value as reported:
  https://cleantechjournal.com/top-10-energy-storage-technologies/
- Hydrogen round trip 28.3% full power / 35.1% low power (NREL, via DOE):
  https://www.energy.gov/documents/h2iqhour-07252024pdf
- Electricity T&D losses ≈5% (EIA):
  https://www.eia.gov/tools/faqs/faq.php?id=105&

All calculations are reproduced by `run_experiments.py`; its output is in
`results.csv` and `results.json`.
