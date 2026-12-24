# Division by zero — the experiment: why it cannot work inside the declared laws

*Date: 2026-12-24. Status: declaration frozen
before the first run. Every number below is produced by `run_experiment.py`.*

---

## 1. Declaration (written before any result, then frozen)

Reservation, first and in both directions: whatever this session finds
holds only inside the laws declared below. A system that drops one of
those laws is the separate companion session (building a system that
allows division by zero); it neither refutes this session nor is
refuted by it. Conversely, a failure here does not forbid such a
system — it only names the law that system must give up.

- **Question (γ, goal):** Inside a system that keeps all four laws
  below, can a quotient a/0 exist as one definite value — tested
  separately for a nonzero numerator and for a zero numerator?
- **Inclination (μ):** Toward proving impossibility, while accepting
  any counterexample that keeps all four laws. The search leans to
  completion of the proof, not to confirmation of a preferred answer.
- **Archive (A):** The four laws, fixed for the whole session:
  (L1) 0 times x equals 0 for every x;
  (L2) division is the inverse of multiplication: a/0 = x means
  0 times x equals a;
  (L3) a quotient, when it exists, is unique: one definite value;
  (L4) 0 is not equal to 1 (the system does not collapse).
  Numerator cases: a in {-2, -1, 1, 2, 5} for the nonzero family,
  and a = 0 for the zero family. The candidate x is symbolic: the
  proof must cover every x, not a searched sample.
- **Reference / denominator (π):** Two case families, kept separate,
  never pooled: family N (a nonzero, divisor 0) and family Z
  (a = 0, divisor 0). Every ratio is reported per family.
- **Factor that moves:** Exactly one — the numerator class:
  nonzero (family N) versus zero (family Z).
- **Factors held fixed:** The divisor (0), laws L1–L4, the meaning
  of division (L2), and the uniqueness demand (L3).
- **Test shape:** Exactness gate. A proposed quotient passes only if
  it satisfies L2 by substitution and L3 by uniqueness, with L1 and
  L4 intact. No sampling, no seeds, no budget: the argument is
  symbolic and must cover all x at once.
- **Sign convention:** δ for a family = (required conditions failed)
  divided by (required conditions), where the required conditions
  are existence of a value satisfying L2, and uniqueness of that
  value under L3. δ = 0 means the quotient works; any positive δ
  means it does not.
- **Line type:** Exactness gate.
- **δmax:** 0. No shortfall is permitted: a quotient that almost
  works is not a quotient.
- **Verification (V):** Independent of the proof route: substitute
  the claimed quotient back into 0 times x and check it returns a;
  for uniqueness, exhibit or rule out a second distinct candidate;
  for collapse, check whether accepting the quotient forces 0 = 1
  against L4. V can reject a case that appears to pass δ.
- **Confirmation (κ):** The human is the door: approving this
  declaration before it is frozen, and after the run he tries the
  result himself — a counterexample keeping L1–L4, or a named flawed
  line in the proof. No result is presented as passed without that
  trial being invited.
- **Control:** Two controls, both able to fail. Deliberate error:
  the claim 1/0 = 0 is planted in the data and V must catch it
  (0 times 0 is 0, not 1). Easy cases that must pass: 6/3 = 2 and
  0/5 = 0, verified by substitution; if either fails, the
  instrument is broken, not the mathematics.
- **Prediction:** [known before the run] Family N: no x satisfies
  0 times x = a for nonzero a, so existence fails and δ = 1/2.
  Family Z: every x satisfies 0 times x = 0, so existence holds
  and uniqueness fails, δ = 1/2. The two families fail for opposite
  reasons: no solution versus all solutions. This is standard
  mathematics, declared known in advance; the session's open value
  is naming exactly which law each family breaks and what a
  companion system must surrender, not discovering the outcome.
- **Losing condition:** The position loses if either (i) an x is
  exhibited for some nonzero a with 0 times x = a while L1–L4 all
  stand, or (ii) 0/0 is shown to have exactly one value while
  L1–L4 all stand, or (iii) either control behaves wrongly — the
  planted error passes V, or an easy case fails. Undecided zone:
  a construction that keeps L1–L4 in words but redefines "times",
  "equals", or "unique" is not a win for either side; it is handed
  to the companion session as a law change.

---

## 2. Result: the map of entry points

All numbers from `run_experiment.py` (output in `RESULTS.json`);
declaration frozen before the run, `--check` OK.

| Line (δmax) | Passing | What entered at this line |
|---:|---:|---|
| 0 | 0/2 families | — nothing passes the exactness gate |
| 1/2 | 2/2 families | family N and family Z both enter here, for opposite reasons |
| 1 | 2/2 families | no family is this deficient; each keeps one of its two conditions |

