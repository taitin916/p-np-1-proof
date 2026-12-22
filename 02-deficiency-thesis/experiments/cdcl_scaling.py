#!/usr/bin/env python3
"""CDCL baseline scaling for the deficiency equation (SPEC sections 4, 6, 8).

Random 3-SAT at clause-to-variable ratio 4.26, three sizes, fixed seed.
Two exact methods on the same instances:

  cdcl            conflict-driven clause learning: watched literals, 1-UIP
                  learning, VSIDS-style activity bumping, phase saving,
                  Luby restarts.
  dpll-majority   the named reference: exact DPLL, majority inclination,
                  full clause scanning (the SPEC section 8 inclination).

Effort C is declared literal inspections in both methods (clause-scan
literals for DPLL; watched-literal examinations plus conflict-analysis
literals for CDCL), never wall-clock time. Deficiency delta is the failed
or unverified fraction: SAT witnesses are checked clause by clause and the
two exact verdicts must agree. Effort ratio rho = median C(cdcl) /
median C(dpll-majority); effort loss lambda = max(0, rho - 1) (SPEC
section 4). Verdict: PASS-observed iff delta <= delta_max = 0.0001; the
95% Wilson upper bound is reported beside it, since a sample this size
cannot establish a population rate at or below 0.01% (SPEC section 6.10).

Writes cdcl-scaling.csv (one row per instance x method) and
cdcl-scaling-summary.json beside itself. Deterministic: seed 20261222.
Usage: python3 cdcl_scaling.py
"""
import csv
import json
import random
import statistics
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
from deficiency_equation import effort_loss, effort_ratio, wilson_interval

SEED = 20261222
RATIO = 4.26
SIZES = [(25, 40), (35, 40), (45, 30)]  # (variables, instances)
DELTA_MAX = 0.0001
OUT = Path(__file__).resolve().parent


def generate(rng, n, ratio=RATIO):
    clauses = []
    for _ in range(round(n * ratio)):
        variables = rng.sample(range(1, n + 1), 3)
        clauses.append([v if rng.random() < 0.5 else -v for v in variables])
    return clauses


def verify(clauses, verdict, witness):
    if not verdict:
        return True  # exact exhaustion is the UNSAT certificate here
    return all(any(witness.get(abs(l), False) == (l > 0) for l in c)
               for c in clauses)


# ---------------------------------------------------------------- DPLL ref
def dpll_majority(clauses, n):
    """Exact DPLL, majority inclination. Effort = literal inspections."""
    ops = 0

    def solve(assignment):
        nonlocal ops
        while True:  # unit propagation by full clause scanning
            unit = None
            for clause in clauses:
                ops += len(clause)
                satisfied, open_lits = False, []
                for lit in clause:
                    val = assignment.get(abs(lit))
                    if val is None:
                        open_lits.append(lit)
                    elif val == (lit > 0):
                        satisfied = True
                        break
                if satisfied:
                    continue
                if not open_lits:
                    return None  # conflict
                if len(open_lits) == 1:
                    unit = open_lits[0]
                    break
            if unit is None:
                break
            assignment[abs(unit)] = unit > 0
        unassigned = [v for v in range(1, n + 1) if v not in assignment]
        if not unassigned:
            return assignment
        pos, neg = Counter(), Counter()
        for clause in clauses:
            ops += len(clause)
            if any(assignment.get(abs(l)) == (l > 0) for l in clause):
                continue
            for lit in clause:
                if abs(lit) not in assignment:
                    (pos if lit > 0 else neg)[abs(lit)] += 1
        var = max(unassigned, key=lambda x: (pos[x] + neg[x], -x))
        for value in (pos[var] >= neg[var], pos[var] < neg[var]):
            branch = dict(assignment)
            branch[var] = value
            result = solve(branch)
            if result is not None:
                return result
        return None

    witness = solve({})
    return witness is not None, witness or {}, ops


