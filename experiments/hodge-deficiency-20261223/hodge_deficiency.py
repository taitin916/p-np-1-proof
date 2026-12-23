#!/usr/bin/env python3
"""Hodge classes through the deficiency equation. Self-contained, seed fixed."""
import json, random, math
from fractions import Fraction
from pathlib import Path

SEED = 20261223
D = 20
rng = random.Random(SEED)

# ---------- literature grid ----------
def general_known(n, p):
    return n <= 3 or p in (0, 1, n - 1, n)

grid = []
for n in range(1, 9):
    for p in range(0, n + 1):
        grid.append({"n": n, "p": p, "general_known": general_known(n, p),
                     "abelian_known": n <= 5})
total = len(grid)
known = sum(g["general_known"] for g in grid)
open_cells = [g for g in grid if not g["general_known"]]
# denominator sensitivity: coverage under different pi
pi_variants = {
    "all_cells_n1_8": known / total,
    "only_p_ge_2": (sum(g["general_known"] for g in grid if g["p"] >= 2)
                    / sum(1 for g in grid if g["p"] >= 2)),
    "only_n_ge_4": (sum(g["general_known"] for g in grid if g["n"] >= 4)
                    / sum(1 for g in grid if g["n"] >= 4)),
    "hard_core_n_ge_4_p_2_to_n_2": (
        sum(g["general_known"] for g in grid if g["n"] >= 4 and 2 <= g["p"] <= g["n"] - 2)
        / max(1, sum(1 for g in grid if g["n"] >= 4 and 2 <= g["p"] <= g["n"] - 2))),
    "abelian_family_n1_8": sum(g["abelian_known"] for g in grid) / total,
}

# ---------- proxy: archive of cycle generators in Q^12 ----------
def rand_vec():
    return [Fraction(rng.randint(-3, 3)) for _ in range(D)]

generators = [rand_vec() for _ in range(12)]

def rank(mat):
    m = [row[:] for row in mat]
    r = 0
    for c in range(len(m[0]) if m else 0):
        piv = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if piv is None: continue
        m[r], m[piv] = m[piv], m[r]
        pv = m[r][c]
        m[r] = [x / pv for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] != 0:
                f = m[i][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[r])]
        r += 1
    return r

def in_span(archive, alpha):
    if not archive: return all(a == 0 for a in alpha)
    return rank(archive) == rank(archive + [alpha])

def residual_delta(archive, alpha):
    # float least squares via normal equations on archive basis
    import itertools
    A = [[float(x) for x in g] for g in archive]
    b = [float(x) for x in alpha]
    if not A: return 1.0
    # Gram-Schmidt projection
    basis = []
    for v in A:
        w = v[:]
        for u in basis:
            d = sum(x * y for x, y in zip(w, u))
            w = [x - d * y for x, y in zip(w, u)]
        nrm = math.sqrt(sum(x * x for x in w))
        if nrm > 1e-12:
            basis.append([x / nrm for x in w])
    resid = b[:]
    for u in basis:
        d = sum(x * y for x, y in zip(resid, u))
        resid = [x - d * y for x, y in zip(resid, u)]
    nb = math.sqrt(sum(x * x for x in b)) or 1.0
    return math.sqrt(sum(x * x for x in resid)) / nb

# classes: 100 in-span (novel combos), 100 residual (in-span + orthogonal-ish)
classes = []
for i in range(100):
    coeffs = [Fraction(rng.randint(-5, 5), rng.choice([1, 2, 5, 10])) for _ in range(12)]
    alpha = [sum(coeffs[k] * generators[k][j] for k in range(12)) for j in range(D)]
    classes.append({"kind": "in_span", "alpha": alpha, "coeffs": coeffs})
for i in range(100):
    coeffs = [Fraction(rng.randint(-5, 5), rng.choice([1, 2, 5, 10])) for _ in range(12)]
    alpha = [sum(coeffs[k] * generators[k][j] for k in range(12)) for j in range(D)]
    # add a component outside span: use a fresh random vector, keep exact alpha rational
    extra = rand_vec()
    scale = Fraction(rng.randint(1, 5), 100)
    alpha = [a + scale * e for a, e in zip(alpha, extra)]
    classes.append({"kind": "residual", "alpha": alpha, "coeffs": coeffs})

# sanity: residual classes truly outside full span? span of 12 gens in Q^12 may be everything.
full_rank = rank(generators)
# If generators span all Q^12, residual concept collapses; report it honestly.
archive_sweep = []
for K in [2, 4, 6, 8, 10, 12]:
    arch = generators[:K]
    row = {"K": K, "archive_rank": rank(arch)}
    for kind in ["in_span", "residual"]:
        cs = [c for c in classes if c["kind"] == kind]
        exact = sum(1 for c in cs if in_span(arch, c["alpha"]))
        deltas = [residual_delta(arch, c["alpha"]) for c in cs]
        row[kind] = {"exact_verdict_delta0": exact, "n": len(cs),
                     "mean_residual_delta": sum(deltas) / len(deltas),
                     "pass_0.001": sum(1 for d in deltas if d <= 0.001),
                     "pass_0.01": sum(1 for d in deltas if d <= 0.01),
                     "pass_0.05": sum(1 for d in deltas if d <= 0.05)}
    archive_sweep.append(row)

# wrong models at full archive K=12, V = exact rank check
arch = generators[:12]
models = {}
# integral-only: accept only if coefficients (in generator basis, approx via declared coeffs) integral
for name, accept in [
    ("rational_exact", lambda c: in_span(arch, c["alpha"])),
    ("integral_only", lambda c: c["kind"] == "in_span" and all(x.denominator == 1 for x in c["coeffs"])),
    ("type_only", lambda c: True),
    ("approximate_0.01", lambda c: residual_delta(arch, c["alpha"]) <= 0.01),
]:
    fa = fr = ta = tr = 0
    for c in classes:
        truth = in_span(arch, c["alpha"])
        a = accept(c)
        if a and truth: ta += 1
        elif a and not truth: fa += 1
        elif not a and truth: fr += 1
        else: tr += 1
    models[name] = {"true_accept": ta, "false_accept": fa, "false_reject": fr, "true_reject": tr}

# shuffled archive control
shuffled = [rand_vec() for _ in range(6)]
shuf_exact_inspan = sum(1 for c in classes if c["kind"] == "in_span" and in_span(shuffled, c["alpha"]))
true6_exact_inspan = sum(1 for c in classes if c["kind"] == "in_span" and in_span(generators[:6], c["alpha"]))

# denominator bound Q: effort form - fraction of in-span classes representable with denom <= Q
effort = {}
for Q in [1, 2, 5, 10, 100]:
    ok = sum(1 for c in classes if c["kind"] == "in_span"
             and all(x.denominator <= Q for x in c["coeffs"]))
    effort[str(Q)] = {"representable": ok, "n": 100, "delta_effort": 1 - ok / 100}

out = {
    "seed": SEED, "ambient_dim": D, "full_generator_rank": full_rank,
    "literature_grid": {"total_cells": total, "general_known": known,
                        "open_cells": open_cells, "pi_variants": pi_variants},
    "archive_sweep": archive_sweep,
    "wrong_models_K12": models,
    "shuffled_control_K6": {"shuffled_exact_inspan": shuf_exact_inspan,
                            "true_archive_exact_inspan": true6_exact_inspan, "n": 100},
    "effort_denominator_bound": effort,
}
Path("results.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
print(json.dumps(out, indent=2))
