# P = NP: The Proof, and the Greatest Value from an Equation with Deficiency

## Abstract

This is a conditional statement, not a proof of P = NP in the standard Turing-machine sense, which remains open. Inside an absolute system — an idealised recogniser whose archive is complete, analogous to an oracle world where P^A = NP^A — finding and checking are one act (E = 1). Built systems must pay to fill the archive; that cost is the deficiency, and it is what protects encryption. A system governed by an equation carrying a declared goal, a declared inclination, and an archive of truth finds and checks in one act of recognition: effort is E = 1 + R, and in the sound state R = 0, so E = 1. The applications built on the equality are determined by the goal, inclination, archive, and deficiency specified by the experimenter. That determination is not a contradiction of the equality; it is how the equality is used. This paper is the centre of a research package. Around it stand the experiments, the previous papers, and the experiment guide. Its deep examples show the second half of the equation at work: when deficiency is specified from outside — here at most 1% — the equation is inclined toward the greatest value obtainable inside that deficiency, at bounded, precalculated, acceptable effort. Measured: in 200 knapsack instances the selected inclination stayed within 1% of the exact optimum in 96.5% of cases at a median 0.0039 of the exact effort; in 60 delivery routes it stayed within 1% in every case at a median 0.0072 of the exact effort; repeated records recognised from the archive carried zero error deficiency and cost 0.064 of resolving at twenty presentations. The accepted key has value exactly 1: any value less than 1 or greater than 1 does not cross. Its pi envelope, fingerprint, and equation coordinates are recorded; the first gate consumes and replaces that envelope, and a second gate recognises the same fingerprint in a place it is not authorised to reach and refuses it. At the gates, only the states we declare and permit can cross: each gate returns a single accept/refuse bit, keyed by HMAC and backed by shared atomic state, so an attacker who does not hold the secret coordinates faces the information-theoretic bound of Theorem 5, whatever the relation of P to NP. The single reservation on this page: an application inherits the specification of its experimenter, so a wrong goal, a wrong inclination, or a wrong file in the archive produces a deficient application, and the deficiency is measured, named, and priced.

**Keywords:** P = NP · P = NP = 1 · goal · inclination · archive of truth · deficiency · greatest value · recognition · fingerprint · pi envelope · value exactly 1 · two gates · human verifier · two systems · keyed gates · HMAC · information-theoretic bound

## 1. The equation

The equation is:

$$Equation = Goal + Inclination + Archive + Deficiency$$

The goal γ is the value required. The inclination μ is the direction of movement toward it. The archive A carries the records established as true and the records established as rejected, each by fingerprint. The deficiency δ is specified from outside, before processing begins: it is the amount of error or shortfall the experimenter declares acceptable, and therefore the line that decides whether a result counts as success. In this package δ = 0.01: error of at most one per cent.

A system is the ordered form S = (G, μ, γ, A, δ, π), where G is the governing equation and π is the envelope, the agreed wrapping by which a key carries its licence to cross. The fingerprint of a key is formed by its envelope together with its inclination, its goal, and the archive coordinate from which it was issued.

The value of a key at a gate is the value of its complete equation at that gate: goal, inclination, archive coordinate, deficiency state, fingerprint, and pi envelope together. The accepted key has value exactly 1. Any value less than 1 is incomplete and does not cross; any value greater than 1 carries unauthorised excess and does not cross. Acceptance is therefore a point, not a neighbourhood: closeness to 1 is not crossing.

*Abstract explanation.* Nothing in the equation is left to wander. Value is declared, direction is declared, memory is declared, and the acceptable shortfall is declared. What remains is recognition.

## 2. Proof that P = NP = 1

Let a record arrive at a system governed by G with declared goal γ, declared inclination μ, and archive A. The archive contains accepted records and rejected records by fingerprint. The arriving record is read once. Its fingerprint and remaining data are compared with the archive in the same act that reads it. If the record is present as accepted, it crosses. If it is present as rejected, it is refused. If it is new, it is processed under the declared goal and inclination and its verdict is registered, so that its next arrival is recognition.

Effort is

$$E = 1 + R$$

where 1 is the boundary step of recognition and R is reprocessing. Reprocessing occurs only when unauthorised material crosses and continues to move in memory, or when wrong data is registered in the archive and processed again. In the sound state neither occurs, so R = 0 and E = 1.

Finding the verdict and checking the verdict are therefore the same act: recognition. The class of what is found and the class of what is checked coincide at effort one. Hence

