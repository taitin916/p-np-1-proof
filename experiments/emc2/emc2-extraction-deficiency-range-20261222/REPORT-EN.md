# E = mc² Extraction — Sweeping the Permitted Deficiency from −0.025 to 0.058

*Re-run of the extraction issue over the deficiency range −0.025 to 0.058
(fractions, i.e. −2.5% to +5.8%), endpoints included. 22 December 2026.
Local research file; not uploaded. Prior measurement:
`emc2-deficiency-extraction-0065-20261222/REPORT-EN.md`; its data are copied
here as `input-prior-data.csv` and every verdict below is recomputed by
`sweep.py` into `sweep.csv` and `graph.png`.*

## What is being swept, declared first

The methods and their measured deficiencies do not change in this re-run.
What moves is the permitted line $\delta_{\max}$, tested at the endpoints
−0.025 and 0.058 and at the meaningful thresholds between them: −0.01,
−0.001, 0, the prior session's 0.00065, 0.01, and 0.025. The definitions
are the prior session's, unchanged:

$$\eta=\frac{E_{\text{usable}}}{m_{\text{reactants}}c^2},\qquad
\delta=1-\eta,\qquad \text{success}\iff\delta\le\delta_{\max}
\iff\eta\ge 1-\delta_{\max}.$$

Ten canonical methods are counted (electron–positron annihilation,
proton–antiproton annihilation, extremal Kerr accretion, Schwarzschild
accretion, the iron-peak binding ceiling, the proton–proton chain, D–T
fusion, D–D fusion, U-235 fission heat, methane combustion); the
proton–antiproton lower estimate and the fission-electricity layer are
variants, counted in the 12-row total but not double-counted as methods.
Extending $\delta_{\max}$ below zero goes outside the [0, 1] fraction range
used in earlier sessions; that extension is the experiment ordered here,
and it is labelled as such rather than absorbed silently.

## What a negative deficiency means in this issue

There are two negative quantities, and they mean different things.

**A negative permitted line, $\delta_{\max}<0$, demands more than the
ceiling.** At $\delta_{\max}=-0.025$, success requires $\eta\ge102.5\%$:
usable energy out equal to 102.5% of the total rest energy counted in the
denominator. At $\delta_{\max}=-0.001$ it requires 100.1%. No rearrangement
or annihilation of the counted reactants can supply the excess, because
$E=mc^2$ of the denominator is all the energy the counted system has.

**A negative measured deficiency, $\delta<0$, is an excess over the counted
ceiling** — $\eta>100\%$. In this issue it cannot be read as energy created
from nothing. It is a diagnostic that the denominator or the context $\pi$
is incomplete: some input energy was not counted. Three concrete ways it
appears:

- *Uncounted kinetic energy.* An electron–positron pair annihilating with
  total kinetic energy $K$ releases $1.022\ \text{MeV}+K$. Against a
  rest-energy-only denominator, $\delta=-K/1.022\ \text{MeV}$; a measured
  $\delta=-0.025$ is exactly 25.55 keV of uncounted kinetic energy, and
  $\delta=-0.058$ is 59.28 keV. Put $K$ in the denominator, where it
  belongs, and $\delta$ returns to 0 at complete capture, or above 0 with
  any capture loss.
- *An uncounted reservoir.* A jet powered by a black hole's spin can radiate
  more than the rest energy of the accreted matter alone; against an
  accreted-mass-only denominator $\delta$ goes negative, because the spin
  reservoir feeding it was left out of $m$.
- *Measurement error* larger than the true gap, which is the subject of the
  companion measurement session.

So in the extraction issue, negative $\delta$ does not extend the success
archive. It marks the place where the archive $A$ or the context $\pi$ is
missing an input, and completing the denominator moves $\delta$ back to
zero or above. A verified negative $\delta$ with a demonstrably complete
denominator would break this reading — and energy conservation with it.
That is the losable edge of the claim.

## The sweep

