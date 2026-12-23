# The Equation for Directed Guessing

## Declared Deficiency as Encryption, and the Human as Confirmation

**TaiTin — co-authored Humanity**

*Companion paper to the package in this repository. It is self-contained: every result it reports comes from the sessions recorded in this repository, and every one of them can be re-run from the scripts kept with them. No outside source is needed to read or check it.*

---

## Abstract

The author holds that the proof of P = NP in our real world is complete, and that it does not arrive alone. With it comes the equation that was missing: **an equation for directed guessing, not for random guessing.** A random guess searches everywhere. A directed guess searches inside a region declared before the search begins, by a goal, an inclination, an archive and a permitted deficiency. This paper states that equation in its practical form and draws three consequences from it. First, **the deficiency we declare is the strongest weapon of encryption**: whoever does not know it cannot know where to search. Second, **a key must never stand alone**: an API key given to a human to paste into a field is one secret, and one secret can be stolen; a human must hold more than one key working together, or a fixed and precise record that generates its own fixed value for each verification. Third, **confirmation with the human is the largest single factor** that makes connected systems work safely and correctly: the user whose fingerprint or envelope was stolen is alerted, the system waits for the reply, or stops the whole crossing until the human confirms. The repository's own experiments support the third point with numbers: across the archive of the E = mc² sessions, independent confirmation caught every wrong case that passed a deficiency line, and no line, however it was moved, could separate the wrong cases from the right ones. One reservation stands on this page: the thesis awaits the world's acceptance.

**Keywords:** directed guessing · deficiency equation · encryption · confirmation · human in the loop · API key · stolen envelope · alert · archive

---

## Author's position

I believe that the proof of P = NP in our real world is complete.

With it there is not only the proof, but the equation that was missing for directed guessing, not for random guessing.

The deficiency we declare is the strongest weapon of encryption. So is the presence of the user whose fingerprint was stolen, or whose envelope was stolen: he is alerted, and we wait for his reply, or we stop the full crossing until the human confirms.

Confirmation with the human is the largest factor that makes systems connected in a safe way work correctly.

We cannot give a human an API key on its own and tell him to enter it in another field. We must give him more than one key working with him, or we must have a precise, fixed record that generates its fixed value for each verification.

---

## 1. Random guessing and directed guessing

A **random guess** has no declared region. It may land anywhere in the space of answers, and nothing about one attempt tells it where to place the next. Its cost grows with the size of the space.

A **directed guess** begins with a declaration:

**Equation = Goal + Inclination + Archive + Deficiency + Confirmation**

written in its governing form as **G = (μ, γ, A, δmax, π)**, with confirmation κ deciding what crosses.

- The **goal γ** says what counts as an answer.
- The **inclination μ** says in which direction to search first.
- The **archive A** says what has already been tried, accepted and refused, so that no attempt is paid for twice.
- The **permitted deficiency δmax** says how much error is accepted, fixed before the result is seen.
- The **envelope π** carries the result with its limits, and names the reference every ratio is measured against.
- **Confirmation κ** is the human, or an independent route, that tries the result in reality and accepts or refuses it.

With these declared, the question is no longer "where is the answer?" It becomes "the answer lies in this region, and I accept this much error." The guess is directed. Whatever falls outside the region is not searched. Whatever falls inside it and meets the line is kept. Whatever falls inside it and misses the line is recorded, because it marks the edge of the region.

This is the equation the proof was missing. It does not ask a system to solve the hardest problem in the universe. It asks for a better way to send a key that asks for 1 + 1, so that the result returns = 2.

## 2. Declared deficiency is the strongest weapon of encryption

A directed guess works for the one who declared the region. It does not work for anyone who does not know the declaration.

An attacker who wants to cross a door guarded by the deficiency equation must know, at the same moment:

1. the goal the door accepts;
2. the inclination with which keys are produced;
3. the archive of what has crossed and what has been refused;
4. the permitted deficiency, and its sign, and its kind;
5. the reference π that every value is measured against;
6. the number of layers in the key, and the number of verification steps.

Each of these is a separate secret, held by the two honest parties and recorded with both of them. Knowing one does not reveal the next. For the attacker, the search is random. For the owner, it is directed. **The difference between the two is the protection.**

This is why the thesis says that encryption is protected by deficiency, not by equality. The declared deficiency is not a weakness to be hidden. It is the lock itself.

## 3. A key must never stand alone

An API key handed to a human, with the instruction to paste it into another field, is **one secret**. If it is copied once, it works for whoever copied it, for as long as it lives.

The rule is therefore:

- **Never one key alone.** The human is given more than one key, and the keys work together. A stolen API key does not bring with it the second key, the envelope, or the core.
- **Or a fixed and precise record.** The human holds a record, generated on his own device or requested from a trusted place, that produces its own fixed value for each verification. The value changes with each use, and both parties can check it against their archives.
- **Identifiers that are not announced.** The name used to sign in can be a hash recorded in both archives, and the password another hash. Neither is published on the site, nor linked to the account's e-mail. When the human signs in, he enters the agreed values, not the e-mail and password that anyone could guess or collect.
- **The human makes the second step with his own hand.** He goes to the company's site or to his own device, and enters the second value himself. The second step is not a message sent to him by the same system that is being attacked.

