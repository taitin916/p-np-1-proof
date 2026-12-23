#!/usr/bin/env python3
"""Verify every example runs: exit 0, prints SUCCESS cases at
delta_max=0.01%, and two runs give identical output. Decision examples
(SPEC 3.1: delta = 0 correct-and-verified, else 1) print FAILURE only for a
wrong verdict, so FAILURE is not required from every script; effort
comparison there is lambda, reported beside delta. No stored results used.
Usage: python3 test_examples.py"""
import os, subprocess, sys
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "examples")
slugs = sorted(d for d in os.listdir(root) if os.path.exists(os.path.join(root, d, "run.py"))) if os.path.isdir(root) else []
if not slugs:
    print(f"ERROR: no example folders with run.py found in {root}", file=sys.stderr)
    sys.exit(1)
failed = 0
for slug in slugs:
    d = os.path.join(root, slug)
    out = subprocess.run([sys.executable, "run.py"], cwd=d, capture_output=True, text=True, timeout=300)
    out2 = subprocess.run([sys.executable, "run.py"], cwd=d, capture_output=True, text=True, timeout=300)
    checks = {"exit0": out.returncode == 0, "has_success": "SUCCESS" in out.stdout,
              "deterministic": out.stdout == out2.stdout}
    status = "PASS" if all(checks.values()) else "FAIL"
    if status == "FAIL": failed += 1
    print(slug, status, checks)
print(f"{len(slugs)} tested, ALL PASS" if failed == 0 else f"{len(slugs)} tested, {failed} FAILED")
sys.exit(1 if failed else 0)
