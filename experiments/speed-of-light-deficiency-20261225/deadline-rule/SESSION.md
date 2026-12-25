# The Speed of Light — the deadline rule

*Date: 2026-12-25. Declaration frozen before any input was collected (see DECLARATION.lock); inputs locked before practice (see INPUTS.lock); session run and closed.*

---

## 1. Declaration (written before any result, then frozen)

Freeze this section with `python3 freeze_declaration.py SESSION.md` before running anything. If it changes after that, the change is a new session.

- **Question (γ, goal):** When a task is far away, what decides whether humans confirm and correct it live from a distance: the distance itself, or the distance measured against the time left before a correction becomes useless?
- **Inclination (μ):** Inclination to completion, not confirmation. The session leans toward the deadline: the deficiency is not in light and not in distance, but in confirmation that arrives after its use has passed. Declared so it can lose.
- **Archive (A):** 24 real cases in three groups of 8, fixed by name here.
  - (i) Earth and Earth orbit: the 2001 transatlantic gallbladder surgery; Canadarm2 commanded from the ground; satellite-relayed drone in cruise; satellite-relayed drone at take-off and landing; collision avoidance for a geostationary satellite; a voice call through a geostationary satellite; an orbital rocket booster landing; a tethered deep-sea vehicle.
  - (ii) Moon: Lunokhod 1 driving; Lunokhod 2 driving; the Surveyor 3 soil scoop; Apollo 11 powered descent; the Apollo 17 rover camera; the Chang'e 3 landing; Yutu driving; the Luna 9 landing.
  - (iii) Beyond the Moon: Curiosity daily drive planning; Curiosity hazard avoidance while moving; an Ingenuity flight; the Perseverance landing; DART terminal guidance; the Hayabusa2 touchdown; the Philae landing; a Voyager 1 fault correction.
- **Inputs per case:** the distance d at the event, and the deadline T, meaning the time between an error becoming detectable and becoming impossible to correct. T comes from a source, or from a calculation shown in the record (for example clearance divided by speed). Inputs are locked before the practice record is collected.
- **Reference / denominator (π):** Recorded practice: was the correcting loop closed live from the remote operator (live), or on site, by a crew or by the machine (local)? 8 cases per group, never pooled before being reported by group. Undecided cases are removed from the denominator and counted openly.
- **Rule:** predict live if n × d / v ≤ T, otherwise local. v is the signal speed on the path used: c in vacuum, about 2/3 c in fibre or cable.
- **Factor that moves:** n, the number of one-way trips the confirmation needs. n = 1: the record arrives. n = 2: the record arrives and the correction returns. n = 4: the correction is itself confirmed and corrected once more. n = 2 is the primary position. Exactly one factor moves.
- **Factors held fixed:** cases, inputs, practice record, v, δmax, scoring. Processing time and human reaction time are not included, and this is a known simplification.
- **δ and δmax:** δ(group) = fraction of decided cases where the rule disagrees with practice. δmax = 0.25 per group, fixed now.
- **Rival rules:** distance alone (live if d is below one cut) and deadline alone (live if T is above one cut). Each rival is given its best possible cut after seeing the answers. The declared rule fits nothing, so the rivals hold the advantage.
- **Control:** the deadlines are shuffled among the 24 cases 10,000 times with seed 20261225. The rule's agreement with the true deadlines must exceed the 95th percentile of the shuffled agreements. If it does not, the rule is reading nothing from T.
- **Verification (V):** a separate session re-derives T for every case from the sources, without seeing the first values or any result. Where the two differ by more than a factor of 10, the case becomes undecided. If no separate session is available, the report says that the same hand checked itself, and does not call it independent.
- **Prediction:** At n = 2 every group is within δmax [open]. The rule agrees with practice more often than either rival [open]. The Moon group separates best, because there distance is nearly constant while practice differs [partly known before the run: several of these missions are famous]. n = 1 predicts live too often and n = 4 too rarely [open].
- **Losing condition:** The position loses if any group exceeds δmax at n = 2, or if either rival matches or beats the rule in total agreement, or if the shuffle control fails. Any one is enough.

---

## 2. Result

Inputs were locked (`INPUTS.lock`) before the practice record was collected. No case was undecided: 0 of 24 removed from denominators. Verification: no separate session was available; the same hand re-derived every T to order of magnitude from its stated source or calculation. That is not independent verification and is not called independent here.

| Group | n = 1 δ | n = 2 δ (primary) | n = 4 δ | Within δmax = 0.25 at n = 2 |
|---|---:|---:|---:|---|
| Earth and orbit | 0.250 | 0.250 | 0.125 | yes, on the line |
| Moon | 0.375 | 0.375 | 0.375 | **no** |
| Beyond the Moon | 0.250 | 0.000 | 0.000 | yes |

Total agreement: n = 1, 17/24; n = 2, 19/24; n = 4, 20/24. Rival rules with best possible cuts after seeing answers: distance alone 17/24, deadline alone 16/24. Shuffle control: true agreement 19 exceeds the 95th percentile of 10,000 shuffles (18; mean 15.33), so the rule reads something real from T.

### Cases where the rule disagreed with practice at n = 2

These are the most important lines in the report:

- **Satellite-relayed drone at take-off and landing** — rule predicted live (round-trip delay 0.48 s against T = 0.5 s, on the line); practice is local. The margin is inside the order-of-magnitude honesty of T.
- **Orbital rocket booster landing** — rule predicted live because the ground is near; practice is local. Nearness does not make a human loop fast enough; processing and reaction time, excluded by declaration, decide here.
- **Apollo 11 powered descent** — rule predicted live (2.56 s against T = 5 s); practice was local crew correction. The door was open and humans still closed the loop on site, because the crew was there.
- **Chang'e 3 landing** — rule predicted live (2.56 s against T = 10 s); practice autonomous. Same reading: an open door is not a used door.
- **Luna 9 landing** — rule predicted live (2.56 s against T = 10 s); practice automatic. The Moon group separates practice at nearly constant distance, and the rule misses exactly the landings.

## 3. Predictions, fallen and held

- Every group within δmax at n = 2 — **fell**: Moon δ = 0.375.
- Rule beats either rival — held: 19 against 17 and 16, rivals fitted after the answers.
- Moon separates best — held in structure, and it is where the rule failed: distance nearly constant, practice split by landings versus driving.
- n = 1 predicts live too often — held in direction (17 agree, more live predictions).
- n = 4 predicts live too rarely — **fell**: n = 4 agreed most, 20/24.

**Losing condition occurred**: the Moon group exceeded δmax at n = 2. The deadline position in its declared form loses. What survives is narrower: the rule beats distance alone and deadline alone and passes its shuffle control, but a deadline longer than the delay does not mean the loop is closed from afar; presence and autonomy close loops the door leaves open.

## 4. Reservations, last

Deadlines are order-of-magnitude for many cases, authored by the declaring hand; several disagreements sit near the line and could move with better T. Processing and human reaction time were excluded by declaration and visibly matter for the booster. Verification was same-hand, not independent. Neither wholly wrong nor claimed wholly right; try it first, keep partial error with the flawed line named, return the record.

*My deficiency is that I cannot try this for you; try it yourself.*
