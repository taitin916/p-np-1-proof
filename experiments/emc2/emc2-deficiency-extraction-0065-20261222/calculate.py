#!/usr/bin/env python3
"""E=mc^2 extraction-deficiency calculations.

Declared before results: delta_max = 0.065% = 0.00065.
eta = E_usable / (m_reactants c^2); delta = 1 - eta.
Success iff delta <= delta_max, i.e. eta >= 99.935%.
Usable = non-neutrino energy in a form capturable as heat/radiation,
before any turbine/electrical conversion, unless a row says otherwise.
"""
import csv, math
from pathlib import Path

U_MEV = 931.49410242          # 1 u c^2 in MeV (CODATA via PDG)
C = 299_792_458               # m/s, exact
DELTA_MAX = 0.00065           # 0.065%, fixed for this session

# name, reactant rest energy (MeV), usable energy (MeV), basis
rows = [
    ("Electron-positron annihilation, ideal complete gamma capture",
     2*0.51099895, 2*0.51099895, "2 x 0.511 MeV photons; capture assumed complete"),
    ("Proton-antiproton annihilation, non-neutrino share (upper estimate)",
     2*938.27208816, 2*938.27208816*1010/1880, "NASA-slide accounting: ~1010 of ~1880 MeV not lost to neutrinos"),
    ("Proton-antiproton annihilation, gamma share (lower estimate)",
     2*938.27208816, 2*938.27208816*0.43, "gamma rays ~43% of released energy"),
    ("Extremal Kerr black-hole accretion, radiated (theoretical)",
     100.0, 100*(1-1/math.sqrt(3)), "eta = 1 - 1/sqrt(3)"),
    ("Schwarzschild black-hole accretion, radiated (theoretical)",
     100.0, 100*(1-math.sqrt(8/9)), "eta = 1 - sqrt(8/9)"),
    ("Iron-peak binding ceiling per free nucleon (bound, not a process)",
     938.9, 8.795, "Ni-62 binding 8.795 MeV/nucleon over ~938.9 MeV/nucleon rest energy"),
    ("Proton-proton chain, heat after pp-I neutrino loss",
     4*1.007825*U_MEV, 26.732*0.978, "26.732 MeV total, 2.2% lost to neutrinos (pp-I)"),
    ("Deuterium-tritium fusion",
     (2.014102+3.016049)*U_MEV, 17.6, "D+T -> He-4 + n, Q = 17.6 MeV"),
    ("Deuterium-deuterium fusion, branch average",
     2*2.014102*U_MEV, 3.65, "branches 3.27 and 4.03 MeV, average ~3.65 MeV"),
    ("Uranium-235 fission, heat in reactor",
     (235.043928+1.008665)*U_MEV, 202.5, "202.5 MeV heat; another 8.8 MeV escapes as antineutrinos"),
    ("Uranium-235 fission, electricity at 33% thermal efficiency",
     (235.043928+1.008665)*U_MEV, 202.5*0.33, "delivered-electricity layer, shown separately"),
    ("Methane combustion CH4 + 2O2",
     None, None, "890.8 kJ/mol over reactant mass 80.043 g/mol"),
]

out = []
for name, denom, usable, basis in rows:
    if denom is None:  # methane, SI route
        eta = 890_800 / (0.080043 * C**2)
        denom_s, usable_s = "0.080043 kg/mol x c^2", "890.8 kJ/mol"
    else:
        eta = usable/denom
        denom_s, usable_s = f"{denom:.4f}", f"{usable:.4f}"
    delta = 1-eta
    out.append(dict(method=name, reactant_rest_energy_MeV=denom_s,
                    usable_energy_MeV=usable_s, eta_percent=eta*100,
                    delta_percent=delta*100,
                    verdict="SUCCESS" if delta <= DELTA_MAX else "FAILURE",
                    basis=basis))
    print(f"{name:70s} eta={eta*100:.8g}%  delta={delta*100:.8g}%  "
          f"{'SUCCESS' if delta <= DELTA_MAX else 'FAILURE'}")

here = Path(__file__).parent
with open(here/"data.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)

# Graph: extracted fraction on a log scale (deficiency itself is ~100% for
# every nuclear/chemical row, so eta is the discriminating quantity).
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plot = [r for r in out if "electricity" not in r["method"] and "lower estimate" not in r["method"]]
labels = [r["method"].split(",")[0] for r in plot][::-1]
etas = [r["eta_percent"] for r in plot][::-1]
fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(labels, etas, color=["#2e7d32" if e >= 99.935 else "#b0bec5" for e in etas])
ax.set_xscale("log"); ax.set_xlim(1e-9, 300)
ax.axvline(99.935, color="#c62828", linestyle="--", label="required eta = 99.935% (delta_max = 0.065%)")
ax.set_xlabel("usable extracted energy / mc^2  (%)  — log scale")
ax.set_title("E = mc^2 extraction deficiency at delta_max = 0.065%")
ax.legend(loc="lower right"); fig.tight_layout()
fig.savefig(here/"graph.png", dpi=160)
print("wrote data.csv and graph.png")
