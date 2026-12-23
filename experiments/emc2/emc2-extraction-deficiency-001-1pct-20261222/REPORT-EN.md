# E = mc² Extraction — Permitted Deficiency from 0.01% to 1%

*The extraction issue across $\delta_{\max}=0.01\%$ to $1\%$ (fractions
0.0001 to 0.01), endpoints included. 22 December 2026. Local research
file; not uploaded. Method deficiencies are inherited from the prior
extraction sessions (`input-prior-data.csv`); only the line moves, and
every verdict is recomputed by `sweep.py` into `summary.csv`,
`verdicts.csv`, and `graph.png`.*

Definitions unchanged: $\eta=E_{\text{usable}}/(m_{\text{reactants}}c^2)$,
$\delta=1-\eta$, success iff $\delta\le\delta_{\max}$. Ten canonical
methods; two variants counted in the 12-row total only. Thresholds tested:
0.01%, the original session's 0.065%, 0.1%, 0.25%, 0.5%, and 1%.

## The sweep

| $\delta_{\max}$ | Required $\eta$ | Successes | Capture-loss allowance per e⁺e⁻ pair |
|---:|---:|---:|---:|
| 0.01% | ≥99.99% | 1/10 (1/12 rows) | 102 eV |
| 0.065% | ≥99.935% | 1/10 (1/12 rows) | 664 eV |
| 0.1% | ≥99.9% | 1/10 (1/12 rows) | 1.02 keV |
| 0.25% | ≥99.75% | 1/10 (1/12 rows) | 2.55 keV |
| 0.5% | ≥99.5% | 1/10 (1/12 rows) | 5.11 keV |
| 1% | ≥99% | 1/10 (1/12 rows) | 10.22 keV |

At every line in the range the one success is electron–positron
annihilation, $\delta=0$, conditional on gamma capture complete enough to
stay inside that line's allowance. No other method comes close: the
nearest, proton–antiproton annihilation's usable share at
$\delta=46.28\%$, is still 45.28 percentage points beyond even the widest
line tested here, and everything else — Kerr accretion 57.74%,
Schwarzschild 94.28%, iron-peak ceiling 99.06%, proton–proton chain
99.30%, D–T 99.62%, D–D 99.90%, fission 99.91%, methane ≈100% — is
further still.

## What this range measures

This is the strictest range tried on the extraction issue, a hundredfold
span from 0.01% to 1%, and it changes no verdict at all. That is because
the whole range lies inside the empty band between $\delta=0$ and
$\delta=46.28\%$ where no known extraction method sits. What the range
does measure, precisely, is the capture quality the single success must
achieve: at 0.01% the pair's 1.022 MeV may lose at most **102 eV** — about
one part in ten thousand — while at 1% it may lose **10.22 keV**. The
classification is indifferent to that hundredfold difference; an
engineering attempt at gamma capture would not be. In this issue, then,
lines inside the empty band are not method selectors. They are tolerances
on the one method that reaches the ceiling, and the first line that would
select a second method remains $\delta_{\max}=46.28\%$.

A method measured with $0<\delta<46.28\%$ would break this stability and
make lines in this range start separating methods; that is the losable
edge. Try it, discuss it with scientists, researchers, or trusted
sources, and return with what survives.

## Reservations, last

These reservations are the experiment's memory, recorded after the result.
Measured $\delta$ values are inherited from the prior extraction sessions
with their reservations: denominator is total reactant rest energy; the
proton–antiproton usable share is a 43–53.7% range whose entry point lies
far outside this range at both ends; accretion rows are theoretical, the
iron-peak row is a bound rather than a process, the one success assumes
capture inside each line's allowance, and antimatter production cost
remains outside the denominator. Nothing was remeasured; only the
permitted line moved. The equation is neither claimed 100% right nor
shown 100% wrong by this range: from 0.01% to 1% it returned one success
and an empty band, and the allowance numbers above are what the range
actually measured. Try first; where a row is wrong, keep the row and name
the flawed line.
