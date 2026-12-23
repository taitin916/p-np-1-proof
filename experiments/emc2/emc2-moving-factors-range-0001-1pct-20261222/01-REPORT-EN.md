# Moving the Factors of E = mc² — δmax from 0.01% to 1%

The same 26 moving-factor cases re-judged across
$\delta_{\max}\in[0.0001,\ 0.01]$ (0.01% to 1%), endpoints included.
Signed deficiency $\delta_s=1-f/f^*$; pass when $\delta_s\le\delta_{\max}$.
No case was re-measured; only the line moved.

*Reservation, stated once here: complete verdicts for these 26 cases in
this range, not new measurements. Try them, discuss them with scientists,
researchers, or other trusted sources, and return with what you find.*

| $\delta_{\max}$ | min. $f/f^*$ | $\alpha_{\min}$ (hold $E$, move $c$) | pass / 26 |
|---:|---:|---:|---:|
| 0.01% | 0.9999 | 0.999950 | 5 |
| 0.05% | 0.9995 | 0.999750 | 5 |
| 0.059973% | 0.999400 | 0.999700 | 6 |
| 0.1% | 0.999 | 0.999500 | 6 |
| 0.5% | 0.995 | 0.997497 | 6 |
| 1% | 0.990 | 0.994987 | 6 |

There is exactly **one flip point** in the whole range:
$\delta_{\max}=0.00059973$ (0.059973%), where the air $c/n$ substitution
($\delta_s=0.059973\%$) enters. Below it, 5 cases pass — $\alpha=1, 1.1,
1.5, 2$ and ideal electron–positron annihilation, all at $\delta_s\le0$.
From the flip point to 1%, 6 pass. Widening the line a hundredfold, from
0.01% to 1%, admits exactly one case, and that case is a wrong model that
passes $\delta$ and is rejected by independent verification $V$; the
admissible set does not grow at all in this range.

Per experiment the counts are flat except B: A 4/10 throughout, B 0/4 then
1/4 from 0.059973%, C 1/4 throughout, D 0/8 throughout. No production,
storage, or transfer case comes near this range — the nearest, electricity
transmission at $\delta_s=5\%$, is five times the widest line here.

For the $c$-moving experiment, the range allows $c$ to fall by only
0.005% at the tight end and 0.501% at the wide end before the same mass
fails ($\alpha_{\min}$ from 0.999950 to 0.994987); at the boundaries the
same energy needs 1.0001× to 1.0101× the mass.

Reproduction: `run_range.py` over `input-cases.json` writes `sweep.csv`
and `summary.json`.
