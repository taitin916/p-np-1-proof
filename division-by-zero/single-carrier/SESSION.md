# Single-carrier totalization — is the larger carrier necessary, and what does it buy?

*Reservation, first and in both directions: this session measures
finite-field systems under a declared identity suite and a declared
marker property; it neither proves division by zero impossible in
every sense nor claims any candidate is the true arithmetic. A
candidate can win the identity suite and still lose the marker, and
the reverse.*

*Date: 2026-12-24. Declaration frozen before first run. Inputs: the previous session
division-by-zero-system-20261224 (its identity suite, fields, scores
and denominators are reused unchanged). Every number below is
produced by `run_session.py`; nothing is typed by hand.*

---

## 1. Declaration (written before any result, then frozen)

Freeze this section with `python3 freeze_declaration.py SESSION.md`
before running anything. The script writes its fingerprint and time to
`DECLARATION.lock`. If this section changes after that, the lock no
longer matches, and the change must be reported as a new session.

- **Question (γ, goal):** The previous session built the archive-pair
  on F_p × F_p and claimed keeping the numerator needs that carrier.
  This session tests the necessity: does a fifth candidate on the
  single carrier F_p itself keep a/0 distinct for every a, where does
  it rank under the same identity suite, and which of the five
  candidates carries a marker — a result from which a reader can tell
  that a division by zero occurred, not merely recover the numerator?
- **Inclination (μ):** Toward narrowing the previous claim, not
  defending it: prefer the smaller carrier wherever it buys the same
  property, and name exactly what the larger carrier buys that the
  smaller one cannot.
- **Archive (A):** Base field F5 (primary), F2, F3, F7 (robustness),
  unchanged from the previous session. Candidate families, the first
  four defined exactly as before, the fifth new:
  1. **Meadow:** carrier F_p; inv(0) = 0, so a/0 = 0 for all a.
  2. **Projective (partial):** carrier F_p plus {∞}; a/0 = ∞ (a ≠ 0),
     0/0, 0·∞, ∞+∞ undefined. Scored as partial: undefined instances
     count as not preserved, reported separately.
  3. **Wheel:** carrier F_p plus {∞, ⊥}; 1/0 = ∞, 0/0 = ⊥, 0·∞ = ⊥,
     x + ⊥ = ⊥, x·⊥ = ⊥, ∞ + ∞ = ⊥, /⊥ = ⊥, /∞ = 0.
  4. **Archive-pair:** carrier F_p × F_p with componentwise +, ·;
     a embedded as (a, a); inv(u, v) = (f(u), g(v)) where f is the
     meadow inverse (f(0) = 0) and g(0) = 1, g(v) = 1/v for v ≠ 0;
     division x/y = x · inv(y). Hence a/0 = (0, a).
  5. **Unit (one-totalized field):** carrier F_p itself, nothing
     added. inv(0) = 1, and inv(x) = x⁻¹ for x ≠ 0. Division
     x/y = x · inv(y), hence a/0 = a for every a. Known archive, not
     a discovery of this session: the one-totalized field of Bergstra
     and Middelburg, arXiv:1406.2092.
- **Marker property (defined before counting):** A candidate carries
  a marker if the image of the map a ↦ a/0, over embedded numerators
  a in F_p, is disjoint from the embedded nonzero elements — a reader
  of the result can tell that a division by zero occurred, not only
  recover the numerator. Undefined values (projective 0/0) are not
  elements of the image; they are counted and reported beside it.
  Marker denominator, declared: per candidate per field, the image
  size, the overlap count with the embedded nonzero elements, the
  distinct count of a/0 values over p numerators, and the marker
  boolean (overlap count equals zero). The marker is reported
  separately from the identity score and never merged into it.
- **Reference / denominator (π):** The fixed identity suite below,
  identical to the previous session. Two scores, never merged:
  (i) universal score = identities true for ALL instances / identities
  in suite; (ii) instance score = instances true / instances tested.
  Denominators stated beside every number. Embedded-field instances
  and whole-carrier instances are scored with separate denominators.
  Marker denominators as declared above, separate from both scores.
- **Factor that moves:** The candidate — one of the five at a time.
  Nothing else changes between candidates.
- **Factors held fixed:** Base fields F2, F3, F5, F7; embedding;
  identity suite of 17; both scores; embedded versus whole-carrier
  separation; denominators never merged; totality requirement
  (projective scored as partial, not repaired); 0 ≠ 1; ordinary +, ·
  on embedded elements unchanged; marker definition and denominator.
