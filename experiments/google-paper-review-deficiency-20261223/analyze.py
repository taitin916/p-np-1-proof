#!/usr/bin/env python3
"""Compute delta per labeller per paper from claims.csv files.
Self-contained: reads only labeller-a/claims.csv and labeller-b/claims.csv
beside this script. Prints a markdown table and separation verdicts.
"""
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAPERS = ["google", "cook", "natarajan-vidick"]
LINES = [0.0, 0.05, 0.15, 0.30]
PREDICTED = {"google": 0.05, "cook": 0.05, "natarajan-vidick": 0.25}


PAPER_ALIASES = {
    "google_pvsnp_lean": "google",
    "Google PvsNP.lean": "google",
    "cook1971": "cook",
    "Cook 1971": "cook",
    "natarajan_vidick2018_retracted": "natarajan-vidick",
    "Natarajan-Vidick 2018": "natarajan-vidick",
    # Retraction-notice rows are metadata about the paper, not claims in it;
    # excluded from the primary delta, reported as sensitivity in summary.
}


def load(labeller):
    path = ROOT / labeller / "claims.csv"
    rows = list(csv.DictReader(path.open(encoding="utf-8")))
    out = {}
    for paper in PAPERS:
        marks = Counter(
            r["mark"].strip()
            for r in rows
            if PAPER_ALIASES.get(r["paper"].strip()) == paper
        )
        total = sum(marks.values())
        out[paper] = {
            "total": total,
            "measured": marks.get("measured", 0),
            "defined": marks.get("defined", 0),
            "claimed": marks.get("claimed", 0),
            "delta": (marks.get("claimed", 0) / total) if total else None,
        }
    return out


def main():
    results = {lab: load(lab) for lab in ["labeller-a", "labeller-b"]}
    print("| Paper | Labeller | claimed/total | δ | measured/total | defined/total | lines passed (δ≤line) |")
    print("|---|---|---|---|---|---|---|")
    for paper in PAPERS:
        for lab in ["labeller-a", "labeller-b"]:
            r = results[lab][paper]
            passed = ", ".join(str(x) for x in LINES if r["delta"] is not None and r["delta"] <= x) or "none"
            print(
                f"| {paper} | {lab} | {r['claimed']}/{r['total']} | {r['delta']:.4f} "
                f"| {r['measured']}/{r['total']} | {r['defined']}/{r['total']} | {passed} |"
            )
    print()
    for lab in ["labeller-a", "labeller-b"]:
        sep = results[lab]["natarajan-vidick"]["delta"] - results[lab]["cook"]["delta"]
        verdict = "SEPARATES" if sep >= 0.15 else "FAILS TO SEPARATE (instrument loses)"
        print(f"{lab}: separation δ(retracted)−δ(sound) = {sep:.4f} -> {verdict}")
    print()
    for paper in PAPERS:
        for lab in ["labeller-a", "labeller-b"]:
            d = results[lab][paper]["delta"]
            inside = abs(d - PREDICTED[paper]) <= 0.10
            print(f"{paper} {lab}: δ={d:.4f} predicted {PREDICTED[paper]:.2f} "
                  f"-> {'within' if inside else 'OUTSIDE'} ±0.10")
    (ROOT / "results.json").write_text(
        json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
