# Hodge Classes Through the Deficiency Equation — archive size moves, the Hodge statement stays fixed

*Date: 2026-12-23. Reservation first, both directions: this session does not prove or disprove the Hodge conjecture. It measures where the known archive ends, and what different deficiency forms do on a declared proxy. Every number below is produced by `hodge_deficiency.py`.*

## 1. Declaration (written before any result, then frozen)

- **Question (γ, goal):** For a rational Hodge class α ∈ H^{2p}(X,ℚ) ∩ H^{p,p}(X), can the deficiency equation separate (i) classes already reached by the known archive of algebraic cycles, (ii) classes reached only after the archive grows, and (iii) the exact remaining gap — without claiming the open general case?
- **Inclination (μ):** Toward the archive: prefer explanations that name which known cycles/theorems reach the class, over explanations that only restate its type (p,p).
- **Archive (A):** Literature archive: Lefschetz (1,1) theorem (codimension 1, all dimensions); dimension ≤ 3 all codimensions; Poincaré duality codimensions 0, n−1, n; abelian varieties dimension ≤ 5 (Tate, Tankeev–Ribet, Deligne, Markman 2025); integral version false (Atiyah–Hirzebruch). Proxy archive: K random integer cycle-generator vectors in ℚ^20, seed 20261223.
- **Reference / denominator (π):** Three declared denominators: (π1) grid cells (dimension n=1..8 × codimension p=0..n), (π2) 200 proxy classes per cell (100 in-span + 100 with residual), (π3) ‖α‖ for residual deficiency. Seen and novel proxy classes reported separately, never pooled.
- **Factor that moves:** Exactly one per sweep: archive size K ∈ {2,4,6,8,10,12}; denominator bound Q ∈ {1,2,5,10,100}; deficiency form (residual / verdict / effort); model (rational / integral-only / type-only / approximate).
- **Factors held fixed:** Ambient dimension 20 (v1 used 12 and lost: 12 generators spanned all of ℚ^12, so residual classes were secretly in-span; v1 kept as a method to avoid), seed 20261223, 200 classes per cell, generator entries integers in [−3,3], in-span coefficients rationals with denominator ≤ 10, residual classes = in-span + orthogonal component of relative size 0.005–0.05.
- **Test shape:** One-sided shortfall allowance; exactness gate δmax = 0 for the verdict form.
- **Sign convention:** d = 1 − achieved/reference; residual δ = ‖α − proj_A α‖/‖α‖ ≥ 0; negative δ would diagnose an excluded input in the denominator.
- **Line type:** Exactness gate (δmax = 0) primary; shortfall lines δmax ∈ {0.001, 0.01, 0.05} for sensitivity.
- **δmax:** 0 (verdict), and 0.001 / 0.01 / 0.05 (residual sensitivity).
- **Verification (V):** Independent exact rational rank check (fractions): α is algebraic-in-proxy iff rank[A] = rank[A|α]. V can reject any case passing δ. Confirmation κ: the human/researcher re-runs the script and checks the frozen declaration before accepting any number.
- **Control:** Deliberate errors planted in the data: (a) integral-only model on rational classes, (b) type-only model accepting every (p,p) class including residual ones, (c) shuffled archive (random generators unrelated to the classes). V must reject their false accepts.
- **Prediction:** [known before the run] Literature grid: general-known cells are exactly p ∈ {0,1,n−1,n} or n ≤ 3. [open] Proxy: residual δ for in-span novel classes falls to 0 only when K reaches the full generator set; type-only and approximate models produce false accepts that V rejects; integral-only produces false rejects. [open] Denominator choice changes coverage percentage more than any single theorem addition in the grid.
- **Losing condition:** The position loses if (i) residual δ reaches 0 for residual classes at any K (archive appears to reach what it cannot), or (ii) V accepts any false accept from the wrong models, or (iii) denominator change does not move coverage. The Hodge conjecture itself neither wins nor loses here; the remaining gap is named, not closed.
- **Budget/censoring:** No budget censoring; exact rational arithmetic, all 200 cases per cell decided. Operation = one rank/residual computation per class.
- **Region:** Literature grid mixes known (easy) and open (hard) cells, labelled per cell; proxy in-span = easy/known, residual = boundary.

## 2. Result: the map of entry points

*Filled after the run from `results.json`.*

## 3. Groups

*Filled after the run.*

## 4. The factor that moved

*Filled after the run.*

## 5. New, fixed, still open

*Filled after the run.*

## 6. Reservations, last

*Filled after the run.*

*The thesis awaits the world's acceptance.*
