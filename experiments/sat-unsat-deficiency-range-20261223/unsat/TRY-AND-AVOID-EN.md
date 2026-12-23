# Try these methods / We do not recommend these methods

Session: UNSAT across the deficiency range 0 to 1 (2026-12-23). Every
number below comes from `run_session.py`; denominators are stated beside
each count. Failed cases here are methods to avoid, not problems.

## Try these methods

- **Freeze the declaration before the run.** Goal γ, inclination μ,
  archive A, denominator π, the δmax grid, verification V, controls,
  predictions marked [open] or [known before the run], and a losing
  condition for each open prediction — written first, frozen with
  `freeze_declaration.py`, checked with `--check` after.
- **Sweep the whole line, not one line.** The same 400 verified UNSAT
  cases (100 per stratum) read at all 101 δmax lines from 0.00 to 1.00
  showed entry complete by δmax = 0.07 and 93 identical lines above it.
  One line would have hidden where discrimination ends.
- **Verify first, then read δ.** DPLL decided UNSAT independently on
  400 of 400 cases and the witness was checked clause by clause before
  any δ verdict was accepted.
- **Plant the wrong claim in the data and run V on it.** 100 planted-SAT
  cases claimed UNSAT: V rejected 100 of 100. 100 witnesses claimed
  satisfying: the checker rejected 100 of 100. A control that cannot
  fail proves nothing.
- **Plant a known answer.** 20 disjoint-triple cases with kmin = 6 and
  δ = 0.125 by construction; the exact reference returned kmin = 6 on
  20 of 20, and a second exhaustive recount agreed on 20 of 20 audited
  cases.
- **Keep denominators separate and labelled.** 100 cases per stratum in
  every verdict, discarded SAT attempts counted with attempts as their
  own denominator (166 of 266 at r = 4.3), axes and legends carrying the
  denominator in `chart.png` / `chart.svg`.
- **Mark the known as known.** The δ ceiling 0.125 and monotonicity were
  arithmetic before the run; they are reported as known, never as
  evidence. Only the three open predictions were measured as evidence.
- **Rerun a lone copy in a temporary folder** and compare byte for byte;
  this package's script reproduced all six output files identically.

## We do not recommend these methods

- **Reading the δ line without V.** The planted wrong claims passed the
  δ line 100 of 100 at every δmax from 0 to 1 — at the exactness gate
  δmax = 0 they passed while every true UNSAT case failed (0 of 100 per
  stratum). A tight line alone ranks the wrong key above the true case.
- **Loosening the line to admit more.** From δmax = 0.07 to 1.00, zero
  of 400 verified cases changed verdict. A wider line past the entry
  band is admission without discrimination; it adds acceptance, not
  knowledge.
- **Reporting a grid cliff as a case property.** The r = 4.3 stratum
  jumped from 0 of 100 at δmax = 0.01 to 100 of 100 at 0.02 because
  every case has exact δ = 1/86 = 0.0116 between the grid lines. Name
  denominator quantisation when you see a cliff.
- **Pooling strata into one rate.** The strata enter at different lines
  (all-pass at 0.02, 0.03, 0.05, 0.07 by stratum); a pooled fraction
  would hide exactly the structure the sweep exists to show.
- **Calling a wide win a sharp test.** P1 predicted at least 80 of 100
  at δmax = 0.05 and got 100 of 100 because the cases sit at δ = 0.0116.
  Record when the line was far from the cases instead of celebrating.
- **Claiming optimality from the verifier.** DPLL proved UNSAT; it did
  not prove kmin minimal. Optimality rested on the exhaustive reference
  plus the known-δ control and recount audit. Say which route carries
  which claim.
- **Extending small-n exactness to large n.** n = 20 with exhaustive
  reference and DPLL node counts at most 37 says nothing measured about
  sizes where UNSAT is hard.

This package's own deficiency is plain: 400 small cases, one denominator,
no human confirmation yet — so try it yourself, rerun `run_session.py`,
move the line or the denominator, and return what you find.
