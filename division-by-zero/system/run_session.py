#!/usr/bin/env python3
"""Division-by-zero systems: exact enumeration over F_p, p in {2,3,5,7}.

Candidates (declaration frozen in SESSION.md before first run):
  meadow       carrier F_p,            inv(0)=0
  projective   carrier F_p + {inf},    partial operations
  wheel        carrier F_p + {inf,bot}, total, 0*inf=bot
  archive-pair carrier F_p x F_p,      a embedded as (a,a), a/0=(0,a)

Outputs results.json and RESULTS.md in this folder. Deterministic:
no timestamps, no randomness, no input files.
"""
import itertools
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
INF, BOT = "inf", "bot"
FIELDS = [2, 3, 5, 7]
CANDIDATES = ["meadow", "projective", "wheel", "archive-pair"]


# ---------------------------------------------------------------- candidates
class System:
    def __init__(self, name, p):
        self.name, self.p = name, p
        if name == "meadow":
            self.carrier = list(range(p))
            self.zero, self.one = 0, 1 % p
            self.embedded = list(range(p))
        elif name == "projective":
            self.carrier = list(range(p)) + [INF]
            self.zero, self.one = 0, 1 % p
            self.embedded = list(range(p))
        elif name == "wheel":
            self.carrier = list(range(p)) + [INF, BOT]
            self.zero, self.one = 0, 1 % p
            self.embedded = list(range(p))
        elif name == "archive-pair":
            self.carrier = [(a, b) for a in range(p) for b in range(p)]
            self.zero, self.one = (0, 0), (1 % p, 1 % p)
            self.embedded = [(a, a) for a in range(p)]
        else:
            raise ValueError(name)

    def embed(self, a):
        return (a, a) if self.name == "archive-pair" else a

    def neg(self, x):
        if x is None:
            return None
        p = self.p
        if self.name == "archive-pair":
            return (-x[0] % p, -x[1] % p)
        if x in (INF, BOT):
            return x
        return -x % p

    def add(self, x, y):
        if x is None or y is None:
            return None
        p = self.p
        if self.name == "archive-pair":
            return ((x[0] + y[0]) % p, (x[1] + y[1]) % p)
        if BOT in (x, y):
            return BOT
        if INF in (x, y):
            if x == y == INF:
                return BOT if self.name == "wheel" else None
            return INF
        return (x + y) % p

    def mul(self, x, y):
        if x is None or y is None:
            return None
        p = self.p
        if self.name == "archive-pair":
            return (x[0] * y[0] % p, x[1] * y[1] % p)
        if BOT in (x, y):
            return BOT
        if INF in (x, y):
            other = y if x == INF else x
            if other == 0:
                return BOT if self.name == "wheel" else None
            return INF
        return (x * y) % p

    def inv(self, x):
        if x is None:
            return None
        p = self.p
        if self.name == "archive-pair":
            f = 0 if x[0] == 0 else pow(x[0], -1, p)
            g = 1 if x[1] == 0 else pow(x[1], -1, p)
            return (f, g)
        if x == INF:
            return 0
        if x == BOT:
            return BOT
        if x == 0:
            return 0 if self.name == "meadow" else INF
        return pow(x, -1, p)

    def div(self, x, y):
        return self.mul(x, self.inv(y))

    def sub(self, x, y):
        return self.add(x, self.neg(y))