- **Identity suite (fixed before counting, identical to the previous
  session):**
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
- **Test shape:** Exact enumeration, no sampling. F5 carriers:
  meadow 5, projective 6, wheel 7, archive-pair 25, unit 5 elements;
  triples at most 25³ = 15,625 instances per identity. Same suite and
  marker measurement rerun on F2, F3, F7. No seeds, no budget cap
  needed; enumeration is exhaustive. No case is censored.
- **Sign convention:** δ = 1 − preserved/reference; δ above zero is
  shortfall. Reported separately for ring core and division core.
- **Line type:** Exactness gate for the ring core (δmax = 0);
  shortfall allowance reported, not gated, for the division core.
- **δmax:** 0 on the ring core for a candidate to count as
  ring-preserving. No δmax is set on the total score; ranking is
  reported, not gated. The marker is a boolean property with its own
  denominator, not a δ line.
- **Verification (V):** Independent second implementation of the fifth
  candidate (unit), written from its definition above without sharing
  code with the first; every identity count and every marker count for
  unit must match exactly. The first four candidates keep the previous
  session's independent implementation, and all counts must again
  match. A candidate that passes δ but fails V is rejected.
- **Control:** Deliberate errors the session must catch, each able to
  fail: (C1) a planted claim that the unit candidate carries a
  marker — the marker check must reject it by exhibiting an explicit
  collision: a numerator a and an embedded nonzero element equal to
  a/0. (C2) the meadow mislabelled as the wheel — V must reject the
  mismatch. Easy cases that must pass: ordinary field arithmetic on
  embedded nonzero elements in all five candidates; if one fails, the
  instrument is broken, not the candidate.
- **Prediction:**
  - [known before the run] The unit candidate keeps the ring core
    10/10 and gives a/0 distinct for every a on all four fields.
    Computed before this declaration was written; not counted as
    evidence.
  - [known before the run] Counting argument: if the carrier is F_p
    alone and a/0 is distinct for every a, the map a ↦ a/0 is a
    bijection on F_p, so its image is the whole field and cannot be
    disjoint from the embedded nonzero elements. Therefore no
    single-carrier candidate with full distinctness carries a marker.
    A proof, not a run result.
  - [open] The unit candidate's universal score on the 17 identities
    and its rank among the five. Undecided zone declared: 11 to 13
    of 17. The position "the single carrier suffices" wins at 14 or
    more and loses at 10 or fewer.
  - [open] Whether any of the five candidates combines full
    distinctness of a/0, a marker, and ring core 10/10.
- **Losing condition:** The session's position — "keeping the
  numerator does not need the larger carrier; what the archive-pair
  buys is the marker, not the keeping" — loses if a candidate on a
  single carrier (carrier F_p itself, nothing added) combines full
  distinctness, a marker, and ring core 10/10; or if the unit
  candidate fails the ring core or distinctness on any tested field;
  or if V's independent implementation disagrees with the first count;
  or if a control is not caught. Undecided zone declared above for
  the unit score: 11 to 13 of 17 neither wins nor loses the
  single-carrier-suffices position.
- **Reproducibility:** Python 3.12.3. The script imports only the
  standard library: itertools, json, pathlib (versions are the
  Python 3.12.3 standard library). No third-party library is used;
  requirements.txt beside the script states this explicitly, so a
  clean machine runs it with python3 alone.

---
## Measured tables (generated by run_session.py)

### F5, whole carrier — universal score / instance score

| Candidate | Carrier | Ring universal | Ring instances | Division universal | Division instances | All universal | All instances |
|---|---:|---|---|---|---|---|---|
| meadow | 5 | 10/10 | 470/470 | 4/7 | 116/125 | 14/17 | 586/595 |
| projective | 6 | 2/10 | 677/799 | 2/7 | 145/193 | 4/17 | 822/992 |
| wheel | 7 | 6/10 | 1170/1268 | 3/7 | 192/295 | 9/17 | 1362/1563 |
| archive-pair | 25 | 10/10 | 48850/48850 | 2/7 | 2243/3425 | 12/17 | 51093/52275 |
| unit | 5 | 10/10 | 470/470 | 3/7 | 115/125 | 13/17 | 585/595 |

### F5, embedded elements only

| Candidate | Ring universal | Division universal | All universal | All instances |
|---|---|---|---|---|
| meadow | 10/10 | 4/7 | 14/17 | 586/595 |
| projective | 10/10 | 3/7 | 13/17 | 583/595 |
| wheel | 10/10 | 4/7 | 14/17 | 584/595 |
| archive-pair | 10/10 | 3/7 | 13/17 | 585/595 |
| unit | 10/10 | 3/7 | 13/17 | 585/595 |

