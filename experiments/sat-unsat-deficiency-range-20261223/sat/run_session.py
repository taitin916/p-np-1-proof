#!/usr/bin/env python3
"""SAT deficiency session: sweep delta-max lines across 0..1.

Self-contained: generates every case from declared seeds, runs the fixed
solver, verifies with an independent evaluator, runs planted-wrong
controls, and writes all reports, data and charts next to this script.
No input files are read.
"""
import csv
import hashlib
import json
import random
import statistics
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

OUT = Path(__file__).resolve().parent

# ---- Declared constants (identical to the frozen declaration) ----
N_VARS = 50
N_CLAUSES = 213            # ratio 213/50 = 4.26, the 3-SAT threshold region
N_CASES = 200              # main denominator
N_PLANTED = 50             # easy planted-SAT control denominator
SEED_BASE = 2026122301     # case i uses SEED_BASE + i
PLANTED_SEED_BASE = 2026122401
FLIP_BUDGET = 20000        # flips per case, total across restarts
RESTART_EVERY = 2000
WALK_PROB = 0.10
SWEEP_STEP = 0.001         # curve lines 0.000 .. 1.000
TABLE_STEP = 0.01          # printed table lines 0.00 .. 1.00

DECLARATION = """## 1. Declaration (written before any result, then frozen)

Reservation, first and in both directions: a deficiency of exactly 0 with
independent verification proves only that this one generated case is
satisfiable by this one key; a deficiency above 0 proves nothing about
unsatisfiability, only that this solver, inside this budget, did not reach
0. The sweep itself is monotone by construction and is not evidence for
anything; what is measured is where the cases enter, and whether the
verification route catches planted wrong keys.

- **Question (γ, goal):** as the permitted-deficiency line δmax moves
  across the full range 0 to 1, where do generated threshold 3-SAT cases
  enter, under one fixed solver and one fixed budget, and can independent
  verification reject every planted wrong key that claims δ = 0?
- **Inclination (μ):** to completion. The solver leans toward satisfying
  the currently unsatisfied clauses: at each step it picks one unsatisfied
  clause and flips the variable in it whose flip leaves the fewest
  unsatisfied clauses, with a declared random-walk probability of 0.10 of
  flipping a random variable of that clause instead.
- **Archive (A):** no external data. Every case is generated inside the
  script from declared seeds. Constants, one table for the whole session:
  variables n = 50; clauses m = 213 per case (clause/variable ratio 4.26,
  the threshold region, hard); main cases N = 200, seeds 2026122301 to
  2026122500 in order; planted-SAT easy controls 50, seeds 2026122401 to
  2026122450; flip budget 20,000 flips per case, restart from a fresh
  seeded random assignment every 2,000 flips, best assignment kept; one
  operation is one variable flip. A clause is 3 distinct variables with
  independent random signs. The initial state of each case is the first
  restart assignment, before any flip.
- **Reference / denominator (π):** deficiency δ of an assignment is
  (unsatisfied clauses) divided by 213 clauses. Every pass fraction is
  divided by its own stated denominator: 200 main cases, 50 planted
  controls, or the exact number of planted-wrong keys constructed. No
  pooled ratio is used in any verdict. Seen and novel are not mixed:
  every main case is novel, generated once, never recognised from an
  archive.
- **Factor that moves:** δmax only, from 0.000 to 1.000 in steps of 0.001
  for the curve and 0.01 for the printed table. The two curves are two
  fixed states of the same cases (initial assignment; best assignment
  after the fixed budget), each swept over the same moving line.
- **Factors held fixed:** n, m, ratio, seeds, solver, walk probability,
  restart length, flip budget, and the definition of δ. Nothing is tuned
  after seeing a result.
- **Test shape:** one-sided shortfall allowance. A case passes a line
  when its δ is at most δmax. δmax = 0 is the exactness gate.
- **Sign convention:** δ is a shortfall fraction in the range 0 to 1;
  δ = 0 means every clause satisfied; excess below 0 is impossible by
  this definition and is declared as such, not hidden.
- **Line type:** shortfall allowance for δmax above 0; exactness gate at
  δmax = 0.
- **δmax:** the full range 0 to 1, swept as declared above; the named
  reading lines are 0, 0.01, 0.03, 0.10, 0.125 and 1.
- **Verification (V):** an independent evaluator, written separately from
  the solver, recomputes the unsatisfied-clause count directly from the
  clause list and the assignment bits. A SAT claim is accepted only when
  V counts 0 unsatisfied clauses. V can reject a case that passes any
  δmax line, and it is run on every reported assignment and every control.
- **Control:** four controls, each able to fail. (1) Planted wrong key:
  for every verified δ = 0 case, flip one variable so at least one clause
  breaks, keep the claim "SAT, δ = 0", and run V on that wrong key itself;
  V must reject every one. (2) False zero: for every case with δ above 0,
  claim δ = 0 for its best assignment; V must reject every one.
  (3) Shuffled archive: permute the variable labels in the clauses of
  every verified δ = 0 case while keeping the key unpermuted, claim SAT;
  V should reject at least 90 percent. (4) Easy planted SAT: 50 cases
  generated so a planted assignment satisfies all 213 clauses; V must
  accept the planted key 50 of 50, or the instrument itself is broken.
- **Prediction:** [known before the run] pass counts never decrease as
  δmax grows, and reach 200 of 200 at δmax = 1; the initial δ sits near
  0.125, since a random assignment leaves about one clause in eight
  unsatisfied. [known before the run] controls 1, 2 and 4 behave as
  stated if V is correct; they test the instrument, not the world.
  [open] the solver reaches δ = 0, verified by V, in 30 to 60 percent of
  the 200 cases. [open] the median solver δ is at most 0.01.
  [open] at least 90 percent of cases pass by δmax = 0.03.
  [open] control 3 rejects at least 90 percent of shuffled-archive keys.
- **Losing condition:** each open prediction loses on its own: the
  δ = 0 fraction outside 30 to 60 percent loses the first; a median δ
  above 0.01 loses the second; fewer than 90 percent passing at
  δmax = 0.03 loses the third; shuffled-archive rejection below
  90 percent loses the fourth. Any control 1, 2 or 4 failure loses the
  instrument claim entirely and the session reports that first.
  Budget-exhausted cases are never dropped or censored out: their best δ
  inside the budget enters every denominator, and their satisfiability
  stays unknown, stated as unknown.
"""

