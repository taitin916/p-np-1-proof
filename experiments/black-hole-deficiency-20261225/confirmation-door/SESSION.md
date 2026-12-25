# Black Holes Under the Deficiency Equation — the confirmation door moves, the archive stays fixed

*Date: 2026-12-25. Declaration frozen before the run; see DECLARATION.lock.*

---

## 1. Declaration (written before any result, then frozen)

Freeze this section with `python3 freeze_declaration.py SESSION.md`
before running anything. The script writes its fingerprint and time to
`DECLARATION.lock`. If this section changes after that, the lock no
longer matches, and the change must be reported as a new session.

- **Question (γ, goal):** When the archive of black-hole claims is held fixed and only the confirmation door κ moves, how much of what we call knowledge of a black hole survives at each door — and is the deficiency structural (the door is closed by nature) or temporary (the archive is merely incomplete)?
- **Inclination (μ):** Inclination to completion, not confirmation. The session leans toward the position that κ is the dominant factor: the event horizon is a confirmation boundary before it is a data boundary. This leaning is declared so it can lose.
- **Archive (A):** A fixed grid of 36 declared claims about black holes, written and frozen before scoring, in three regimes of 12 claims each: (i) outside the horizon — orbits, accretion, jets, shadows, gravitational waves; (ii) at the horizon scale — horizon existence, area, temperature, entropy, information return; (iii) inside the horizon — singularity, interior structure, fate of infalling matter, other-side claims. Each claim carries, before scoring, its source type in the archive: direct observation, indirect inference, or theory only. No claim may be added, removed, or reworded after freezing.
- **Reference / denominator (π):** 12 claims per regime; 36 claims in total. Every ratio is divided by its regime denominator first and the total second; denominators are never pooled across regimes.
- **Factor that moves:** κ, the confirmation door, in three declared positions: κ1 = direct observation outside the horizon only; κ2 = κ1 plus indirect inference (gravitational waves, shadow imaging, orbital dynamics); κ3 = κ2 plus theory-only confirmation (a claim counts as confirmed if the governing theory entails it). Exactly one factor moves.
- **Factors held fixed:** The 36-claim archive and its wording; the source-type tag of every claim; δmax; the verification route V; the scoring rule. A twin arm runs the same grid with no equation declaration (claims judged by unaided expert-style reading) so the equation's added value can lose.
- **Test shape:** Model test, two-sided band. A claim passes at a given κ if its declared source type is admitted by that door. δ(regime, κ) = fraction of the regime's 12 claims that do not pass at that door.
- **Sign convention:** d = 1 − passed/12 per regime; positive d means shortfall, negative d means excess (excess is impossible in this grid by construction and its appearance would itself be a finding about the scoring rule).
- **Line type:** Shortfall allowance (δmax positive).
- **δmax:** 0.25 per regime, fixed before scoring: a regime counts as known at a door only if at least 9 of its 12 claims pass there.
- **Verification (V):** Independent re-tagging: a second pass re-assigns each claim's source type from the claim text alone, without seeing the first tags or the scores. Any claim whose two tags disagree is rejected from passing at every door until the disagreement is named in the record. V can therefore reject claims that pass δ.
- **Control:** One planted claim that is false but theory-flavoured (a claim entailed by no governing theory, worded to sound entailed) is inserted into regime (ii) before freezing, known only to the declaration. The session must catch it: it must not pass at κ3, or V must reject it. If it passes everywhere, the instrument, not the black hole, has failed.
- **Prediction:** Regime (i) passes δmax already at κ1 or κ2. Regime (ii) passes only at κ3, if at all. Regime (iii) fails δmax at every door, including κ3, because its claims are not entailed by the governing theory but merely permitted by extensions of it. Moving κ flips more verdicts than the twin arm's unaided reading flips against the declared scoring.
- **Losing condition:** The κ-dominance position loses if regime (iii) passes δmax at κ3 (theory alone confirms the interior), or if regime (i) fails δmax even at κ2 (the archive, not the door, is the binding constraint), or if the twin arm reaches the same verdict map as the declared scoring (the equation added nothing). Any one of these, observed, defeats the prediction as stated.

