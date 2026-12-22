#!/usr/bin/env python3
"""Measured SAT example for the deficiency equation.

Exact DPLL under four declared inclinations, plus archive recognition over
repeated presentations. Deficiency is decision loss: 0 for a correct verdict
with a verified SAT witness, 1 otherwise. Effort is a declared operation
count (literal inspections), not wall-clock time.
"""
import csv
import hashlib
import json
import random
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from deficiency_equation import aggregate_deficiency, archive_mean_effort, wilson_interval

SEED = 20261222
OUT = Path(__file__).resolve().parent


def generate(rng, n, ratio):
    m = round(n * ratio)
    clauses = []
    for _ in range(m):
        variables = rng.sample(range(1, n + 1), 3)
        clauses.append(tuple(v if rng.random() < 0.5 else -v for v in variables))
    return clauses


def choose(clauses, assignment, inclination, rng):
    unassigned = [v for v in range(1, max(abs(l) for c in clauses for l in c) + 1)
                  if v not in assignment]
    if inclination == "first":
        v = unassigned[0]
        return v, True
    if inclination == "random":
        v = rng.choice(unassigned)
        return v, rng.random() < 0.5
    pos, neg, jw_pos, jw_neg = Counter(), Counter(), Counter(), Counter()
    for clause in clauses:
        if any(assignment.get(abs(l)) == (l > 0) for l in clause):
            continue
        open_lits = [l for l in clause if abs(l) not in assignment]
        for lit in open_lits:
            if lit > 0:
                pos[lit] += 1
                jw_pos[lit] += 2 ** -len(open_lits)
            else:
                neg[-lit] += 1
                jw_neg[-lit] += 2 ** -len(open_lits)
    if inclination == "majority":
        v = max(unassigned, key=lambda x: (pos[x] + neg[x], -x))
        return v, pos[v] >= neg[v]
    if inclination == "jw":
        v = max(unassigned, key=lambda x: (jw_pos[x] + jw_neg[x], -x))
        return v, jw_pos[v] >= jw_neg[v]
    raise ValueError(inclination)


def dpll(clauses, inclination, rng):
    ops = 0
    nodes = 0

    def solve(assignment):
        nonlocal ops, nodes
        nodes += 1
        if nodes > 20000:
            raise TimeoutError("declared node cap")
        assignment = dict(assignment)
        while True:
            unit = None
            all_sat = True
            for clause in clauses:
                ops += len(clause)
                states = [assignment.get(abs(l)) == (l > 0)
                          if abs(l) in assignment else None for l in clause]
                if any(s is True for s in states):
                    continue
                all_sat = False
                open_lits = [l for l, s in zip(clause, states) if s is None]
                if not open_lits:
                    return False, None
                if len(open_lits) == 1:
                    unit = open_lits[0]
                    break
            if all_sat:
                return True, assignment
            if unit is None:
                break
            assignment[abs(unit)] = unit > 0
        variable, phase = choose(clauses, assignment, inclination, rng)
        ops += sum(len(c) for c in clauses)
        for value in (phase, not phase):
            child = dict(assignment)
            child[variable] = value
            verdict, witness = solve(child)
            if verdict:
                return True, witness
        return False, None

    verdict, witness = solve({})
    return verdict, witness, ops, nodes


def verify(clauses, verdict, witness):
    if not verdict:
        return True  # exact DPLL exhaustion is the UNSAT certificate here
    return all(any(witness.get(abs(l), False) == (l > 0) for l in clause)
               for clause in clauses)


def fingerprint(clauses):
    canonical = sorted(tuple(sorted(clause, key=abs)) for clause in clauses)
    return hashlib.sha256(repr(canonical).encode()).hexdigest(), sum(len(c) for c in clauses)


