# Experiments — a plain-language guide (English)

**Download:** [experiments-review-package-20261222.zip](experiments-review-package-20261222.zip)

**Arabic version:** [EXPERIMENTS-AR.md](EXPERIMENTS-AR.md) · **Back to:** [README.md](README.md)

## What is this package, in ordinary words?

Imagine a hard puzzle with a huge number of possible answers. Checking one proposed answer is usually easy, but finding the right one can feel like searching a maze. This package collects hands-on experiments that try a particular equation-based idea on several famous hard puzzles, so you can look at the evidence yourself instead of taking anyone's word for it.

It is a review package: scripts you can run, tables (CSV) you can open in a spreadsheet, graphs you can look at, and archives of the recorded sessions. Experiments can support or challenge an idea; by themselves they are not a mathematical proof. Please inspect them critically.

## The 12 sessions inside

| # | Session | What an ordinary reader should look for |
|---|---|---|
| 1 | Equation specification | The exact rules/formula being tested, stated before the runs. Start here. |
| 2 | Main experiment (0.01) | The central run and its headline measurements. |
| 3 | UNSAT | Cases with no valid answer — does the method correctly report none? |
| 4 | Knapsack | Choosing the best items to fit in a bag with a weight limit. |
| 5 | TSP (travelling salesman) | Finding a short route that visits every place once. |
| 6 | Graph colouring | Colouring a map/network so neighbours differ, with few colours. |
| 7 | SAT67 | A larger logic puzzle (SAT) at the 67 scale. |
| 8 | Knapsack67 | The bag problem at the larger 67 scale. |
| 9 | TSP67 | The route problem at the larger 67 scale. |
| 10 | Colouring67 | The colouring problem at the larger 67 scale. |
| 11 | Sweep | Many settings tried in a row — look for where results change. |
| 12 | SAT applications | Using the SAT setup on applied examples. |

## Try it yourself (suggested)

1. Download and unzip `experiments-review-package-20261222.zip`.
2. Read the README inside the unzipped folder first — it names the files and the intended order.
3. Open a CSV table in a spreadsheet and a graph image; check that the numbers and the picture tell the same story.
4. If you have Python installed, run one small Python script from a session folder, for example `python3 script_name.py` (use the actual script name shown in that folder, and follow any requirements note inside the package). Start small; larger sessions may take longer.
5. Change one input slightly — a size, a limit, or a setting — and run again. Note what changes and what does not.
6. Try a case that should fail (for example an UNSAT case) and confirm the result really says there is no solution.

## How to inspect the results like a careful reviewer

- **Reproduce:** do your rerun numbers match the saved CSV/graph for the same settings?
- **Scale:** as the problem grows (for example toward the 67 sessions), how do time and success change?
- **Failures:** are failed or timed-out runs recorded, or only successes shown?
- **Fair comparison:** is the same input given to every method being compared?
- **Limits:** what sizes, settings, or problem types were not tested?

## Safety note

Only run scripts you have opened and read first, ideally in a separate folder. The package is provided for inspection and review.
