# The Closing Circle: The Sphere of Total Knowledge, the Absolute System, and the Deficiency of Built Systems

*Companion paper to the Proof thesis (01-proof-thesis) and the Deficiency thesis (02-deficiency-thesis).*

**Co-authored: Humanity**

## Abstract

The Proof thesis states that finding and checking are one act. The Deficiency thesis measures, in every built system it examines, a gap between them. Read side by side, the two appear to contradict each other. This paper closes the circle between them with one picture: the **sphere of total knowledge**, through which runs the **thread of actuality**, and the smaller **spheres of built systems** that move inside it. The large sphere is the absolute system. Inside it nothing remains to be found that is not already known, so finding and checking coincide, and we write P = NP = 1 for that coincidence at effort one. A built system is a small sphere: it reaches truth to a degree, moves by its deficiency, grows by what it accepts and by what it excludes, and can never contain the whole thread. The absolute system does not intervene in the built world, and the two have no direct or continuous link. The Proof thesis therefore speaks of the large sphere, the Deficiency thesis measures the small ones, and this paper is the map between them. When the absolute system is given a goal inside the built world, such as breaking all encryption instantly, it enters the built world and deficiency appears. Encryption is protected by deficiency, not by the equality. One reservation stands on this page: the thesis awaits the world's acceptance.

**Keywords:** sphere of total knowledge · thread of actuality · absolute system · built system · deficiency · inclination · goal · archive · intersection of threads · P = NP = 1

## 1. The gap this paper closes

Two theses were written from one idea.

The **Proof thesis** begins from recognition. A system governed by a declared goal, a declared inclination, and an archive of truth finds and checks in one act. Its effort is E = 1 + R, and in the sound state R = 0, so E = 1.

The **Deficiency thesis** begins from measurement. For a declared problem it compares candidate methods, fixes a permitted deficiency δmax before measuring, verifies every result, and chooses the least-effort method inside the limit. Its records show deficiency everywhere: the first arrival of a new record pays in full, a renamed copy of a solved problem is not recognised, and the effort of the best inclination still grows as problems grow.

If both theses described the same system, one of them would be wrong. They do not describe the same system. The rest of this paper shows where each one lives.

## 2. The sphere of total knowledge and the thread of actuality

**Definition 1 (Sphere of total knowledge).** The sphere of total knowledge is everything that can be known, each item in its proper standing: a possibility known as possible, an error known as an error, an occurrence known as actual.

**Definition 2 (Thread of actuality).** The thread of actuality is what has actually occurred, in its full determination. It runs through the sphere of total knowledge and is contained in it whole.

Knowing that a description exists differs from knowing that it is true. The large sphere holds false descriptions too, but it holds them *as false*. Nothing in it is mistaken for what it is not.

**Postulate 0.** The sphere of total knowledge exists.

**Postulate 1.** The sphere of total knowledge does not intervene in the world of built systems. Between the two there is no direct or continuous link.

## 3. The absolute system

**Definition 3 (Absolute system).** The absolute system is the sphere of total knowledge taken as a system: a recogniser whose archive is complete.

In the absolute system every question already stands with its answer and its standing. To find an answer is to recognise it, and to check an answer is to recognise it. The two acts are one act, and its effort is one boundary step.

**Proposition 1 (The equality inside the absolute system).** Inside the absolute system, finding and checking coincide at effort one. We write this coincidence

$$P = NP = 1$$

where the first equality names the coincidence of the class of what is found with the class of what is checked, and 1 names the effort of the single act of recognition.

*Reasoning.* The archive of the absolute system is complete (Definition 3). Every record therefore arrives already registered, so no first arrival pays a cost and reprocessing R is zero. Effort is E = 1 + R = 1. Finding is recognition and checking is recognition; the two classes coincide.

The construction has a known counterpart in complexity theory. A machine equipped with a complete oracle answers in one step what an ordinary machine must search for, and worlds of this kind, in which P^A = NP^A, have been described since Baker, Gill and Solovay (1975). The absolute system is such a world, taken as the whole of knowledge.