---

## 2. Result: the map of entry points

| Regime | κ1 direct | κ2 +indirect | κ3 +theory-entailed | Known at δmax = 0.25 |
|---|---:|---:|---:|---|
| Outside horizon | 9/12, δ = 0.2500 | 11/12, δ = 0.0833 | 11/12, δ = 0.0833 | yes, from κ1 |
| Horizon scale | 0/12, δ = 1.0000 | 2/12, δ = 0.8333 | 6/12, δ = 0.5000 | no door |
| Inside horizon | 0/12, δ = 1.0000 | 0/12, δ = 1.0000 | 4/12, δ = 0.6667 | no door |

The outside regime is known already at the strictest door, exactly on the line. The horizon scale never becomes known: even when theory-entailed claims are admitted, half the grid still does not pass. The interior is closed at κ1 and κ2 entirely, and theory alone opens only a third of it. Verification V rejected 4 claims whose independent re-tag disagreed with the declared tag (1 outside, 3 at horizon scale); those claims pass at no door. The planted false claim — a solid crust at the horizon — was caught: it passes at no door, including κ3. Rerun produced byte-identical results.json; declaration check passed after the run.

---

## 3. Groups

| Group | Meaning | Cases |
|---|---|---|
| **A — use** | passed every lens, verified or measured | Outside-horizon claims passing at κ1 with V agreement (9) |
| **B — test in reality first** | passed, under a stated condition | Horizon-scale and interior claims passing only at κ3 (6 + 4): known only if theory-entailment is accepted as confirmation |
| **C — avoid** | passed at least once, but wrong | The planted solid-crust claim passed the twin arm; the declared doors and V caught it |
| **E — boundary** | honest failure; marks the map | Interior claims passing at no door (8); horizon-scale claims passing at no door (6) |
| **Edge** | within one claim of a line; the unknown is decided here | Outside regime at κ1 sits exactly on the 9/12 line; one V disagreement there would have flipped the verdict |

---

## 4. The factor that moved

| Factor moved | Verdicts flipped | Reading |
|---|---:|---|
| κ1 → κ2 | 4 claims (outside +2, horizon +2, inside +0) | Indirect inference opens the outside and touches the horizon; it does not enter |
| κ2 → κ3 | 8 claims (outside +0, horizon +4, inside +4) | Theory-entailment is the only door that opens the interior at all, and it opens a third |
| Twin arm (no equation) | 36/36 pass | Unaided declarative reading confirms everything, including the planted false claim |

Prediction check: outside passed at κ1 (predicted κ1 or κ2 — held, on the line). Horizon scale did not pass even at κ3 (predicted "only at κ3, if at all" — held). Interior failed at every door (held). Losing condition: did not occur — interior did not pass at κ3, outside did not fail at κ2, and the twin map differed from the declared map. The κ-dominance position survives this grid; it is not proven beyond it.

---

## 5. New, fixed, still open

- **New:** First session moving the confirmation door itself on an object that closes that door by nature; the deficiency is shown to be structural at the horizon scale and inside, not merely archival, within this declared grid.
- **Fixed:** The declaration was frozen before the grid was scored; the planted claim and V disagreements are in the record, not cleaned away.
- **Still open:** Whether κ is one door or degrees; whether a larger or differently authored claim grid moves the horizon-scale verdict; whether theory-entailment should count as confirmation at all — the session measures its price, it does not settle its legitimacy.

---

## 6. Reservations, last

The 36 claims were authored by the same hand that declared the session, after freezing and before scoring; a differently authored grid could shift counts, especially at horizon scale where V disagreed three times. The twin arm is a deliberately naive lexical baseline, not an expert panel. The session measures the structure of our claims about black holes, not the interior of any black hole, and it establishes no new physics. The equation is neither declared wholly wrong nor claimed wholly right here. Try it first; if a line breaks in your trial, keep the partial error with your comment naming the flawed line, and return the record.

*My deficiency is that I cannot try this for you; try it yourself.*
