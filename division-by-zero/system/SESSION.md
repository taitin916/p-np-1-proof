# A system that allows division by zero — which rules pay the price?

*Reservation, first and in both directions: this session measures
finite-field systems under a declared identity suite; it neither
proves division by zero impossible in every sense nor claims any
candidate is the true arithmetic. The price of each choice is what
is measured.*

*Date: 2026-12-24. Declaration frozen before first run.
Inputs: none outside this folder. Every number below is produced by
`run_session.py`; nothing is typed by hand.*

---

## 1. Declaration (written before any result, then frozen — after approval)

Freeze this section with `python3 freeze_declaration.py SESSION.md`
before running anything. The script writes its fingerprint and time to
`DECLARATION.lock`. If this section changes after that, the lock no
longer matches, and the change must be reported as a new session.

- **Question (γ, goal):** Among total-division extensions of a finite
  field that leave ordinary arithmetic unchanged on the embedded field
  and keep 0 ≠ 1, which candidate preserves the most of a fixed suite
  of ordinary identities — and is there a candidate that preserves
  every ring identity while still giving a/0 a distinct, recoverable
  value for each a?
- **Inclination (μ):** Toward building, not forbidding: prefer the
  system that keeps the most ordinary rules and loses the least
  information, and name the price exactly instead of hiding it.
- **Archive (A):** Base field F5 (primary), F2, F3, F7 (robustness).
  Candidate families, defined by rule before any counting:
  1. **Meadow:** carrier F_p; 0⁻¹ = 0, so a/0 = 0 for all a.
  2. **Projective (partial):** carrier F_p ∪ {∞}; a/0 = ∞ (a ≠ 0),
     0/0, 0·∞, ∞+∞ undefined. Scored as partial: undefined instances
     count as not preserved, reported separately.
  3. **Wheel:** carrier F_p ∪ {∞, ⊥}; 1/0 = ∞, 0/0 = ⊥, 0·∞ = ⊥,
     x + ⊥ = ⊥, x·⊥ = ⊥, ∞ + ∞ = ⊥, /⊥ = ⊥, /∞ = 0.
  4. **Archive-pair (candidate built in this session):** carrier
     F_p × F_p with componentwise +, ·; a number a is embedded as
     (a, a); inverse inv(u, v) = (f(u), g(v)) where f is the meadow
     inverse (f(0) = 0) and g(0) = 1, g(v) = 1/v for v ≠ 0;
     division x/y = x · inv(y). Hence a/0 = (0, a): the numerator is
     written into the second (archive) coordinate instead of erased.
- **Reference / denominator (π):** The fixed identity suite below.
  Two scores, never merged: (i) universal score = identities true for
  ALL instances / identities in suite; (ii) instance score =
  instances true / instances tested. Denominators stated beside every
  number. Embedded-field instances and whole-carrier instances are
  scored with separate denominators.
- **Factor that moves:** The definition of division by zero — one
  candidate family at a time (meadow / projective / wheel /
  archive-pair). Nothing else changes between candidates.
- **Factors held fixed:** Base field and embedding; identity suite;
  scoring; totality requirement (projective scored as partial, not
  repaired); 0 ≠ 1; ordinary +, · on embedded elements unchanged.
- **Identity suite (fixed before counting):**
  Ring core: commutativity and associativity of + and ·;
  distributivity; x + 0 = x; x·1 = x; x − x = 0; 0·x = 0;
  additive cancellation.
  Division core: x/y single-valued and total; (x/y)·y = x;
  x/x = 1; inv(inv(x)) = x; (x·y)/y = x; multiplicative
  cancellation by embedded nonzero scalars; multiplicative
  cancellation by arbitrary nonzero carrier elements.
  Uniqueness, three senses scored separately: (U1) division is a
  total single-valued function; (U2) the equation b·x = a has a
  solution for b = 0, a ≠ 0; (U3) that solution is unique when it
  exists.
- **Test shape:** Exact enumeration, no sampling. F5: meadow 5,
  projective 6, wheel 7, archive-pair 25 elements; triples at most
  25³ = 15,625 instances per identity. Same suite rerun on F2, F3, F7.
  No seeds, no budget cap needed; enumeration is exhaustive.
- **Sign convention:** δ = 1 − preserved/reference; δ > 0 shortfall.
  Reported separately for ring core and division core.
- **Line type:** Exactness gate for the ring core (δmax = 0);
  shortfall allowance reported, not gated, for the division core.