| $\delta_{\max}$ | Required $\eta$ | Successes (canonical) | Successes (all rows) | Who succeeds |
|---:|---:|---:|---:|---|
| −0.025 (−2.5%) | ≥102.5% | 0/10 | 0/12 | none |
| −0.01 (−1%) | ≥101% | 0/10 | 0/12 | none |
| −0.001 (−0.1%) | ≥100.1% | 0/10 | 0/12 | none |
| 0 | ≥100% | 1/10 | 1/12 | electron–positron annihilation |
| 0.00065 (0.065%, prior line) | ≥99.935% | 1/10 | 1/12 | electron–positron annihilation |
| 0.01 (1%) | ≥99% | 1/10 | 1/12 | electron–positron annihilation |
| 0.025 (2.5%) | ≥97.5% | 1/10 | 1/12 | electron–positron annihilation |
| 0.058 (5.8%) | ≥94.2% | 1/10 | 1/12 | electron–positron annihilation |

The whole range contains exactly one event: **the step at zero.** Below
zero, nothing succeeds, including the one method that reaches the ceiling
exactly, because $\delta=0$ is already greater than any negative line. At
zero and everywhere above it up to 0.058, exactly one method succeeds —
electron–positron annihilation at $\delta=0$, conditional on complete
gamma capture, as before. Widening the line from the prior 0.065% to 5.8%,
almost ninety times wider, admits **no new method at all**.

The reason is the size of the empty band. A method enters the success
archive only when $\delta_{\max}$ reaches its own $\delta$. The entry
points are: electron–positron annihilation at 0%; then nothing until
proton–antiproton annihilation (usable share) at 46.28%, extremal Kerr
accretion at 57.74%, Schwarzschild accretion at 94.28%, the iron-peak
ceiling at 99.06%, the proton–proton chain at 99.30%, D–T fusion at
99.62%, D–D fusion at 99.90%, fission heat at 99.91%, and methane
combustion at ≈100%. The tested range ends at 5.8%, which is **40.48
percentage points short** of the nearest other method. Between 0% and
46.28% deficiency there is no known extraction method at all: the archive
is one point at the ceiling, an empty band, and then everything else.

That emptiness is itself the measurement this sweep adds. At the prior
fixed line it was possible to wonder whether 0.065% was simply too strict
and a slightly kinder line would admit the next method. It would not: no
line inside −2.5% to +5.8% separates the methods any differently, except
the sign of the line itself deciding whether the ceiling-reaching method
counts. The classification is stable across the entire range, and the
first line that would change it is $\delta_{\max}=46.28\%$, far outside
the range tested.

Try it: re-run `sweep.py`, move any threshold, or bring a method whose
measured $\delta$ falls inside the empty band between 0% and 46.28% —
that single case would change the map more than any movement of the line
inside this range. Discuss it with scientists, researchers, or trusted
sources, and return with what survives.

## Reservations, last

These reservations are the experiment's memory, recorded after the result.
The sweep reuses the prior session's measured $\delta$ values and inherits
their reservations: the denominator is total reactant rest energy; the
proton–antiproton usable share is a 43–53.7% range whose entry point
(46.28% at the upper estimate, 57% at the lower) is outside the tested
range at both ends, so the verdicts here do not depend on which estimate
is used; accretion rows are theoretical and the iron-peak row is a bound,
not a process; the one success assumes complete gamma capture; antimatter
production cost remains outside the denominator. Negative $\delta_{\max}$
values are a deliberate extension beyond the [0, 1] permitted-deficiency
fraction of earlier sessions, tested because it was ordered, and a
negative measured $\delta$ is interpreted here as an incomplete
denominator — an interpretation that stands or falls with energy
conservation, not with the deficiency equation alone. The equation is
neither claimed 100% right nor shown 100% wrong by this sweep: across
−0.025 to 0.058 it produced one step at zero and an empty band, and both
are now measured facts about the archive rather than impressions. Try
first; where a row is wrong, keep the row and name the flawed line.
