# How to Use AI with Deficiency Equation

TaiTin — co-authored Humanity

An AI answer can be fluent, fast, and wrong in exactly the place where the user needed it to be right. The usual remedy is to write a longer prompt. Length, however, is not control. A prompt can contain every detail the user remembers and still leave unstated the purpose of the work, the direction in which doubtful choices should lean, the material the answer may rely on, the amount of error that can be tolerated, and the test by which the result will be accepted or rejected.

The deficiency equation turns those missing decisions into a declaration made before the work begins:

> Equation = Goal + Inclination + Archive + Deficiency + Confirmation

In governing form:

> G = (μ, γ, A, δmax, π), with confirmation κ at the door.

Here γ is the goal, μ is the inclination, A is the archive, δmax is the permitted deficiency fixed before measurement, π is the denominator or reference against which deficiency is counted, and κ is confirmation: the person or procedure that tries the result in reality, under a check declared before the result is seen, and accepts or rejects it.

Used with AI, the equation is not decoration around a prompt. It is the difference between asking a model to produce words and assigning it a task whose success can be recognized.

## 1. Declare the goal before asking for the answer

The goal γ states what the result must make possible. It is not the topic, and it is not the format alone.

“Write about bank interest” names a topic. “Explain the mechanisms by which interest can harm a borrower, separate them from the benefits of credit, and leave me able to examine one real contract” names a goal. The second declaration tells the AI what would count as having done the work.

A usable goal answers three questions:

- Who will use the result?
- What decision or action will it support?
- What must the reader be able to do afterwards that they could not do before?

If the goal changes during the work, say so and declare the new goal. A silently moving goal makes every later judgment of quality meaningless, because the answer is being measured against a target that was never fixed.

## 2. Declare the inclination, because the AI already has one

Inclination μ is the direction in which the work leans when the evidence does not settle every choice. Every answer leans somewhere: toward caution or speed, toward the seller or the buyer, toward confirming the user's opinion or toward finding the flaw in it.

If the user does not declare the inclination, the model supplies its own, usually the inclination most common in its training or most likely to please the person asking. That hidden lean is often the real author of the answer.

Declare it in one sentence:

- “Lean toward finding the flaw in our own work, not toward confirming it.”
- “Lean toward the person who bears the cost of a wrong answer.”
- “Lean toward the simplest explanation that still survives the examples.”
- “Lean toward action that can be reversed, and name what cannot be reversed.”

Inclination is not bias to be ashamed of. It is a factor to be named, so that it can be examined, changed, and measured. In an experiment, moving the inclination while holding the other factors fixed is often the fastest way to discover which factor was doing the work.

## 3. Bound the archive

The archive A is the material the answer may rely on: documents supplied by the user, named sources, prior results, data files, or the model's general knowledge. An unbounded archive lets the AI mix memory, invention, and evidence in one fluent paragraph, with no way for the reader to tell which sentence came from where.

Bound it explicitly:

- “Use only the attached reports. If a number is not in them, say it is absent.”
- “Use published sources and name them. Do not invent a citation.”
- “You may use general knowledge for explanation, but every number must come from the supplied table.”
- “Treat the earlier draft as material to revise, not as evidence that its claims are true.”

The archive also includes what must not enter: private data, unrelated files, and conclusions from a different task. A smaller, named archive is easier to verify than a large, silent one. When the archive grows, record what was added and when, so a later reader can reconstruct why the answer changed.

## 4. Fix the permitted deficiency before measuring

Deficiency δ is the measured distance between the result and the declared goal, counted against a declared denominator π. The permitted deficiency δmax is the largest distance the user accepts for this purpose, and it must be fixed before the result is seen. A line drawn after seeing the result will always be drawn where the result already stands.

Deficiency needs a denominator. “Mostly correct” is not a measurement. These are measurements:

- wrong claims divided by all claims checked;
- cases failed divided by all cases in the declared set;
- cost above the reference divided by the reference cost;
- required items missing divided by all required items.

The same result can carry different deficiencies under different denominators, and both readings can be correct. That is why the denominator is declared, not discovered afterwards. A result that fails under the denominator that matters to the person bearing the cost has failed, however well it reads under another.

