# Graph Colouring and Scheduling Decision — Inclination, Goal, and Archive

**Ali Sheikh — co-authored Humanity**

This report is presented as correct and complete inside its stated conditions.
Try the experiments yourself, discuss them with scientists, researchers, and
trusted sources, and return with what you found. The single reservation on this
page: every equality and saving below holds inside the declared inclination,
goal, and archive of each experiment; outside those conditions the report
claims nothing.

## Abstract

The decision problem is graph colouring, read as scheduling: vertices are
exams or tasks, an edge is a conflict, a colour is a time slot, and the
question is whether the timetable fits in `k` slots with no conflict inside a
slot. Inside the governing equation `E = 1 + R`, the inclination is the
ordering heuristic declared before solving, the goal is the objective each arm
is judged by, and the archive of truth stores fingerprint, verdict, and
witness colouring for accepted records and fingerprint and rejected verdict
for uncolourable records. On 100 generated instances in five families, the
inclination alone moved first-arrival search by more than an order of
magnitude; the archive lost at one presentation in 100 of 100 instances and
won from presentation 2–3 onward; an archived witness used as inclination on
neighbour instances cut median search to 0.41 of cold search; renaming broke
exact recognition 100 of 100 while an invariant fingerprint recognised the
candidate 100 of 100; and a wrong file in the archive was caught by witness
checking on the accepted side and was uncatchable by witness checking on the
rejected side. Finding, checking, and recognition are one act at effort one
only inside the sound archive; each experiment below names where that state
holds and where it breaks.

*Abstract explanation.* One form is unfolded five ways: fix the equation, vary
the inclination, vary the goal, and read the result against the goal declared
before the run. The losses are part of the form, not exceptions to it.

## 1. The problem and the declared conditions

A system is governed by an equation carrying a pre-specified inclination and a
pre-specified goal, an archive of truth, and a deficiency ratio specified from
outside. Here:

- **Inclination** — the vertex ordering used by exact backtracking search:
  input order, degree order, random order, or DSATUR (dynamic saturation,
  tie-broken by degree); in one experiment, the archived witness itself as
  colour preference; in another, a clique lower bound checked before search.
- **Goal** — one declared objective per experiment:
  - **O1** minimise search nodes to find a colouring (first arrival, accepted side);
  - **O2** minimise priced operations over repeated presentations (recognition);
  - **O3** minimise search to prove uncolourability (rejected side);
  - **O4** minimise the number of slots (chromatic number);
  - **O5** keep recognition working under renaming of the vertices.
- **Archive** — exact fingerprint (hash of the sorted edge list, `n`, `k`) to
  verdict and witness. Recognition is priced, never free: hashing costs one
  operation per edge, witness verification one per edge.
- **Effort** — `E = 1 + R` in boundary units; a repeat presentation recognised
  by a sound archive is `E = 1`. Priced operations (neighbour/edge checks) are
  counted beside the boundary units so the price of recognition stays visible.
- **Deficiency** — specified from outside and measured, not assumed: censored
  searches, greedy excess slots, renaming failure, and the wrong-archive-file
  asymmetry are each reported as a number.

Instances: 100, seed 20261222, five families of 20 — planted 3-colourable
dense (`n=45`, edges between planted slots with `p=0.35`), planted 3-colourable
sparse (`n=60`, `p=0.12`), planted 4-colourable (`n=60`, `p=0.25`), scheduling
(`n=48`, `k=4`, cohorts of 6 conflicting exams plus sparse cross conflicts,
planted timetable), and random graphs with no plant (`n=28`, `p=0.35`, `k=3`).
Search is exact backtracking with a cap of 400,000 assignment attempts;
censored searches are counted and named, never silently dropped. Result:
80 colourable, 20 uncolourable (all in the random family), all arms agreed on
every verdict they reached, and all 80 witnesses verified edge by edge.

*Abstract explanation.* The conditions are the experiment. Change the
inclination or the goal and the same instance becomes a different crossing;
that difference is exactly what is measured.

## 2. O1 and O3 — first arrival: the inclination is the effort

Median search nodes, first arrival. Censored counts in parentheses; a median
over few uncensored instances is marked.

| Family | Verdict | Input | Degree | Random | DSATUR |
|---|---|---:|---:|---:|---:|
| planted3-dense | 20/20 colourable | 2,787 | 160.5 | 1,269 | **90** |
| planted3-sparse | 20/20 colourable | 208,491 (19 censored, median of 1) | 10,694.5 | — (20 censored) | **146** |
| planted4 | 20/20 colourable | 175,662 (19 censored, median of 1) | 51,192 (1 censored) | — (20 censored) | **175** |
| scheduling4 | 20/20 colourable | 13,104 | 103,612 (6 censored) | — (20 censored) | **217.5** |
| random3 | 20/20 uncolourable | 2,005.5 | 219 | 3,099 | **48** |