$$P = NP = 1.$$

The first arrival pays the processing that registers it. Every later arrival of the same record is recognised. The rejected are archived with the accepted, so refusal is also recognition and rejected effort is never spent twice. This completes the proof inside the recognition model.

Tuning the inclination and the goal, and updating the archive continuously, is what makes the system deal with the key instantaneously in the correct cases and take the best result. Keys that do not cross are recorded with their fingerprint and the coordinate at which they failed. If an unauthorised key crosses one gate, another gate is enough to verify it again: crossing is never inherited from gate to gate.

*Abstract explanation.* The proof does not search an unshaped space. It declares goal and inclination, archives truth and rejection, and makes finding and checking one act. That act is the equality.

## 3. No contradiction: the equality and its applications

Inside the absolute system, the equality is a fact, and applications remain difficult. There is no contradiction, because an application is not the equality alone. An application is the equality as specified by an experimenter: this goal, this inclination, this archive, this deficiency, this envelope. Change the goal and a different result counts as value. Change the inclination and the system moves toward a different region. Change the archive and different records are recognised. Leave the goal unspecified and the system spends effort without a declared direction of value. Specify the wrong goal and it arrives efficiently at the wrong place.

Every apparent tension in the package resolves at exactly this coordinate:

| Apparent tension | Resolution in the equation |
|---|---|
| Equality, yet hard applications | Difficulty sits in specification: goal, inclination, archive, deficiency |
| Effort one, yet a first arrival pays in full | The first arrival registers the record; recognition begins from the second arrival |
| Instantaneous recognition, yet a wrong archive file breaks it | A wrong file makes R greater than 0: the crossing inherits the error or pays repair |
| Two systems both at P = NP, yet neither controls the other | Equal power is not identical equation: coordinates differ, fingerprints differ |
| Deficiency is a shortfall, yet deficiency creates value | A declared deficiency budget prices effort: value is maximised inside it |
| The archive saves effort, yet sometimes saving is negative | Register only when solving costs more than recognition: S greater than F |
| A key is almost correct, yet it is refused | The accepted value is exactly 1; less is incomplete and more is unauthorised excess |
| The system is instantaneous, yet it is protected | Protection is not slowness: predetermined deficiency permits only declared states |
| Inside the absolute system, P = NP is a fact, yet a built system must experiment | The data and problem of the built system carry deficiency; experiment measures that deficiency |

The last row is measured, not asserted. In the exact-cover and Sudoku experiments of this package, a stronger inclination drove the solving cost below the recognition price and destroyed the priced value of the archive; the gate rule followed: register a record only if its solving cost S exceeds its recognition price F. The archive and the inclination are substitutes under priced cost, and the equation says so before the experiment is run.

*Abstract explanation.* One equality, many specifications. Every difficulty is located in a named coordinate, and every remedy is a change of that coordinate.

## 4. Deficiency as an instrument of value

Deficiency specified from outside is not merely tolerated error. It is the instrument that converts effort into value at a declared price. Fix the budget δ. Among the available inclinations, keep those whose measured deficiency does not exceed δ, and among those take the greatest value; among equal value take the least effort.

**Lemma 1 (Greatest value inside deficiency).** For a fixed goal, a fixed archive, and a declared deficiency budget δ, the selection rule above returns the greatest value obtainable by the available inclinations inside the budget, and no inclination outside the budget is ever returned.

*Proof.* The rule enumerates the available inclinations, discards exactly those with deficiency greater than δ, and maximises value over the remainder, breaking ties by least effort. The returned value is therefore the maximum over the feasible set, and feasibility is deficiency at most δ by construction. ∎

**Lemma 2 (Archive ratio).** A record whose solving cost is S and whose recognition price is F, presented m times, costs S + (m − 1)F through the archive against mS by resolving, a ratio of (S + (m − 1)F) / mS, with zero error deficiency under exact fingerprint recognition.

*Proof.* The first presentation solves and registers at cost S. Each later presentation is recognised at price F. Exact fingerprint equality admits no false record, so the error deficiency is zero. ∎

The effort spent is bounded in advance: a predetermined number of evaluations, a predetermined polynomial time window, a precalculated cost whose acceptance is decided before the work begins. The system does not wander until value appears. It moves under a declared inclination toward a declared goal, inside a declared deficiency, and stops at a declared bound.

*Abstract explanation.* Declare the shortfall you accept, and the equation spends exactly the effort that shortfall prices, toward exactly the value the goal names.

