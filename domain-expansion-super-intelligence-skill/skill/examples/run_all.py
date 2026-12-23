#!/usr/bin/env python3
"""Run every example in this package. Usage: python3 run_all.py [--delta-max 0.67]"""
import argparse, os, subprocess, sys
p = argparse.ArgumentParser(); p.add_argument("--delta-max", type=float, default=0.0001)
a = p.parse_args()
if not 0 <= a.delta_max <= 1: p.error('--delta-max must be a fraction in [0, 1] (0.0001 = 0.01%, 0.01 = 1%, 0.67 = 67%)')
 root = os.path.dirname(os.path.abspath(__file__))
for slug in sorted(d for d in os.listdir(root) if os.path.exists(os.path.join(root, d, "run.py"))):
    print("=" * 72); print(slug)
    subprocess.run([sys.executable, "run.py", "--delta-max", str(a.delta_max)],
                   cwd=os.path.join(root, slug), check=True)
