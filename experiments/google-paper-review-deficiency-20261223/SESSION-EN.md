# Reviewing a Paper with the Deficiency Equation — declaration only

*Date: 2026-12-23. Stage 1 of 2. The target paper has not been opened
or read in this stage. This declaration is not frozen yet; freezing and
reading wait for Tai's approval.*

---

## 1. Declaration (written before any result, then frozen)

- **Question (γ, goal):** Can a declared claim-audit instrument measure
  the deficiency of a scientific paper — what is measured, what is
  defined, and what is merely claimed — without judging the correctness
  of its mathematics, and can that instrument separate a sound paper
  from a retracted one? A result can fail this question: see the losing
  condition.
- **Inclination (μ):** Toward what can be measured. Neither toward
  acceptance nor toward rejection of any paper, and no conclusion about
  P = NP may be drawn from this review. This is a paper review, not a
  verdict on the question.
- **Archive (A):** The three reference papers below, chosen from
  bibliographic metadata only, plus the classification definitions of
  the repository's CLAIM-AUDIT, copied here so the instrument is fixed
  before reading:
  - **measured** — a numeric result backed by a script and data in the
    package under review.
  - **defined** — a definition, stipulation, normative rule, declared
    assumption or scope limit, arithmetic on definitions, or a
    statement proved in the text from those definitions under its
    stated assumptions.
  - **claimed** — asserted without measurement in the package and
    without a derivation from the definitions: a general, causal,
    deployed-system, or unconditional claim the package does not
    establish.
  - A declared conditional assumption ("if P ≠ NP, then …") is a sound
    declaration, marked **defined**, not a deficiency. The deficiency
    is the undeclared assumption.
  - Each distinct claim is counted once; repetitions (abstract,
    conclusion, translation, restatement) inherit the mark of the claim
    they repeat.
  - Correctness of the mathematics is not judged. A proof presented in
    the text is **defined** whether or not it is later found wrong;
    that is the mathematicians' work, not this instrument's.
- **Reference / denominator (π):** The total number of distinct claims
  in each paper. Every number is reported beside its denominator:
  claimed/total, measured/total, defined/total.
- **Factor that moves:** The paper under review — exactly three papers,
  one instrument.
  - **(أ) Target:** the Google paper, *FormalConjectures/Millennium/
    PvsNP.lean* in Google DeepMind's `formal-conjectures` repository.
    Not opened in this stage.
  - **(ب) Sound control:** Stephen A. Cook, "The Complexity of
    Theorem-Proving Procedures," STOC 1971, pp. 151–158 — published,
    peer-reviewed, agreed sound, same field.
  - **(ج) Retracted control:** Anand Natarajan and Thomas Vidick,
    "Two-Player Entangled Games are NP-Hard," CCC 2018 (LIPIcs 102,
    20:1–20:18), retracted by agreement of authors, editors, and
    publisher due to an error in the proof of the main result, carried
    over from a referenced paper, not addressable by erratum.
- **Factors held fixed:** The definitions above, the claim unit, the
  δmax lines, the two labellers' independence, and the rules: no
  judgement of mathematical correctness; a declared assumption is not
  a deficiency; every number beside its denominator; no conclusion
  about P = NP from this review.
- **Test shape:** Two-sided separation test on the controls, then the
  target read against the same lines.
- **Sign convention:** δ = claimed/total, a shortfall ratio in [0, 1];
  larger δ means more of the paper is asserted without measurement or
  derivation in the package.
- **Line type:** Shortfall allowance (δmax above 0), with an exactness
  gate at δmax = 0.
- **δmax:** Lines declared before reading: **0, 0.05, 0.15, 0.30**.
- **Verification (V):** Every claim is labelled twice, independently,
  by two labellers who do not see each other's marks. Disagreement is
  recorded claim by claim, never resolved by vote. δ is reported for
  each labelling separately, with the disagreement count beside its
  denominator (disagreements/total claims).
- **Control:** The sound/retracted pair itself. The control can fail:
  if the instrument cannot separate them, the deficiency is in our
  instrument, not in the papers, and the session stops and says so
  explicitly.
- **Prediction (written before reading any of the three):**
  - (أ) Google target: δ ≈ **0.05** — a formalisation file is expected
    to be mostly definitions and statements proved in the text, with
    few unbacked assertions; expected to pass the 0.15 line, possibly
    the 0.05 line.
  - (ب) Cook 1971, sound: δ ≈ **0.05** — theorems proved in the text
    and declared conjectures; expected to pass the 0.15 line.
  - (ج) Natarajan–Vidick, retracted: δ ≈ **0.25** — the main result
    rests on a referenced proof rather than a derivation in the text,
    so a substantial share is expected to mark claimed; expected to
    fail the 0.15 line.
  - Predicted separation: δ(ج) − δ(ب) ≈ 0.20, above the 0.15 minimum.
