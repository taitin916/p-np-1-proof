# E = mc² — The Deficiency Between Potential Energy and Extracted Usable Energy

*Extraction-deficiency research at a fixed permitted deficiency of 0.065%.
22 December 2026. Local research file; not uploaded.*

## The declared equation, fixed before any result

$$G=(\mu,\gamma,A,\delta_{\max},\pi)$$

- $\gamma$ (goal): extract usable energy from a mass of reactants.
- $\mu$ (inclination): toward the highest extraction fraction each conversion
  method allows.
- $A$ (archive): the known conversion methods — chemical combustion, fission,
  fusion, matter–antimatter annihilation, and gravitational accretion as a
  boundary case.
- $\pi$ (context): $E=mc^2$ is the ceiling. The denominator is the **total
  rest energy of all reactants entering the reaction**, not the fuel alone
  and not the mass defect alone.
- $\delta_{\max}=0.065\%=0.00065$, fixed for every measurement in this
  session, declared before results and not moved afterwards.

For each method:

$$\eta=\frac{E_{\text{usable}}}{m_{\text{reactants}}c^2},
\qquad \delta=1-\eta,
\qquad \text{success}\iff \delta\le 0.065\%\iff \eta\ge 99.935\%.$$

$E_{\text{usable}}$ is the non-neutrino energy released in a form capturable
as heat or radiation, before any turbine or electrical conversion. The
delivered-electricity layer is measured separately, once, for fission, so the
two layers are never mixed. Verification $V=1$ means the input energy and
mass values are taken from the cited sources and every $\eta$ and $\delta$ is
recomputed by the accompanying script (`calculate.py`, output `data.csv`,
comparison graph `graph.png`).

The line is severe, and that is the point of fixing it in advance: success
requires extracting **99.935% of the entire rest mass** of the reactants.
For an electron–positron pair the total allowed loss is 0.66 keV out of
1.022 MeV.

## Success cases first

Exactly one case succeeds, and it succeeds in principle:

| Method | Reactant rest energy | Usable energy | $\eta$ | $\delta$ | Verdict at 0.065% |
|---|---:|---:|---:|---:|---|
| Electron–positron annihilation, ideal complete gamma capture | 1.022 MeV | 1.022 MeV | 100% | 0% | **SUCCESS** |