### F5, identity by identity (whole carrier, kept/total)

| Identity | Core | meadow | projective | wheel | archive-pair | unit |
|---|---|---|---|---|---|---|
| add_comm | ring | 25/25 ✓ | 35/36 | 49/49 ✓ | 625/625 ✓ | 25/25 ✓ |
| add_assoc | ring | 125/125 ✓ | 200/216 | 343/343 ✓ | 15625/15625 ✓ | 125/125 ✓ |
| mul_comm | ring | 25/25 ✓ | 34/36 | 49/49 ✓ | 625/625 ✓ | 25/25 ✓ |
| mul_assoc | ring | 125/125 ✓ | 186/216 | 343/343 ✓ | 15625/15625 ✓ | 125/125 ✓ |
| distributivity | ring | 125/125 ✓ | 165/216 | 313/343 | 15625/15625 ✓ | 125/125 ✓ |
| add_identity | ring | 5/5 ✓ | 6/6 ✓ | 7/7 ✓ | 25/25 ✓ | 5/5 ✓ |
| mul_identity | ring | 5/5 ✓ | 6/6 ✓ | 7/7 ✓ | 25/25 ✓ | 5/5 ✓ |
| self_subtraction | ring | 5/5 ✓ | 5/6 | 5/7 | 25/25 ✓ | 5/5 ✓ |
| zero_annihilation | ring | 5/5 ✓ | 5/6 | 5/7 | 25/25 ✓ | 5/5 ✓ |
| add_cancellation | ring | 25/25 ✓ | 35/55 | 49/113 | 625/625 ✓ | 25/25 ✓ |
| division_total | division | 25/25 ✓ | 34/36 | 49/49 ✓ | 625/625 ✓ | 25/25 ✓ |
| division_inverse | division | 21/25 | 24/36 | 31/49 | 441/625 | 21/25 |
| self_division | division | 4/5 | 4/6 | 4/7 | 16/25 | 4/5 |
| reciprocal_involution | division | 5/5 ✓ | 6/6 ✓ | 7/7 ✓ | 20/25 | 4/5 |
| mul_div_cancel | division | 21/25 | 24/36 | 31/49 | 441/625 | 21/25 |
| mul_cancellation_embedded | division | 20/20 ✓ | 24/24 ✓ | 28/28 ✓ | 100/100 ✓ | 20/20 ✓ |
| mul_cancellation_arbitrary | division | 20/20 ✓ | 29/49 | 42/106 | 600/1400 | 20/20 ✓ |

### a/0 for a = 0..4 in F5, and solutions of 0·x = a

| Candidate | a/0 values | Distinct | #solutions 0·x=a (a=0,1) |
|---|---|---:|---|
| meadow | 0, 0, 0, 0, 0 | 1/5 | 5, 0 |
| projective | None, inf, inf, inf, inf | 2/5 | 5, 0 |
| wheel | bot, inf, inf, inf, inf | 2/5 | 5, 0 |
| archive-pair | (0, 0), (0, 1), (0, 2), (0, 3), (0, 4) | 5/5 | 25, 0 |
| unit | 0, 1, 2, 3, 4 | 5/5 | 5, 0 |

### All fields, whole carrier, all-identity scores

| Field | meadow | projective | wheel | archive-pair | unit |
|---|---|---|---|---|---|
| F2 | 14/17 uni, 61/64 inst | 4/17 uni, 105/164 inst | 9/17 uni, 297/360 inst | 12/17 uni, 309/336 inst | 13/17 uni, 60/64 inst |
| F3 | 14/17 uni, 160/165 inst | 4/17 uni, 252/342 inst | 9/17 uni, 542/641 inst | 12/17 uni, 2745/2889 inst | 13/17 uni, 159/165 inst |
| F5 | 14/17 uni, 586/595 inst | 4/17 uni, 822/992 inst | 9/17 uni, 1362/1563 inst | 12/17 uni, 51093/52275 inst | 13/17 uni, 585/595 inst |
| F7 | 14/17 uni, 1436/1449 inst | 4/17 uni, 1880/2154 inst | 9/17 uni, 2742/3085 inst | 12/17 uni, 369169/373821 inst | 13/17 uni, 1435/1449 inst |

### Marker property (separate from identity score)