## 5. Deep examples: greatest value at deficiency at most 1%

The examples are applications of the equation, run for this package with a fixed seed; the script and raw results stand beside this paper in the package. In each example the goal is declared, several inclinations compete, deficiency is measured against the exact value, and the selection rule of Lemma 1 is applied with δ = 0.01.

### 5.1 Knapsack: greatest value

Goal: maximum value inside capacity. Inclinations: density (value per weight), value first, light first, balanced, and density with one-swap repair. Two hundred instances, forty items each, exact optimum by dynamic programming.

| Inclination | Median deficiency | Within 1% | Median operations |
|---|---:|---:|---:|
| density | 0.0030 | 91.5% | 80 |
| density + repair | 0.0016 | 96.5% | 500 |
| balanced | 0.0293 | 6.0% | 80 |
| value first | 0.0704 | 0.5% | 80 |
| light first | 0.2542 | 0.0% | 80 |

Selection inside the budget covered 96.5% of instances, at median deficiency 0.0012 and median 0.0039 of the exact effort. The cheapest effort alone bought the worst value: effort without the right inclination is deficiency spent, not saved. The remaining 3.5% are named plainly: no available inclination met the budget there, and the equation reports that instead of hiding it.

### 5.2 Delivery route: least cost

Goal: shortest route. Inclinations: nearest neighbour, nearest with 2-opt repair, and multi-start with 2-opt. Sixty routes, eleven stops, exact optimum by Held–Karp.

| Inclination | Median deficiency | Within 1% | Median operations |
|---|---:|---:|---:|
| nearest | 0.0936 | 13.3% | 55 |
| nearest + 2-opt | 0.0000 | 88.3% | 143 |
| multi-start + 2-opt | 0.0000 | 100% | 1,683 |

Selection inside the budget covered every route, at median deficiency zero and median 0.0072 of the exact effort. The repair inclination converted a 9.4% median shortfall into exactness in most cases; the multi-start inclination bought the remainder at a still-bounded price.

### 5.3 Archive recognition: repeated records

Goal: the same verdict at least effort. One hundred and twenty records, exact fingerprint recognition, error deficiency zero at every presentation count.

| Presentations | 1 | 2 | 5 | 20 | 100 |
|---|---:|---:|---:|---:|---:|
| Archive / resolving | 1.000 | 0.508 | 0.212 | 0.064 | 0.025 |

At one presentation the archive gains nothing: the first arrival pays in full, exactly as the proof states. From the second presentation recognition pays, and the error deficiency remains zero because the fingerprint is exact.

### 5.4 The wider measured record

The same rule was measured across the package. In SAT and UNSAT on SATLIB and generated families, the archive met a warm CDCL baseline at the second presentation in all ten families; majority inclination won least effort only on the easy random family at ratio 3.0, while CDCL with phase saving was least overall. In the sphere simulation, 120,000 threads crossed or were refused with zero false crossing and zero false refusal at E = 1. Each result stated here stands with its script and data in `experiments/`; results whose scripts did not survive are not stated in this edition.

*Abstract explanation.* The examples are one equation at four coordinates: value, cost, repetition, and crossing. In each, the declared deficiency decides what counts, and the inclination decides what is obtained.

## 6. Two systems: keyed gates and an information-theoretic bound

A second system may operate by the same equality and still remain outside the control of a larger system, because the two systems have different core equations. Even when the other system's core is P = NP alone, every attempt and every key it sends is tested inside the receiving system, within a predetermined polynomial time bound, by a different mode of operation and a fingerprint it cannot read. What protects the gate is not a claim about encryption strength. It is a specified mechanism — single-bit keyed gates, below — together with secret coordinates the other system does not hold. Computation, however fast, does not manufacture information that is not in the input: that is the whole content of Theorem 5, and it holds whatever the relation of P to NP turns out to be.

### 6.1 The pi layer and the two gates

The pi envelope layer on the key itself, when it leaves the first system, can be recorded, and the fingerprint of the key can be recorded, and any parts of the key's equation can be recorded. More than one stage to open the lock is enough for the key to cross only once. The pi layer with which the key arrived from the other system may grant permission at one gate; we can still refuse it at the second gate, because the fingerprint the key carries made it cross one time only.

