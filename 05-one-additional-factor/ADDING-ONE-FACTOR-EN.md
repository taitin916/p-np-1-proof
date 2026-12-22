# Adding One Additional Factor to the Equation Helps Humans Benefit from Using It

*Companion paper to the Proof thesis (01), the Deficiency thesis (02), The Closing Circle (03) and P = NP When the Human Is the Processor (04).*

**Co-authored: Humanity**

## Abstract

The equation of the thesis has four factors: goal, inclination, archive and deficiency. With them, a system can find, check and measure. Yet a result that is correct inside a system does not by that alone benefit anyone. A calculator with a broken screen may add correctly, and still no one can use the sum, or even tell it apart from a wrong one. This paper adds one factor to the equation: **confirmation**, the step in which a human tries the result against reality, measures it, and accepts or refuses it. The equation becomes Goal + Inclination + Archive + Deficiency + Confirmation. We show that without confirmation a correct result and a wrong result look the same to the person who receives them; that confirmation does not require checking every result, because a declared sample with a declared bound is enough; and that confirmation turns the equation from a description of a system into a working method for anyone who uses artificial intelligence today. We also give the rule by which every factor, this one included, earns its place in the equation. If we do not confirm, try and accept, no human will ever benefit from anything. One reservation stands on this page: the thesis awaits the world's acceptance.

**Keywords:** confirmation · benefit · discovery and invention · artificial intelligence · deficiency · broken screen · sample · acceptance · P = NP = 1

## 1. Discovery and invention

Two readers can meet the same thesis and judge it by different measures.

- One reads it as a **discovery**: a way of seeing something that was already there. He asks: does this way of seeing let me see and use things better?
- The other wants an **invention**: something that did not exist before, forced into being because it exists in his imagination. He asks: where is it? Run it.

Both questions are legitimate. When a discovery is judged by the measure of an invention, or an invention by the measure of a discovery, the discussion turns in circles.

The plus sign in 1 + 1 = 2 did not invent the number one. It let us treat the same number in a different way: we read the first one, read on, read the second one, and arrive at 2 at once. The thesis is of the same kind. Its parts were known: the archive, the choice of method, the line fixed before measuring, the human who checks. What it offers is a form in which they work together and can be written down and measured by anyone.

## 2. The broken screen

A calculator adds faster than a human, but asks the human for different steps. The machine performs the addition and the addition is correct, but the human must see the result and confirm it.

Suppose the screen is broken. The calculation inside may still be correct: one plus one became two. The broken screen does not undo that. But the person in front of it cannot tell apart two machines:

1. a machine that calculated correctly, with a broken screen;
2. a machine that calculated wrongly, with a broken screen.

From outside, they are the same. In the language of the *Scope of Equations* (Abstract II, section 10.1), the receiver's representation T gives T(x) = T(y) while the question that matters gives p(x) ≠ p(y).

**Proposition 1 (No benefit without confirmation).** Let a system produce a result r, and let a receiver have no check of r against reality. Then the receiver cannot distinguish a correct r from a wrong r, and cannot act on r with any declared confidence.

*Argument.* Without a check, everything the receiver observes about r is the same whether r is correct or not. Any action taken on r is taken on both possibilities alike. ∎

The truth of r and the benefit of r are therefore separate. The *Scope of Equations* keeps them separate too (Abstract II, section 4.2): truth, evidence, value and recognition are different relations of one result. Confirmation is the factor that joins truth to benefit. It is the screen.

## 3. The fifth factor

**Definition 1 (Confirmation).** Confirmation κ is the step in which a human, by a check declared before the result is seen, tries a result against reality, measures it, and then accepts or refuses it. Both verdicts are written to the archive.

The equation becomes:

**Equation = Goal + Inclination + Archive + Deficiency + Confirmation**

Each factor answers one question:

| Factor | Question |
|---|---|
| Goal | What do I want? |
| Inclination | Which way do I move toward it? |
| Archive | What is already known, accepted and refused? |
| Deficiency | How much error do I accept, decided before I look? |
| **Confirmation** | **Did the result hold when a human tried it against reality?** |

The first four describe how a system reaches a result. The fifth decides whether anyone benefits from it.

## 4. Confirmation without checking everything

A human cannot confirm every result. A system may produce thousands of answers a minute. Confirmation therefore works by declared sampling:

1. Before running, declare the permitted deficiency δmax and the sample size n.
2. After running, draw n results at random and confirm each against reality.
3. Count the failures f. Report the observed rate f / n and its 95% Wilson interval.
4. Accept the batch only if the upper bound of the interval is at or below the line you declared, or state honestly that the sample is too small to establish it.

**Proposition 2 (What a clean sample establishes).** Zero failures in n confirmed results do not establish a failure rate of zero. They establish an upper bound, which shrinks as n grows.

*Example from the package.* In the Deficiency thesis, 100 random SAT instances were solved with zero failures. The 95% Wilson upper bound on the failure rate is still 3.70%. To support a line of 0.01% from a clean sample, roughly 38,000 confirmed results would be needed. The number of confirmations is part of the price of the claim, and it is known before the experiment begins.

## 5. Artificial intelligence today

Is there a supercomputer? Yes. Does it have deficiency? Yes. Can there be an absolute supercomputer? In theory, perhaps, but not in the form we picture or imagine. More likely, any manufactured system is flawed in its origin and cannot be both super and absolute.

We already have artificial intelligence, and we can reach positive results by using it. With the fifth factor, every use becomes an experiment:

1. **Goal:** write what you want from the model.
2. **Inclination:** write how you will ask: the method, the prompt, the tools.
3. **Archive:** give it what is already established, including what was refused before.
4. **Deficiency:** write how much error you accept, before you read the answer.
5. **Confirmation:** try the answer, or a declared sample of answers, against reality. Accept or refuse, and archive both.

Nothing in these steps requires the user to accept any claim about P and NP. They work for a student, a craftsman, a translator, a researcher, or anyone who hands work to a model and must answer for the result.

## 6. How a factor earns its place

Adding a factor raises a fair question: how do we know any factor belongs in the equation?

**Rule (Removal test).** A factor earns its place when removing it, with everything else held fixed (the same data, the same deficiency, the same problems), changes the measured outcome.

The rule applies to every factor and every working postulate of the thesis, the new factor included. For confirmation, the test is direct: run the same batch twice, once accepting every result as produced and once accepting only confirmed results, and compare the failure rate of what was accepted. Where removing a factor changes nothing, the record says so, and the factor is marked as a frame of reading rather than a working part. Either outcome enlarges the sphere, because either outcome is measured.

## 7. Conclusion

The four factors let a system reach a result. The fifth lets a human benefit from it. A correct calculation behind a broken screen is a truth no one can use or recognise. Confirmation is the screen: a human, a declared check, a sample with a known bound, a verdict, and an archive that keeps both the accepted and the refused.

If we do not confirm, try and accept, no human will ever benefit from anything.

*Reservation: the thesis awaits the world's acceptance.*

## Sources

The Proof thesis (01-proof-thesis); the Deficiency thesis (02-deficiency-thesis), section 8 and `experiments/`; The Closing Circle (03-closing-circle); P = NP When the Human Is the Processor (04-human-processor); *Scope of Equations*, Abstract II, sections 4.2, 6 and 10.1; Wilson, "Probable inference, the law of succession, and statistical inference" (1927); Rice, "The algorithm selection problem" (1976).

The thesis is built on multiple sources from the collective knowledge of humanity.