An electron and a positron at rest annihilate into two 511 keV photons
carrying the whole rest energy of the pair, $2m_ec^2\approx1.022$ MeV
([Fermilab](https://www.fnal.gov/pub/science/inquiring/questions/annihilation2.html)).
No rest mass survives in the products, so the ceiling itself is reached —
provided every photon is captured. The success is therefore a statement
about the reaction, conditional on complete capture; no existing plant
captures and converts gamma energy at 99.935%.

## Failure cases, in order of closeness

| Method | Reactant rest energy | Usable energy | $\eta$ | $\delta$ | Verdict |
|---|---:|---:|---:|---:|---|
| Proton–antiproton annihilation, non-neutrino share (upper estimate) | 1876.54 MeV | ≈1008 MeV | 53.72% | 46.28% | FAILURE |
| Proton–antiproton annihilation, gamma share (lower estimate) | 1876.54 MeV | ≈807 MeV | 43.00% | 57.00% | FAILURE |
| Extremal Kerr black-hole accretion, radiated (theoretical) | 100 (per 100 rest) | 42.26 | 42.26% | 57.74% | FAILURE |
| Schwarzschild black-hole accretion, radiated (theoretical) | 100 (per 100 rest) | 5.72 | 5.72% | 94.28% | FAILURE |
| Iron-peak binding ceiling per free nucleon (a bound, not a process) | ≈938.9 MeV | 8.795 MeV | 0.937% | 99.063% | FAILURE |
| Proton–proton chain, heat after pp-I neutrino loss | 3755.13 MeV | 26.14 MeV | 0.696% | 99.304% | FAILURE |
| Deuterium–tritium fusion | 4685.56 MeV | 17.6 MeV | 0.376% | 99.624% | FAILURE |
| Deuterium–deuterium fusion, branch average | 3752.25 MeV | 3.65 MeV | 0.097% | 99.903% | FAILURE |
| Uranium-235 fission, heat in reactor | 219881.60 MeV | 202.5 MeV | 0.092% | 99.908% | FAILURE |
| Methane combustion, CH₄ + 2O₂ | 80.043 g/mol × $c^2$ | 890.8 kJ/mol | 1.24×10⁻⁸% | ≈100% | FAILURE |

Inputs: 1 u $c^2$ = 931.494 MeV, electron 0.511 MeV/$c^2$, proton
938.272 MeV/$c^2$ ([PDG physical constants](https://pdg.lbl.gov/2023/reviews/rpp2022-rev-phys-constants.pdf)).
U-235 fission releases 202.5 MeV as heat inside a reactor, with another
8.8 MeV escaping as antineutrinos, from a U-235 atom of 235.043928 u plus
the incoming neutron
([Uranium-235](https://en.wikipedia.org/wiki/U-235)). D–T fusion releases
17.6 MeV (3.5 MeV alpha + 14.1 MeV neutron) from reactants of
2.014102 u + 3.016049 u
([Deuterium–tritium fusion](https://en.wikipedia.org/wiki/Deuterium%E2%80%93tritium_fusion));
the two D–D branches release 3.27 and 4.03 MeV, averaging ≈3.65 MeV. The
proton–proton chain releases 26.732 MeV per helium nucleus, of which 2.2%
is lost to neutrinos in the pp-I branch, converting about 0.7% of the
original mass
([Proton–proton chain](https://en.wikipedia.org/wiki/Proton%E2%80%93proton_chain)).
Methane combustion releases 890.8 kJ/mol
([LibreTexts enthalpy of combustion](https://chem.libretexts.org/Courses/Widener_University/Widener_University:_Chem_135/06:_Thermochemistry/6.04:_Enthalpy-_Heat_of_Combustion)).
Accretion efficiencies are $\eta=1-\sqrt{8/9}\approx5.72\%$ for a
non-spinning hole and $\eta=1-1/\sqrt3\approx42.26\%$ for an extremal
prograde Kerr hole
([ISCO and accretion efficiency](https://unseel.com/astronomy/innermost-stable-circular-orbit)).
Binding energy per nucleon peaks at 8.795 MeV for nickel-62
([nuclear binding energy](https://phys.libretexts.org/Courses/Fresno_City_College/Physics:_A_Foundation_for_Scientists_and_Engineers/43:_Nuclear_Physics/43.02:_Nuclear_Binding_Energy)).

## The map the deficiency equation draws

**1. Rearranging nucleons can never pass this line.** Fission and fusion do
not consume mass; they rearrange it into more tightly bound nuclei, and the
products keep almost all of their rest mass. The absolute ceiling for any
such rearrangement is the iron-peak binding energy, 8.795 MeV against
≈938.9 MeV of rest energy per nucleon: $\eta\le0.937\%$, $\delta\ge99.06\%$,
even starting from free nucleons and ending at the most bound nucleus in
nature. Every real nuclear method sits below that bound — the proton–proton
chain at 0.696% is the closest, still needing **144 times** more extraction
to reach 99.935%; D–T needs 266 times more, fission 1085 times more. The
deficiency here is not an engineering gap. It is the surviving rest mass of
the products, and no improvement in reactors moves it.

**2. Annihilation splits into two different answers.** Counted as total
release, proton–antiproton annihilation also converts 100% of the rest mass.
Counted as usable energy, it fails by a wide margin: the annihilation
produces pions, the charged pions and muons decay through neutrinos, and
the neutrinos leave without interacting. Depending on the accounting, only
about 43% of the energy ends as gamma rays
([antimatter-initiated microfission/fusion overview](https://fti.neep.wisc.edu/fti.neep.wisc.edu/neep602/SPRING00/TERMPAPERS/mcmahon.pdf)),
or about 53.7% remains in non-neutrino form in the NASA-slide accounting of
≈1010 MeV usable out of ≈1880 MeV
([antimatter propulsion, NASA Marshall](https://docslib.org/download/8208008/antimatter-propulsion-dr)).
Either way $\delta$ is 46–57%, roughly 700–900 times the permitted line.
The electron–positron pair is the unique case with no neutrino channel and
no surviving rest mass — which is exactly why it alone can pass.

**3. Gravity comes second, and still fails.** Accretion onto a black hole
radiates 5.72% of the infalling rest mass for a non-spinning hole and up to
42.26% in the extremal Kerr limit — far beyond any fusion, because the
energy is drawn from the gravitational well rather than from binding-energy
differences. It is the most efficient steady extraction short of
annihilation, and its deficiency is still 57.7% at best, needing 2.36 times
more extraction to pass.

**4. The delivered layer multiplies the deficiency again.** Everything above
counts capturable heat or radiation. Converting heat to electricity costs
another factor: a standard nuclear plant turns about 33% of fission heat
into electricity
([heat recovery from nuclear power plants](https://www.sciencedirect.com/science/article/abs/pii/S0142061512001792)),
so fission delivered as electricity has $\eta=0.0304\%$ and
$\delta=99.970\%$. The same multiplication would apply to any thermal
annihilation plant, which is why the single success above is stated at the
capture layer, not the delivery layer.

**5. What passing would require.** A method passes at $\delta_{\max}=0.065\%$
only if (a) essentially no rest mass survives in its products, (b) essentially
no energy leaves in neutrinos or other uncapturable carriers, and (c) capture
losses stay under 0.065% of $mc^2$. Condition (a) excludes every chemical and
nuclear rearrangement by the iron-peak bound. Condition (b) excludes
proton–antiproton annihilation. What remains is lepton annihilation with
near-perfect gamma capture — or a process not in the present archive. That
is the concrete, losable content of the map: **produce any conversion method
whose measured usable $\eta$ reaches 99.935% of reactant rest energy, and
this classification falls.**

## Reproducing the measurement

`calculate.py` recomputes every row from the declared inputs, writes
`data.csv`, and draws `graph.png` (usable fraction on a log scale, because
$\delta$ itself saturates near 100% for every chemical and nuclear row and
stops discriminating; $\eta$ is where the methods separate). Changing any
input energy or mass and re-running moves that row and only that row; the
0.065% line does not move.

Try it, check the inputs against the sources, discuss it with scientists,
researchers, or trusted sources, and return with what survives. A method
that beats the line, or an error in a named row, is a result either way.

## Reservations, last

These reservations are the experiment's memory, recorded after the result
and not scattered through it. The denominator choice — total reactant rest
energy — is the declared $\pi$ of this session; measuring against fuel mass
alone, or against the mass defect alone, would give different $\delta$
values for the same physics, and those are different experiments, not
corrections to this one. The proton–antiproton usable share is a range
(43–53.7%) because published accountings differ in pion multiplicities; the
verdict is the same at both ends. Accretion rows are theoretical radiative
efficiencies assuming the radiation is captured, and the iron-peak row is a
bound, not a process; both are labelled as such and neither is counted as a
measured plant. The one success assumes complete gamma capture, which no
existing device achieves, so it is a success of the reaction at the capture
layer, not of a delivered-energy system. Antimatter production cost — the
energy spent making and storing the antimatter — is outside this session's
denominator; including it would be a different, harder experiment. The
equation is neither claimed 100% right nor shown 100% wrong by this map:
at the fixed line of 0.065% it separated the archive into one conditional
success and a failure register whose distances are now measured numbers
instead of impressions. Try first; where a row is wrong, keep the row and
name the flawed line.