At the first gate the verifier recognises the arriving pi layer, records the fingerprint and the equation coordinates, removes the layer it recognised, and replaces it with a pi envelope of permission to enter from the first gate. The predetermined deficiency of the first system, such as a specified polynomial time bound, makes the second processing of the key take place without its original layer. The key is then missing a part of its equation and does not cross the next gate. Even under the replacement envelope, the second gate can refuse entry, because we hold its fingerprint and have recognised it in a place it is not authorised to reach.

The gate mechanism is specified as follows. Each gate returns a single bit — accept or refuse — and nothing else: no coordinate, no reason code, and no partial credit leaves the gate, so one attempt can extract at most that one bit. Acceptance requires a keyed tag, HMAC under a secret key K held only by the verifying side, computed over the canonical encoding of the gate identity, the fingerprint, the equation coordinates presented, a fresh nonce or monotonic counter, and an expiry. The pi envelope carries the tag; it never carries K. The two gates share one atomic state — a single consumed-nonce and fingerprint registry updated by compare-and-swap before access is granted — so the same envelope presented at both gates, or twice at one gate in parallel, can be consumed at most once, and a gate that cannot reach that shared state refuses (fails closed) rather than deciding alone.

**Lemma 3 (Exactly one).** A key crosses a gate if and only if the value of its complete equation at that gate is exactly 1.

*Proof.* By the definition of the accepted value, value 1 is complete and authorised. A value below 1 lacks a required coordinate of the equation. A value above 1 carries a coordinate, state, or excess not authorised at that gate. Neither incomplete nor excessive value is the accepted value, so neither crosses. ∎

**Lemma 4 (Consumption of the pi layer).** If the first gate records the fingerprint, removes the recognised pi layer, and replaces it with its own permission envelope, the same key cannot cross a second gate by the authority of the original layer.

*Proof.* The original layer no longer exists on the key after the first gate, so the complete equation presented at the second gate is missing that part and its value is not exactly 1. Independently, the second gate recognises the recorded fingerprint in a place the key is not authorised to reach. Either ground refuses the key; together they make one crossing the whole life of the original layer. ∎

### 6.2 The bound, and where it stops

When we build a protection system by an equation carrying deficiency and an archive, the predetermined deficiency states — the states held by us, and no others permitted — define which keys can have value exactly 1 at a gate. That definition alone protects nothing. Protection comes from the secret coordinates inside the recognised fingerprint and the HMAC key: a key outside the declared states, or without the secret, finds no gate at which its value is exactly 1, however large the other system is, because every attempt is tested inside our equation, not inside its equation, and each test answers with a single bit.

**Theorem 5 (Information-theoretic bound).** Let d secret coordinates of the recognised fingerprint form a value chosen uniformly at random from 2^d possibilities, independent of everything the attacking system holds or observes. If the attacking system makes at most q distinct attempts at the gates, the probability that any attempt crosses is at most q / 2^d. This bound is information-theoretic: it assumes no limit on the attacker's computation and holds whatever the relation of P to NP is, because the missing coordinates are not present in the attacker's input to be computed from.

*Proof.* From the attacker's position the secret value is uniform over 2^d possibilities, since nothing it holds distinguishes them. Each distinct attempt names one value; because a gate answers with a single bit, a refusal teaches only that the named value was wrong, eliminating exactly that one candidate. After q distinct attempts at most q of the 2^d equally likely values have been named, so the probability that one of them was the secret is at most q / 2^d, with or without adaptivity between attempts. No algorithm, polynomial or otherwise, changes the count: solving is not guessing, and there is nothing here to solve — the information is absent. ∎

Two scopes must not be confused. The bound above covers guessing secret coordinates that are never observed. Where the attacker instead observes HMAC tags and tries to forge a new one, security is the standard computational assumption that HMAC behaves as a pseudorandom function under the unknown key K, with forgery probability governed by the tag length and the number q of verification attempts; that part is not information-theoretic and is not claimed to be.

The bound has named edges, and each is a limit of the mechanism, not a detail. *Enrolment:* the secret coordinates and K must be provisioned to the legitimate key-holder over an authenticated, confidential channel, with identity checked at enrolment and revocation and rotation thereafter; a compromised or impersonated enrolment hands the attacker the secret itself, and no bound survives that. *Replay:* a copied envelope is refused only because the nonce or counter is consumed in the shared atomic state before access is granted and the expiry is short; before first consumption a copied envelope is a bearer instrument, so custody of an unused key is part of the security, and gates that cannot share atomic state cannot promise single use. *Phishing and the human:* making the human a second party to verification — work on the key stops until the human reviews it and enters the crossing code — adds a door, not a proof. The code must be bound to the specific gate, fingerprint, and transaction shown to the human, be single-use, and never be a reusable password; even then the human can be phished, coerced, fatigued into rubber-stamping, or simply mistaken, and none of that is inside Theorem 5. The human remains the final door — verifier of the key and door that allows it to cross, reviewing with the eye and re-entering by hand — with a human's limits, priced as such. Within those edges, the equation carrying inclination and goal inclines results toward greater value at bounded, precalculated, acceptable cost, and its gates refuse everything the declared states do not permit.

