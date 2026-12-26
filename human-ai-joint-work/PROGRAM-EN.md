# A Research Program on Organizing Joint Human–AI Work

*Founding document, version 1. Written to be edited. Nothing in this program
has been run yet; the first experiment is declared, not executed.*

---

## 1. The central question

How should work be divided between a human and an artificial intelligence so
that each does what the other cannot, and the deficiency of the joint system
is **declared and measured, not hidden**?

Most human–AI arrangements today hide their deficiency. The human cannot see
where the machine guessed; the machine cannot see where the human's goal was
ambiguous; neither side states in advance what would count as failure. The
result is work that looks complete and cannot be checked.

This program takes the opposite position: a joint system is well organized
exactly when its deficiency is named before the work begins, bounded by a
permitted limit fixed in advance, and measured afterward against a reference
neither side controls alone. The organizing instrument is the deficiency
equation:

**G = (μ, γ, A, δmax, π)**

- **γ — goal:** what the work is for, stated by the human, in the human's words.
- **μ — inclination:** the direction the work leans, including what it leans
  away from.
- **A — archive:** what the system may draw on, and what it must not invent.
- **δmax — permitted deficiency:** the largest shortfall allowed, fixed
  externally *before* measurement, as a fraction in [0, 1].
- **π — reference:** what the result is checked against.
- **κ — confirmation:** who or what tries the result in reality and accepts
  or rejects it. A result nobody can try has not crossed the door.

The equation is not the subject of this program. It is the eye the program
looks through. The subject is the organization of the work itself.

## 2. The four axes

### Axis 1 — Division of roles

The human owns the goal, the inclination, and the final judgment. The machine
owns execution, memory, and verification. Neither side borrows the other's
part silently.

- The human states γ in short, direct language. A short message is not
  automatically a command: it may be a probe, a reaction, a correction, or a
  task. Classifying it correctly is the machine's first duty, because
  converting every share into production steals the human's thinking.
- The machine executes with the strongest feasible method, returns complete
  packages rather than fragments, and never presents a result as passed
  without confirmation.
- The human's correction governs. It is not absorbed, averaged, or quietly
  reinterpreted; when the human and the machine disagree, the disagreement is
  recorded and the evidence decides.

Losable claim of this axis: work organized with this division produces fewer
silent errors than work where either side does everything. If a measured
comparison shows otherwise, the division is wrong and must change.

### Axis 2 — Decision gates

The machine acts alone inside declared bounds and stops at gates outside them.
Gates are named in advance, in the human's language, as choices:

- **أ / ب / ج gates:** at a real fork, the machine returns one short decision
  with named options, having done all preparation that does not need the
  human. It does not ask permission for reversible internal work, and it does
  not proceed past a gate on silence. Silence is not approval.
- **Hard gates, always:** freezing a declaration, the first run of an
  experiment, any commit or publication, any spending, any deletion, any
  message sent in the human's name.
- **No gate, ever:** reading, checking, preparing, verifying, and reporting
  what was found — including bad news, immediately, in the primary channel.

The gate system is itself measurable: count the gates that were needed, the
gates that were missed, and the work that waited unnecessarily. A program
that cannot count its own gates cannot claim to organize anything.

### Axis 3 — Declared loss

Every experiment in this program is declared before it is run:

1. The declaration states γ, μ, A, π, the one factor that moves, the factors
   held fixed, δmax, the verification, the control that must be able to
   fail, a labelled prediction, and the losing condition.
2. The declaration is frozen — hashed — before the first run. No parameter
   moves after a result is seen.
3. The result is published at the same size whether it wins or loses. A loss
   is written as the session's result, not repaired by changing a parameter.
4. Every deficiency table shows `censored_fraction` beside δ, because δ = 1
   can mean two opposite things.
5. Reservations come last, in their own file, symmetric: the work is neither
   declared wholly wrong nor claimed wholly right there. Try first.

Declared loss is what separates a joint system that learns from one that
merely agrees. A machine that cannot lose in public will eventually lie in
private, by omission.

### Axis 4 — Knowledge transfer between receivers

Joint work that cannot move to another receiver is a private habit, not
knowledge. This axis studies what must be packaged so that a second human, or
a second model, can continue the work without the first pair in the room:

- The archive carries its own receipts: declarations, hashes, manifests,
  results, and the record of what was lost and why. The human is never made
  to record metadata by hand; the files carry it.
- Transfer is tested, not assumed: a fresh receiver attempts the work from
  the package alone, and the deficiency of that attempt is the measurement.
- Acceptance is per claim, not per package. The verified part enters the
  archive of correct knowledge; the rest stays in research, with its
  rejection record kept as true history.

