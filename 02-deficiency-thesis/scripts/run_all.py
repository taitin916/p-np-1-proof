#!/usr/bin/env python3
"""Run every example in this package. Usage: python3 run_all.py [--delta-max 0.67]"""
import argparse, os, subprocess, sys
p = argparse.ArgumentParser(); p.add_argument("--delta-max", type=float, default=0.0001)
a = p.parse_args()
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "examples")
slugs = sorted(d for d in os.listdir(root) if os.path.exists(os.path.join(root, d, "run.py"))) if os.path.isdir(root) else []
if not slugs:
    print(f"ERROR: no example folders with run.py found in {root}", file=sys.stderr)
    sys.exit(1)
for slug in slugs:
    print("=" * 72); print(slug)
    subprocess.run([sys.executable, "run.py", "--delta-max", str(a.delta_max)],
                   cwd=os.path.join(root, slug), check=True)
