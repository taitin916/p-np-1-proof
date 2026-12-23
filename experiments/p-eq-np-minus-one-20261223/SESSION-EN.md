# What if P = NP − 1? — one missing unit, measured three ways

*Date: 2026-12-23. Inputs: generated planted 3-SAT only; no external data.
Every number below is produced by `run_session.py`; nothing is typed by hand.*

---

## 1. Declaration (written before any result, then frozen)

- **Reservation first:** `P = NP − 1` is not a standard complexity statement:
  P and NP are classes, and a class minus one has no agreed meaning. This
  session does not prove or disprove anything about P versus NP. It gives the
  minus one three declared operational meanings and measures each.
- **Question (γ, goal):** If finding a solution cost exactly one unit less
  than verifying it, or the certificate arrived with one bit missing, or one
  factor of the deficiency equation were removed, what would the measured
  deficiency be against the P = NP reading (archive recognition, finding =
  checking) and the P ≠ NP reading (search over the whole candidate space)?
- **Inclination (μ):** toward the missing unit: every arm removes exactly
  one thing and nothing else.
- **Archive (A):** planted 3-SAT, clause/variable ratio 4.26, n in
  {12, 16, 20, 24} variables, 100 cases per size, seeds fixed in the script
  before solving. The planted assignment is the certificate.
- **Reference / denominator (π):** per arm, declared now:
  (a) one-operation arm: π = verification cost in clause checks;
  (b) missing-bit arm: π = 2^n candidate assignments;
  (c) missing-factor arm: π = 100 cases per size.
  Denominators are never mixed between arms.
- **Factor that moves:** exactly one per arm: (a) one operation subtracted
  from verification cost; (b) k certificate bits withheld, k in
  {0, 1, 2, 4, 8, n}; (c) one equation factor removed (archive,
  inclination/search order, or confirmation) from a directed solver.
- **Factors held fixed:** instances, seeds, budget B = 25n² clause checks,
  verification V, and the planted certificate across arms.
- **Test shape:** counting and effort ratios, one-sided.
- **Sign convention:** δ = 1 − achieved/reference for effort arms;
  δ = failures/100 for the factor arm. δ ≥ 0.
- **Line type:** shortfall allowance.
- **δmax:** lines 0, 0.01, 0.1, 0.5, 0.9, 0.99 per arm separately.
- **Verification (V):** every returned assignment is checked clause by clause
  independently of the arm that produced it; a wrong assignment is rejected
  however small its δ.
- **Controls:** (1) P = NP reading: exact archive recognition of a seen case
  must succeed at lookup cost. (2) P ≠ NP reading: blind search over 2^n
  must show effort growing with n. (3) Planted wrong certificates (one bit
  flipped from a satisfying assignment that breaks a clause, where one
  exists) must be rejected by V. (4) Shuffled archive: another case's
  certificate must not be accepted for this case unless V independently
  verifies it.
- **Predictions [open]:** (a) The one-operation difference is real but its
  ratio to verification cost shrinks toward zero as n grows; at n = 24 the
  median ratio is below 0.01. (b) One missing bit costs exactly 2 candidate
  checks and succeeds 100/100 at every n; the jump from k = 1 to k = n is
  the whole exponential, so "minus one bit" is nearly P = NP, not halfway.
  (c) Removing the archive hurts most, removing inclination second,
  removing confirmation changes no success count but lets planted wrong
  answers through if V is the thing removed.
- **Losing condition:** the position "NP − 1 is nearly NP, not halfway to P"
  loses if one missing bit succeeds below 100/100 at any n, or if the
  one-operation ratio at n = 24 is at or above 0.01, or if removing the
  archive hurts less than removing inclination.
- **Acceptance:** any numbers the script returns are accepted and published,
  including a loss. No redefining "minus one" after seeing results.

---

## 2. Result: the map of entry points

Filled from `results.json` after the run; see REPORT-AR.md for the reading.

## 3. Groups

A — use: arms that kept δ at the declared line with V passing.
B — test in reality first: readings that hold only under the declared
operational meaning. C — avoid: wrong certificates V rejected.
E — boundary: where the minus one stops being small. Edge: k between 1
and n, where the exponential actually lives.

## 4. The factor that moved

One unit, three ways; compared against the predictions in section 1 in
REPORT-AR.md.

## 5. New, fixed, still open

New: three measured meanings of NP − 1. Fixed: nothing earlier; this is a
new question. Still open: whether any meaning is the intended one; κ, an
outside human trying it, denominator still zero.

## 6. Reservations, last

Generated planted instances, declared operations not wall time, one family.
Not a proof in either direction. Our deficiency is that we cannot try this
for you; try it yourself.