| Field | Candidate | Image of a/0 | Image size | Undefined | Overlap with embedded nonzero | Distinct | Marker | Ring universal |
|---|---|---|---:|---:|---|---:|---|---:|
| F2 | meadow | 0 | 1 | 0 | 0 | 1/2 | yes | 10/10 |
| F2 | projective | inf | 1 | 1 | 0 | 2/2 | yes | 2/10 |
| F2 | wheel | bot, inf | 2 | 0 | 0 | 2/2 | yes | 6/10 |
| F2 | archive-pair | (0, 0), (0, 1) | 2 | 0 | 0 | 2/2 | yes | 10/10 |
| F2 | unit | 0, 1 | 2 | 0 | 1 | 2/2 | no | 10/10 |
| F3 | meadow | 0 | 1 | 0 | 0 | 1/3 | yes | 10/10 |
| F3 | projective | inf | 1 | 1 | 0 | 2/3 | yes | 2/10 |
| F3 | wheel | bot, inf | 2 | 0 | 0 | 2/3 | yes | 6/10 |
| F3 | archive-pair | (0, 0), (0, 1), (0, 2) | 3 | 0 | 0 | 3/3 | yes | 10/10 |
| F3 | unit | 0, 1, 2 | 3 | 0 | 2 | 3/3 | no | 10/10 |
| F5 | meadow | 0 | 1 | 0 | 0 | 1/5 | yes | 10/10 |
| F5 | projective | inf | 1 | 1 | 0 | 2/5 | yes | 2/10 |
| F5 | wheel | bot, inf | 2 | 0 | 0 | 2/5 | yes | 6/10 |
| F5 | archive-pair | (0, 0), (0, 1), (0, 2), (0, 3), (0, 4) | 5 | 0 | 0 | 5/5 | yes | 10/10 |
| F5 | unit | 0, 1, 2, 3, 4 | 5 | 0 | 4 | 5/5 | no | 10/10 |
| F7 | meadow | 0 | 1 | 0 | 0 | 1/7 | yes | 10/10 |
| F7 | projective | inf | 1 | 1 | 0 | 2/7 | yes | 2/10 |
| F7 | wheel | bot, inf | 2 | 0 | 0 | 2/7 | yes | 6/10 |
| F7 | archive-pair | (0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6) | 7 | 0 | 0 | 7/7 | yes | 10/10 |
| F7 | unit | 0, 1, 2, 3, 4, 5, 6 | 7 | 0 | 6 | 7/7 | no | 10/10 |

### Distinctness + marker + ring 10/10 combined

- F2: combined = ['archive-pair']; on a single carrier = []
- F3: combined = ['archive-pair']; on a single carrier = []
- F5: combined = ['archive-pair']; on a single carrier = []
- F7: combined = ['archive-pair']; on a single carrier = []

### Controls

- C1 fake both-claims caught: True
  - meadow: 0·x=0 universal=True, (1/0)·0=1 is False
  - projective: 0·x=0 universal=False, (1/0)·0=1 is False
  - wheel: 0·x=0 universal=False, (1/0)·0=1 is False
  - archive-pair: 0·x=0 universal=True, (1/0)·0=1 is False
  - unit: 0·x=0 universal=True, (1/0)·0=1 is False
- C2 meadow-mislabelled-as-wheel caught by V: True
- C1 planted marker claim for unit caught: True
  - F2 collision: numerator 1, a/0 = 1 = embedded nonzero 1
  - F3 collision: numerator 1, a/0 = 1 = embedded nonzero 1
  - F5 collision: numerator 1, a/0 = 1 = embedded nonzero 1
  - F7 collision: numerator 1, a/0 = 1 = embedded nonzero 1
- Easy embedded-nonzero cases pass: {'meadow': True, 'projective': True, 'wheel': True, 'archive-pair': True, 'unit': True}
- V independent implementation: all identity counts matched exactly for every candidate and field (asserted in code).

Reading of the map, F5 whole carrier: the unit candidate — carrier
F5 itself, inv(0) = 1, a/0 = a — ranks second of five on the identity
suite (13/17 universal, 585/595 instances), above the archive-pair
(12/17 universal, 51093/52275 instances on its larger carrier), below
the meadow (14/17, 586/595). It keeps the ring core 10/10 and a/0
distinct 5/5, so keeping the numerator does not need the larger
carrier. What it cannot do is carry a marker: the image of a/0 is the
whole field {0,1,2,3,4}, overlapping the embedded nonzero elements in
4 values, so a reader who sees 3 cannot tell whether it came from
3/0 or from ordinary arithmetic. The archive-pair's image
{(0,0),(0,1),(0,2),(0,3),(0,4)} overlaps the embedded nonzero
elements in 0 values: the result itself announces that a division by
zero occurred. The meadow also carries a marker by the declared
definition (image {0}, overlap 0) but erases the numerator (distinct
1/5); the projective and wheel images {∞} and {⊥,∞} are disjoint from
the embedded nonzero elements but collapse every nonzero numerator to
one value and fail the ring core on the whole carrier (2/10, 6/10).