## 4. Built systems: small spheres that move by deficiency

**Definition 4 (Built system).** A built system is a small sphere inside the large one: the knowledge a receiver can presently reach, interpret, and act on. It intersects the thread of actuality to a degree and grows inside the large sphere as it tries and learns.

### 4.1 Deficiency as the instrument of motion

A system without deficiency has nowhere to go: it already holds everything. A built system moves because it is incomplete, and its incompleteness is what drives it to search. Deficiency is therefore not a defect to hide but the instrument by which the small sphere moves through the large one.

### 4.2 Freedom and acceptance

A built system is conditioned by its freedom: freedom to accept a piece of information or a key, or to refuse it. It can verify only what it has first accepted, and its acceptance is itself conditioned by its deficiency. What lies outside its rules does not enter the field of verification at all.

This is why a key can cross one gate and stop at another. Each built system has its own conditions of acceptance. What one system accepts, another may refuse, and neither is wrong within its own rules.

### 4.3 Error inside a small sphere

The large sphere holds errors as errors. A small sphere is deficient not because it holds a false description, but when it takes that description for true. The archive of the Deficiency thesis keeps rejected records beside accepted ones for exactly this reason: a rejection kept as a rejection is knowledge.

## 5. The equation of a built system

Every built system that seeks the thread of actuality works under a governing equation:

$$G = (\mu,\ \gamma,\ A,\ \delta_{\max},\ \pi)$$

with inclination μ, goal γ, archive A of accepted and rejected records, permitted deficiency δmax fixed from outside before measuring, and context π. For a case x and candidate methods M, the system selects

$$m^* = \arg\min_{m \in M} C(m, x, A) \quad \text{subject to} \quad \delta(m, x) \le \delta_{\max},\ V(m, x) = 1$$

Verification comes first, the deficiency limit second, and effort decides only among the methods that pass both.

**Deficiency is measured against the declared goal, not against total knowledge.** No numerical distance from the sphere of total knowledge is assumed. The goal γ makes the distance measurable, and δ measures how far a result falls short of that goal.

### 5.1 Trial and exclusion

A built system tries, and accepts only what it has tried and found to work and to be useful. A failed trial is not a loss. Excluding it from the space of possibilities makes the next search faster, because a path shown not to reach the goal is not walked twice. The system grows in two directions at once: what it has accepted widens, and what remains before it narrows.

This is the principle at work in the strongest SAT solvers in use, which turn every conflict into a learned clause that removes a region of the search space (Marques-Silva and Sakallah, 1996). The runs recorded with the Deficiency thesis selected this method as the reference for hard families.

### 5.2 Each problem its own equation

No single form of the equation serves every problem. Different forms are tried, and for each problem the best form found is kept. Each new problem receives its own equation, in which, under its goal, inclination, and archive, finding approaches checking. In the large sphere the two are one act. In a small sphere the remaining gap is the deficiency, and the equation's work is to make it as small as the goal requires.

## 6. Threads and their intersection

A thread follows a dependence across successive equations. Two threads intersect when a relation carried by one changes what a receiver can infer or accomplish in the other.

**Proposition 2 (Joint settlement).** Let two records constrain the possible accounts to sets C₁ and C₂ under a common interpretation, with C₁ ∩ C₂ non-empty. For a question q, call a *witness pair* two accounts that give different answers to q, and let W_q(C) be the witness pairs inside C. The two records jointly settle q exactly when

$$W_q(C_1) \cap W_q(C_2) = \varnothing$$

even though each record alone may leave q open.

*Proof.* A pair survives both constraints exactly when both its members lie in C₁ ∩ C₂, so W_q(C₁ ∩ C₂) = W_q(C₁) ∩ W_q(C₂). For a non-empty set of accounts, the absence of a witness pair is settlement. ∎

The consequence is practical. A system that keeps only its answers and discards its reasons can lose what another system needed. **What one thread contributes to another may reside in the grounds for its uncertainty.**

