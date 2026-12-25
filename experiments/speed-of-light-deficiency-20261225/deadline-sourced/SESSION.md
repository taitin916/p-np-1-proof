# The Speed of Light — the deadline rule with sourced deadlines

*Date: 2026-12-25. Declaration frozen before inputs (see DECLARATION.lock); inputs locked before running (see INPUTS.lock); session run and closed.*

---

## 1. Declaration (written before any result, then frozen)

Freeze this section with `python3 freeze_declaration.py SESSION.md` before running anything. If it changes after that, the change is a new session.

- **Question (γ, goal):** Same 24 cases and same deadline rule as the previous session, but every deadline T must be a published number with a source, not an order-of-magnitude estimate. Does the rule survive real deadlines, and does the Moon group still break it?
- **Inclination (μ):** Inclination to completion, not confirmation. The session leans toward the deadline surviving sourced numbers better than estimated ones, because several estimated deadlines were chosen near the line. Declared so it can lose.
- **Archive (A):** The same 24 cases in three groups of 8 as the previous deadline session, fixed by name there. Distances and signal speeds unchanged. Only T is re-collected.
- **Inputs per case:** T must be a published numeric window: safe-lag bound, frame interval, burn, descent, flight, or planning duration, decision deadline, or a calculation from published numbers shown in the record. Each T carries its source URL. A case with no published number is undecided, removed from the denominator, and counted openly. No order-of-magnitude invention.
- **Reference / denominator (π):** Recorded practice from the previous session, unchanged: live or local. 8 cases per group before undecided removal, never pooled before group reporting.
- **Rule:** predict live if n × d / v ≤ T, otherwise local. n = 2 primary; n = 1 and n = 4 reported.
- **Factor that moves:** n, exactly one factor.
- **Factors held fixed:** cases, distances, practice, v, δmax, scoring. Processing and reaction time excluded, known simplification.
- **δ and δmax:** δ(group) = fraction of decided cases disagreeing with practice. δmax = 0.25 per group.
- **Rival rules:** distance alone and deadline alone, each given its best cut after seeing answers.
- **Control:** deadlines shuffled among decided cases 10,000 times, seed 20261225; true agreement must exceed the 95th percentile.
- **Verification (V):** every T re-checked against its source URL in the record; same hand, not independent, and said so.
- **Prediction:** Moon δ falls within δmax with sourced deadlines, because landing windows are minutes, not seconds [open]. Total agreement rises above 19/24 [open]. n = 4 no longer beats n = 2 [open].
- **Losing condition:** any group exceeds δmax at n = 2, or a rival matches or beats the rule, or the shuffle control fails. Any one is enough.

---

## 2. Result

20 of 24 cases carried a published numeric deadline, each with its source URL in `inputs.json`. Four were undecided and removed from denominators, counted openly: Canadarm2 ground commanding, satellite drone cruise, Surveyor 3 scoop, Yutu driving. Inputs locked before running; verification same hand against source URLs, not independent.

| Group | Decided | n = 1 δ | n = 2 δ (primary) | n = 4 δ | Within δmax = 0.25 at n = 2 |
|---|---:|---:|---:|---:|---|
| Earth and orbit | 6 | 0.333 | 0.333 | 0.333 | **no** |
| Moon | 6 | 0.500 | 0.500 | 0.667 | **no** |
| Beyond the Moon | 8 | 0.375 | 0.250 | 0.250 | yes, on the line |

Total agreement: n = 1, 12/20; n = 2, 13/20; n = 4, 12/20. Rivals with best cuts after answers: distance alone 14/20, deadline alone 14/20 — both beat the rule. Shuffle control failed: true agreement 13 did not exceed the 95th percentile of shuffles (14; mean 11.77).

### Cases where the rule disagreed with practice at n = 2

- **Satellite drone take-off and landing** — predicted live (0.48 s against 0.5 s); practice local.
- **Orbital booster landing** — predicted live; practice local. Sourced burn duration 32 s makes the window look wide; reaction and processing decide.
- **Apollo 11 descent** — predicted live (2.56 s against 150 s manual phase); practice local crew.
- **Chang'e 3 landing** — predicted live (2.56 s against 20 s hover); practice autonomous.
- **Luna 9 landing** — predicted live (2.56 s against 48 s burn); practice automatic.
- **DART terminal guidance** — predicted live (73 s against four autonomous hours); practice local. A long autonomous phase is not a long deadline.
- **Philae landing** — predicted live (3400 s against seven unguided hours); practice local. Same reading.

## 3. Predictions, fallen and held

- Moon δ within δmax with sourced deadlines — **fell**: δ = 0.500, worse than estimated deadlines.
- Total agreement rises above 19/24 — **fell**: 13/20.
- n = 4 no longer beats n = 2 — held: 12 against 13.

**Losing condition occurred on every clause**: two groups exceeded δmax, both rivals beat the rule, and the shuffle control failed. The reading is now sharper than the previous session: published windows are mostly durations of autonomous phases, not deadlines for correction. A duration tells how long the local loop ran; it does not tell how long a remote loop had. Feeding durations as deadlines predicts live wherever autonomy was patient. The deadline the rule needs — last moment a correction still matters — is rarely the number missions publish. That absence is itself a finding about archives: what is recorded is what the local loop did, not the door it did not use.

## 4. Reservations, last

Four undecided cases shrink two denominators to 6, so each disagreement weighs more. Several sourced numbers are thresholds or durations, named as such in the record, not literal last-correction moments. Verification same hand. Neither wholly wrong nor claimed wholly right; try it first, keep partial error with the flawed line named, return the record.

*My deficiency is that I cannot try this for you; try it yourself.*
