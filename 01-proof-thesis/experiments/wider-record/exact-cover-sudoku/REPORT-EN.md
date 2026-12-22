# Exact Cover and Sudoku as Constraint Decision: Inclination, Goal, and the Archive

Ali Sheikh — co-authored Humanity

This report is presented as correct and complete inside its stated
conditions. The single reservation on this page: every number below is
inside the declared instances, inclinations, and cost models of
`PROTOCOL-EN.md`; outside them it claims nothing. Try the experiment
yourself — one command reruns it — discuss it with scientists,
researchers, and trusted sources, and return with what you found.

## Abstract

Exact cover and Sudoku are the same decision wearing two clothes:
Sudoku is exact cover over cell, row-digit, column-digit, and box-digit
constraints. We ran 259 instances (103 exact cover, 156 Sudoku; primary
and hard arms) under four inclinations each — branching rules from
`first` to `mrv` (fewest candidates) to an anti-inclination `max` — and
judged them against six goals declared before running. The inclination
is the largest lever in the system: `mrv` cuts median search by 3–16×
on primary instances and by two orders of magnitude on hard ones, where
weak inclinations mostly hit the 100,000-node cap. Two declared criteria
lost, and the losses are the finding: rejection is *not* the expensive
side under a good inclination (UNSAT medians are below SAT medians in
both families, both arms), and priced archive recognition does *not*
beat re-solving for UNSAT records at 20 presentations in any arm.
Inclination and archive are substitutes: a strong inclination drives
solve cost `S` below fingerprint cost `F`, and then recognition cannot
pay for its own hashing. The archive earns exactly where inclination
cannot go — hard planted SAT records (priced ratio 0.72 at 20
presentations), hard Sudoku SAT (0.74), and borderline regular UNSAT
(1.017, near parity) — and everywhere under the abstract model where
recognition is one boundary step, `E = 1` (ratios 0.05–0.38). The
deficiency is exact: canonical fingerprints recognise 103/103
reorderings and 0/103 relabellings.

*Abstract explanation.* One form, three dials. Inclination decides how
much search a first arrival pays. The archive decides how much a repeat
arrival pays. The goal decides which of those the system is judged by —
and the experiment shows the dials trade against each other, so fixing
the goal before turning them is not bookkeeping, it is the experiment.

## 1. The problem and the frame

Exact cover by 3-sets (X3C): given a universe and 3-element subsets,
decide whether some subfamily covers every element exactly once.
NP-complete; a proposed cover is checked in polynomial time. Sudoku:
given a partially filled grid, decide whether a completion exists;
9×9 Sudoku decision is NP-complete in general (generalised n²×n²), and
it is literally exact cover — each cell filled once, each digit once
per row, column, and box (the DLX formulation). Finding is search;
checking is one pass. That asymmetry is the NP side of the thesis, and
the archive of decided records is where finding and checking are made
one act of recognition.

The governing equation is `E = 1 + R`: effort one in the sound state,
`R` the reprocessing. Inclination here is concrete — the branching
rule. Goal is concrete — six objectives with losable criteria, declared
in `PROTOCOL-EN.md` before the primary run, with one recorded amendment
adding a hard arm after the primary instances proved too easy under
`mrv`. Deficiency is concrete — permutation blindness, cheap records,
and wrong archive records, each measured or modelled below.

*Abstract explanation.* A constraint problem is a door with many keys.
Inclination is which keyhole you try first. The archive remembers every
key already decided. The deficiency ratio is what the door cannot see:
the same key relabelled, the cheap key not worth remembering, the wrong
key remembered as right.

## 2. Instances

Primary exact cover: random 3-uniform, universe 18/24/30 at two
densities, stratified toward 8 SAT + 8 UNSAT per configuration. The
stratification itself produced a finding: at subset count equal to
universe size, SAT instances essentially do not exist at n=24 and n=30
(0 found in 600 attempts each) — the perfect-matching threshold in
random 3-uniform hypergraphs sits near m ≈ (n/3)·ln n, so m = n is
below it once n grows. Primary exact cover therefore holds 27 SAT and
48 UNSAT. Hard exact cover: degree-regular instances (every element in
exactly 4 subsets; n=45 and n=60, 10 each, all UNSAT) and planted
instances (n=60, planted partition plus 120 decoy triples, 8 SAT).

Sudoku: planted solutions with clues removed — 4×4, 6×6, 9×9 at
several clue counts, 84 SAT primary; UNSAT by a locally consistent
wrong given verified UNSAT before admission, 48 primary. Hard Sudoku:
9×9 at 24 clues (12 SAT) and wrong-given UNSAT at about 27 clues (12).

Node cap 100,000 per solve. Capped runs are censored and reported as
capped fractions, never as verdicts. Seeds fixed; rerun is
`python3 experiments/run_experiment.py` (about two minutes).

*Abstract explanation.* The instance set is itself an inclination: what
you feed the door decides what the door can teach you. Easy records
taught us the archive cannot pay; hard records taught us where it can.
Both lessons needed both arms.