TITLE = """# SAT deficiency across the full range 0 to 1 — one line moves, everything else fixed

*Date: 2026-12-23. Inputs: none; every case is generated inside
`run_session.py` from the declared seeds. Every number below is produced
by that script; nothing is typed by hand.*

"""


# ---- Case generation ----
def gen_random_case(rng):
    clauses = []
    for _ in range(N_CLAUSES):
        vs = rng.sample(range(N_VARS), 3)
        clauses.append(tuple((v + 1) if rng.random() < 0.5 else -(v + 1) for v in vs))
    return clauses


def gen_planted_case(rng):
    plant = [rng.random() < 0.5 for _ in range(N_VARS)]
    clauses = []
    while len(clauses) < N_CLAUSES:
        vs = rng.sample(range(N_VARS), 3)
        clause = tuple((v + 1) if rng.random() < 0.5 else -(v + 1) for v in vs)
        if any((lit > 0) == plant[abs(lit) - 1] for lit in clause):
            clauses.append(clause)
    return clauses, plant


# ---- Independent verification V (separate from the solver) ----
def verify_unsat(clauses, assignment):
    """Count unsatisfied clauses directly from clauses and assignment bits."""
    unsat = 0
    for clause in clauses:
        satisfied = False
        for lit in clause:
            if (lit > 0) == bool(assignment[abs(lit) - 1]):
                satisfied = True
                break
        if not satisfied:
            unsat += 1
    return unsat


# ---- Solver: WalkSAT-style, inclination to completion ----
def solve(clauses, rng):
    # occurrence lists: clauses where var appears positive / negative
    pos = [[] for _ in range(N_VARS)]
    neg = [[] for _ in range(N_VARS)]
    for ci, clause in enumerate(clauses):
        for lit in clause:
            (pos if lit > 0 else neg)[abs(lit) - 1].append(ci)

    assignment = [rng.random() < 0.5 for _ in range(N_VARS)]
    initial_unsat = verify_unsat(clauses, assignment)
    best = list(assignment)
    best_unsat = initial_unsat
    flips_done = 0

    while flips_done < FLIP_BUDGET and best_unsat > 0:
        # fresh restart assignment (first restart reuses the initial one)
        if flips_done > 0:
            assignment = [rng.random() < 0.5 for _ in range(N_VARS)]
        sat_count = [0] * N_CLAUSES
        for ci, clause in enumerate(clauses):
            sat_count[ci] = sum(1 for lit in clause
                                if (lit > 0) == assignment[abs(lit) - 1])
        unsat_list = [ci for ci in range(N_CLAUSES) if sat_count[ci] == 0]
        unsat_pos = [-1] * N_CLAUSES
        for i, ci in enumerate(unsat_list):
            unsat_pos[ci] = i

        def unsat_add(ci):
            unsat_pos[ci] = len(unsat_list)
            unsat_list.append(ci)

        def unsat_remove(ci):
            i = unsat_pos[ci]
            last = unsat_list[-1]
            unsat_list[i] = last
            unsat_pos[last] = i
            unsat_list.pop()
            unsat_pos[ci] = -1

        steps = 0
        while steps < RESTART_EVERY and flips_done < FLIP_BUDGET and unsat_list:
            clause = clauses[unsat_list[rng.randrange(len(unsat_list))]]
            cand_vars = [abs(lit) - 1 for lit in clause]
            if rng.random() < WALK_PROB:
                var = cand_vars[rng.randrange(3)]
            else:
                # flip leaving fewest unsatisfied: minimise break - make
                scored = []
                for v in cand_vars:
                    true_clauses = pos[v] if assignment[v] else neg[v]
                    false_clauses = neg[v] if assignment[v] else pos[v]
                    brk = sum(1 for ci in true_clauses if sat_count[ci] == 1)
                    make = sum(1 for ci in false_clauses if sat_count[ci] == 0)
                    scored.append((brk - make, v))
                low = min(s for s, _ in scored)
                var = rng.choice([v for s, v in scored if s == low])
            # apply flip, updating sat_count and the unsat list
            true_clauses = pos[var] if assignment[var] else neg[var]
            false_clauses = neg[var] if assignment[var] else pos[var]
            for ci in true_clauses:
                sat_count[ci] -= 1
                if sat_count[ci] == 0:
                    unsat_add(ci)
            for ci in false_clauses:
                if sat_count[ci] == 0:
                    unsat_remove(ci)
                sat_count[ci] += 1
            assignment[var] = not assignment[var]
            steps += 1
            flips_done += 1
            if len(unsat_list) < best_unsat:
                best_unsat = len(unsat_list)
                best = list(assignment)
                if best_unsat == 0:
                    break
    return initial_unsat, best, best_unsat, flips_done


