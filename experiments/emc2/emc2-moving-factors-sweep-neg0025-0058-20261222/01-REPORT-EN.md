# Moving the Factors of E = mc² — Sweeping δmax from −0.025 to 0.058

The same 26 moving-factor cases from the previous session, re-judged at
every line in the range $\delta_{\max}\in[-0.025,\ 0.058]$
(−2.5% to 5.8%). Nothing was re-measured; only the line moved, so every
change below is the line's doing, not the cases'.

*Reservation, stated once here: this sweep is complete for these 26 cases
and this range, and a negative line changes the meaning of the test, as
explained next — it does not show that nature supplies a surplus over
$mc^2$. Try it, discuss it with scientists, researchers, or other trusted
sources, and return with what you find.*

## What a negative deficiency means

The previous session used $\delta=\max(0,\,1-f/f^*)$, which clips every
excess to zero. That definition cannot express a negative line, so this
sweep uses the **signed deficiency**

$$\delta_s = 1-\frac{f}{f^*},\qquad \text{pass}\iff \delta_s\le\delta_{\max}
\iff \frac{f}{f^*}\ge 1-\delta_{\max}.$$

- $\delta_s>0$: shortfall below the reference.
- $\delta_s=0$: exactly the reference.
- $\delta_s<0$: **excess above the reference**, by $|\delta_s|$. A measured
  negative deficiency means the result beat its reference — because the
  reference was set too low, an input was not counted, the archive or
  instrument is off, or (in Experiment A) the case is counterfactual.

So $\delta_{\max}=-0.025$ is not a "permitted deficiency" at all: it is a
**required surplus** — a case passes only if it reaches at least 102.5% of
its reference. At $\delta_{\max}=0$ a case must reach the reference
exactly or exceed it. Only for $\delta_{\max}>0$ is the line a permitted
shortfall in the usual sense (at 0.058, up to 5.8% short, i.e. at least
94.2% of the reference).

## The sweep

| $\delta_{\max}$ | min. $f/f^*$ | $\alpha_{\min}$ (hold $E$, move $c$) | pass / 26 | what entered |
|---:|---:|---:|---:|---|
| −0.025 (−2.5%) | 1.025 | 1.012423 | 3 | only $\alpha=1.1, 1.5, 2$ (counterfactual excess) |
| −0.01 (−1%) | 1.010 | 1.004988 | 3 | — |
| 0 | 1.000 | 1.000000 | 5 | $\alpha=1$ and $e^+e^-$ annihilation ($\delta_s=0$) |
| +0.000600 (+0.06%) | 0.999400 | 0.999700 | 6 | air $c/n$ substitution ($\delta_s=0.06\%$) |
| +0.01 (+1%) | 0.990 | 0.994987 | 6 | — |
| +0.025 (+2.5%) | 0.975 | 0.987421 | 6 | — |
| +0.05 (+5%) | 0.950 | 0.974679 | 7 | electricity transmission & distribution ($\delta_s=5\%$) |
| +0.058 (+5.8%) | 0.942 | 0.970567 | 7 | — |

Verdicts change at exactly three flip points inside the range —
$\delta_{\max}=0$, $0.000600$, and $0.05$ — and are constant between them:
3 passes on $[-0.025,0)$, 5 on $[0,0.000600)$, 6 on $[0.000600,0.05)$,
7 on $[0.05,0.058]$. (Counts pool four experiments with different named
references, as before; per-experiment counts are in `summary.json`.)

## Reading by experiment

**A — Hold $E$, move $c$ (10 cases).** The boundary tightens from
$\alpha_{\min}=0.568595$ at the old 67.67% line to $\alpha_{\min}=1.012423$
at −2.5%: $c$ would have to *grow* by 1.24% for the same mass to pass, or
the same energy would need only 0.9756× the mass. At +5.8%,
$\alpha_{\min}=0.970567$ — $c$ may fall 2.94%. Only $\alpha\ge1.1$ passes
the whole range, and those are the counterfactual excess cases
($\delta_s=-0.21,-1.25,-3$). The exact case $\alpha=1$ fails every
negative line: demanding a surplus rejects exactness itself.

**B — Medium-speed substitution (4 cases).** The tight range repairs the
previous session's sharpest problem: the wrong $c/n$ models for water
($\delta_s=43.72\%$) and glass (56.72%) now fail at every line in the
range. Only air ($\delta_s=0.06\%$) enters, from $\delta_{\max}\ge0.000600$
— and it is still a wrong model that passes $\delta$; independent
verification $V$ remains what rejects it. Passing the line and being
admissible are different verdicts, and this sweep keeps them separate.

**C — Hold mass, extract rest energy (4 cases).** Annihilation
($\delta_s=0$) enters exactly at $\delta_{\max}=0$ and fails all negative
lines, because even complete conversion supplies no surplus over $mc^2$.
Fission (99.91%), fusion (99.62%), and chemical energy (≈100%) fail the
entire range by a wide margin. Against a true ceiling reference, a
negative line is unpassable in principle — which is itself the diagnostic:
if a real extraction ever measured $\delta_s<0$ against $mc^2$, the
reference, the accounting, or the archive would be wrong somewhere, and
finding where would be the experiment.

**D — Move the goal (8 cases).** Only transfer enters the range:
transmission & distribution at $\delta_s=5\%$, from $\delta_{\max}=0.05$
upward. Every production and storage case fails the whole range — the
nearest, lithium-ion storage at $\delta_s=17\%$, sits far above 5.8%. At
the old line the deficiency concentrated in production; at this tight
range, storage joins it, and only moving energy — not making or keeping
it — stays inside the line.

## What the range teaches

The interval $[-0.025,0.058]$ straddles the sign change, and the sign is
the content. Below zero the test demands surplus and only counterfactual
excess passes; at zero it demands exactness and the two exact cases enter;
above zero it permits a shortfall and real systems begin to enter in order
of their deficiency — air substitution at 0.06%, transmission at 5%, and
nothing else before 5.8%. A deficiency line is therefore not one instrument
but three, depending on its sign: a surplus demand, an exactness gate, or
a shortfall allowance. Naming which of the three is in force belongs in
the declaration of $\delta_{\max}$ itself, before any case is judged.

Reproduction: `run_sweep.py` over `input-cases.json` (the previous
session's 26 cases, unchanged) writes `sweep.csv` (every case at every
threshold) and `summary.json`.