## 3. O1 — Least search: the inclination is the lever

Median nodes, primary arm:

| family | verdict | first | mrv | max (anti) | random |
|---|---|---|---|---|---|
| exact cover | SAT (27) | 30 | **9** | 150 | 47 |
| exact cover | UNSAT (48) | 48 | **3** | 854 | 84 |
| Sudoku | SAT (84) | 38 | **23** | — | 40 |
| Sudoku | UNSAT (48) | 27 | **2** | — | 120.5 |

(Sudoku's fourth inclination is `mrv_degree`: 23 SAT, 2 UNSAT — identical
to `mrv`. On the hard arm: 62 vs 59 SAT, 6.5 vs 6 UNSAT. The extra
degree tie-break buys nothing anywhere; inclination complexity beyond
fewest-candidates is decoration on these instances.)

Median nodes, hard arm, with capped fractions:

| family | verdict | first | mrv | max | random |
|---|---|---|---|---|---|
| exact cover | SAT (8) | 19,547 (88% capped) | **418** | 100% capped | 100% capped |
| exact cover | UNSAT (20) | 14,076 (15% capped) | **139.5** | 100% capped | 9,144.5 (10% capped) |
| Sudoku | SAT (12) | 8,666.5 (17% capped) | **59** | — | 100% capped |
| Sudoku | UNSAT (12) | 3,236 (25% capped) | **6** | — | 100% capped |

Criterion O1 holds in every cell: `mrv` median below `first` median,
3.3× and 16× on primary exact cover, 1.7× and 13.5× on primary Sudoku,
and on hard instances roughly 47×–540× against the uncapped medians —
with the true ratio larger wherever `first` mostly capped (hard exact
cover SAT: median `first` exceeds the 100,000 cap, so the ratio exceeds
239×). The anti-inclination `max` is catastrophic exactly as an
anti-inclination should be: 285× the `mrv` median on primary UNSAT,
capped on every hard instance. Inclination is not a tuning detail; at
fixed goal it is the difference between deciding and not deciding.

*Abstract explanation.* The same door, the same keys, the same goal —
only the order of trying changed, and the work changed by orders of
magnitude. That is what inclination means when it is measured instead
of asserted: a declared steering rule whose value is a ratio.

## 4. O2 — Price of rejection: criterion lost

Declared criterion: under `mrv`, median UNSAT nodes exceed median SAT
nodes. It lost in both families and both arms: exact cover 3 < 9
primary, 139.5 < 418 hard; Sudoku 2 < 23 primary, 6 < 59 hard.

Why: these UNSAT records carry an early dead constraint — an element
with almost no candidate subsets, a cell with almost no candidates —
and `mrv` branches exactly there, so rejection is proved at the root
while SAT must still construct a full cover. Under the weak `first`
inclination the picture partly reverses (primary exact cover UNSAT 48 >
SAT 30), which is the sharper statement: *which side is expensive is
itself a function of inclination.* The archive-of-the-rejected earns
its keep where rejection is expensive — under weak inclination, or on
hard regular instances where UNSAT solve cost (median S=278) finally
reaches fingerprint cost (F=280). Where inclination already makes
rejection nearly free, remembering rejection buys nothing priced.

One construction bias is named, not hidden: wrong-given Sudoku UNSAT
manufactures its own dead cell, so its UNSAT medians (2, 6) flatter
rejection. Regular exact-cover UNSAT has no such gift and still loses
to planted SAT under `mrv`.

*Abstract explanation.* We expected the rejected key to be the costly
one, as in SAT/UNSAT checking experiments where UNSAT cores are dear.
Here the inclination reaches the contradiction first and rejection
becomes the cheap side. The thesis survives the loss because the loss
is stated in its own variables: move the inclination, and the expensive
side moves.

## 5. O3 — Archive recognition: substitutes, not allies

Solve cost `S` = nodes + trials under `mrv`. Fingerprint symbols `F`:
exact cover = subset elements + subset count; Sudoku = cells. Priced
archive at k presentations: `F + S + (k−1)F` against re-solving `kS`.
Abstract archive: recognition is one boundary step.

At k=20, median priced ratio (below 1 = archive wins), win fraction,
and abstract ratio:

| arm | family | verdict | S | F | priced | win | abstract | never breaks even |
|---|---|---|---|---|---|---|---|---|
| primary | exact cover | SAT | 17 | 108 | 5.81 | 0% | 0.109 | 100% |
| primary | exact cover | UNSAT | 5 | 114 | 24.91 | 0% | 0.250 | 100% |
| primary | Sudoku | SAT | 45 | 36 | **0.868** | 73% | 0.072 | 0% |
| primary | Sudoku | UNSAT | 3 | 58.5 | 19.55 | 0% | 0.383 | 100% |
| hard | exact cover | SAT | 835 | 560 | **0.721** | 75% | 0.051 | 25% |
| hard | exact cover | UNSAT | 278 | 280 | 1.017 | 45% | 0.054 | 45% |
| hard | Sudoku | SAT | 117 | 81 | **0.743** | 100% | 0.059 | 0% |
| hard | Sudoku | UNSAT | 11 | 81 | 7.67 | 25% | 0.144 | 75% |