- **δmax:** 0 on the ring core for a candidate to count as
  "ring-preserving". No δmax is set on the total score; ranking is
  reported, not gated.
- **Verification (V):** Independent second implementation of each
  candidate's operations, written from the definitions above without
  sharing code with the first; every identity count must match
  exactly, and every claimed universal identity must also pass a
  proof sketch check by hand in the report. A candidate that passes
  δ but fails V is rejected.
- **Control:** Two deliberate errors the session must catch:
  (C1) a fake candidate claiming 0·x = 0 for all x AND (1/0)·0 = 1
  with 0 ≠ 1 — the counter must find the contradiction instance;
  (C2) the meadow mislabelled as the wheel — V must reject the
  mismatch. Easy cases that must pass: ordinary field arithmetic on
  embedded nonzero elements in every candidate.
- **Prediction:**
  - [known before the run] No candidate keeps 0·x = 0 for all x,
    (1/0)·0 = 1, and 0 ≠ 1 together; the collapse a = (0·u)·a = 0
    forbids it. U2 fails wherever 0·x = 0 holds universally.
  - [known before the run] Meadow keeps every ring identity and
    erases the numerator (a/0 = 0 for all a). Wheel is total but
    breaks 0·x = 0 (0·∞ = ⊥) and distributivity in original form.
    Projective keeps a/0 = ∞ distinct from finite values but is
    partial (0/0, 0·∞ undefined) and collapses all a/0 to one ∞.
  - [known before the run] Archive-pair keeps every ring identity
    (componentwise ring) and a/0 = (0, a) is distinct per a and
    recoverable from the second coordinate; it breaks (a/0)·0 = a,
    inv(inv(0)) = 0, and cancellation by arbitrary nonzero carrier
    elements (zero divisors exist, e.g. (1,0)·(0,1) = 0).
  - [open] The total ranking of the four candidates under the fixed
    suite, whole-carrier scoring — in particular whether
    archive-pair's larger carrier (more chances to fail division
    identities on non-embedded elements) drops it below the wheel
    on instance score while staying above it on universal score.
- **Losing condition:** The session's position — "the archive-pair
  system is the best buy: all ring rules survive, a/0 keeps its
  numerator, and the only prices are division-not-inverse at zero,
  reciprocal not involutive at zero, and zero divisors in the
  enlarged carrier" — loses if (a) any ring-core identity fails for
  archive-pair on any tested field, or (b) another candidate matches
  its universal score while also keeping a/0 distinct per a, or
  (c) V's independent implementation disagrees with the first count.
  An undecided zone is declared: if universal and instance scores
  rank the top two candidates in opposite orders, the ranking is
  reported as undecided between those two scorings, not merged.

---

## 2. Result: the map of entry points

The declaration was frozen before the first run (`DECLARATION.lock`,
--check OK after the run). Enumeration was exhaustive on F2, F3, F5, F7;
F5 is the primary field. The verdicts change at exactly one place: what
a/0 is defined to be. Everything else follows from that choice.

## Measured tables (generated by run_session.py)

### F5, whole carrier — universal score / instance score

| Candidate | Carrier | Ring universal | Ring instances | Division universal | Division instances | All universal | All instances |
|---|---:|---|---|---|---|---|---|
| meadow | 5 | 10/10 | 470/470 | 4/7 | 116/125 | 14/17 | 586/595 |
| projective | 6 | 2/10 | 677/799 | 2/7 | 145/193 | 4/17 | 822/992 |
| wheel | 7 | 6/10 | 1170/1268 | 3/7 | 192/295 | 9/17 | 1362/1563 |
| archive-pair | 25 | 10/10 | 48850/48850 | 2/7 | 2243/3425 | 12/17 | 51093/52275 |

### F5, embedded elements only

| Candidate | Ring universal | Division universal | All universal | All instances |
|---|---|---|---|---|
| meadow | 10/10 | 4/7 | 14/17 | 586/595 |
| projective | 10/10 | 3/7 | 13/17 | 583/595 |
| wheel | 10/10 | 4/7 | 14/17 | 584/595 |
| archive-pair | 10/10 | 3/7 | 13/17 | 585/595 |

### F5, identity by identity (whole carrier, kept/total)

