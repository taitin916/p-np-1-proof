import unittest

from deficiency_equation import (
    Measurement, aggregate_deficiency, archive_breakeven,
    archive_mean_effort, deficiency_decision, deficiency_maximization,
    deficiency_minimization, effort, effort_loss, key_crosses,
    select_method, success, wilson_interval,
)


class DeficiencyEquationTests(unittest.TestCase):
    def test_decision_and_objective_deficiency(self):
        self.assertEqual(deficiency_decision(True, True), 0.0)
        self.assertEqual(deficiency_decision(True, False), 1.0)
        self.assertAlmostEqual(deficiency_maximization(9999, 10000), 0.0001)
        self.assertAlmostEqual(deficiency_minimization(10001, 10000), 0.0001)

    def test_sat_001_percent_arithmetic(self):
        delta = aggregate_deficiency([0.0] * 9999 + [1.0])
        self.assertAlmostEqual(delta, 0.0001)
        self.assertTrue(success(delta))
        self.assertAlmostEqual(1 - delta, 0.9999)
        lo, hi = wilson_interval(1, 10000)
        self.assertLess(lo, delta)
        self.assertGreater(hi, delta)

    def test_effort_and_archive(self):
        self.assertEqual(effort(0), 1.0)
        self.assertEqual(effort(2.5), 3.5)
        self.assertAlmostEqual(effort_loss(125, 100), 0.25)
        self.assertAlmostEqual(archive_mean_effort(100, 5, 20), 9.75)
        self.assertEqual(archive_breakeven(100, 5, 40), 3)
        self.assertIsNone(archive_breakeven(100, 40, 40))

    def test_exact_key_gate(self):
        self.assertTrue(key_crosses({"fingerprint": True, "goal": True,
                                     "inclination": True, "envelope": True}))
        self.assertFalse(key_crosses({"fingerprint": True, "goal": False,
                                      "inclination": True, "envelope": True}))

    def test_constrained_selection(self):
        rows = [Measurement("fast-lossy", 0.001, 10),
                Measurement("exact-slow", 0.0, 100),
                Measurement("within-limit", 0.0001, 50)]
        self.assertEqual(select_method(rows, 0.0001).method, "within-limit")
        self.assertIsNone(select_method(rows, 0.0).__class__ and
                          select_method([rows[0]], 0.0))


if __name__ == "__main__":
    unittest.main()