# -------------------------------------------------------------------- CDCL
class CDCL:
    """Watched-literal CDCL with 1-UIP learning and Luby restarts.

    Effort counts every watched-literal examination during propagation and
    every literal examined during conflict analysis.
    """

    def __init__(self, clauses, n):
        self.n = n
        self.clauses = [list(c) for c in clauses]
        self.watchers = {lit: [] for lit in
                         list(range(-n, 0)) + list(range(1, n + 1))}
        for idx, clause in enumerate(self.clauses):
            self.watchers[clause[0]].append(idx)
            if len(clause) > 1:
                self.watchers[clause[1]].append(idx)
        self.assign = {}          # var -> bool
        self.level = {}           # var -> decision level
        self.reason = {}          # var -> clause index or None
        self.trail = []           # literals made true, in order
        self.trail_lim = []       # trail index where each level starts
        self.qhead = 0
        self.activity = [0.0] * (n + 1)
        for clause in clauses:
            for lit in clause:
                self.activity[abs(lit)] += 1.0
        self.var_inc = 1.0
        self.phase = [True] * (n + 1)
        self.ops = 0
        self.conflicts = 0
        self.decisions = 0
        self.learned = 0

    def value(self, lit):
        val = self.assign.get(abs(lit))
        return None if val is None else val == (lit > 0)

    def enqueue(self, lit, reason=None):
        var = abs(lit)
        if var in self.assign:
            return self.assign[var] == (lit > 0)
        self.assign[var] = lit > 0
        self.phase[var] = lit > 0
        self.level[var] = len(self.trail_lim)
        self.reason[var] = reason
        self.trail.append(lit)
        return True

    def propagate(self):
        """Return a conflicting clause index, or None."""
        while self.qhead < len(self.trail):
            false_lit = -self.trail[self.qhead]
            self.qhead += 1
            watching = self.watchers[false_lit]
            kept = []
            conflict = None
            for idx in watching:
                clause = self.clauses[idx]
                self.ops += 1
                if len(clause) == 1:
                    kept.append(idx)
                    if not self.enqueue(clause[0], idx):
                        conflict = idx
                    continue
                # keep the false watched literal at position 1
                if clause[0] == false_lit:
                    clause[0], clause[1] = clause[1], clause[0]
                if self.value(clause[0]) is True:
                    kept.append(idx)
                    continue
                moved = False
                for k in range(2, len(clause)):
                    self.ops += 1
                    if self.value(clause[k]) is not False:
                        clause[1], clause[k] = clause[k], clause[1]
                        self.watchers[clause[1]].append(idx)
                        moved = True
                        break
                if moved:
                    continue
                kept.append(idx)
                if self.value(clause[0]) is False:
                    conflict = idx
                elif not self.enqueue(clause[0], idx):
                    conflict = idx
            self.watchers[false_lit] = kept
            if conflict is not None:
                # unprocessed watchers of this literal stay registered:
                # `kept` already holds every clause examined above and any
                # clause moved to a new watcher; clauses after the conflict
                # were still examined, so nothing is lost.
                self.qhead = len(self.trail)
                return conflict
        return None

    def analyse(self, conflict_idx):
        """1-UIP: return (learnt clause, backjump level)."""
        learnt = [0]  # placeholder for the asserting literal
        seen = set()
        path_count = 0
        idx = conflict_idx
        skip_var = None  # literal implied by the reason clause being opened
        trail_pos = len(self.trail) - 1
        current_level = len(self.trail_lim)
        while True:
            clause = self.clauses[idx]
            for lit in clause:
                self.ops += 1
                var = abs(lit)
                if var == skip_var or var in seen or self.level.get(var, 0) == 0:
                    continue
                seen.add(var)
                self.activity[var] += self.var_inc
                if self.level[var] >= current_level:
                    path_count += 1
                else:
                    learnt.append(lit)
            while abs(self.trail[trail_pos]) not in seen:
                trail_pos -= 1
            lit = self.trail[trail_pos]
            trail_pos -= 1
            seen.discard(abs(lit))
            path_count -= 1
            if path_count == 0:
                learnt[0] = -lit
                break
            skip_var = abs(lit)
            idx = self.reason[abs(lit)]
        self.var_inc *= 1.0 / 0.95
        if self.var_inc > 1e100:  # rescale activities
            self.activity = [a * 1e-100 for a in self.activity]
            self.var_inc *= 1e-100
        if len(learnt) == 1:
            return learnt, 0
        # watch the literal with the highest level after the asserting one
        rest = learnt[1:]
        rest.sort(key=lambda l: -self.level[abs(l)])
        learnt = [learnt[0]] + rest
        return learnt, self.level[abs(learnt[1])]

    def backjump(self, level):
        if len(self.trail_lim) <= level:
            return
        cut = self.trail_lim[level]
        for lit in self.trail[cut:]:
            var = abs(lit)
            del self.assign[var], self.level[var], self.reason[var]
        del self.trail[cut:]
        del self.trail_lim[level:]
        self.qhead = len(self.trail)

    @staticmethod
    def luby(i):
        k = 1
        while (1 << k) - 1 < i:
            k += 1
        if i == (1 << k) - 1:
            return 1 << (k - 1)
        return CDCL.luby(i - (1 << (k - 1)) + 1)

    def solve(self):
        # level-0 unit clauses
        for idx, clause in enumerate(self.clauses):
            if len(clause) == 1 and not self.enqueue(clause[0], idx):
                return False, {}
        if self.propagate() is not None:
            return False, {}
        restart_budget = 100
        conflicts_at_restart = 0
        restart_index = 1
        while True:
            conflict = self.propagate()
            if conflict is not None:
                self.conflicts += 1
                if not self.trail_lim:
                    return False, {}
                learnt, back_level = self.analyse(conflict)
                self.backjump(back_level)
                idx = len(self.clauses)
                self.clauses.append(learnt)
                self.learned += 1
                self.watchers[learnt[0]].append(idx)
                if len(learnt) > 1:
                    self.watchers[learnt[1]].append(idx)
                self.enqueue(learnt[0], idx)
                if self.conflicts - conflicts_at_restart >= restart_budget:
                    self.backjump(0)
                    conflicts_at_restart = self.conflicts
                    restart_index += 1
                    restart_budget = 100 * self.luby(restart_index)
            else:
                unassigned = [v for v in range(1, self.n + 1)
                              if v not in self.assign]
                if not unassigned:
                    return True, dict(self.assign)
                var = max(unassigned, key=lambda v: (self.activity[v], -v))
                self.trail_lim.append(len(self.trail))
                self.decisions += 1
                self.enqueue(var if self.phase[var] else -var)