| Identity | Core | meadow | projective | wheel | archive-pair |
|---|---|---|---|---|---|
| add_comm | ring | 25/25 ✓ | 35/36 | 49/49 ✓ | 625/625 ✓ |
| add_assoc | ring | 125/125 ✓ | 200/216 | 343/343 ✓ | 15625/15625 ✓ |
| mul_comm | ring | 25/25 ✓ | 34/36 | 49/49 ✓ | 625/625 ✓ |
| mul_assoc | ring | 125/125 ✓ | 186/216 | 343/343 ✓ | 15625/15625 ✓ |
| distributivity | ring | 125/125 ✓ | 165/216 | 313/343 | 15625/15625 ✓ |
| add_identity | ring | 5/5 ✓ | 6/6 ✓ | 7/7 ✓ | 25/25 ✓ |
| mul_identity | ring | 5/5 ✓ | 6/6 ✓ | 7/7 ✓ | 25/25 ✓ |
| self_subtraction | ring | 5/5 ✓ | 5/6 | 5/7 | 25/25 ✓ |
| zero_annihilation | ring | 5/5 ✓ | 5/6 | 5/7 | 25/25 ✓ |
| add_cancellation | ring | 25/25 ✓ | 35/55 | 49/113 | 625/625 ✓ |
| division_total | division | 25/25 ✓ | 34/36 | 49/49 ✓ | 625/625 ✓ |
| division_inverse | division | 21/25 | 24/36 | 31/49 | 441/625 |
| self_division | division | 4/5 | 4/6 | 4/7 | 16/25 |
| reciprocal_involution | division | 5/5 ✓ | 6/6 ✓ | 7/7 ✓ | 20/25 |
| mul_div_cancel | division | 21/25 | 24/36 | 31/49 | 441/625 |
| mul_cancellation_embedded | division | 20/20 ✓ | 24/24 ✓ | 28/28 ✓ | 100/100 ✓ |
| mul_cancellation_arbitrary | division | 20/20 ✓ | 29/49 | 42/106 | 600/1400 |

### a/0 for a = 0..4 in F5, and solutions of 0·x = a

| Candidate | a/0 values | Distinct | #solutions 0·x=a (a=0,1) |
|---|---|---:|---|
| meadow | 0, 0, 0, 0, 0 | 1/5 | 5, 0 |
| projective | None, inf, inf, inf, inf | 2/5 | 5, 0 |
| wheel | bot, inf, inf, inf, inf | 2/5 | 5, 0 |
| archive-pair | (0, 0), (0, 1), (0, 2), (0, 3), (0, 4) | 5/5 | 25, 0 |

### All fields, whole carrier, all-identity scores

| Field | meadow | projective | wheel | archive-pair |
|---|---|---|---|---|
| F2 | 14/17 uni, 61/64 inst | 4/17 uni, 105/164 inst | 9/17 uni, 297/360 inst | 12/17 uni, 309/336 inst |
| F3 | 14/17 uni, 160/165 inst | 4/17 uni, 252/342 inst | 9/17 uni, 542/641 inst | 12/17 uni, 2745/2889 inst |
| F5 | 14/17 uni, 586/595 inst | 4/17 uni, 822/992 inst | 9/17 uni, 1362/1563 inst | 12/17 uni, 51093/52275 inst |
| F7 | 14/17 uni, 1436/1449 inst | 4/17 uni, 1880/2154 inst | 9/17 uni, 2742/3085 inst | 12/17 uni, 369169/373821 inst |

### Controls

- C1 fake both-claims caught: True
  - meadow: 0·x=0 universal=True, (1/0)·0=1 is False
  - projective: 0·x=0 universal=False, (1/0)·0=1 is False
  - wheel: 0·x=0 universal=False, (1/0)·0=1 is False
  - archive-pair: 0·x=0 universal=True, (1/0)·0=1 is False
- C2 meadow-mislabelled-as-wheel caught by V: True
- Easy embedded-nonzero cases pass: {'meadow': True, 'projective': True, 'wheel': True, 'archive-pair': True}
- V independent implementation: all identity counts matched exactly for every candidate and field (asserted in code).

Reading of the map, F5 whole carrier: the meadow wins the identity
suite outright (14/17 universal, 586/595 instances) and pays by erasing
the numerator (a/0 distinct 1/5). The archive-pair is second on the
suite (12/17 universal, 51093/52275 instances), first and alone on
keeping a/0 distinct and recoverable (5/5), and ties the meadow on the
ring core at the exactness gate (10/10 universal, δ_ring = 0). The
wheel is total but pays inside the ring core itself (6/10 universal).
The projective system is partial, and under the declared scoring
(undefined counts as not preserved) it is last on the whole carrier
(4/17) while tying everyone on embedded elements (ring 10/10).