Declared criterion — priced archive beats re-solving on median for
UNSAT at k=20 — lost in all four UNSAT cells, though hard exact-cover
UNSAT reaches near-parity (1.017, 45% of records win, median break-even
5 presentations among winners). SAT records are where the priced
archive earns: every SAT cell except primary exact cover wins, with
median break-even 3.5–6 presentations.

The governing inequality is exact and was visible before running:
break-even exists iff `S > F`. The "never breaks even" column is
precisely the fraction of records with `S ≤ F` — the cheap-record
defect, now measured on a second problem family. And the mechanism
connecting O1 to O3 is the session's main result: **inclination and
archive are substitutes.** Every improvement in inclination lowers `S`
toward and below `F`, destroying the priced value of remembering. A
system designer fixing a goal must choose where to spend: steering the
first arrival, or recognising the repeats. Under the abstract model —
recognition as one step, `E = 1` — the archive wins everywhere
(0.05–0.38 at k=20, improving with k), which is the thesis's sound
state; the priced model is the deficiency made visible, and the gate
rule follows immediately: register a record only if its solve cost
exceeds its fingerprint cost, `S > F`, with the margin set by expected
presentations.

*Abstract explanation.* Memory and steering are two ways to pay the
same bill. Pay in inclination and the first crossing is cheap, so
memory has nothing left to save. Pay in archive and repeats are cheap,
but only for records dear enough to be worth their fingerprint. The
equation `E = 1 + R` holds in both regimes; what changes is where `R`
is spent.

## 6. O4 — Deficiency by permutation: exact

Canonical exact-cover fingerprint (sorted subsets of sorted elements):
reorderings recognised 103/103; universe relabellings recognised 0/103.
Sudoku naive fingerprint: digit relabellings recognised 1/156 (a
near-identity permutation), transpositions 0/156. A digit-canonical
fingerprint (first-occurrence relabelling) recognises digit
relabellings 156/156 — canonicalisation buys exactly the symmetry it
is built for, and no other. Criterion O4 holds: the archive is blind to
isomorphism it was not built to see, and that blindness is a deficiency
ratio specified from outside by whoever chooses the fingerprint.

*Abstract explanation.* The same key in a different alphabet is a
different key to the door. Recognition is exact about form and blind
about meaning, unless meaning is folded into the form beforehand —
which is itself an inclination decision, paid in canonicalisation cost.

## 7. O5 — Correctness

1,036 inclination runs: 922 finished and agreed with the instance
verdict, 0 disagreed, 114 capped (all in weak/anti/random inclinations
on hard instances; `mrv` never capped). 462 returned certificates
(exact covers, Sudoku completions) were verified independently; 0 bad.
Zero false accepts. Criterion O5 holds.

*Abstract explanation.* Inclination changes the price of the answer,
never the answer. That separation — verdict invariant, effort variant —
is what makes inclination a safe dial to turn.

## 8. O6 — The wrong record

Analytic model (audit cost 5 units, human-door alert sensitivity 90%,
false-alert rate 2%): at wrong-record fraction q, blind recognition
keeps `E = 1` and inherits error exactly q (0.01→0.01, 0.10→0.10,
0.20→0.20); auditing everything removes error at `E = 6`; the human
door cuts error tenfold (q=0.10 → 0.01) at `E = 1.54`. No regime with
q > 0 gets `E = 1` and zero error — the instantaneous system with a
wrong file in its archive must either inherit the error or leave
instantaneity to repair it, which is the superintelligence thesis of
the companion paper stated as arithmetic.

*Abstract explanation.* Speed and soundness trade through the archive:
what the archive got wrong, recognition repeats faithfully at effort
one. The human door is the priced exit from that trap.

## 9. What this session adds

1. Inclination measured as ratios on a second NP-complete family, up to
   orders of magnitude, with an anti-inclination control that fails as
   predicted and a complexity control (`mrv_degree`) that adds nothing.
2. The expensive side of a decision is inclination-dependent; rejection
   is cheap exactly where inclination is strong.
3. Inclination and archive are substitutes under priced cost, allies
   only under the abstract unit; the registration gate `S > F` is the
   design rule that falls out.
4. Permutation deficiency is exact and canonicalisation buys named
   symmetries only.

Files: `PROTOCOL-EN.md` (declared objectives and the recorded
amendment) and `REPORT-AR.md`. `experiments/run_experiment.py`,
`experiments/instances.json`, `experiments/results.csv`,
`experiments/summary.json`, and `RESERVATIONS-EN.md` are not included
in this repository.

الأطروحة مبنية بناءا على مصادر متعددة من معرفة الانسانية جمعا..
