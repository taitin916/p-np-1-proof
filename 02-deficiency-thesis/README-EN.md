# The Deficiency Thesis

A second, separate thesis.

Deficiency theory is the extreme case of use, and at the same time the criterion by which different results are measured, tuned, and directed toward a goal and a specified deficiency ratio.

## The equation
m* = argmin C(m,x,A) subject to δ(m,x) ≤ δmax and V(m,x)=1

Choose the least-effort verified method inside a permitted deficiency fixed before measuring.

## Website concept
A visitor uploads a data package; the website runs the problem-solving script on it and displays the result: solution, effort, deficiency ratio, and verdict at the specified limit. Every number comes from actually running code.

## Contents
- `SPEC-EN.md` / `SPEC-AR.md`: mathematical specification
- `COEFFICIENTS-PAPER-EN.md`: coefficient definitions
- `examples/`: runnable scripts for eight famous problems, each folder with run.py and problem.txt
- `scripts/`: run-all and example tests

## Run
python scripts/run_all.py --delta-max 0.67
cd examples/sat && python run.py problem.txt --delta-max 0.0001

δmax is a fraction in [0,1]: 0.0001 means 0.01%, 0.67 means 67%.
