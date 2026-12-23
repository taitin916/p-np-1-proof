# Claim Audit — Two Theses (2026-12-22)

Audit scope, stated explicitly: the two theses 01 and 02 as edited on 2026-12-22; δ = 17/54 does not cover papers added after them, including `human-proof/`, and widening this scope is Tai's decision.

Scope: `01-proof-thesis/PROOF-EN.md` / `PROOF-AR.md` and
`02-deficiency-thesis/SPEC-EN.md` / `SPEC-AR.md`, as edited on 2026-12-22.
The Arabic editions carry the same claims; each distinct claim is counted
once, and repetitions (abstract, conclusion, translation) inherit the mark
of the claim they repeat.

## Marks and the delta

- **measured** — a numeric result backed by a script and data in this
  package (see each thesis's `experiments/NUMBERS-AUDIT-EN.md`).
- **defined** — a definition, stipulation, normative rule, declared
  assumption or scope limit, arithmetic on definitions, or a statement
  proved in the text from those definitions under its stated assumptions.
- **claimed** — asserted without measurement in this package and without a
  derivation from the definitions: a general, causal, deployed-system, or
  unconditional claim the package does not establish.

$$\delta = \frac{\text{claimed}}{\text{total}}, \qquad \text{aim } \delta = 0$$

| Thesis | measured | defined | claimed | total | δ = claimed/total |
|---|---:|---:|---:|---:|---:|
| 01 Proof thesis | 6 | 14 | 12 | 32 | 12/32 = **0.375** |
| 02 Deficiency specification | 5 | 12 | 5 | 22 | 5/22 = **0.227** |
| **Both** | **11** | **26** | **17** | **54** | 17/54 = **0.315** |

**The aim δ = 0 is not met.** Old δ = 17/54 = **0.315**; new
δ = 17/54 = **0.315**. Seventeen claimed claims remain; they are listed
honestly below (P21–P32 and S18–S22), not re-marked to reach zero. In the
publish edition the five specified "fact/proof" sentences in §§2, 3, 7, 9
are scoped to the absolute system / recognition model, but P21 remains
**claimed**: the title, the coincidence of the found and checked classes,
recognition-as-finding, and the unbounded first-arrival cost are still not
derived for new instances. The author's position is stated separately in
the package README and is not counted as a derivation.

## 01 — Proof thesis

| ID | § | Claim | Mark | Basis |
|---|---|---|---|---|
| P01 | Abstract | Conditional statement, not a proof of P = NP in the standard Turing-machine sense, which remains open; oracle-world analogy | defined | Scope declaration; the standard question is indeed open |
| P02 | 1 | Equation = Goal + Inclination + Archive + Deficiency; γ, μ, A, δ defined, δ fixed outside before processing; δ = 0.01 in this package | defined | Definitions and stipulation |
| P03 | 1 | System S = (G, μ, γ, A, δ, π); fingerprint formed from envelope, inclination, goal, archive coordinate | defined | Definition |
| P04 | 1, 6.1 | Accepted key value exactly 1; less incomplete, more unauthorised excess; neither crosses | defined | Definition of acceptance |
| P05 | 2 | Effort E = 1 + R, 1 the recognition step, R reprocessing | defined | Definition (attainability of R = 0 is P24) |
| P06 | 4 | Lemma 1: selection rule returns greatest value among available inclinations inside budget δ, none outside | defined | Proved from the rule; scope is *available* inclinations only |
| P07 | 4 | Lemma 2: archive ratio (S + (m−1)F)/mS, zero error deficiency under exact fingerprint | defined | Arithmetic under exact-match assumption |
| P08 | 6.1 | Gate specification: single accept/refuse bit, HMAC tag over gate/fingerprint/coordinates/nonce/expiry, shared atomic consumed-state, fail closed | defined | Design specification (not a deployed-system claim; deployment is P29) |
| P09 | 6.1 | Lemma 3 (Exactly one): crosses iff complete-equation value is exactly 1 | defined | Restates P04 |
| P10 | 6.1 | Lemma 4: consumed/replaced pi layer cannot authorise a second gate; recorded fingerprint refused there | defined | Follows from P04 + P08 mechanism assumptions |
| P11 | 6.2 | Theorem 5: q distinct attempts against a uniform secret of 2^d values cross with probability at most q/2^d, regardless of P vs NP | defined | Proved in text under uniformity, independence, single-bit answers |
| P12 | 6.2 | HMAC forgery resistance is a computational PRF assumption, not information-theoretic; enrolment, replay, phishing, human limits named | defined | Declared assumption and scope limits |
| P13 | 3 | Tension table: each apparent tension located in a named coordinate (specification, first arrival, wrong file, differing coordinates, priced budget, S > F rule, exactly-1, declared states) | defined | Definitional mapping (the scoped "Inside the absolute system, P = NP is a fact" row is P21) |
| P14 | Sources | Named sources (Cook, Karp, Garey–Johnson, Arora–Barak, Sipser, Held–Karp, Shannon, Diffie–Hellman, Goldreich, Katz–Lindell, Formal Conjectures) | defined | Bibliographic listing; editions not verified here |
| P15 | 5.1 | Knapsack: 200 instances, table by inclination; selection within 1% in 96.5%, median deficiency 0.0012, median 0.0039 of exact effort, 3.5% uncovered | measured | `experiments/section5-examples/` script + results |
| P16 | 5.2 | Delivery: 60 routes, table by inclination; selection within 1% in 100%, median deficiency 0, median 0.0072 of exact effort | measured | Same script + results |
| P17 | 5.3 | Archive recognition: 120 records, error deficiency 0, ratios 1.000 / 0.508 / 0.212 / 0.064 / 0.025 at 1/2/5/20/100 presentations | measured | Same script + results |
| P18 | 5.4 | Archive met warm CDCL baseline at second presentation in all ten SAT/UNSAT families | measured | Carried per-instance rows in `experiments/wider-record/records-02-main-archive/data/sat_rows.json`; SATLIB re-solving needs tarballs not redistributed |
| P19 | 5.4 | Majority inclination least effort only on easy random family at ratio 3.0; CDCL with phase saving least overall | measured | Carried rows / regenerated summary, as narrowed |
| P20 | 5.4 | Sphere: 120,000 threads, zero false crossing, zero false refusal at E = 1 | measured | `experiments/wider-record/sphere/` script + results (simulation of the defined gate) |
| P21 | Title, 2, 3, 7, 9 | Scoped in the publish edition: "Inside the absolute system, P = NP is a fact"; "This completes the proof inside the recognition model"; classes of found and checked coincide; recognition of an archived record is finding | **claimed** | The five specified sentences are now scoped, but no derivation for new instances is added; first-arrival cost is unbounded in the text; title/coincidence/recognition-as-finding remain asserted beyond P01's conditional scope |
| P22 | Abstract, 2 | Inside a complete-archive absolute system finding and checking are one act, E = 1, as a substantive equality | **claimed** | Completeness is assumed, and the cost of completing the archive is excluded; as stated it is the assumption, not a result |
| P23 | Abstract | Built systems pay to fill the archive; that cost is the deficiency, and it is what protects encryption | **claimed** | General causal claim; no encryption system measured; §6's mechanism (P08/P11) is a different, narrower basis |
| P24 | 2, 3, 9 | Sound state R = 0; tuning inclination/goal and updating archive makes the system deal with the key instantaneously and take the best result | **claimed** | Attainability and "best" not measured or proved outside P15–P20 samples |
| P25 | Abstract, 3 | Wrong goal/inclination/archive file produces a deficient application whose deficiency is measured, named, and priced | **claimed** | Shown only in the measured examples; no general pricing procedure is given |
| P26 | 4, Abstract | Effort bounded in advance, precalculated, acceptable; greatest value obtainable inside the deficiency | **claimed** | Lemma 1 (P06) covers available inclinations only; bound/acceptability in general is asserted |
| P27 | 3 | Exact-cover/Sudoku: stronger inclination drove solving cost below recognition price; gate rule S > F followed, "measured, not asserted" | **claimed** | Report-only in this package; no generating script survives (`experiments/NUMBERS-AUDIT-EN.md`) |
| P28 | 3 | Archive and inclination are substitutes under priced cost, and the equation says so before the experiment | **claimed** | Generalisation/prediction beyond the report behind P27 |
| P29 | 6 | A second P = NP system remains outside a larger system's control; every attempt tested within a predetermined polynomial bound by a fingerprint it cannot read | **claimed** | P08 is a specification; no implementation, deployment, or polynomial-bound test in the package |
| P30 | 7 | Human judge over SAT/UNSAT improvement; approach the correct 1 with no extra effort and no extra instantaneous time | **claimed** | No human-judge experiment; zero-extra-cost endpoint asserted |
| P31 | 8 | Package inventory: experiment guide, SAT methods comparison, sphere/threads/keys, two systems, superintelligence archive paper, reports each with script and data, consistency audit | **claimed** | Several named items are not present under those names in `01-proof-thesis/`; some reports lack scripts (P27) |
| P32 | 9 | Applications valuable exactly where goal/inclination/archive/deficiency are set as described; "The equality does the rest" | **claimed** | General conclusion beyond measured samples |

## 02 — Deficiency specification

| ID | § | Claim | Mark | Basis |
|---|---|---|---|---|
| S01 | 1 | G = (μ, γ, A, δ_max, π); select argmin effort subject to δ ≤ δ_max and V = 1; no silent relaxation; lexicographic order | defined | Definition of the governing rule |
| S02 | 2 | Variable table (x, m, μ, γ, A, δ, δ_max, π, C, R, E, V, r), types and how each is fixed | defined | Definitions |
| S03 | 3.1 | Decision deficiency δ_i ∈ {0, 1}, δ = failed-or-unverified/N, η = 1 − δ, success line δ ≤ 0.01% = 0.0001 | defined | Definitions and stipulated line |
| S04 | 3.2–3.3 | Maximization/minimization deficiency formulas, ε guard, unknown optimum must name its reference | defined | Definitions and reporting rule |
| S05 | 3.4 | Aggregate mean deficiency; also report median, maximum, successes, failures; store success/failure separately | defined | Reporting rule |
| S06 | 4 | E = 1 + R; effort ratio ρ and loss λ; archive mean effort and breakeven inequality; register when expected saving exceeds recognition/storage cost | defined | Formulas and rule under the declared accounting model (applicability is S21) |
| S07 | 4 | Archive map fingerprint ↦ (verdict, witness, state, history); rejected retained; unknown ≠ accepted; hash alone is not the verdict | defined | Definition and rule |
| S08 | 5 | Exact gate v(k) = 1 iff every coordinate matches; cross iff v(k) = 1; pi layer consumed at first gate; no inheritance between gates | defined | Definition (deployed effectiveness is S20) |
| S09 | 6 | Twelve-step measurement protocol, incl. Wilson interval and nomination by case type | defined | Normative protocol |
| S10 | 7 | Worked example: 1 failure in 10,000 gives δ = 0.0001, η = 99.99%, Wilson interval ≈ [0.0000177, 0.0005663]; effort illustration ρ = 0.8, λ = 0 | defined | Arithmetic on S03/S06, hypothetical counts |
| S11 | 10 | Nomination tuple archived per family/case type; later lower-effort method at same line replaces nomination, history kept | defined | Rule |
| S12 | 3.1, 6, Sources | Default δ_max = 0.0001; sources named by topic (SAT/UNSAT, DPLL, Jeroslow–Wang, verification, fingerprint archive, binomial intervals, accompanying experiments) | defined | Stipulation and listing |
| S13 | 8 | SAT comparison: 100 random 3-SAT (60×30 vars, 40×40, ratio 4.26, seed 20261222), four DPLL inclinations + archive rows, 0 failures, median efforts as tabled (random 192,837) | measured | `experiments/run_sat_example.py`, `results.csv/json` |
| S14 | 8 | Derived: Jeroslow–Wang 0.839 of majority median; archive ratios 0.059 (r = 20), 0.019 (r = 100); Wilson 95% upper bound 3.70% for 0/100; population 0.01% not established | measured | Computed from S13 data |
| S15 | 8.1 | CDCL scaling table: n = 25/35/45, CDCL medians 905 / 1,555 / 3,622 vs DPLL-majority 20,718 / 43,725 / 195,612, ρ = 0.0437 / 0.0356 / 0.0185, λ = 0, δ observed 0, Wilson uppers 0.088 / 0.088 / 0.114, counting asymmetry declared | measured | `experiments/cdcl_scaling.py`, `cdcl-scaling.csv`, summary JSON |
| S16 | 8.1 | CDCL solver brute-force-checked on 500 small instances | measured | In `experiments/cdcl_scaling.py` |
| S17 | 9 | Reference implementation `code/deficiency_equation.py` implements the listed functions; tests check SAT arithmetic, archive formula, exact gate, constrained selection | measured | Files present; 5 unit tests run and pass (2026-12-22) |
| S18 | Intro | Specification is in a form another researcher can implement, run, and measure; protocol is complete | **claimed** | No independent-researcher trial in the package |
| S19 | 4 | Sound state R = 0, E = 1, in a built system; reprocessing only from the named causes | **claimed** | Defined state (S06); attainability/exhaustiveness in built systems not measured |
| S20 | 5 | First gate records/consumes pi layer so the same key fails the second gate in operation | **claimed** | Gate defined (S08); no gate implementation or test in `code/` beyond exact-value arithmetic |
| S21 | 4 | Archive breakeven/register rule prices real recognition (constant first/recognition/resolving costs, storage) | **claimed** | Model applicability beyond measured samples asserted; storage and cost drift unmeasured |
| S22 | 10 | Choose per case until the correct 1 is approached with no extra effort and no extra instantaneous time | **claimed** | Endpoint asserted; no measurement reaches it |

## What would move δ toward 0

Not re-marking: either measuring/defining the claimed claims, or narrowing
the text to what P01–P20 and S01–S17 support — in particular deriving or
further narrowing P21 beyond the five scoped sentences, the encryption
sentence (P23), the report-only measurement (P27), and the package
inventory (P31). Old δ = 17/54 ≈ 0.315; new δ = 17/54 ≈ 0.315.
