#!/usr/bin/env python3
"""Match labeller A/B claims by paraphrase similarity; record disagreements.
No voting: both marks are kept. Unmatched claims are inventory disagreements.
"""
import csv
import difflib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ALIASES = {
    "google_pvsnp_lean": "google", "Google PvsNP.lean": "google",
    "cook1971": "cook", "Cook 1971": "cook",
    "natarajan_vidick2018_retracted": "natarajan-vidick",
    "Natarajan-Vidick 2018": "natarajan-vidick",
}


def norm(s):
    return re.sub(r"[^a-z0-9 ]", " ", s.lower()).split()


def load(lab):
    rows = list(csv.DictReader((ROOT / lab / "claims.csv").open(encoding="utf-8")))
    out = {}
    for r in rows:
        paper = ALIASES.get(r["paper"].strip())
        if paper:
            out.setdefault(paper, []).append(r)
    return out


def main():
    a, b = load("labeller-a"), load("labeller-b")
    lines = ["# Labeller disagreements (recorded, not voted)", ""]
    for paper in ["google", "cook", "natarajan-vidick"]:
        pairs = []
        for ra in a[paper]:
            for rb in b[paper]:
                score = difflib.SequenceMatcher(
                    None, norm(ra["claim_paraphrase"]), norm(rb["claim_paraphrase"])
                ).ratio()
                if score >= 0.45:
                    pairs.append((score, ra, rb))
        pairs.sort(key=lambda x: -x[0])
        used_a, used_b, matched = set(), set(), []
        for score, ra, rb in pairs:
            if ra["claim_id"] in used_a or rb["claim_id"] in used_b:
                continue
            used_a.add(ra["claim_id"]); used_b.add(rb["claim_id"])
            matched.append((score, ra, rb))
        disagree = [(s, ra, rb) for s, ra, rb in matched if ra["mark"] != rb["mark"]]
        lines += [
            f"## {paper}",
            "",
            f"- Labeller A inventory: {len(a[paper])} claims; "
            f"Labeller B inventory: {len(b[paper])} claims.",
            f"- Matched by paraphrase similarity: {len(matched)} pairs; "
            f"mark disagreements among matched: {len(disagree)}/{len(matched)}.",
            f"- Unmatched (inventory disagreement): A {len(a[paper]) - len(used_a)}, "
            f"B {len(b[paper]) - len(used_b)}.",
            "",
        ]
        for score, ra, rb in disagree:
            lines.append(
                f"- A {ra['claim_id']} [{ra['mark']}] vs B {rb['claim_id']} [{rb['mark']}] "
                f"(similarity {score:.2f}): {ra['claim_paraphrase']}"
            )
        lines.append("")
    (ROOT / "DISAGREEMENTS.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