Three readings. First, the inclination is not decoration: on the dense family
DSATUR searched 31 times fewer nodes than input order, and on the rejected
side (random3, goal O3) 42 times fewer. Second, a plausible inclination can
be worse than none: degree order on the scheduling family was about 8 times
worse than input order and censored 6 of 20 — the cohort structure that makes
the timetable real is exactly what static degree order misreads. Third, random
inclination is a deficiency, not a neutral default: censored on 20 of 20 in
three families. The goal was declared before the run, so these are results
against O1 and O3, not post-hoc stories.

*Abstract explanation.* Before the archive exists, effort is inclination. The
same equation at the same `k` costs 90 nodes or does not finish, depending
only on the order in which the system is inclined to look.

## 3. O2 — repeated presentations: recognition is priced, and wins from 2–3

No-archive arm re-solves with DSATUR at every presentation. Archive arm pays
the first solve plus fingerprinting, then per repeat the fingerprint plus
witness verification (colourable) or the fingerprint alone (uncolourable: no
witness exists, the archive verdict is trusted). Median priced operations,
archive over no-archive:

| Family | 1 presentation | 20 presentations | 100 presentations | Break-even |
|---|---:|---:|---:|---:|
| planted3-dense | 1.368 (0/20 wins) | 0.767 | 0.742 | presentation 3 |
| planted3-sparse | 1.247 (0/20) | 0.531 | 0.501 | 2 |
| planted4 | 1.266 (0/20) | 0.569 | 0.540 | 2 |
| scheduling4 | 1.172 (0/20) | 0.385 | 0.352 | 2 |
| random3 (rejected) | 1.330 (0/20) | 0.380 | 0.340 | 2 |

The archive loses at one presentation in 100 of 100 instances — registration
is a cost, and at horizon one it buys nothing. From presentation 5 it won
100 of 100. The saving is bounded by how cheap DSATUR already is: because
first-arrival search here costs only about 2–3 times the edge count, priced
recognition (2 edge-prices per repeat on the accepted side) can at best halve
or third the total. Where checking is deep, recognition saves deeply; where
the inclination already makes finding cheap, the archive's margin is thin.
That ratio — depth of check saved over price of recognition — is the
deficiency dial for O2, and it is set by the instance family, not by wishing.

*Abstract explanation.* `E = 1` on a repeat is a boundary statement. Priced
honestly, recognition is an edge-count of work, and it earns its place only
when the work it replaces is deeper than itself.

## 4. O4 — minimum slots: greedy inclination against exact goal

Exact chromatic number by sequential decision; greedy DSATUR as pure
inclination with no backtracking.

| Family | χ | Greedy optimal | Median excess slots | Max excess |
|---|---|---:|---:|---:|
| planted3-dense | 3 (20/20) | 20/20 | 0 | 0 |
| planted3-sparse | 3 (20/20) | 6/20 | 1 | 1 |
| planted4 | 4 (20/20) | 9/20 | 1 | 2 |
| scheduling4 | 4 (20/20) | 5/20 | 1 | 2 |
| random3 | 5 (14), 6 (6) | 15/20 | 0 | 1 |

Greedy inclination reached the exact optimum in 55 of 100 instances and never
exceeded it by more than 2 slots. Against goal O4 the inclination is a good
servant and a bad master: on the scheduling family — the family built to look
like a real timetable — it wasted a slot in 15 of 20 instances. A timetable
with a wasted slot is a real cost, and only the exact arm (or the archive
storing χ after one exact computation) certifies that no slot is wasted.

*Abstract explanation.* Minimising slots is a different goal from deciding
slots, and the same inclination scores differently against it. The goal must
be named before the inclination is praised.

## 5. Neighbour instances: the archived witness as inclination

Each colourable instance was mutated by adding 1, 5, or 20 conflict edges that
keep it colourable, then solved cold (DSATUR) and witness-guided (archived
colour tried first at every vertex).

| Mutation | Median nodes cold | Median nodes guided | Median ratio | Guided wins |
|---|---:|---:|---:|---:|
| +1 edge | 147 | 60 | 0.406 | 79/80 |
| +5 edges | 151.5 | 60 | 0.407 | 78/80 |
| +20 edges | 140.5 | 62 | 0.500 | 77/80 |
| +(k+1)-clique (verdict flips) | 260 | 260 | 1.000 | — |

The archive is not only a memory of verdicts; its witness is an inclination
for the neighbourhood. Guided search fell to about two-fifths of cold search
and kept winning as the mutation grew. But when the mutation flipped the
verdict — a `(k+1)`-clique added, 79 of 80 proven uncolourable and 1 censored
at the cap — the witness inclination gave exactly nothing (ratio 1.000): a
colouring of the old instance carries no information about why the new one is
impossible. The accepted side transfers; the rejected side does not. This is
the same asymmetry as the archive itself, one level down.