**Family N — nonzero numerator (a in {-2, -1, 1, 2, 5}), divisor 0.**
L2 demands 0*x = a. L1 reduces 0*x to 0 for every symbolic x, so the
equation reduces to 0 = a, false for all five cases. Existence fails;
uniqueness (at most one candidate) holds vacuously. δ = 1/2.
There is no solution at all — the quotient does not exist.

**Family Z — zero numerator, divisor 0.** L2 demands 0*x = 0, and L1
makes every x satisfy it; witnesses x = 0, 1, 2, -5 all check by
substitution, and 0 and 1 are distinct by L4. Existence holds;
uniqueness fails. δ = 1/2. There are all solutions — the quotient
exists as an equation but not as one definite value.

The same δ = 1/2 therefore hides opposite failures, which is why the
declaration kept the families separate and reports the decomposition:
N fails existence, Z fails uniqueness. Moving the one declared factor
(numerator class) flips which condition fails and changes nothing else.

**Collapse check.** If 1/0 = u kept L2, then 0*u = 1; by L1, 0*u = 0;
hence 1 = 0, against L4. Forcing a value for a nonzero numerator does
not bend one law, it collapses the system: with 0 = 1 every number
equals every other, and "the quotient" stops meaning anything.

**Controls.** The planted error 1/0 = 0 was caught by V (0*0 = 0, not
1). The easy cases 6/3 = 2 and 0/5 = 0 passed substitution. Controls
valid; the instrument is not broken.

**Prediction and losing condition.** The prediction, declared
[known before the run], held exactly. The losing condition did not
occur: no x for a nonzero a, no unique value for 0/0, controls
behaved. κ remains open by design: the result is presented with the
invitation for the reader to try a counterexample keeping L1–L4 or name a
flawed line.

---

## 3. Groups

| Group | Meaning | Cases |
|---|---|---|
| **A — use** | passed every lens | 6/3 = 2 and 0/5 = 0 (nonzero divisor; division as inverse of multiplication, verified by substitution) |
| **B — test in reality first** | passed under a stated condition | any system that allows a/0, on condition it names the law it surrenders: L1 (0*x no longer always 0), L2 (division no longer the inverse of multiplication), L3 (no unique value), or L4 (collapse accepted). That is the companion session's work |
| **C — avoid** | claimed at least once, but wrong | 1/0 = 0 (planted; caught by V); "a/0 is infinity" and "0/0 = 1" as definite values inside L1–L4 — neither survives substitution plus uniqueness |
| **E — boundary** | honest failure; marks the map | family N (no solution) and family Z (all solutions), δ = 1/2 each, opposite reasons |
| **Edge** | where the unknown is decided | constructions that keep L1–L4 in words while redefining "times", "equals", or "unique" — declared undecided here, handed to the companion session as a law change |

---

## 4. The factor that moved

| Factor moved | Verdicts flipped | Reading |
|---|---:|---|
| Numerator class: nonzero → zero | 0/2 families change gate verdict; 2/2 change which condition fails | Both families stay outside δmax = 0 at δ = 1/2, but the failure flips from existence to uniqueness. The factor does not rescue the quotient; it chooses the manner of its failure |

Compared with the prediction in section 1: exact match, including the
opposite-reasons decomposition. Losing condition: did not occur.

---

## 5. New, fixed, still open

- **New:** the two failures separated and measured on one declared
  scale — a/0 (nonzero a) and 0/0 both sit at δ = 1/2, one for having
  no solution, the other for having all of them; and the price list
  for the companion session: exactly which of L1–L4 a system that
  allows division by zero must surrender, family by family.
- **Fixed:** the loose phrase "division by zero is undefined" split
  into its two different meanings, which are usually merged.
- **Still open:** κ — the reader's own trial of the result; and the
  companion session, building the system that pays one of the prices
  named above.

---

## 6. Reservations, last

This is standard mathematics, declared known before the run; the
session discovered no new theorem. Its value is the declared frame:
laws named in advance, families kept separate, one factor moved,
controls that could fail, and a losing condition stated before the
result. The proof covers every x only through L1 (0*x = 0); a system
that rejects L1 is outside this session by declaration, not refuted
by it. δ = 1/2 for both families is a count of failed required
conditions (1 of 2), not a measure of "how undefined" each quotient
is in any deeper sense. Uniqueness was read as "at most one
candidate", with existence counted separately; under the other
reading ("exactly one") family N would fail both conditions and its
δ would be 1 — the gate verdict at δmax = 0 is the same either way,
and the decomposition above names the reading used. The script
verifies the symbolic reduction and the concrete witnesses and
controls; it does not machine-check the prose proof line by line.

*The thesis awaits the world's acceptance.*