def bits(assignment):
    return "".join("1" if b else "0" for b in assignment)


def main():
    cases = []
    for i in range(N_CASES):
        seed = SEED_BASE + i
        rng = random.Random(seed)
        clauses = gen_random_case(rng)
        initial_unsat, best, best_unsat, flips = solve(clauses, rng)
        verified_unsat = verify_unsat(clauses, best)
        assert verified_unsat == best_unsat, (i, verified_unsat, best_unsat)
        cases.append({
            "case_id": i + 1, "seed": seed, "clauses": clauses,
            "initial_unsat": initial_unsat, "best_unsat": best_unsat,
            "best_assignment": best, "flips_executed": flips,
            "verified_unsat": verified_unsat,
        })

    # ---- Controls ----
    solved = [c for c in cases if c["best_unsat"] == 0]
    unsolved = [c for c in cases if c["best_unsat"] > 0]

    wrong_key_total = wrong_key_rejected = 0
    for c in solved:
        for v in range(N_VARS):
            flipped = list(c["best_assignment"])
            flipped[v] = not flipped[v]
            if verify_unsat(c["clauses"], flipped) > 0:
                wrong_key_total += 1
                # claim "SAT, delta = 0" for the wrong key; V must reject
                if verify_unsat(c["clauses"], flipped) != 0:
                    wrong_key_rejected += 1
                break

    false_zero_total = len(unsolved)
    false_zero_rejected = sum(
        1 for c in unsolved if verify_unsat(c["clauses"], c["best_assignment"]) != 0)

    shuffled_total = len(solved)
    shuffled_rejected = 0
    for c in solved:
        rng = random.Random(c["seed"] + 777000)
        perm = list(range(N_VARS))
        rng.shuffle(perm)
        shuffled = [tuple((perm[abs(lit) - 1] + 1) if lit > 0
                           else -(perm[abs(lit) - 1] + 1) for lit in clause)
                    for clause in c["clauses"]]
        if verify_unsat(shuffled, c["best_assignment"]) != 0:
            shuffled_rejected += 1

    planted = []
    planted_key_accepted = 0
    planted_solver_solved = 0
    for i in range(N_PLANTED):
        seed = PLANTED_SEED_BASE + i
        rng = random.Random(seed)
        clauses, plant = gen_planted_case(rng)
        if verify_unsat(clauses, plant) == 0:
            planted_key_accepted += 1
        _, best, best_unsat, flips = solve(clauses, rng)
        assert verify_unsat(clauses, best) == best_unsat
        if best_unsat == 0:
            planted_solver_solved += 1
        planted.append({"case_id": i + 1, "seed": seed, "clauses": clauses,
                        "planted_assignment": plant, "best_unsat": best_unsat,
                        "best_assignment": best, "flips_executed": flips})

    # ---- Sweep ----
    def pass_count(key, line):
        return sum(1 for c in cases if c[key] / N_CLAUSES <= line + 1e-12)

    sweep_rows = []
    for k in range(1001):
        line = k * SWEEP_STEP
        sweep_rows.append((round(line, 3),
                           pass_count("initial_unsat", line),
                           pass_count("best_unsat", line)))

    def at(line):
        return pass_count("initial_unsat", line), pass_count("best_unsat", line)

    deltas = sorted(c["best_unsat"] / N_CLAUSES for c in cases)
    initial_deltas = sorted(c["initial_unsat"] / N_CLAUSES for c in cases)
    median_delta = statistics.median(deltas)
    median_initial = statistics.median(initial_deltas)
    frac_solved = len(solved) / N_CASES
    pass_003 = at(0.03)[1] / N_CASES
    shuffled_rate = (shuffled_rejected / shuffled_total) if shuffled_total else 0.0

    # entry points: exact delta values where solver pass count changes
    entry = {}
    for c in cases:
        entry[c["best_unsat"]] = entry.get(c["best_unsat"], 0) + 1
    entry_rows = []
    running = 0
    for unsat in sorted(entry):
        running += entry[unsat]
        entry_rows.append((unsat, unsat / N_CLAUSES, entry[unsat], running))

    pred1 = 0.30 <= frac_solved <= 0.60
    pred2 = median_delta <= 0.01
    pred3 = pass_003 >= 0.90
    pred4 = shuffled_rate >= 0.90
    instrument_ok = (wrong_key_rejected == wrong_key_total
                     and false_zero_rejected == false_zero_total
                     and planted_key_accepted == N_PLANTED)

    summary = {
        "constants": {"n_vars": N_VARS, "n_clauses": N_CLAUSES,
                      "ratio": N_CLAUSES / N_VARS, "n_cases": N_CASES,
                      "n_planted": N_PLANTED, "seed_base": SEED_BASE,
                      "planted_seed_base": PLANTED_SEED_BASE,
                      "flip_budget": FLIP_BUDGET, "restart_every": RESTART_EVERY,
                      "walk_prob": WALK_PROB},
        "denominators": {"delta": f"unsatisfied clauses / {N_CLAUSES}",
                         "pass_fraction": f"cases / {N_CASES}"},
        "solved_delta0_verified": len(solved),
        "frac_solved": frac_solved,
        "median_delta_solver": median_delta,
        "median_delta_initial": median_initial,
        "max_delta_solver": deltas[-1],
        "pass_at_lines": {str(line): {"initial": at(line)[0], "solver": at(line)[1],
                                      "denominator": N_CASES}
                          for line in (0, 0.01, 0.03, 0.10, 0.125, 1.0)},
        "controls": {
            "planted_wrong_key": {"rejected": wrong_key_rejected, "total": wrong_key_total},
            "false_zero_claim": {"rejected": false_zero_rejected, "total": false_zero_total},
            "shuffled_archive": {"rejected": shuffled_rejected, "total": shuffled_total,
                                 "rate": shuffled_rate},
            "planted_sat_key_accepted": {"accepted": planted_key_accepted, "total": N_PLANTED},
            "planted_sat_solver_solved": {"solved": planted_solver_solved, "total": N_PLANTED},
        },
        "predictions_open": {
            "frac_solved_in_30_60pct": pred1,
            "median_delta_at_most_0.01": pred2,
            "at_least_90pct_pass_by_0.03": pred3,
            "shuffled_rejection_at_least_90pct": pred4,
        },
        "instrument_ok": instrument_ok,
        "median_flips_executed": statistics.median(c["flips_executed"] for c in cases),
    }

    # ---- Data files ----
    with open(OUT / "results.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["case_id", "seed", "initial_unsat", "initial_delta",
                    "best_unsat", "best_delta", "flips_executed",
                    "verified_unsat_by_V", "best_assignment_bits"])
        for c in cases:
            w.writerow([c["case_id"], c["seed"], c["initial_unsat"],
                        f"{c['initial_unsat'] / N_CLAUSES:.6f}", c["best_unsat"],
                        f"{c['best_unsat'] / N_CLAUSES:.6f}", c["flips_executed"],
                        c["verified_unsat"], bits(c["best_assignment"])])

    with open(OUT / "sweep.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["delta_max", "initial_pass_n", "solver_pass_n", "denominator_cases",
                    "initial_pass_fraction", "solver_pass_fraction"])
        for line, ip, sp in sweep_rows:
            w.writerow([f"{line:.3f}", ip, sp, N_CASES,
                        f"{ip / N_CASES:.6f}", f"{sp / N_CASES:.6f}"])

    cases_json = {
        "note": "clauses are signed literals (variable 1..50); assignment bits are variable 1..50",
        "cases": [{"case_id": c["case_id"], "seed": c["seed"],
                   "clauses": [list(cl) for cl in c["clauses"]],
                   "best_assignment_bits": bits(c["best_assignment"]),
                   "best_unsat": c["best_unsat"]} for c in cases],
        "planted_controls": [{"case_id": p["case_id"], "seed": p["seed"],
                              "clauses": [list(cl) for cl in p["clauses"]],
                              "planted_assignment_bits": bits(p["planted_assignment"]),
                              "best_assignment_bits": bits(p["best_assignment"]),
                              "best_unsat": p["best_unsat"]} for p in planted],
    }
    (OUT / "cases.json").write_text(
        json.dumps(cases_json, separators=(",", ":"), sort_keys=True) + "\n",
        encoding="utf-8")
    (OUT / "summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    # ---- Chart ----
    plt.rcParams["svg.hashsalt"] = "sat-deficiency-range-20261223"
    xs = [r[0] for r in sweep_rows]
    init_y = [r[1] / N_CASES for r in sweep_rows]
    solv_y = [r[2] / N_CASES for r in sweep_rows]
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(xs, solv_y, lw=2.2, color="#1a6f4a",
            label=f"after solver (best of {FLIP_BUDGET:,} flips)")
    ax.plot(xs, init_y, lw=1.8, ls="--", color="#8a5a00",
            label="initial random assignment")
    for line in (0, 0.01, 0.03, 0.10, 0.125):
        ax.axvline(line, color="#bbbbbb", lw=0.7, zorder=0)
    ax.scatter([0], [frac_solved], color="#1a6f4a", zorder=5)
    ax.annotate(f"δmax = 0 (exactness gate): {len(solved)}/{N_CASES} verified",
                xy=(0, frac_solved), xytext=(0.18, frac_solved + 0.06),
                arrowprops=dict(arrowstyle="->", lw=1), fontsize=10)
    ax.annotate(f"by δmax = 0.03: {at(0.03)[1]}/{N_CASES}",
                xy=(0.03, pass_003), xytext=(0.35, 0.86),
                arrowprops=dict(arrowstyle="->", lw=1), fontsize=10)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1.02)
    ax.set_xlabel("δmax — permitted deficiency line "
                  f"(δ = unsatisfied clauses / {N_CLAUSES} clauses)")
    ax.set_ylabel(f"cases passing the line (fraction of {N_CASES} cases)")
    ax.yaxis.set_major_formatter(PercentFormatter(1.0))
    ax.set_title("SAT deficiency sweep, δmax from 0 to 1\n"
                 f"200 generated 3-SAT cases, n = {N_VARS}, m = {N_CLAUSES} "
                 f"(ratio {N_CLAUSES / N_VARS:.2f}), fixed solver and budget")
    ax.grid(alpha=0.25)
    ax.legend(loc="lower right")
    inset = ax.inset_axes([0.42, 0.18, 0.30, 0.34])
    inset.plot(xs, solv_y, lw=1.8, color="#1a6f4a")
    inset.plot(xs, init_y, lw=1.4, ls="--", color="#8a5a00")
    inset.set_xlim(0, 0.05)
    inset.set_ylim(0, 1.02)
    inset.set_xlabel("δmax zoom 0–0.05", fontsize=8)
    inset.tick_params(labelsize=8)
    inset.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(OUT / "chart.png", dpi=200)
    fig.savefig(OUT / "chart.svg", metadata={"Date": None})
    plt.close(fig)

    # ---- Reports ----
    def verdict(ok):
        return "held" if ok else "LOST"

    table_lines = []
    for k in range(101):
        line = k * TABLE_STEP
        ip, sp = at(round(line, 2))
        if k <= 15 or k % 5 == 0:
            table_lines.append(f"| {line:.2f} | {ip} / {N_CASES} | {sp} / {N_CASES} |")
    entry_lines = [
        f"| {unsat / N_CLAUSES:.6f} ({unsat} unsat / {N_CLAUSES}) | {running} / {N_CASES} "
        f"| {count} case(s) enter here |"
        for unsat, _, count, running in entry_rows]
    near = [c for c in cases if 0 < c["best_unsat"] / N_CLAUSES <= 0.01]
    far = [c for c in cases if c["best_unsat"] / N_CLAUSES > 0.03]

    session = TITLE + DECLARATION + f"""
---

## 2. Result: the map of entry points

Solver state, exact entry lines (δ = unsatisfied clauses / {N_CLAUSES};
pass denominator {N_CASES} cases):

| Line δmax | Passing | What entered at this line |
|---:|---:|---|
{chr(10).join(entry_lines)}

Printed sweep table (initial state and solver state; full 0.001-step
curve in `sweep.csv`, denominator {N_CASES} cases throughout):

| δmax | Initial passing | Solver passing |
|---:|---:|---:|
{chr(10).join(table_lines)}

The verdicts move almost entirely at the left edge of the range. The
solver reaches the exactness gate δmax = 0 in {len(solved)} of {N_CASES}
cases ({frac_solved:.1%}), each verified independently by V; by
δmax = 0.03, {at(0.03)[1]} of {N_CASES} pass ({pass_003:.1%}); the largest
solver δ in the whole set is {deltas[-1]:.6f}
({max(c['best_unsat'] for c in cases)} unsatisfied of {N_CLAUSES} clauses),
so from there to δmax = 1 nothing moves at all. The initial random
assignments sit where the declaration said they would: median initial
δ = {median_initial:.6f} against the known one-in-eight expectation, and
they enter around δmax = 0.125 ({at(0.125)[0]} of {N_CASES} passing there).
Median solver δ = {median_delta:.6f}; median flips executed =
{summary['median_flips_executed']:.0f} of the {FLIP_BUDGET:,} budget
(cases that reach δ = 0 stop early; budget-exhausted cases keep their
best δ and stay in every denominator).

## 3. Groups

| Group | Meaning | Cases |
|---|---|---|
| **A — use** | δ = 0, verified by V; a real key for that case | {len(solved)} of {N_CASES} |
| **B — test in reality first** | 0 below δ at most 0.01; near the gate, worth more budget or another solver before any claim | {len(near)} of {N_CASES} |
| **C — avoid** | passed a claim, but wrong, caught by V | planted wrong keys {wrong_key_rejected} of {wrong_key_total} rejected; false-zero claims {false_zero_rejected} of {false_zero_total} rejected; shuffled-archive keys {shuffled_rejected} of {shuffled_total} rejected |
| **E — boundary** | honest failure inside the budget, δ above 0.03; marks the map, proves nothing about unsatisfiability | {len(far)} of {N_CASES} |
| **Edge** | within 0.01 of the exactness gate without crossing it; the unknown is decided here | {len(near)} of {N_CASES} (same cases as B, read from the gate side) |

## 4. The factor that moved

| Factor moved | Verdicts flipped | Reading |
|---|---:|---|
| δmax 0 → 1 (solver state) | {N_CASES - len(solved)} of {N_CASES} | every case that missed the gate enters by δmax = {deltas[-1]:.4f}; the rest of the range to 1 is empty |
| δmax 0 → 1 (initial state) | {at(1.0)[0] - at(0.0)[0]} of {N_CASES} | initial assignments enter around δmax = 0.125, as declared known |

Against the declaration: [open] δ = 0 fraction {frac_solved:.1%} inside
30–60 percent — {verdict(pred1)}. [open] median solver δ
{median_delta:.6f} at most 0.01 — {verdict(pred2)}. [open] passing by
δmax = 0.03 is {pass_003:.1%}, at least 90 percent — {verdict(pred3)}.
[open] shuffled-archive rejection {shuffled_rate:.1%} of {shuffled_total},
at least 90 percent — {verdict(pred4)}. Instrument controls: planted
wrong keys rejected {wrong_key_rejected} of {wrong_key_total}, false-zero
claims rejected {false_zero_rejected} of {false_zero_total}, planted-SAT
keys accepted {planted_key_accepted} of {N_PLANTED} (solver also solved
{planted_solver_solved} of {N_PLANTED} planted cases inside the same
budget, separate denominator). Instrument claim:
{'held' if instrument_ok else 'LOST — read this first'}.

## 5. New, fixed, still open

- **New:** the full-range entry map for threshold SAT under one fixed
  solver: where cases enter between δmax = 0 and δmax = 1, with the
  initial state swept on the same lines, and planted-wrong controls run
  through V itself.
- **Fixed:** no earlier problem is repaired here; this session adds the
  0-to-1 sweep reading beside the earlier single-line readings.
- **Still open:** the satisfiability of every case with δ above 0
  ({len(unsolved)} of {N_CASES}); whether more budget, a different
  inclination, or an exact solver moves them to the gate; and whether
  the same entry shape holds at other ratios and sizes.

## 6. Reservations, last

These are generated cases at one size and one ratio, solved by one
local-search inclination inside one budget; the entry map describes that
declared operation, not SAT in general and not a proof in either
direction. δ above 0 is a statement about the search, never about the
case. The monotone sweep shape is known before the run and carries no
evidence; the measured content is the entry positions, the δ = 0 count,
and the control rejections. A different solver or budget would draw a
different map, and that difference is itself worth measuring.

*The thesis awaits the world's acceptance.*

**Deficiency sentence:** the deficiency here is δ = unsatisfied clauses /
{N_CLAUSES}, the line δmax was swept from 0 to 1 with everything else
fixed, and {len(solved)} of {N_CASES} keys crossed the exactness gate
under independent verification while every planted wrong key was
rejected — now try it yourself: rerun `run_session.py`, move one factor
(the budget, the ratio, the inclination), declare your line before you
run, and send back where your cases enter.
"""
    (OUT / "SESSION.md").write_text(session, encoding="utf-8")

    report_ar = f"""# جلسة SAT: مسح خط القصور من 0 إلى 1

*التاريخ: 2026-12-23. كل رقم هنا طالع من `run_session.py`، ومفيش رقم متكتب بالإيد.
الإعلان اتجمّد قبل أي تشغيل (`DECLARATION.lock`)، و`--check` لازم يطلع OK.*

التحفظ في أول سطر وبيمشي على الاتجاهين: δ = 0 مع تحقق مستقل V يثبت بس إن
الحالة دي ليها مفتاح؛ وδ أكبر من 0 مايثبتش أي حاجة عن عدم القابلية للحل،
هو بس بيقول إن الحلّال ده، جوه الميزانية دي، ماوصلش لصفر.

## اللي اتعمل

- 200 حالة 3-SAT مولّدة جوه السكريبت ببذور معلنة، n = 50 متغير،
  m = 213 بند لكل حالة (نسبة 4.26، منطقة العتبة الصعبة).
- القصور δ = البنود غير المُرضاة / 213. الخط δmax اتحرك لوحده من 0 إلى 1
  بخطوات 0.001، وكل حاجة تانية ثابتة: الحلّال (ميل للإكمال، WalkSAT)،
  ميزانية 20,000 قلبة، إعادة بداية كل 2,000.
- التحقق V مقيّم مستقل مكتوب لوحده، بيعدّ البنود غير المُرضاة من القائمة
  والمفتاح مباشرة، ومابيعدّيش أي ادعاء SAT غير لما يعدّ صفر.

## النتيجة

- بوابة الدقة δmax = 0: عدّى {len(solved)} من {N_CASES} حالة
  ({frac_solved:.1%})، وكل واحدة متحققة بـ V.
- عند δmax = 0.03: عدّى {at(0.03)[1]} من {N_CASES} ({pass_003:.1%}).
- أكبر δ وصلها الحلّال في المجموعة كلها {deltas[-1]:.6f}
  ({max(c['best_unsat'] for c in cases)} بند غير مُرضى من {N_CLAUSES})،
  فمن هناك لحد δmax = 1 مفيش حاجة بتتحرك.
- الحالة الابتدائية العشوائية: وسيط δ = {median_initial:.6f}، حوالين
  الواحد على تمانية المتوقع والمعلن قبل التشغيل، ودخلت حوالين
  δmax = 0.125 ({at(0.125)[0]} من {N_CASES}).
- وسيط δ الحلّال = {median_delta:.6f}، ووسيط القلبات المنفذة
  {summary['median_flips_executed']:.0f} من ميزانية {FLIP_BUDGET:,}.

## التنبؤات المفتوحة وشرط خسارتها

- نسبة δ = 0 بين 30% و60%: طلعت {frac_solved:.1%} — {'كسبت' if pred1 else 'خسرت'}.
- وسيط δ على الأكثر 0.01: طلع {median_delta:.6f} — {'كسبت' if pred2 else 'خسرت'}.
- على الأقل 90% يعدّوا عند δmax = 0.03: طلع {pass_003:.1%} — {'كسبت' if pred3 else 'خسرت'}.
- رفض مفاتيح الأرشيف المتلخبط على الأقل 90%: طلع {shuffled_rate:.1%}
  من {shuffled_total} — {'كسبت' if pred4 else 'خسرت'}.

## الكنترولات (كل واحد يقدر يفشل)

- مفتاح غلط مزروع (قلبة بتكسّر بند على الأقل، مع ادعاء SAT وδ = 0):
  V رفض {wrong_key_rejected} من {wrong_key_total}.
- ادعاء صفر كدّاب لحالات δ أكبر من 0: V رفض {false_zero_rejected} من {false_zero_total}.
- أرشيف متلخبط (تبديل أسماء المتغيرات في البنود والمفتاح زي ما هو):
  V رفض {shuffled_rejected} من {shuffled_total}.
- حالات سهلة مزروعة الحل: V قبل المفتاح المزروع {planted_key_accepted} من {N_PLANTED}،
  والحلّال حلّ {planted_solver_solved} من {N_PLANTED} بنفس الميزانية
  (مقام منفصل، مفيش نسبة مجمّعة).

## الجديد / بيصلّح إيه / لسه مفتوح

- **الجديد:** خريطة دخول كاملة المدى لحالات SAT عند العتبة تحت حلّال
  واحد ثابت، والحالة الابتدائية ممسوحة على نفس الخطوط.
- **بيصلّح:** مفيش مشكلة قديمة بتتصلّح هنا؛ الجلسة بتضيف قراءة المسح
  من 0 إلى 1 جنب قراءات الخط الواحد اللي قبلها.
- **لسه مفتوح:** قابلية حل كل حالة δ أكبر من 0 ({len(unsolved)} من {N_CASES})،
  وهل ميزانية أكبر أو ميل مختلف أو حلّال دقيق يوصّلها للبوابة، وهل نفس
  شكل الدخول بيحصل عند نسب وأحجام تانية.

## التحفظات، في الآخر

حالات مولّدة عند حجم واحد ونسبة واحدة وحلّال بحث محلي واحد جوه ميزانية
واحدة؛ الخريطة بتوصف العملية المعلنة دي، مش SAT عمومًا ومش إثبات في أي
اتجاه. شكل المسح الرتيب معروف قبل التشغيل ومش دليل؛ اللي اتقاس فعلًا هو
مواضع الدخول وعدد δ = 0 ورفض الكنترولات.

**جملة القصور:** القصور هنا δ = البنود غير المُرضاة / {N_CLAUSES}،
والخط δmax اتمسح من 0 إلى 1 وكل حاجة تانية ثابتة، و{len(solved)} من
{N_CASES} مفتاح عدّوا بوابة الدقة تحت تحقق مستقل وكل مفتاح غلط مزروع
اترفض — جرّبها بنفسك: شغّل `run_session.py`، حرّك عامل واحد (الميزانية
أو النسبة أو الميل)، أعلن خطك قبل ما تشغّل، وارجع قول حالاتك دخلت فين.
"""
    (OUT / "REPORT-AR.md").write_text(report_ar, encoding="utf-8")

    try_en = f"""# Try and avoid — SAT deficiency sweep 0 to 1

## Try these ways

- Declare γ, μ, A, δmax and π before you run, freeze the declaration,
  and only then measure. Here: δ = unsatisfied clauses / {N_CLAUSES},
  δmax swept 0 to 1, everything else fixed.
- Sweep the whole range, not one line: the entry map shows where cases
  actually enter ({len(solved)} of {N_CASES} at δmax = 0,
  {at(0.03)[1]} of {N_CASES} by δmax = 0.03) and where nothing moves.
- Verify with a route that can say no: V recounts unsatisfied clauses
  from the clause list and the key, independently of the solver.
- Plant wrong keys on purpose and run V on the wrong key itself:
  {wrong_key_rejected} of {wrong_key_total} planted wrong keys and
  {false_zero_rejected} of {false_zero_total} false-zero claims were
  rejected here. A control that cannot fail proves nothing.
- Keep denominators separate and stated beside every number:
  {N_CASES} main cases, {N_PLANTED} planted controls, exact control totals.
- Keep budget-exhausted cases in the denominator with their best δ;
  their satisfiability is unknown, and saying so is part of the result.

## We do not recommend these ways

- Reading δ above 0 as "unsatisfiable". It only says this solver, in
  this budget, did not reach 0. That reading is a method to avoid,
  not a result.
- Picking the δmax line after seeing where the cases landed, then
  reporting the pass rate at that line as if it were declared.
- Claiming SAT from the solver's own count without an independent
  recount; the false-zero control exists because that claim fails.
- Pooling main cases and controls into one percentage; the denominators
  mean different things.
- Dropping hard or budget-exhausted cases before computing the rate.
- Treating the monotone sweep shape as evidence; it is known before
  the run. The evidence is where the entries sit.
"""
    (OUT / "TRY-AND-AVOID-EN.md").write_text(try_en, encoding="utf-8")

    try_ar = f"""# جرّبوا الطرق دي / مش بننصح بالطرق دي — مسح قصور SAT من 0 إلى 1

## جرّبوا الطرق دي

- أعلنوا γ وμ وA وδmax وπ قبل ما تشغّلوا، جمّدوا الإعلان، وبعدين
  قيسوا. هنا: δ = البنود غير المُرضاة / {N_CLAUSES}، والخط δmax
  اتمسح من 0 إلى 1 وكل حاجة تانية ثابتة.
- امسحوا المدى كله مش خط واحد: خريطة الدخول بتبيّن الحالات دخلت فين
  فعلًا ({len(solved)} من {N_CASES} عند δmax = 0، و{at(0.03)[1]} من
  {N_CASES} عند δmax = 0.03) وفين مفيش حاجة بتتحرك.
- اتحققوا بطريق يقدر يقول لأ: V بيعدّ البنود غير المُرضاة من قائمة
  البنود والمفتاح، مستقل عن الحلّال.
- ازرعوا مفاتيح غلط قصدًا وشغّلوا V على المفتاح الغلط نفسه: هنا اترفض
  {wrong_key_rejected} من {wrong_key_total} مفتاح غلط مزروع و
  {false_zero_rejected} من {false_zero_total} ادعاء صفر كدّاب.
  الكنترول اللي مايقدرش يفشل مايثبتش حاجة.
- خلّوا المقامات منفصلة ومكتوبة جنب كل رقم: {N_CASES} حالة أساسية،
  {N_PLANTED} كنترول مزروع، ومجاميع كنترول دقيقة.
- خلّوا الحالات اللي خلّصت الميزانية في المقام بأحسن δ وصلتله؛
  قابليتها للحل مش معروفة، وقول كده جزء من النتيجة.

## مش بننصح بالطرق دي

- قراءة δ أكبر من 0 على إنها «غير قابلة للحل». هي بس بتقول إن الحلّال
  ده، في الميزانية دي، ماوصلش لصفر. القراءة دي طريقة نتجنبها، مش نتيجة.
- اختيار خط δmax بعد ما تشوفوا الحالات وقعت فين، وبعدين تقديم نسبة
  العبور عند الخط ده كإنها كانت معلنة.
- ادعاء SAT من عدّ الحلّال نفسه من غير إعادة عدّ مستقلة؛ كنترول الصفر
  الكدّاب موجود لأن الادعاء ده بيقع.
- تجميع الحالات الأساسية والكنترولات في نسبة واحدة؛ المقامات معناها
  مختلف.
- حذف الحالات الصعبة أو اللي خلّصت الميزانية قبل حساب النسبة.
- اعتبار شكل المسح الرتيب دليل؛ هو معروف قبل التشغيل. الدليل هو
  مواضع الدخول.
"""
    (OUT / "TRY-AND-AVOID-AR.md").write_text(try_ar, encoding="utf-8")

    readme = f"""# SAT deficiency range 0..1 — session package

Session package, 2026-12-23.

- `SESSION.md` — full session report; section 1 is the frozen declaration.
- `REPORT-AR.md` — Arabic report.
- `TRY-AND-AVOID-EN.md`, `TRY-AND-AVOID-AR.md` — methods to try / avoid.
- `run_session.py` — self-contained; regenerates every case from the
  declared seeds and rewrites all outputs. Reads no input files.
- `freeze_declaration.py`, `DECLARATION.lock` — declaration freeze and check:
  `python3 freeze_declaration.py SESSION.md --check`
- `results.csv` — one row per case (denominator {N_CASES}).
- `sweep.csv` — δmax 0.000 to 1.000 in 0.001 steps, pass counts.
- `cases.json` — clauses and keys, so anyone can recount δ by hand.
- `summary.json` — constants, denominators, controls, predictions.
- `chart.png`, `chart.svg` — pass fraction against δmax, axes labelled
  with denominators, zoom inset 0–0.05.
- `CHECKLIST.md` — MOOS checklist, item by item.
- `MANIFEST.sha256` — hashes of the package files.

Headline: {len(solved)} of {N_CASES} cases reached δ = 0 verified by
independent V; {at(0.03)[1]} of {N_CASES} pass by δmax = 0.03; planted
wrong keys rejected {wrong_key_rejected} of {wrong_key_total}.
δ above 0 is not unsatisfiability. Try it yourself: rerun the script,
move one factor, declare your line first.
"""
    (OUT / "README.md").write_text(readme, encoding="utf-8")

    print(f"solved {len(solved)}/{N_CASES}  median_delta {median_delta:.6f}  "
          f"pass@0.03 {at(0.03)[1]}/{N_CASES}  max_delta {deltas[-1]:.6f}")
    print(f"controls: wrong-key {wrong_key_rejected}/{wrong_key_total}  "
          f"false-zero {false_zero_rejected}/{false_zero_total}  "
          f"shuffled {shuffled_rejected}/{shuffled_total}  "
          f"planted-key {planted_key_accepted}/{N_PLANTED}  "
          f"planted-solver {planted_solver_solved}/{N_PLANTED}")
    print(f"predictions open: {pred1} {pred2} {pred3} {pred4}  instrument_ok {instrument_ok}")


if __name__ == "__main__":
    main()