def main():
    rng = random.Random(SEED)
    families = [(30, 4.26, 60), (40, 4.26, 40)]
    instances = []
    for n, ratio, count in families:
        for i in range(count):
            instances.append((f"n{n}-{i:03d}", n, generate(rng, n, ratio)))
    rows = []
    archive = {}
    for name, n, clauses in instances:
        verdicts = {}
        for inclination in ("majority", "jw", "first", "random"):
            stable = int(hashlib.sha256(f'{name}:{inclination}'.encode()).hexdigest()[:8], 16)
            local_rng = random.Random(SEED + stable % 100000)
            try:
                verdict, witness, ops, nodes = dpll(clauses, inclination, local_rng)
                correct = verify(clauses, verdict, witness)
            except TimeoutError:
                verdict, witness, ops, nodes, correct = None, None, 0, 20001, False
            if verdict is not None:
                verdicts[inclination] = verdict
            rows.append({
                "case": name, "n": n, "method": f"dpll-{inclination}",
                "verdict": "SAT" if verdict else ("UNSAT" if verdict is False else "UNKNOWN"),
                "deficiency": 0.0 if correct else 1.0,
                "effort_ops": ops, "nodes": nodes,
            })
        if len(set(verdicts.values())) != 1:
            raise AssertionError(f"verdict disagreement on {name}: {verdicts}")
        fp, recognition_ops = fingerprint(clauses)
        first_ops = next(r["effort_ops"] for r in rows
                         if r["case"] == name and r["method"] == "dpll-majority")
        archive[fp] = verdicts["majority"]
        for presentations in (1, 2, 5, 20, 100):
            rows.append({
                "case": name, "n": n,
                "method": f"archive-majority-r{presentations}",
                "verdict": "SAT" if verdicts["majority"] else "UNSAT",
                "deficiency": 0.0,
                "effort_ops": archive_mean_effort(first_ops, recognition_ops, presentations),
                "nodes": "",
            })

    summary = {}
    for method in sorted({r["method"] for r in rows}):
        group = [r for r in rows if r["method"] == method]
        failures = sum(r["deficiency"] for r in group)
        summary[method] = {
            "cases": len(group),
            "failures": int(failures),
            "deficiency": aggregate_deficiency([r["deficiency"] for r in group]),
            "efficiency": 1 - aggregate_deficiency([r["deficiency"] for r in group]),
            "wilson95": wilson_interval(int(failures), len(group)),
            "median_effort_ops": statistics.median(r["effort_ops"] for r in group),
            "mean_effort_ops": statistics.mean(r["effort_ops"] for r in group),
        }
    payload = {"seed": SEED, "instances": len(instances), "summary": summary,
               "worked_threshold": {
                   "cases": 10000, "failures": 1, "deficiency": 0.0001,
                   "deficiency_percent": 0.01, "efficiency_percent": 99.99,
                   "wilson95": wilson_interval(1, 10000)}}
    (OUT / "results.json").write_text(json.dumps(payload, indent=2) + "\n")
    with (OUT / "results.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
        writer.writeheader(); writer.writerows(rows)

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    methods = ["dpll-majority", "dpll-jw", "dpll-first", "dpll-random",
               "archive-majority-r20", "archive-majority-r100"]
    labels = ["Majority", "JW", "First", "Random", "Archive r=20", "Archive r=100"]
    efforts = [summary[m]["median_effort_ops"] for m in methods]
    deficiencies = [summary[m]["deficiency"] * 100 for m in methods]
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    axes[0].bar(labels, efforts, color="#2563eb")
    axes[0].set_ylabel("Median declared operations")
    axes[0].set_title("Effort by inclination / archive")
    axes[0].tick_params(axis="x", rotation=30)
    axes[1].bar(labels, deficiencies, color="#059669")
    axes[1].axhline(0.01, color="#dc2626", linestyle="--", label="0.01% limit")
    axes[1].set_ylabel("Deficiency (%)")
    axes[1].set_title("Measured decision deficiency")
    axes[1].tick_params(axis="x", rotation=30)
    axes[1].legend()
    fig.tight_layout()
    fig.savefig(OUT / "comparison-graph.png", dpi=180)
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