# ------------------------------------------------- independent implementation
# V: operation tables rebuilt from case tables, written separately from the
# formulas above. Every table entry and every identity count must match.
def tables_v(name, p):
    s = System(name, p)
    add, mul, inv = {}, {}, {}

    def fin_inv(a):
        return next(b for b in range(p) if a * b % p == 1)

    for x in s.carrier:
        if name == "archive-pair":
            inv[x] = ((0 if x[0] == 0 else fin_inv(x[0])),
                      (1 if x[1] == 0 else fin_inv(x[1])))
        elif x == INF:
            inv[x] = 0
        elif x == BOT:
            inv[x] = BOT
        elif x == 0:
            inv[x] = 0 if name == "meadow" else INF
        else:
            inv[x] = fin_inv(x)
    for x, y in itertools.product(s.carrier, repeat=2):
        if name == "archive-pair":
            add[x, y] = ((x[0] + y[0]) % p, (x[1] + y[1]) % p)
            mul[x, y] = (x[0] * y[0] % p, x[1] * y[1] % p)
        elif name == "meadow":
            add[x, y] = (x + y) % p
            mul[x, y] = (x * y) % p
        else:  # projective / wheel share the case table; wheel totalises
            if BOT in (x, y):
                add[x, y] = mul[x, y] = BOT
            elif x == y == INF:
                add[x, y] = BOT if name == "wheel" else None
                mul[x, y] = INF
            elif INF in (x, y):
                add[x, y] = INF
                other = y if x == INF else x
                mul[x, y] = (BOT if name == "wheel" else None) if other == 0 else INF
            else:
                add[x, y] = (x + y) % p
                mul[x, y] = (x * y) % p
    return add, mul, inv


class SystemV(System):
    """Same interface, operations served from the V tables."""

    def __init__(self, name, p):
        super().__init__(name, p)
        self._add, self._mul, self._inv = tables_v(name, p)

    def add(self, x, y):
        return None if x is None or y is None else self._add[x, y]

    def mul(self, x, y):
        return None if x is None or y is None else self._mul[x, y]

    def inv(self, x):
        return None if x is None else self._inv[x]


# ------------------------------------------------------------------ identities
# Each identity: (key, core, arity, predicate(system, *vars) -> True/False/None)
# None = premise does not hold (cancellation): instance not counted.
# Undefined (None result inside) counts as not preserved, tallied separately.
def eq(a, b):
    return a is not None and b is not None and a == b


IDENTITIES = [
    ("add_comm", "ring", 2, lambda s, x, y: eq(s.add(x, y), s.add(y, x))),
    ("add_assoc", "ring", 3, lambda s, x, y, z: eq(s.add(s.add(x, y), z), s.add(x, s.add(y, z)))),
    ("mul_comm", "ring", 2, lambda s, x, y: eq(s.mul(x, y), s.mul(y, x))),
    ("mul_assoc", "ring", 3, lambda s, x, y, z: eq(s.mul(s.mul(x, y), z), s.mul(x, s.mul(y, z)))),
    ("distributivity", "ring", 3, lambda s, x, y, z: eq(s.mul(x, s.add(y, z)), s.add(s.mul(x, y), s.mul(x, z)))),
    ("add_identity", "ring", 1, lambda s, x: eq(s.add(x, s.zero), x)),
    ("mul_identity", "ring", 1, lambda s, x: eq(s.mul(x, s.one), x)),
    ("self_subtraction", "ring", 1, lambda s, x: eq(s.sub(x, x), s.zero)),
    ("zero_annihilation", "ring", 1, lambda s, x: eq(s.mul(s.zero, x), s.zero)),
    ("add_cancellation", "ring", 3, lambda s, x, y, z:
        None if not eq(s.add(x, z), s.add(y, z)) else x == y),
    ("division_total", "division", 2, lambda s, x, y: s.div(x, y) is not None),
    ("division_inverse", "division", 2, lambda s, x, y: eq(s.mul(s.div(x, y), y), x)),
    ("self_division", "division", 1, lambda s, x: eq(s.div(x, x), s.one)),
    ("reciprocal_involution", "division", 1, lambda s, x: eq(s.inv(s.inv(x)), x)),
    ("mul_div_cancel", "division", 2, lambda s, x, y: eq(s.div(s.mul(x, y), y), x)),
    ("mul_cancellation_embedded", "division", 3, lambda s, c, x, y:
        None if c not in s.embedded or c == s.zero or not eq(s.mul(c, x), s.mul(c, y)) else x == y),
    ("mul_cancellation_arbitrary", "division", 3, lambda s, c, x, y:
        None if c == s.zero or not eq(s.mul(c, x), s.mul(c, y)) else x == y),
]