This narrows the previous session's claim; it does not correct it as
an error. The archive-pair buys the marker, not the keeping: keeping
is given by a function on the original carrier, marking is what the
larger carrier pays for. Combined distinctness + marker + ring 10/10:
archive-pair alone, on all four fields; on a single carrier, none —
as the counting argument declared before the run proves must be so.

Uniqueness senses are unchanged: U2 (0·x = 1 has a solution) fails for
all five candidates (0 solutions); U3 fails at a = 0 for all five
(5, 5, 5, 25, 5 solutions on F5). Division is still not the inverse of
multiplication at zero in any candidate. Note: division_inverse and
mul_div_cancel returned identical counts for every candidate; reported
as two identities, measured as one result.

## 3. Groups

| Group | Meaning | Cases |
|---|---|---|
| **A — use** | passed every lens | Unit, if the goal is keeping the numerator on the original carrier with ring rules intact and no marker needed. Archive-pair, if the result must also announce that a division by zero occurred. Meadow, if the most identities matter and a/0 may be erased. |
| **B — test in reality first** | passed, under a stated condition | Unit as a working convention: condition is that downstream readers never need to distinguish a/0 from a — the marker absence is silent, so the condition must be enforced by the surrounding system, not the value. |
| **C — avoid** | passed at least once, but wrong | Claiming the unit candidate carries a marker (control C1: collision 1/0 = 1 on every field). Buying a larger carrier to keep a numerator that a function on the original carrier already keeps. |
| **E — boundary** | honest failure; marks the map | No single-carrier candidate combines full distinctness, a marker and ring 10/10 — proved by counting before the run, confirmed in the count. |
| **Edge** | where the unknown is decided | Unit 13/17 sits inside the declared undecided zone 11–13: the single-carrier-suffices position neither wins (needs 14) nor loses (10 or fewer) on the suite; it wins on distinctness and ring, loses only the marker. |

## 4. The factor that moved

| Factor moved | Verdicts flipped | Reading |
|---|---:|---|
| Candidate (one at a time, unit added) | a/0 distinct 1/5 → 5/5 on a single carrier; marker yes → no exactly where distinctness becomes full on F_p | Distinctness and marker trade against each other on one carrier; the larger carrier is the price of having both. |

Against the predictions: both [known] clauses held (ring 10/10,
distinct 5/5 on all fields; no single-carrier marker with full
distinctness). The [open] unit score resolved at 13/17 universal on
every field, inside the declared undecided zone, ranking second of
five. The [open] combination question resolved: archive-pair alone
combines distinctness, marker and ring 10/10; none on a single
carrier. The session position survived its losing condition.

## 5. New, fixed, still open

- **New:** The unit candidate measured under the identical suite, and
  the marker property defined, denominated and measured for all five
  candidates separately from the identity score.
- **Fixed:** The previous session's unpriced necessity claim: keeping
  the numerator does not need F_p × F_p; the larger carrier buys the
  marker. Reproducibility: Python and library versions declared,
  requirements.txt states standard-library only.
- **Still open:** Whether a marker is worth a larger carrier in real
  code (group B condition, untested); signed-infinity/IEEE-style and
  common-meadow candidates remain outside the declared set; order and
  geometry beyond finite fields unmeasured.

## 6. Reservations, last

Finite fields are the measured ground; the counting argument (full
distinctness on F_p leaves no room for a marker) is general for any
finite carrier, and the ring-core results for meadow, unit and
archive-pair are theorems for any commutative ring, but division-core
instance rates move with p (universal scores identical on F2, F3, F5,
F7). The marker definition is a choice: it asks only that the image
avoid embedded nonzero elements, so the meadow's {0} counts as a
marker although it erases the numerator; a stricter definition
requiring the marker to also identify the numerator would leave
archive-pair alone. Projective distinctness counts the undefined 0/0
as a distinct value, as in the previous session; its marker image
excludes the undefined value, counted beside it. These reservations
are the experiment's memory: the equation is neither 100% wrong nor
claimed 100% right here — try it, and where a line is flawed, keep the
result with a comment naming the line.

*The thesis awaits the world's acceptance.*