- **Losing condition:** The instrument loses if it does not separate
  the sound paper from the retracted paper by at least **0.15** in δ —
  that is, if δ(ج) − δ(ب) is below 0.15 under either independent labelling.
  If δ comes out close across all three papers, the deficiency is in
  our instrument, not in the papers; that is written explicitly and
  the session stops. The prediction also loses, separately, if any
  paper's measured δ falls outside ±0.10 of its predicted value.

---

*Stage 1 ends here. Stage 2 — freezing this declaration with
`freeze_declaration.py`, then reading and classifying the three papers —
begins only after Tai approves this declaration. No commit, no
publication.*

## 2. Entry-point map

- Declaration frozen before reading: `DECLARATION.lock`, `--check` OK.
  Two inequality symbols in section 1 were respelled as words before
  freezing because the freeze script reads angle brackets as
  placeholders; meaning unchanged.
- Sources read after freezing: Google `PvsNP.lean` (82 lines), Cook
  1971 (retyped transliteration), Natarajan–Vidick CCC 2018 (publisher
  PDF) plus retraction metadata.
- Two independent labellers extracted and marked claims separately
  (`labeller-a/`, `labeller-b/`); neither saw the other's marks.
  Disagreements are recorded in `DISAGREEMENTS.md`, never voted away.
- All numbers below come from `analyze.py` over the two `claims.csv`
  files; matching from `match_disagreements.py`.

## 3. Results

| Paper | Labeller | claimed/total | δ | measured/total | defined/total | δmax lines passed |
|---|---|---|---|---|---|---|
| Google target | A | 2/8 | 0.2500 | 0/8 | 6/8 | 0.30 |
| Google target | B | 3/8 | 0.3750 | 0/8 | 5/8 | none |
| Cook 1971 (sound) | A | 30/91 | 0.3297 | 0/91 | 61/91 | none |
| Cook 1971 (sound) | B | 25/66 | 0.3788 | 0/66 | 41/66 | none |
| Natarajan–Vidick (retracted) | A | 59/102 | 0.5784 | 0/102 | 43/102 | none |
| Natarajan–Vidick (retracted) | B | 78/117 | 0.6667 | 0/117 | 39/117 | none |

- Separation: A δ(retracted) − δ(sound) = 0.5784 − 0.3297 = **0.2488**;
  B = 0.6667 − 0.3788 = **0.2879**. Both are at or above the declared
  0.15 minimum, so the losing condition is **not** triggered: under
  this instrument the retracted paper carries a larger claimed share
  than the sound paper, in both independent labellings.
- Prediction: **lost on all three papers, both labellings.** Predicted
  δ ≈ 0.05 / 0.05 / 0.25; measured 0.2500–0.3750 / 0.3297–0.3788 /
  0.5784–0.6667, every value outside the declared ±0.10 band. The
  prediction underestimated how much of a theory paper is imported:
  every distinct external result relied on without derivation in the
  text marks claimed, and introduction/general assertions mark claimed
  too. The δmax lines 0–0.30, calibrated on a self-contained package
  audit, are passed by almost nothing here; only Google under
  labeller A passes 0.30.
- measured = 0 in all three papers: none contains a numeric result
  backed by script and data in the package. δ here is therefore the
  share of claims neither measured nor derived/defined in the text.
- Google denominator is only 8 claims, so one disagreement
  (1/8, the verifier characterisation of NP: A defined, B claimed)
  moves δ by 0.125. Its δ is the least stable number in the table.
- Disagreements: Google 1/8 matched; Cook 4/54 matched, inventories
  91 vs 66 claims; Natarajan–Vidick 5/68 matched, inventories 102 vs
  117 claims. Inventory granularity is the largest disagreement
  source; mark disagreement on matched claims is small.
- What the instrument saw in the retracted paper: its main theorems
  outsource derivation to a referenced paper or omit details, marking
  claimed, while its presented lemmas mark defined even though the
  proof was later found wrong. The instrument measures reliance
  structure, not correctness. Cook's sound paper still marks about a
  third claimed, from imported premises and underived assertions.
- No judgement of mathematical correctness was made, and no conclusion
  about P = NP is drawn from this review.

## 4. New / fixed / still open

- New: the instrument separates sound from retracted by 0.2488 and
  0.2879 in two independent labellings, above the declared 0.15.
- Fixed: nothing in the papers; this is a measurement session.
- Still open: δmax lines for theory papers need recalibration before
  reuse (0.30 was passed once in six readings); claim-unit granularity
  needs a sharper rule to shrink inventory disagreement (91 vs 66 on
  the same paper); a third control, a sound modern paper with heavy
  imports, would test whether separation survives genre matching.

## 5. Reservations

Reservations are this experiment's memory, not a verdict on the papers.
δ counts imported results as claimed by declared rule, so a paper
standing on literature scores worse than a self-contained one of equal
soundness; the separation may partly measure genre and age, not only
the retraction. The Google file's 8-claim denominator makes its δ
fragile. Claim extraction was done by the labellers themselves, so
denominators differ; matched-claim disagreement is reported beside
its denominator, and unmatched claims are inventory disagreement, not
error. Try the instrument on your own papers first; a partial error
found in it is kept here with the line that failed: the prediction
line, on all three papers.