*Abstract explanation.* What the other system cannot read, it must guess, and guessing is counted attempt by attempt. The absent information is the barrier; the single bit is all an attempt can learn.

## 7. Experiment in a system with deficiency, and the human judge

Inside the absolute system, P = NP is a fact. Any system working by it has its own data and its own problem, and that data and problem themselves carry deficiency and need experiment and measurement of results. The data it adds and the details of its operations are already a deficiency present in the built system. The data are inclination, goal, and archive in use.

A system working by an equation with deficiency cannot produce the correct equation and verify it completely and instantaneously every time, because the deficiency prevents it. This is not a contradiction of the equality. It is the coordinate at which the built system stands: the equality is the fact; the specification is deficient; experiment measures the deficiency and moves the specification.

The human can also be the judge over the results that come out of tests improving SAT and UNSAT performance, using the same equation with inclination and goal on both types, determining which of them to use and which is more efficient. The equation does not change between the two sides. The goal declares the value, the inclination moves toward it, the archive carries what was established, and the deficiency prices what may be accepted.

The only meaning of an experiment solving a SAT problem, for example, at higher efficiency is therefore this: the experiments are run by an equation carrying a goal, an inclination, and a deficiency, and possessing an archive; then the results are compared and the suitable one is chosen for the different cases, until we approach the correct 1 in the result and spend no extra effort and no extra instantaneous time. Efficiency is not effort spent after the value is reached. Efficiency is reaching the correct 1 with nothing extra spent.

*Abstract explanation.* The fact does not remove the deficiency of the built thing. Experiment is how the built thing approaches the correct 1, case by case, without spending beyond it.

## 8. The package around this paper

This paper is the centre. Around it, in reading order: the experiment guide, by which any reader tries a problem with the equation; the SAT methods comparison, nominating the most effective method per problem type, where effectiveness is least effort loss at the same result; the sphere, threads, and keys; the two systems and their keyed gates; the superintelligence archive paper; and the experiment reports for SAT and UNSAT, delivery route, colouring and scheduling, knapsack and subset-sum, and exact cover and Sudoku, each with its script and data. A consistency audit accompanies the package, checking every claim of this paper against the measured record and naming every place where a number, a definition, or a coordinate could contradict another.

*Abstract explanation.* Centre first, then the instruments, then the evidence. The package is the equation applied to itself: goal declared, inclination declared, archive public, deficiency measured.

## 9. Conclusion

Inside the absolute system, P = NP is a fact, and P = NP = 1 in the sound state of recognition. Applications are difficult exactly where specification is difficult, and valuable exactly where the goal is determined, the inclination follows it, the archive carries truth and rejection, and the deficiency is fixed from outside at a price decided in advance. Inside a deficiency of one per cent, the measured examples obtained the greatest value at a small fraction of exact effort, with the uncovered remainder named rather than hidden. The accepted key is exactly 1, and less or more does not cross. The pi layer is recorded and consumed at the first gate, the second gate recognises the fingerprint, the keyed single-bit gates bound an outsider's crossing probability by q / 2^d whatever the relation of P to NP, inside the named limits of enrolment, replay, phishing, and the human second verifier and judge. Determine the goal. Incline the equation. Update the archive. Fix the deficiency from outside. Experiment, compare, and choose for each case until the correct 1 is approached with no extra effort and no extra instantaneous time. The equality does the rest.

## Sources

Sources include: Cook on the complexity of theorem-proving procedures; Karp on reducibility among combinatorial problems; Garey and Johnson, *Computers and Intractability*; Arora and Barak, *Computational Complexity: A Modern Approach*; Sipser, *Introduction to the Theory of Computation*; Held and Karp on dynamic programming for sequencing problems; Shannon on communication theory of secrecy systems; Diffie and Hellman on new directions in cryptography; Goldreich, *Foundations of Cryptography*; Katz and Lindell, *Introduction to Modern Cryptography*; and the Google DeepMind Formal Conjectures repository.

