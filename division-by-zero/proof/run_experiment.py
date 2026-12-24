#!/usr/bin/env python3
"""Division by zero — the experiment.

Runs exactly what the frozen declaration in SESSION.md declared:
two families kept separate, one factor moves (numerator class),
laws L1-L4 fixed, exactness gate delta_max = 0.

The argument is symbolic: sympy simplifies 0*x to 0 for an arbitrary
symbol x, which is law L1 applied to every candidate at once, not a
searched sample. Concrete witnesses and controls are checked by
substitution (verification V), independent of the proof route.

Writes RESULTS.json beside this script. Deterministic: no seeds,
no randomness, no timestamps in the output.
"""

import json
from fractions import Fraction
from pathlib import Path

import sympy

x = sympy.symbols("x")

# Law L1, applied symbolically to an arbitrary candidate.
LHS = sympy.simplify(0 * x)  # -> 0 for every x


def family_nonzero(a_values):
    """Family N: a/0 with a nonzero. L2 demands 0*x = a; L1 says 0*x = 0."""
    cases = []
    for a in a_values:
        # Equation 0*x = a reduces, by L1, to 0 = a.
        reduced = sympy.Eq(LHS, a)
        existence = bool(reduced)  # False for every nonzero a
        cases.append({"a": a, "equation_reduces_to": f"0 = {a}",
                      "existence": existence})
    existence = any(c["existence"] for c in cases)
    # Uniqueness = at most one candidate. With no candidate it holds
    # vacuously; existence is the condition that fails.
    uniqueness = True
    failed = (not existence) + (not uniqueness)
    return {
        "family": "N (nonzero numerator, divisor 0)",
        "cases": cases,
        "existence": existence,
        "uniqueness_at_most_one": uniqueness,
        "conditions_failed": int(failed),
        "conditions_required": 2,
        "delta": failed / 2,
        "reason": "no solution: 0*x is 0 for every x, never a nonzero a",
    }


def family_zero(witnesses):
    """Family Z: 0/0. L2 demands 0*x = 0; L1 makes every x satisfy it."""
    checked = [{"x": str(w), "zero_times_x": str(Fraction(0) * w),
                "satisfies": Fraction(0) * w == 0} for w in witnesses]
    existence = any(c["satisfies"] for c in checked)
    # Two distinct witnesses (0 and 1, distinct by L4) both satisfy,
    # so at-most-one fails. Symbolically every x satisfies.
    distinct_satisfying = sorted({c["x"] for c in checked if c["satisfies"]})
    uniqueness = len(distinct_satisfying) <= 1
    failed = (not existence) + (not uniqueness)
    return {
        "family": "Z (zero numerator, divisor 0)",
        "symbolic": f"0*x simplifies to {LHS}, so 0*x = 0 for every x",
        "witnesses": checked,
        "distinct_satisfying_witnesses": distinct_satisfying,
        "existence": existence,
        "uniqueness_at_most_one": uniqueness,
        "conditions_failed": int(failed),
        "conditions_required": 2,
        "delta": failed / 2,
        "reason": "all solutions: every x satisfies 0*x = 0, so no unique value",
    }


def verify_by_substitution(a, divisor, claimed):
    """Verification V: divisor * claimed must return a."""
    product = Fraction(divisor) * Fraction(claimed)
    return {"claim": f"{a}/{divisor} = {claimed}",
            "divisor_times_claimed": str(product),
            "returns_numerator": product == Fraction(a)}


def main():
    fam_n = family_nonzero([-2, -1, 1, 2, 5])
    fam_z = family_zero([Fraction(0), Fraction(1), Fraction(2), Fraction(-5)])

    # Collapse check: if 1/0 = u kept L2, then 0*u = 1; by L1 0*u = 0;
    # hence 1 = 0, against L4.
    u = sympy.symbols("u")
    collapse = {
        "assumed": "1/0 = u with L2 kept, so 0*u = 1",
        "by_L1": f"0*u simplifies to {sympy.simplify(0 * u)}",
        "forces": "1 = 0",
        "contradicts": "L4 (0 is not equal to 1)",
    }

    controls = {
        "planted_error": verify_by_substitution(1, 0, 0),
        "easy_cases": [verify_by_substitution(6, 3, 2),
                       verify_by_substitution(0, 5, 0)],
    }
    controls["planted_error_caught"] = not controls["planted_error"]["returns_numerator"]
    controls["easy_cases_pass"] = all(c["returns_numerator"] for c in controls["easy_cases"])
    controls["valid"] = controls["planted_error_caught"] and controls["easy_cases_pass"]

    families = [fam_n, fam_z]
    delta_max = 0
    passing = [f["family"] for f in families if f["delta"] <= delta_max]

    prediction_held = (
        fam_n["delta"] == 0.5 and not fam_n["existence"]
        and fam_z["delta"] == 0.5 and fam_z["existence"]
        and not fam_z["uniqueness_at_most_one"]
    )
    losing_condition_occurred = bool(passing) or not controls["valid"]

    results = {
        "delta_max": delta_max,
        "families": families,
        "families_passing_gate": passing,
        "families_passing_count": f"{len(passing)}/{len(families)}",
        "same_delta_opposite_reason": fam_n["delta"] == fam_z["delta"],
        "collapse_check": collapse,
        "controls": controls,
        "prediction_held": prediction_held,
        "losing_condition_occurred": losing_condition_occurred,
    }

    out = Path(__file__).with_name("RESULTS.json")
    out.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n",
                   encoding="utf-8")
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