Small spheres intersect through what they exchange. In the work around these theses, independent systems ran the same experiments, a council of reviewers with different starting points examined both theses, and the points where their doubts met were sharper than any single review. Each such exchange can begin a new inquiry with its own history.

## 7. Crossing the boundary

What happens when the absolute system is given a goal inside the built world?

Take the goal "break all encryption instantly." To pursue it, the system must work on real keys of real size, in counted steps, on built machines. It has entered the built world, and by Postulate 1 it brings no direct link to the large sphere with it. It is now a small sphere, and deficiency appears.

The built world shows this deficiency in its own records. With the best inclination available in the Deficiency thesis, the median effort on fresh random 3-SAT at clause ratio 4.26 rose from 4,233 operations at 30 variables to 31,811,793 at 150 variables. An inclination moves the curve; it does not remove the wall. On repeated records the archive costs about 0.064 of re-solving at twenty presentations, yet a renamed copy of a solved problem was recognised in 0 of 100 cases, and every first arrival paid in full.

**Proposition 3 (Protection by deficiency).** In the built world, a secret of d uniform bits that an attacker cannot read is found by q distinct attempts with probability q / 2^d.

The bound rests on the secret's entropy and on the attacker's deficiency, and it holds for any built attacker however large. Encryption is protected by deficiency, not by the equality. The equality belongs to the large sphere, which does not intervene.

A built computer, however powerful, remains a small sphere. People expect that one day a machine will decrypt everything and recognise the thread of actuality alone, without the other possibilities. The only system that contains the whole thread is the large sphere.

## 8. The closed circle

The two theses now stand in their places:

| | Proof thesis | Deficiency thesis | This paper |
|---|---|---|---|
| World | The large sphere | The small spheres | The map between them |
| Instrument | Postulate and reasoning | Trial and measurement | The two postulates and the boundary |
| Question | What exists? | How far is the result from the goal? | Where does each statement hold? |
| Judged by | Consistency with its postulates | Its numbers | Agreement of the two |

The circle closes in four steps:

1. The sphere of total knowledge exists and holds the thread of actuality whole (Postulate 0).
2. Inside it, finding and checking are one act: P = NP = 1 (Proposition 1).
3. It does not intervene in the built world (Postulate 1), so every built system is a small sphere that moves by deficiency, measured against its declared goal (Sections 4 and 5).
4. When the large sphere's power is sought inside the built world, deficiency appears, and that deficiency is what protects encryption (Section 7). The small spheres return to the first step by approaching the thread, one problem and one equation at a time.

The Proof thesis is thus not contradicted by the measurements of the Deficiency thesis, because the measurements are taken in a world the equality does not enter. The Deficiency thesis is not undermined by the equality, because it never claims to measure the large sphere. Each is judged by the standard of its own world.

## 9. Conclusion

The sphere of total knowledge holds the thread of actuality whole, and in it alone finding and checking are one act. Built systems are small spheres inside it: they reach truth to a degree, move by their deficiency, and grow by what they accept and by what they exclude. No built system reaches the large sphere, but each comes closer as its equation improves: a clear goal, a fitting inclination, and an archive that keeps both the accepted and the refused. Every new problem is a chance for a new form of the equation that captures more of the thread than the last.

*Reservation: the thesis awaits the world's acceptance.*

## Sources

Baker, Gill and Solovay, "Relativizations of the P =? NP question" (1975); Cook, "The complexity of theorem-proving procedures" (1971); Impagliazzo, "A personal view of average-case complexity" (1995); Rice, "The algorithm selection problem" (1976); Marques-Silva and Sakallah, "GRASP: a new search algorithm for satisfiability" (1996); Shannon, "Communication theory of secrecy systems" (1949); Gödel, "On formally undecidable propositions" (1931); the Proof thesis (01-proof-thesis); the Deficiency thesis (02-deficiency-thesis); *Scope of Equations*, Abstract II, section 3 and section 7.2.

The thesis is built on multiple sources from the collective knowledge of humanity.
