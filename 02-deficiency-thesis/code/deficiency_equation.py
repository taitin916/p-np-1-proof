"""Reference implementation of the deficiency equation.

The governing system is G = (mu, gamma, A, delta_max, pi):
inclination, goal, archive, externally fixed deficiency limit, envelope.
A method is admissible only when its measured deficiency does not exceed
delta_max. Among admissible methods, the equation selects least effort.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import ceil, isfinite, sqrt
from typing import Iterable, Mapping, Optional, Sequence


@dataclass(frozen=True)
class Measurement:
    method: str
    deficiency: float          # delta, dimensionless, normally in [0, 1]
    effort: float              # declared operation count C
    correct: bool = True
    value: Optional[float] = None

    @property
    def efficiency(self) -> float:
        return 1.0 - self.deficiency


def _check_probability(x: float, name: str) -> None:
    if not isfinite(x) or not 0.0 <= x <= 1.0:
        raise ValueError(f"{name} must be finite and in [0, 1]")


def deficiency_decision(correct: bool, verified: bool = True) -> float:
    """One decision case: 0 only for a correct, independently verified result."""
    return 0.0 if correct and verified else 1.0


def deficiency_maximization(achieved: float, optimum: float) -> float:
    """Relative shortfall for a maximization objective."""
    scale = max(abs(optimum), 1e-12)
    return min(1.0, max(0.0, (optimum - achieved) / scale))


def deficiency_minimization(achieved: float, optimum: float) -> float:
    """Relative excess for a minimization objective."""
    scale = max(abs(optimum), 1e-12)
    return min(1.0, max(0.0, (achieved - optimum) / scale))


def aggregate_deficiency(deficiencies: Sequence[float]) -> float:
    """Mean deficiency over cases; for 0/1 decision loss this is failure rate."""
    if not deficiencies:
        raise ValueError("at least one case is required")
    for d in deficiencies:
        _check_probability(d, "deficiency")
    return sum(deficiencies) / len(deficiencies)


def wilson_interval(failures: int, cases: int, z: float = 1.959963984540054):
    """Wilson score interval for a binomial failure/deficiency rate."""
    if cases <= 0 or not 0 <= failures <= cases:
        raise ValueError("require 0 <= failures <= cases and cases > 0")
    p = failures / cases
    den = 1.0 + z * z / cases
    centre = (p + z * z / (2 * cases)) / den
    half = z * sqrt(p * (1 - p) / cases + z * z / (4 * cases * cases)) / den
    return max(0.0, centre - half), min(1.0, centre + half)


def effort(reprocessing: float) -> float:
    """E = 1 + R. R is reprocessing in declared boundary-step units."""
    if reprocessing < 0 or not isfinite(reprocessing):
        raise ValueError("reprocessing must be finite and nonnegative")
    return 1.0 + reprocessing


def effort_ratio(effort_method: float, effort_reference: float) -> float:
    if effort_method < 0 or effort_reference <= 0:
        raise ValueError("efforts must be nonnegative with positive reference")
    return effort_method / effort_reference


def effort_loss(effort_method: float, effort_reference: float) -> float:
    """Excess effort over the reference; savings are reported by the ratio."""
    return max(0.0, effort_ratio(effort_method, effort_reference) - 1.0)


def archive_mean_effort(first_effort: float, recognition_effort: float,
                        presentations: int) -> float:
    """Mean effort per presentation, first arrival paying in full."""
    if presentations < 1:
        raise ValueError("presentations must be at least 1")
    if first_effort < 0 or recognition_effort < 0:
        raise ValueError("efforts must be nonnegative")
    return (first_effort + (presentations - 1) * recognition_effort) / presentations


def archive_breakeven(first_effort: float, recognition_effort: float,
                      resolve_effort: float) -> Optional[int]:
    """First presentation count at which archive mean effort <= resolving.

    Returns None when recognition is not cheaper than resolving.
    """
    if recognition_effort >= resolve_effort:
        return None
    if first_effort <= resolve_effort:
        return 1
    # first + (r-1)rec <= r*resolve  <=>  r >= (first-rec)/(resolve-rec)
    return max(1, ceil((first_effort - recognition_effort) /
                       (resolve_effort - recognition_effort)))


def key_value(coordinate_matches: Mapping[str, bool]) -> float:
    """Exact gate value: 1 iff every declared coordinate matches, else 0."""
    if not coordinate_matches:
        raise ValueError("at least one gate coordinate is required")
    return 1.0 if all(coordinate_matches.values()) else 0.0


def key_crosses(coordinate_matches: Mapping[str, bool]) -> bool:
    """Accepted-key rule: value exactly 1 crosses; less or more does not."""
    return key_value(coordinate_matches) == 1.0


def select_method(measurements: Iterable[Measurement],
                  delta_max: float) -> Optional[Measurement]:
    """The usable equation: least effort subject to delta <= delta_max.

    Ties are broken by lower deficiency, then method name for determinism.
    Returns None if no measured method satisfies the externally fixed limit.
    """
    _check_probability(delta_max, "delta_max")
    admissible = [m for m in measurements
                  if m.correct and m.deficiency <= delta_max]
    if not admissible:
        return None
    return min(admissible, key=lambda m: (m.effort, m.deficiency, m.method))


def success(deficiency: float, delta_max: float = 0.0001) -> bool:
    """Default success line: delta <= 0.01% = 0.0001 (efficiency >= 99.99%)."""
    _check_probability(deficiency, "deficiency")
    _check_probability(delta_max, "delta_max")
    return deficiency <= delta_max