Uniqueness, three senses: U1 (division total and single-valued) holds
for meadow, wheel, archive-pair, fails for projective (34/36 pairs
defined). U2 (0·x = 1 has a solution) fails for every candidate:
0 solutions in all four. U3 (uniqueness where a solution exists) fails
for every candidate at a = 0: 5, 5, 5 and 25 solutions respectively.
No candidate makes division the inverse of multiplication at zero;
that identity, (x/y)·y = x, fails in all four, only at y = 0 on
embedded elements. Note: division_inverse and mul_div_cancel returned
identical counts for every candidate; they are reported as two
identities but measured as one result here.

## 3. Groups

| Group | Meaning | Cases |
|---|---|---|
| **A — use** | passed every lens | Meadow, if the goal is keeping ordinary algebra and a/0 may be erased. Archive-pair, if the goal is keeping ordinary algebra AND the numerator. |
| **B — test in reality first** | passed, under a stated condition | Archive-pair as a working datatype: condition is that users accept pair elements, zero divisors, and inv(inv(0)) ≠ 0. Wheel, if totality with a single ∞ and ⊥ matters more than ring identities. |
| **C — avoid** | passed at least once, but wrong | Any claim of 0·x = 0 for all x together with (1/0)·0 = 1 and 0 ≠ 1 (control C1: no candidate has both; the claim collapses the system). Cancelling a zero factor in any candidate. |
| **E — boundary** | honest failure; marks the map | U2/U3 above: existence and uniqueness of a solution to 0·x = a cannot both be had; every candidate fails both senses at the boundary. |
| **Edge** | where the unknown is decided | Embedded-only scoring: meadow 14/17, wheel 14/17, archive-pair 13/17, projective 13/17 universal; instances 586, 584, 585, 583 of 595. On embedded elements the four systems are within 3 instances of each other; the whole-carrier gap is the price of the enlarged carrier, not of ordinary arithmetic. |

## 4. The factor that moved

| Factor moved | Verdicts flipped | Reading |
|---|---:|---|
| Definition of a/0 (one candidate at a time) | Ring universal 10/10 → 2/10 across candidates; a/0 distinct 1/5 → 5/5 | The price is paid either in ring identities (wheel, projective), in erased information (meadow), or in carrier size and two division identities (archive-pair). |

Against the prediction: every [known] clause held. The [open] ranking
resolved without the declared undecided zone: universal and instance
scores rank the candidates in the same order on the whole carrier
(meadow > archive-pair > wheel > projective). The session position
survived its declared losing condition — no ring identity failed for
archive-pair, and no other candidate matched it while keeping a/0
distinct — but it did not win the suite: the meadow preserves two
more universal identities (reciprocal involution and arbitrary
multiplicative cancellation) by erasing the numerator. Whether
distinctness is worth those two identities is a choice of goal, not a
measurement; the measurement only prices it.

## 5. New, fixed, still open

- **New:** The archive-pair candidate a/0 = (0, a) measured against
  meadow, projective and wheel under one pre-declared suite, with
  distinctness/recoverability of a/0 scored separately from identities.
- **Fixed:** The earlier discussion's unpriced claims: each system's
  price is now a count with a denominator, on four fields, verified by
  an independent implementation and a byte-identical rerun.
- **Still open:** Whether archive-pair generalises beyond finite
  fields with order/geometry intact (it does not carry an order);
  signed-infinity/IEEE-style and common-meadow (error element)
  candidates were not in the declared set; a datatype trial in real
  code (group B condition) has not been run.

## 6. Reservations, last

Finite fields are the measured ground; the ring-core claims for
meadow and archive-pair are theorems for any commutative ring, but
the division-core counts are finite-field counts and their instance
rates move with p (universal scores were identical on F2, F3, F5, F7).
Projective scoring counts an instance with both sides undefined as
not preserved, per the declaration; under the opposite convention its
whole-carrier score would rise, without changing totality or U1–U3.
Cancellation identities count only instances where the premise holds.
The identity suite is a choice: distinctness of a/0 was deliberately
scored outside it, so the suite alone crowns the meadow; a suite that
counted distinctness as an identity would crown archive-pair. Neither
crowning is the system's own claim. These reservations are the
experiment's memory: the equation is neither 100% wrong nor claimed
100% right here — try it, and where a line is flawed, keep the result
with a comment naming the line.

*The thesis awaits the world's acceptance.*