Set δmax according to consequence, not according to hope. A draft for private thinking can tolerate a wide line. Instructions that move money, publish a claim, or touch another person's safety need a narrow line and a stronger confirmation. The equation does not choose the line for the user; it forces the user to admit that a line was chosen.

## 5. Put confirmation at the door

Confirmation κ is the factor that keeps the loop from closing on itself. The AI that produced a result cannot be the only witness that the result is good. Confirmation means a check declared in advance, performed by a person or procedure other than the act of generation, with the power to reject.

Confirmation can take many forms:

- rerun the script and compare the output byte for byte;
- check every number against its source and denominator;
- test the instructions on a small case whose answer is already known;
- plant a deliberate error and confirm that the review catches it;
- give the package to a person who did not make it and watch where they stop;
- try the recommendation in reality on the smallest scale that can fail safely.

Record both outcomes. A rejected result is not waste; it is the archive learning where the door is. A confirmation that has never rejected anything has not yet shown that it can.

Zero failures in a sample does not prove a zero failure rate. It gives an upper bound that shrinks as the sample grows. State the sample beside the claim, every time.

## 6. The working declaration

Before a substantial AI task, write the declaration in this form and give it to the model with the task:

> Goal γ: what the result must make possible, and for whom.
>
> Inclination μ: the direction doubtful choices should lean, and why.
>
> Archive A: the material that may be relied on, and what must not enter.
>
> Permitted deficiency δmax: the line fixed now, with its denominator π.
>
> Confirmation κ: who or what will try the result, by what check, with power to reject.
>
> Required result: the files, form, and evidence to return.

Then add the working rules that keep the declaration alive:

- State a prediction before running anything, and mark whether it is known in advance or genuinely open.
- Move one factor at a time. If the goal, archive, and inclination all change together, nothing learned can be attributed to any of them.
- Every number returns beside its denominator and reference.
- A failure is reported as a method to avoid, with the case preserved, not hidden.
- If the check cannot fail, it is not a check. Replace it before trusting the result.
- Do not redefine a rule after seeing the result. A changed rule begins a new trial, declared as such.

## 7. A small example

Suppose the task is to summarize twenty experiment reports for a reader who will decide which method to reuse.

A weak prompt says: “Summarize these reports and tell me the best method.” The AI will lean toward the most confident report, mix numbers from different denominators, and recommend a method whose failures were never counted.

The declaration says instead:

> Goal γ: a reader can choose one method to reuse and can state what would make the choice wrong.
>
> Inclination μ: toward finding the flaw in our own reports, not toward confirming them.
>
> Archive A: the twenty named reports only. A number absent from them is reported as absent.
>
> Permitted deficiency δmax: at most one unsupported claim in twenty checked claims, π being the claims actually checked.
>
> Confirmation κ: every number is traced to its report and denominator by a second pass; one planted wrong number must be caught; the reader tries the chosen method on one known case before reuse.
>
> Required result: a table of methods with denominators, the failures preserved, and the losing condition for the recommendation.

The model may still err. The difference is that the error now has somewhere to appear: against the goal, against the archive, across the declared line, or at the door of confirmation. An error that can appear can be corrected. An error dissolved in fluency cannot.

## 8. What changes when the equation is used

The user stops being a consumer of answers and becomes the keeper of a door. The AI proposes; the declaration governs; confirmation decides what crosses into the archive as knowledge that may be reused. What crosses is not the whole answer by default. Acceptance is per claim, per key, per result that survived its check. The rest remains research, and its rejection is recorded as true history.

This also changes what a good AI session leaves behind. Not only a final text, but a declaration that can be frozen, an archive that can be named, numbers with denominators, failures preserved as methods to avoid, and a confirmation record showing what was tried and what returned. The next session begins from that archive instead of from memory of a conversation.

The equation does not make the AI truthful. It makes untruth expensive to hide, and it gives the human a declared place to stand: at the goal, at the inclination, at the line, and at the door.

هذا كان طلبا من المستخدم وهذه الجملة هي القصور المحدد لي فقط.
