#!/usr/bin/env python3
"""E=mc2 measurement-deficiency session. delta_max fixed before results: 6.767%."""
import csv, json, math, pathlib
OUT = pathlib.Path(__file__).parent
DELTA_MAX = 0.06767          # 6.767%, declared in the session instruction, before any result below
U_MEV = 931.49410372         # CODATA 2022: 1 u c^2 in MeV, unc. 0.00000029 MeV
E_HIST = 17.2                # MeV, Cockcroft-Walton quoted total release (Nobel lecture account)

# Modern atomic masses (NIST / AME2020), electrons balance: Li(3e)+H(1e) -> 2 He(4e)
m_Li7, u_Li7 = 7.0160034366, 4.5e-9
m_H1,  u_H1  = 1.00782503223, 9e-11
m_He4, u_He4 = 4.00260325413, 6e-11
dm_modern = m_Li7 + m_H1 - 2*m_He4
u_dm_modern = math.sqrt(u_Li7**2 + u_H1**2 + (2*u_He4)**2)

rows = []
def add(case, archive_tool, dm_u, e_meas, note):
    e_pred = dm_u * U_MEV
    signed = (e_pred - e_meas) / e_meas          # signed residual, fraction
    rows.append(dict(case=case, archive_or_tool=archive_tool, delta_m_u=dm_u,
                     E_pred_MeV=e_pred, E_meas_MeV=e_meas,
                     signed_residual_pct=signed*100, delta_pct=abs(signed)*100,
                     delta_max_pct=DELTA_MAX*100,
                     verdict="PASS" if abs(signed) <= DELTA_MAX else "FAIL",
                     kappa_implied=e_meas/e_pred, note=note))

# Same reaction, same goal/inclination, same historical energy; only the mass archive varies.
add("A1-1932-archive", "1932 mass table (dm=0.0154 u)", 0.0154, E_HIST,
    "Mass archive of the day; energy tool frozen at quoted 17.2 MeV")
add("A2-Bainbridge-archive", "Bainbridge revised Li-7 (dm=0.0180 u)", 0.0180, E_HIST,
    "One archive entry remeasured; everything else frozen")
add("A3-modern-archive", "AME2020/NIST atomic masses + CODATA 2022", dm_modern, E_HIST,
    "Modern mass archive; historical energy still frozen, so residual now indicts the old energy tool")
# Deliberate archive-bookkeeping error: nuclear alpha masses against atomic reactants (electrons unbalanced)
m_alpha = 4.001506179127
add("A4-mismatched-archive", "DELIBERATE ERROR: atomic reactants - nuclear alphas",
    m_Li7 + m_H1 - 2*m_alpha, E_HIST,
    "Electron bookkeeping broken on purpose: manufactures a fake missing coefficient")

# Independent modern tool family: Rainville et al. 2005, 1 - dm c^2/E (fraction)
for case, val, unc in [("B1-Rainville-S", 2.1e-7, 5.2e-7),
                       ("B2-Rainville-Si", -9.7e-7, 8.0e-7),
                       ("B3-Rainville-combined", -1.4e-7, 4.4e-7)]:
    rows.append(dict(case=case, archive_or_tool="Penning-trap masses + crystal-diffraction gamma (2005)",
                     delta_m_u="", E_pred_MeV="", E_meas_MeV="",
                     signed_residual_pct=-val*100, delta_pct=abs(val)*100,
                     delta_max_pct=DELTA_MAX*100,
                     verdict="PASS" if abs(val) <= DELTA_MAX else "FAIL",
                     kappa_implied=1/(1-val),
                     note=f"published 1-dmc2/E = ({val*1e7:+.1f} +/- {unc*1e7:.1f})e-7; "
                          f"|residual|+1sigma = {(abs(val)+unc)*100:.6f}%"))

with open(OUT/"results.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

summary = {
  "delta_max_pct": DELTA_MAX*100,
  "kappa_excluded_outside": [1-DELTA_MAX, 1+DELTA_MAX],
  "modern_delta_m_u": dm_modern,
  "modern_delta_m_uncertainty_u": u_dm_modern,
  "modern_mass_archive_relative_uncertainty_pct": u_dm_modern/dm_modern*100,
  "modern_Q_MeV": dm_modern*U_MEV,
  "historical_E_rounding_floor_pct": 0.05/E_HIST*100,
  "rainville_combined_abs_plus_1sigma_pct": (1.4e-7+4.4e-7)*100,
  "delta_max_over_rainville_bound": DELTA_MAX/(1.4e-7+4.4e-7),
  "rows": rows,
}
(OUT/"results.json").write_text(json.dumps(summary, indent=2))
for r in rows:
    print(f"{r['case']:26s} signed={r['signed_residual_pct']:+12.6f}%  delta={r['delta_pct']:.6f}%  "
          f"kappa={r['kappa_implied']:.8f}  {r['verdict']}  (delta_max=6.767%)")
print(f"\nmodern dm = {dm_modern:.12f} +/- {u_dm_modern:.2e} u "
      f"({u_dm_modern/dm_modern*100:.6f}%); Q = {dm_modern*U_MEV:.6f} MeV")
print(f"kappa outside [{1-DELTA_MAX}, {1+DELTA_MAX}] would fail; "
      f"Rainville bound is {DELTA_MAX/(5.8e-7):,.0f}x tighter than delta_max")
