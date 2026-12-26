# Experiment 1 — Declaration (ready to freeze, NOT frozen, NOT run)

*Status: unfrozen draft awaiting the human's approval. No run may start before the
declaration is frozen with a hash and the human approves the first run.*

Program: organizing joint human–AI work. This is the program's first
measurement: same task, three organizations, deficiency measured in all
three.

---

## Declaration

- **γ (goal):** Determine which organization of work produces the least
  deficiency on the same decidable task: human alone, AI alone, or joint
  with declared gates.
- **μ (inclination):** Toward the reading that can lose. The joint arm is
  predicted to win; if it does not, the organization changes, not the
  measurement.
- **A (archive):** One fixed archive, identical for all three arms, packaged
  inside the experiment folder. No external data during the run.
- **π (reference):** True verdicts known by construction, sealed before any
  arm runs, opened only at scoring.
- **δmax (permitted deficiency):** 0.10, fixed here, before any result.
- **κ (confirmation):** Scoring against the sealed reference by a checker
  neither arm controls; the planted false claim is the control.

## Task family

Claim audit against a fixed archive. 60 claims, each decidable from the
archive alone: supported, refuted, or not addressed. Verdicts known by
construction when the claims are generated. One planted false claim that the
archive plainly refutes is included in the 60 and marked only in the sealed
reference.

## Arms

- **Arm H — human alone.** No machine assistance. Time recorded. The human
  may flag uncertainty per claim.
- **Arm M — machine alone.** One pass, no human gates, no revision after
  seeing any other arm. The machine may flag uncertainty per claim.
- **Arm J — joint with declared gates.** Human states γ in his own words.
  Machine prepares and executes. Gates أ/ب/ج only at forks declared in
  advance: (أ) ambiguous claim wording, (ب) archive silence on a claim,
  (ج) machine–human verdict disagreement. Human gives final judgment per
  claim. Gate count recorded.

Order is fixed to prevent leakage: Arm M runs first and is sealed; Arm H
runs without seeing M; Arm J runs last, without seeing H or M verdicts.

## Measurements

Per arm: δ = wrong-or-undecided verdicts / 60; `censored_fraction` beside δ
(fraction flagged uncertain); silent errors = wrong verdicts not flagged;
time. Arm J additionally: gates used, by type.

## Prediction, labelled

- P1 [open]: δ(J) < δ(H) and δ(J) < δ(M).
- P2 [open]: silent errors: J fewest, M most.
- P3 [open]: time: M fastest, H slowest, J between.
- P4 [open]: no arm accepts the planted false claim; if one does, its
  control has failed regardless of δ.

## Losing condition

The program's central claim loses in this form if δ(J) fails to beat both
single arms, or if J's silent-error rate equals M's. A loss is published as
the result at full size. No parameter moves after a result is seen; a changed
design is a new declaration.

## Accepted in advance

Any numbers the count produces are accepted. Reservations, if any, go last
in their own file, symmetric. Try first.
