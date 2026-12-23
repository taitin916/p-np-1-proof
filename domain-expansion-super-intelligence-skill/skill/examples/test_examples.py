#!/usr/bin/env python3
"""Verify every example runs: exit 0, prints SUCCESS and FAILURE cases at
delta_max=0.01%, and two runs give identical output. No stored results are used.
Usage: python3 test_examples.py"""
import os, subprocess, sys
root = os.path.dirname(os.path.abspath(__file__)); failed = 0
for slug in sorted(d for d in os.listdir(root) if os.path.exists(os.path.join(root, d, "run.py"))):
    d = os.path.join(root, slug)
    out = subprocess.run([sys.executable, "run.py"], cwd=d, capture_output=True, text=True, timeout=300)
    out2 = subprocess.run([sys.executable, "run.py"], cwd=d, capture_output=True, text=True, timeout=300)
    checks = {"exit0": out.returncode == 0, "has_success": "SUCCESS" in out.stdout,
              "has_failure": "FAILURE" in out.stdout, "deterministic": out.stdout == out2.stdout}
    status = "PASS" if all(checks.values()) else "FAIL"
    if status == "FAIL": failed += 1
    print(slug, status, checks)
print("ALL PASS" if failed == 0 else f"{failed} FAILED")
sys.exit(1 if failed else 0)