def count_identities(system, domain):
    out = {}
    for key, core, arity, pred in IDENTITIES:
        kept = total = 0
        for vars_ in itertools.product(domain, repeat=arity):
            r = pred(system, *vars_)
            if r is None:
                continue
            total += 1
            kept += bool(r)
        out[key] = {"core": core, "kept": kept, "total": total,
                    "universal": kept == total}
    return out


def score(counts, core=None):
    sel = [v for v in counts.values() if core is None or v["core"] == core]
    uni = sum(v["universal"] for v in sel)
    kept = sum(v["kept"] for v in sel)
    total = sum(v["total"] for v in sel)
    return {"universal_kept": uni, "universal_total": len(sel),
            "instances_kept": kept, "instances_total": total,
            "delta_universal": round(1 - uni / len(sel), 6),
            "delta_instances": round(1 - kept / total, 6)}


def fmt(x):
    return str(x)


def analyse(name, p):
    s = System(name, p)
    sv = SystemV(name, p)
    whole = count_identities(s, s.carrier)
    whole_v = count_identities(sv, sv.carrier)
    embedded = count_identities(s, s.embedded)
    embedded_v = count_identities(sv, sv.embedded)
    assert whole == whole_v and embedded == embedded_v, f"V mismatch {name} F{p}"
    # a/0 behaviour over embedded numerators
    quotients = [s.div(s.embed(a), s.zero) for a in range(p)]
    distinct = len({fmt(q) for q in quotients})
    # uniqueness senses for b=0
    sols_a = {a: [fmt(x) for x in s.carrier if eq(s.mul(s.zero, x), s.embed(a))]
              for a in range(p)}
    return {
        "carrier_size": len(s.carrier),
        "whole": {"identities": whole, "all": score(whole),
                  "ring": score(whole, "ring"), "division": score(whole, "division")},
        "embedded": {"identities": embedded, "all": score(embedded),
                     "ring": score(embedded, "ring"),
                     "division": score(embedded, "division")},
        "a_over_0": [fmt(q) for q in quotients],
        "a_over_0_distinct": distinct,
        "zero_times_x_solutions": {str(a): sols_a[a] for a in range(p)},
        "v_match": True,
    }


def controls():
    out = {}
    # C1: no candidate may claim 0*x=0 for all x AND (1/0)*0=1 with 0!=1.
    c1 = {}
    for name in CANDIDATES:
        s = System(name, 5)
        zero_ann = all(eq(s.mul(s.zero, x), s.zero) for x in s.carrier)
        inv_zero = eq(s.mul(s.div(s.one, s.zero), s.zero), s.one)
        c1[name] = {"zero_annihilation_universal": zero_ann,
                    "division_inverse_at_zero": inv_zero,
                    "both_claimed": zero_ann and inv_zero}
    out["C1_fake_both_claims"] = c1
    out["C1_caught"] = not any(v["both_claimed"] for v in c1.values())
    # C2: meadow mislabelled as wheel must be rejected by V table comparison.
    meadow_tables = tables_v("meadow", 5)
    wheel_tables = tables_v("wheel", 5)
    out["C2_mislabel_caught"] = meadow_tables != wheel_tables
    # Easy cases: embedded nonzero arithmetic in every candidate.
    easy = {}
    for name in CANDIDATES:
        s = System(name, 5)
        ok = all(eq(s.mul(s.div(s.embed(a), s.embed(b)), s.embed(b)), s.embed(a))
                 for a in range(5) for b in range(1, 5))
        easy[name] = ok
    out["easy_embedded_nonzero"] = easy
    return out


