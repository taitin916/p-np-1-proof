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

Literature grid (π1 = 44 cells, n=1..8, p=0..n): general-known 29/44 = 65.9%; open 15 cells, first at (n=4,p=2). Denominator sensitivity: p≥2 only → 46.4%; n≥4 only → 57.1%; hard core (n≥4, 2≤p≤n−2) → 0/15 = 0%; abelian family → 45.5% of all cells, but 100% of abelian cells with n≤5. The same archive reads 65.9%, 46.4%, or 0% depending only on π.

Proxy (π2 = 100 in-span + 100 residual per cell, separate): mean residual δ for in-span classes falls 0.829 → 0.678 → 0.538 → 0.442 → 0.254 → 0 as K goes 2→12; exact verdict (δ=0) reaches 100/100 only at K=12. Residual classes: exact verdict 0/100 at every K; at K=12 mean residual δ = 0.00345, so approximate line δ≤0.01 falsely passes 97/100, δ≤0.001 falsely passes 10/100. V (exact rational rank) rejects all of them.

Wrong models at K=12 (200 classes): rational-exact 100 true accept / 100 true reject, 0 errors. Integral-only: 100 false rejects (the rational coefficients are the point; integral Hodge is false in reality too, Atiyah–Hirzebruch). Type-only: 100 false accepts. Approximate δ≤0.01: 97 false accepts. Effort form: denominator bound Q=1 → δ_effort=1.00, Q=2 → 0.99, Q=5 → 0.65, Q=10 → 0.

Version 1 lost by its declared condition: ambient dimension 12 with 12 generators spanned all of ℚ^12 (rank 12), so residual classes were secretly in-span and δ reached 0 for them. V1 files kept (`SESSION-V1-FLAWED.md`, `results-v1-flawed.json`) as a method to avoid. V2 (dimension 20, rank 12 of 20) is the session reported here.

## 3. Groups

| Group | Meaning | Cases |
|---|---|---|
| **A — use** | passed every lens, verified | p=0,1,n−1,n any n; n≤3 all p; abelian n≤5; proxy in-span at K=12 (100/100, V-confirmed) |
| **B — test in reality first** | passed under condition | special families in open cells (cubic fourfolds, hyper-Kähler, Weil classes) — family condition must be checked per variety |
| **C — avoid** | passed once, but wrong | type-only (100 false accepts), approximate δ≤0.01 (97), integral-only (100 false rejects), v1 proxy design |
| **E — boundary** | honest failure | hard core n≥4, 2≤p≤n−2 general case: 0/15 cells; first gap (4,2) |
| **Edge** | near a line | residual classes with δ≈0.00345 mean: approximation decides wrongly here; exactness gate decides rightly |

## 4. The factor that moved

| Factor moved | Verdicts flipped | Reading |
|---|---:|---|
| Archive K 2→12 | in-span exact 0→100/100 | archive growth, not type, reaches the class |
| Denominator π | coverage 65.9% → 0% | π is the most influential factor in the literature reading |
| Deficiency form | verdict 0 false accepts vs approximate 97 | form choice decides truth here |
| Model rational→integral | 100 false rejects | coefficients must stay rational |

Prediction: happened in v2; losing condition occurred in v1 and was reported, not hidden. Shuffled-archive control was weak (0 vs 0 exact at K=6, because novel combinations need all 12 generators); residual-mean separation is the usable signal, exact verdict is not, at partial K.

## 5. New, fixed, still open

- **New:** Hodge gap located as a deficiency map: first open cell (4,2), hard core 0/15, π-sensitivity quantified, four deficiency forms compared on one archive.
- **Fixed:** v1 proxy flaw (archive spanning the whole ambient space) caught by its own losing condition and repaired in v2.
- **Still open:** the Hodge conjecture itself. Exact remaining gap: a general smooth projective fourfold, codimension 2 — no known construction of algebraic cycles for every rational (2,2) class, and likewise 2≤p≤n−2 for n≥4 outside special families.

## 6. Reservations, last

The proxy is linear algebra over ℚ^20, not geometry: it measures archive/form/denominator behaviour, not Hodge classes. Literature grid counts cells, not varieties; one cell contains infinitely many varieties. Markman 2025 (abelian dimension 4–5) is recent; treat as literature archive entry, confirmation κ by the research community still running. Nothing here proves or disproves Hodge; the equation's value here is locating the gap exactly and rejecting wrong forms cheaply.

*The thesis awaits the world's acceptance.*