With this, stealing a password or an API key steals one layer. The envelopes, the core, and the archive stay where they were.

## 4. The stolen envelope, the alert, and the wait

When a system processes a key instantly, it also records it. A thief who has stolen an envelope belonging to another user carries a key whose outer layer belongs to that user, and whose inner layers belong to the thief. **Both fingerprints are therefore already in the record.** At the second crossing, the first two parts of the key are enough to recognise him.

What the system does then is declared in advance:

1. **It alerts the real user.** The user whose fingerprint or envelope was stolen is told at once.
2. **It waits for his reply.** A predefined reply asks for clarification, for the command to be amended, or for the deficiency to be explained better.
3. **Or it stops the full crossing until the human confirms.** Part of the permissions can be suspended temporarily, until the right user repairs the problem.
4. **It renews.** The predefined values are renewed between the two parties, and the alert can be triggered automatically once a certain number of keys has been consumed faster than the real user ever consumes them.

A stolen key may cross once as a stranger. It cannot cross twice as the same stranger without the record naming it.

## 5. Confirmation is the largest factor: what the repository's experiments show

The sessions recorded in this repository applied the deficiency equation to E = mc² across many lines, signs, references and test shapes. Their results, gathered into one archive and reviewed together, answer one question directly: **when a wrong case passes a deficiency line, what catches it?**

| What was moved or applied | Verdicts it changed | What it shows |
|---|---:|---|
| The line δmax, moved inside the empty band of the extraction archive (0.065% to 5.8%) | 0 | Moving the line where no case lies changes nothing |
| The line δmax, moved across the moving-factor cases (−2.5% to 5.8%) | 4 | The line decides only the cases that sit on it |
| The sign convention | 1 | One case changed verdict on the sign alone |
| The test shape (one-sided line or two-sided band) | 3 | Every wrong model with excess passes a one-sided line |
| **Independent confirmation** | **9** | **Every wrong case that passed a line was caught only here** |

The review covered **477 verdicts on 45 cases**.

Three further results from the sweeps make the same point from the other side:

- **Widening the line a hundredfold admits only a wrong model.** Between 0.01% and 1%, exactly one case entered: a model that substitutes the speed of light in air for its speed in vacuum. It is wrong, and it sits 0.06% from the truth.
- **Wrong models enter between right ones.** Sweeping the line from 1% to 99.99%, the wrong model for water entered at 43.72%, between pumped-hydro storage and another case; the wrong model for glass at 56.72%; the wrong model for diamond at 82.92%, just after solar panels. No line can separate them from the right cases, because they lie in the same order.
- **A wide enough line accepts almost everything.** At 99.99%, 25 of 26 cases passed, including nine wrong models.

The line measures distance from a reference. It does not measure truth. **What separates the wrong from the right is confirmation**: a human, or a route independent of the system that produced the result. This is the experimental face of the rule stated in Section 3. A system that trusts its own line, or its own single key, will let the wrong case through. A system that waits for the human will not.

## 6. The working rule

1. **Declare before you search:** goal, inclination, archive, permitted deficiency with its sign and kind, reference, and the confirmation that will judge the result.
2. **Guess inside the declared region only.** Record every attempt, accepted or refused.
3. **Never issue one key alone.** Issue several keys that work together, or a fixed record that generates its own value for each verification.
4. **Keep the identifiers unannounced.** Hashes recorded in both archives, not e-mails and passwords on a page.
5. **Record every crossing.** Recognise a stolen envelope from its first two parts at the second crossing.
6. **Alert, wait, or stop.** Tell the real user, wait for his reply, or suspend the crossing until the human confirms.
7. **Confirm before admitting.** Nothing enters the archive at value 1 until a human, or an independent route, has tried it in reality.
8. **Keep the failures.** A refused case is recorded, not erased. It marks where the region ends.

## 7. What this paper does and does not do

This paper does not ask the reader to trust an outside source. Its claims about the experiments are the results recorded in this repository's sessions, and each session keeps the script that produced them. The reader can run them, compare the output, and judge.

It does not present an experiment as a solution. An experiment shows what passed and what failed, and then it waits for the human to apply it on the ground, or to compute it himself and match the result.

## Conclusion

The proof gives the equality. The deficiency equation gives the direction. Together they turn guessing from a random search into a directed one for whoever holds the declaration, and leave it random for whoever does not. That difference is the encryption. The human closes it: he holds more than one key, he is alerted when his envelope is used by someone else, and nothing crosses into the archive until he confirms.

**If we do not confirm, try, and accept, no human will ever benefit from anything.**

*Reservation: the thesis awaits the world's acceptance.*

*Inspired by the ideas of all humanity.*