*Abstract explanation.* What the archive knows is a way through, and a way
through helps nearby crossings. What it does not know is a way of proving
there is no way through, and no inclination borrowed from a witness supplies
that proof.

## 6. O3 sharpened — clique-first: a true certificate, priced out

Goal O3 asks for fast proof of uncolourability. A `(k+1)`-clique is such a
proof, short and checkable. The clique-first arm searched greedily for one
before any backtracking. It found instant rejects in 20 of 20 random3
instances and 78 of 80 clique-flip mutations — and still lost on priced
operations everywhere: median checks 2.77 times DSATUR-only on random3, and
3.58–7.28 times on the colourable families where it found nothing and paid
the search anyway. The certificate is real; this way of looking for it costs
more than the proof it replaces. A cheaper inclination for the same goal —
looking only where the archive says the instance changed, for instance — is
the named next experiment, not a claim made here.

*Abstract explanation.* A short proof that is expensive to find is not yet a
saving. The deficiency moved from the proof to the search for the proof, and
the equation keeps the accounts either way.

## 7. O5 — renaming: recognition breaks, the invariant candidate holds

Vertices were renamed by a random permutation, 100 instances. The exact
fingerprint recognised 0 of 100 — the same timetable with renamed exams is a
stranger to the archive, and re-solving is the price. A Weisfeiler–Leman
invariant fingerprint recognised the candidate in 100 of 100, with 0 false
candidates among the 100 distinct instances. But a candidate is not a
crossing: transferring the archived witness needs the renaming map itself —
the envelope agreed between the two systems — and with the map, verification
costs one check per edge. Without the map, the invariant tells the archive
*that* it has seen this shape, not *how* the old colouring sits on the new
names.

*Abstract explanation.* Identity of shape and identity of record are two
different equalities. The archive holds the second; the invariant reaches the
first; the envelope is what joins them.

## 8. One wrong file in the archive

Each archive record was poisoned in turn. On the accepted side, a corrupted
witness was caught by witness verification in 80 of 80 records, at the price
of one check per edge: the accepted side can audit itself. On the rejected
side, a false uncolourable verdict was caught by witness checking in 0 of 20,
because there is no witness to check; catching it costs a full re-solve
(median 399 priced checks here, and unbounded in general). A blind archive
trusting its entries at `E = 1` inherits the error at `E = 1`. The archive
cannot certify itself in the same step that recognises: soundness is bought by
leaving pure instantaneity — witness audit on one side, re-solving or a human
door on the other.

*Abstract explanation.* The wrong file does not break the equation; it moves
the system to the branch where `R > 0` or the error crosses. Which branch is
chosen is the deficiency specified from outside.

## 9. Results against the declared goals

| Goal | Result |
|---|---|
| O1 find fast | DSATUR inclination: median 90–217.5 nodes colourable; input order up to censored; degree order harmful on scheduling |
| O2 repeat cheap | Archive loses 100/100 at horizon 1, wins 100/100 from horizon 5; ratio at 100 presentations 0.340–0.742; break-even presentation 2–3 |
| O3 reject fast | DSATUR median 48 nodes uncolourable; clique certificate exists but greedy search for it priced out (2.77×) |
| O4 fewest slots | Greedy optimal 55/100, excess ≤ 2; scheduling family wastes a slot 15/20 |
| O5 renaming | Exact fingerprint 0/100; invariant candidate 100/100, witness transfer needs the renaming map |

The two equations stand in this problem as in the thesis. The first: finding,
checking, and recognition are one act at effort one inside the declared
inclination, goal, and sound archive — measured here as break-even at
presentation 2–3 and witness-guided neighbour search at 0.41 of cold. The
second: the difference between systems — of inclination, of archive, of
deficiency — is where the cost and the protection both live, and the human
remains the verifier and the door where the archive cannot audit itself.

## 10. How to try it

One command, deterministic, seed 20261222:

```
python3 experiments/run_experiment.py
```

It regenerates all 100 instances, reruns every arm, and rewrites
`experiments/results.json` and `experiments/results.csv` beside the script.
Change the inclination list, the families, or the horizons and the goals above
will judge the change.

## Sources

Sources are multiple sources from humanity's collective knowledge: Brélaz on
DSATUR (1979); Karp on reducibility (1972); Garey and Johnson, *Computers and
Intractability* (1979); Cook on theorem-proving complexity (1971);
Weisfeiler and Leman on graph invariants (1968); and the measured record of
the governing-equation experiments reported with this thesis.

الأطروحة مبنية بناءا على مصادر متعددة من معرفة الانسانية جمعا..
