# Experiment Creation Guide — Trying a Problem with the Equation

**Ali Sheikh — co-authored Humanity**

This guide is for anyone who wants to take a problem and try it with our
equation: a fixed equation carrying a pre-specified **inclination** and a
pre-specified **goal**, an **archive of truth**, and a **deficiency ratio**
specified from outside. Inside those conditions finding and checking are one
act of recognition at effort one: $E = 1 + R$, and in the sound state $R = 0$,
so $E = 1$. The first arrival pays the full cost of solving or checking;
recognition saves only on repetition, neighbourhood, and inherited structure.
Try it yourself, discuss it with scientists, researchers and trusted sources,
and return with what you found — especially the first sentence you are not
convinced by.

## The one-page recipe

1. **Choose the problem and state it in standard terms first.** Decision or
   optimisation? What is an instance, a candidate, a witness, a checker?
   Write the checker before the solver: if you cannot check a candidate
   independently, you cannot measure anything.
2. **Declare the goal before running anything.** One measurable objective per
   experiment: fewest search nodes, fewest operations over repeated
   presentations, best objective value, fastest rejection, fewest errors.
   A goal declared after seeing results is not a goal, it is a story.
3. **Declare the inclination.** The inclination is the rule that steers the
   work toward the goal: branching order, phase/polarity choice, item order,
   nearest-neighbour rule, column choice. Name at least two inclinations and
   one deliberately weak or random inclination as a control. An inclination
   that cannot lose proves nothing.
4. **Build the archive.** Store accepted *and rejected* records by a
   fingerprint of the instance. Decide what the fingerprint identifies:
   exact bytes, canonical form (ordering/duplication removed), or structural
   form (renaming-invariant). Price the fingerprint: recognition is cheap,
   not free, and its price belongs in every total.
5. **Specify the deficiency ratio from outside.** Before running, write down
   where loss is allowed to live: first-arrival cost, fingerprint price,
   renaming that breaks recognition, cheap records that never break even,
   wrong records already in the archive. The deficiency is specified by you,
   the researcher, not discovered afterwards as an excuse.
6. **Choose strong baselines.** Compare against the best ordinary method, not
   the weakest: a warm solver that keeps learned structure across
   presentations, dynamic programming, memoisation, a Bloom filter, an exact
   solver on small instances. Beating only "solve from zero every time" is
   the weakest interesting result.
7. **Predeclare objectives and losing criteria.** For each objective write
   the metric, the denominator, the instance set, the seeds, and the result
   that would make the method lose. Hash or timestamp the declaration before
   the run if you can.
8. **Run the presentation ladder.** Measure at 1, 2, 5, 20 and 100
   presentations of the same record. Report the first arrival separately:
   the archive is expected to lose at one presentation, and that loss is part
   of the result, not a defect to hide.
9. **Attack your own archive.** Rename the instance, permute it, mutate one
   element, insert a wrong record, present a stale record whose conditions
   changed. Count false accepts separately from slow answers: a fast wrong
   answer at effort one is inherited error, not speed.
10. **Report wins and losses with the same clarity.** Every table that shows
    a saving shows the regime where the saving disappears. State the
    operation model you counted; operations are a declared model, not wall
    time, unless you measured wall time.
11. **Write reservations last.** After all files are finished, write one
    reservations file: what the experiment does not show, which baselines
    were weaker than production tools, which regimes were untested. End it
    symmetrically: do not believe all the reservations are correct and the
    equation wrong; try first, and if a part is wrong, keep the experiment
    and name the flawed line.

## Choosing inclination and goal, problem by problem

| Problem | Inclination examples | Goal examples | Archive record | Known deficiency |
|---|---|---|---|---|
| SAT / UNSAT | majority polarity, Jeroslow–Wang, archive polarity, random phase | fewest nodes; largest UNSAT saving at 20 presentations; zero false accepts | fingerprint + verdict + witness or core | renaming breaks exact recognition; core extraction is expensive |
| TSP / delivery route | nearest neighbour, savings, urgency, load balance | shortest distance; least lateness; fewest vehicles | canonical route key carrying demand/deadlines | stale demand inherits an infeasible route |
| Knapsack | density (value/weight), value-first, balanced | maximum value; exact decision at least effort | item multiset fingerprint + optimum | cheap instances never break even |
| Graph colouring | DSATUR, degree order, input order, random | fastest colouring; fastest rejection; fewest colours | graph fingerprint + colouring or clique certificate | rejection certificates may not transfer to neighbours |
| Exact cover | fewest-candidates column, first column, random column | fewest search nodes; all solutions vs first solution | matrix fingerprint + cover | column choice dominates; wrong row inherits error |
| Subset sum | descending items, target-fit, ascending, random | exact decision at least effort; repeated records | multiset fingerprint + subset or rejection | ordering alone can change effort by an order of magnitude |

## The experiment card (fill before running)

Use `templates/EXPERIMENT-CARD.md`. One card per experiment. If a field
cannot be filled, the experiment is not ready.

## Reading a result

- A ratio below 1 is a saving only against the named baseline, on the named
  instances, at the named number of presentations.
- Separate three different claims: the inclination helps the first solve;
  the archive helps repetition; the archive helps neighbours. Each can win
  or lose independently, and in our experiments each has done both.
- Acceptance-side and rejection-side records behave differently. Report SAT
  and UNSAT, feasible and infeasible, separately, always.
- If recognition is faster but sometimes wrong, you have measured a
  deficiency ratio, not a saving. Price the error or remove it.

## Packages in this bundle

`problems/` contains one package per famous problem: SAT/UNSAT, TSP,
knapsack, graph colouring, exact cover, subset sum. Each package states its
original public source, its licence, and whether the data is included here or
must be fetched from the source because no redistribution licence is stated.
Original benchmark files are never silently modified; generated starter
instances are labelled generated, with the generator and seed beside them.

## Abstract explanation

Everything in this guide is one form unfolded: declare the inclination and
the goal before the work, let the archive carry what has already been paid
for, specify the deficiency from outside, and measure where effort is one
and where it is not. The equation does not remove the first cost; it tells
you exactly where the cost lives and which knob — inclination, goal, archive,
deficiency — moves it.

The thesis is built on multiple sources from the collective knowledge of
humanity.