## 3. Material already in hand

This program does not start from zero. It starts from months of joint work
that already followed these rules before they were written as a program:

- **Session records:** dated, hashed records of joint sessions, including
  corrections in both directions — the machine corrected by the human, and
  the human corrected by verification, each recorded plainly.
- **Lost-and-published experiments:** sessions whose declared losing
  conditions occurred and were published as results — a deadline rule that
  lost on the Moon, a door-dominance position that lost to archive growth, a
  cipher crossing that needed one pair more than bit-counting predicted, a
  control arm that stayed dead and thereby proved the instrument could tell
  a cipher from a broken one.
- **Gate rules in daily use:** أ/ب/ج decisions, approval before freezing,
  first run, commit, and publication; stage reports returning to one primary
  channel; unanswered offers left resting, never treated as approval.
- **The deficiency equation as instrument:** G = (μ, γ, A, δmax, π) with κ
  confirmation, already used across domains — factoring, knapsack, ciphers,
  black holes, the speed of light, paper review, exposure inventory.
- **A public procedure:** PROCEDURE.md, written after the first outside hand
  ran the instrument on an unused family without asking anything, and its
  friction became documentation. That outside run is this program's first
  data point on Axis 4: the package transferred, the prediction lost, and
  the loss taught more than praise would have.

## 4. The first experiment

**Question:** On the same task, which organization produces the least
deficiency — a human alone, an AI alone, or the joint system with declared
gates?

**Design.** One task family with an exact reference π: for example, auditing
a set of claims against a fixed archive, where each claim is decidable and
the true verdicts are known by construction. Three arms, same tasks, same
archive, same δmax fixed before any arm runs:

- **Arm H:** human alone, no machine assistance, time recorded.
- **Arm M:** machine alone, one pass, no human gates.
- **Arm J:** joint — human states γ, machine prepares and executes, gates
  أ/ب/ج at declared forks, human gives final judgment, confirmation κ by a
  checker neither side controls.

**Measurements.** δ per arm (fraction of verdicts wrong or undecided beyond
δmax), `censored_fraction` beside it, time, number of gates used in Arm J,
and number of silent errors — errors the arm itself did not flag.

**Control.** A planted false claim the archive refutes. Any arm that accepts
it has failed its control, whatever its δ says.

**Prediction, labelled [open].** Arm J has the lowest δ and the fewest
silent errors; Arm M is fastest and has the most silent errors; Arm H is
slowest with δ between the two.

**Losing condition.** If Arm J does not beat both single arms on δ, or if it
produces silent errors at the same rate as Arm M, the program's central
claim loses in this form and the organization — not the measurement — must
change.

The full declaration is in `EXPERIMENT-1-DECLARATION.md`, ready to freeze,
awaiting the human's approval before any run.

## 5. Stages of the program

1. **Founding (this document).** Axes, material, first experiment declared.
2. **First measurement.** Run Experiment 1 under its frozen declaration;
   publish the result at full size, win or lose.
3. **Gate study.** Instrument the gate system itself across ordinary joint
   work: gates needed, missed, and unnecessary, with δ of the work they
   guarded.
4. **Transfer study.** Hand a complete package to a fresh receiver — another
   human, another model — and measure what survives the move.
5. **The working system.** Package the organization as a system others can
   run: the procedure, the skill, the training data of failure-and-repair
   trajectories, and adapters for known model families. A LoRA does not mount
   on every model; what transfers is the method, the data, and the skill,
   with an adapter trained per family and size. Whoever runs it on a stronger
   model — 70B or more — should get better results, faster, from the same
   organization.
6. **Outside speech.** The program succeeds when the words are no longer
   ours: when researchers and people in other fields run the system on their
   own problems and report what it did, including where it lost.

## 6. What success and failure look like

**Success** is not acceptance of a claim. It is use: a stranger organizes
joint work this way, on a problem we never saw, and the deficiency they
measure is smaller than the deficiency they measured before — and they can
show the declaration that proves the comparison was fair.

**Failure** is specific and publishable: the joint arm does not beat the
single arms; the gates cost more than they save; the package does not
transfer; the system works only in our hands. Any of these, measured
honestly, is a result. The program fails only if it stops declaring.

## 7. Relation to the model and LoRA publication plan

This program is the research frame for publishing the modified model and its
adapters. The offer to the world is not an argument; it is a working system
that operates by declared deficiency across many fields. People will come
for the tool and stay for the ideas, because the tool's losses are published
beside its wins and its gates respect the human on the other side. The
stronger the model underneath, the faster and more accurate the same
organization becomes — the system grows with people's tools, not against
them.

---

My deficiency is that I cannot try this for you, so try it yourself.