def cdcl(clauses, n):
    solver = CDCL(clauses, n)
    verdict, witness = solver.solve()
    return verdict, witness, solver.ops, solver.conflicts, solver.learned


# -------------------------------------------------------------------- main
def main():
    rng = random.Random(SEED)
    rows, summary = [], {}
    for n, count in SIZES:
        efforts = {"cdcl": [], "dpll-majority": []}
        failures = {"cdcl": 0, "dpll-majority": 0}
        sat_count = 0
        for i in range(count):
            clauses = generate(rng, n)
            name = f"n{n}-{i:03d}"
            c_verdict, c_witness, c_ops, conflicts, learnt = cdcl(clauses, n)
            d_verdict, d_witness, d_ops = dpll_majority(clauses, n)
            sat_count += c_verdict
            for method, verdict, witness, ops in (
                    ("cdcl", c_verdict, c_witness, c_ops),
                    ("dpll-majority", d_verdict, d_witness, d_ops)):
                correct = (verdict == c_verdict == d_verdict
                           and verify(clauses, verdict, witness))
                failures[method] += 0 if correct else 1
                efforts[method].append(ops)
                rows.append({
                    "case": name, "n_variables": n,
                    "n_clauses": len(clauses), "method": method,
                    "verdict": "SAT" if verdict else "UNSAT",
                    "correct_verified": int(correct),
                    "effort_literal_inspections": ops,
                    "conflicts": conflicts if method == "cdcl" else "",
                    "learnt_clauses": learnt if method == "cdcl" else "",
                })
        med_c = statistics.median(efforts["cdcl"])
        med_d = statistics.median(efforts["dpll-majority"])
        rho = effort_ratio(med_c, med_d)
        entry = {
            "instances": count, "sat_instances": sat_count,
            "unsat_instances": count - sat_count,
            "reference": "dpll-majority median effort, same instances",
            "cdcl_median_effort": med_c,
            "dpll_majority_median_effort": med_d,
            "effort_ratio_rho": rho,
            "effort_loss_lambda": effort_loss(med_c, med_d),
            "cdcl_failures": failures["cdcl"],
            "dpll_majority_failures": failures["dpll-majority"],
            "delta_cdcl": failures["cdcl"] / count,
            "delta_max": DELTA_MAX,
            "wilson95_delta_cdcl": list(
                wilson_interval(failures["cdcl"], count)),
            "verdict": ("PASS-observed" if failures["cdcl"] / count
                        <= DELTA_MAX else "FAIL"),
        }
        summary[f"n={n}"] = entry
        print(f"n={n} cases={count} SAT={sat_count} "
              f"cdcl_median={med_c:.0f} dpll_majority_median={med_d:.0f} "
              f"rho={rho:.4f} lambda={entry['effort_loss_lambda']:.4f} "
              f"delta={entry['delta_cdcl']} verdict={entry['verdict']} "
              f"wilson95_upper={entry['wilson95_delta_cdcl'][1]:.4f}")

    with (OUT / "cdcl-scaling.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    payload = {"seed": SEED, "ratio": RATIO, "delta_max": DELTA_MAX,
               "effort_unit": "declared literal inspections",
               "summary": summary}
    (OUT / "cdcl-scaling-summary.json").write_text(
        json.dumps(payload, indent=2) + "\n")
    print("wrote cdcl-scaling.csv and cdcl-scaling-summary.json")


if __name__ == "__main__":
    main()