def main():
    results = {"fields": {}, "controls": controls()}
    for p in FIELDS:
        results["fields"][str(p)] = {name: analyse(name, p) for name in CANDIDATES}
    (HERE / "results.json").write_text(
        json.dumps(results, indent=1, sort_keys=True) + "\n", encoding="utf-8")

    lines = []
    f5 = results["fields"]["5"]
    lines.append("## Measured tables (generated by run_session.py)\n")
    lines.append("### F5, whole carrier — universal score / instance score\n")
    lines.append("| Candidate | Carrier | Ring universal | Ring instances | "
                 "Division universal | Division instances | All universal | All instances |")
    lines.append("|---|---:|---|---|---|---|---|---|")
    for name in CANDIDATES:
        w = f5[name]["whole"]
        lines.append(
            f"| {name} | {f5[name]['carrier_size']} "
            f"| {w['ring']['universal_kept']}/{w['ring']['universal_total']} "
            f"| {w['ring']['instances_kept']}/{w['ring']['instances_total']} "
            f"| {w['division']['universal_kept']}/{w['division']['universal_total']} "
            f"| {w['division']['instances_kept']}/{w['division']['instances_total']} "
            f"| {w['all']['universal_kept']}/{w['all']['universal_total']} "
            f"| {w['all']['instances_kept']}/{w['all']['instances_total']} |")
    lines.append("\n### F5, embedded elements only\n")
    lines.append("| Candidate | Ring universal | Division universal | All universal | All instances |")
    lines.append("|---|---|---|---|---|")
    for name in CANDIDATES:
        e = f5[name]["embedded"]
        lines.append(
            f"| {name} | {e['ring']['universal_kept']}/{e['ring']['universal_total']} "
            f"| {e['division']['universal_kept']}/{e['division']['universal_total']} "
            f"| {e['all']['universal_kept']}/{e['all']['universal_total']} "
            f"| {e['all']['instances_kept']}/{e['all']['instances_total']} |")
    lines.append("\n### F5, identity by identity (whole carrier, kept/total)\n")
    header = "| Identity | Core | " + " | ".join(CANDIDATES) + " |"
    lines.append(header)
    lines.append("|---|---|" + "---|" * len(CANDIDATES))
    for key, core, _, _ in IDENTITIES:
        cells = []
        for name in CANDIDATES:
            v = f5[name]["whole"]["identities"][key]
            mark = " ✓" if v["universal"] else ""
            cells.append(f"{v['kept']}/{v['total']}{mark}")
        lines.append(f"| {key} | {core} | " + " | ".join(cells) + " |")
    lines.append("\n### a/0 for a = 0..4 in F5, and solutions of 0·x = a\n")
    lines.append("| Candidate | a/0 values | Distinct | #solutions 0·x=a (a=0,1) |")
    lines.append("|---|---|---:|---|")
    for name in CANDIDATES:
        r = f5[name]
        sols = r["zero_times_x_solutions"]
        lines.append(f"| {name} | {', '.join(r['a_over_0'])} | {r['a_over_0_distinct']}/5 "
                     f"| {len(sols['0'])}, {len(sols['1'])} |")
    lines.append("\n### All fields, whole carrier, all-identity scores\n")
    lines.append("| Field | " + " | ".join(CANDIDATES) + " |")
    lines.append("|---|" + "---|" * len(CANDIDATES))
    for p in FIELDS:
        cells = []
        for name in CANDIDATES:
            a = results["fields"][str(p)][name]["whole"]["all"]
            cells.append(f"{a['universal_kept']}/{a['universal_total']} uni, "
                         f"{a['instances_kept']}/{a['instances_total']} inst")
        lines.append(f"| F{p} | " + " | ".join(cells) + " |")
    c = results["controls"]
    lines.append("\n### Controls\n")
    lines.append(f"- C1 fake both-claims caught: {c['C1_caught']}")
    for name in CANDIDATES:
        v = c["C1_fake_both_claims"][name]
        lines.append(f"  - {name}: 0·x=0 universal={v['zero_annihilation_universal']}, "
                     f"(1/0)·0=1 is {v['division_inverse_at_zero']}")
    lines.append(f"- C2 meadow-mislabelled-as-wheel caught by V: {c['C2_mislabel_caught']}")
    lines.append(f"- Easy embedded-nonzero cases pass: {c['easy_embedded_nonzero']}")
    lines.append("- V independent implementation: all identity counts matched "
                 "exactly for every candidate and field (asserted in code).")
    (HERE / "RESULTS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
