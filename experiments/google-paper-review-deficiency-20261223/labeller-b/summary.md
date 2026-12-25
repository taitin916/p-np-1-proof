# Labeller B — claim-audit summary

Independent audit under the fixed definitions supplied. No other labeller's work was consulted. No conclusion about P=NP is drawn. Correctness of mathematics was not judged: a proof presented in the text is `defined` whether later found wrong; a result imported/cited and relied on without derivation in the text is `claimed`, counted once per distinct imported result. Repetitions inherit the original mark and are counted once. Assumptions inside a theorem statement are counted with that theorem, not separately. Pure questions, hopes, and hedged opinions/suggestions not asserted as fact are not counted; general remarks asserted as fact are. Bibliographic existence, headings, notation alone, the Google file's licence text, and Cook transliterator's notes are not counted. No paper contains a numeric result backed by script/data in the package, so `measured` is 0 throughout.

| Paper | Total | Measured | Defined | Claimed | delta = claimed/total |
|---|---:|---:|---:|---:|---:|
| Google PvsNP.lean | 8 | 0 | 5 | 3 | 3/8 = 0.3750 |
| Cook 1971 | 66 | 0 | 41 | 25 | 25/66 = 0.3788 |
| Natarajan-Vidick 2018 | 117 | 0 | 39 | 78 | 78/117 = 0.6667 |
| Natarajan-Vidick retraction notice | 3 | 0 | 0 | 3 | 3/3 = 1.0000 |
| Natarajan-Vidick combined | 120 | 0 | 39 | 81 | 81/120 = 0.6750 |

## Notes on borderline calls (applied consistently across papers)

- Google: `P subset NP`, the verifier characterisation of NP, and the encoded-pair length formula are `claimed` because the 82-line file imports their definitions/lemma from elsewhere without derivation in the file. `P != NP` itself is a declared open conjecture (`defined`, not a deficiency). The conditional unary-verifier theorem has a proof presented in the file (`defined`).
- Cook: Theorems 1, 2, 3A, 3B and 4 and the Corollary are `defined` (proofs/outlines presented), while distinct premises imported inside those proofs or remarks (Davis-Putnam D2 membership, Corneil, Herbrand, Wang, the diagonal argument, Bennett's L+, undecidability) are separate `claimed` rows. Bare assertions with no derivation in text (transitivity of P-reducibility, L* = polynomial-time recognisable sets, the L+ characterisation, removing the quantifier bound) are `claimed`.
- Natarajan-Vidick: Proposition 12, Lemmas 6, 10, 11, 13, Claim 14 and Appendix A claims are `defined` (proofs presented in text; retraction does not change the mark under the fixed definitions). Theorems 1, 2, 15 and Corollary 16 are `claimed` because their derivations are outsourced to [26]/[20] or omitted ('same steps', 'scaling up', 'we omit the details') rather than presented. The many cited prior results in the introduction are each one `claimed` row. Standard named tools invoked inside a presented proof as a premise (SDP strong duality, KKT complementary slackness) are separate `claimed` rows; elementary proof steps are not counted separately.
- The retraction notice is audited as its own labelled set (R rows) so the paper-only figures and the combined figures are both visible above; its three factual assertions carry no derivation in the package, hence `claimed`.

## Files

- `claims.csv` — every extracted distinct claim with location, paraphrase, mark and rationale.
- `summary.md` — this file.
