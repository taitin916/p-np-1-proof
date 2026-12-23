# Moving the Factors of E = mc² at δmax = 0.025, 0.058, 0.034

The same 26 moving-factor cases, each ratio judged separately. Signed
deficiency $\delta_s=1-f/f^*$; a case passes when $\delta_s\le\delta_{\max}$,
i.e. it reaches at least $1-\delta_{\max}$ of its named reference. No case
was re-measured; only the line moved.

*Reservation, stated once here: these are complete verdicts for these 26
cases at these three lines, not new measurements of nature. Try them,
discuss them with scientists, researchers, or other trusted sources, and
return with what you find.*

| $\delta_{\max}$ | min. $f/f^*$ | $\alpha_{\min}$ (hold $E$, move $c$) | mass factor at boundary | pass / 26 |
|---:|---:|---:|---:|---:|
| 0.025 (2.5%) | 0.975 | 0.987421 | 1.025641 | **6** |
| 0.058 (5.8%) | 0.942 | 0.970567 | 1.061571 | **7** |
| 0.034 (3.4%) | 0.966 | 0.982853 | 1.035197 | **6** |

Per experiment (A hold $E$ move $c$, 10 cases; B medium substitution, 4;
C extract rest energy, 4; D move goal, 8):

| $\delta_{\max}$ | A | B | C | D |
|---:|---:|---:|---:|---:|
| 0.025 | 4 | 1 | 1 | 0 |
| 0.058 | 4 | 1 | 1 | 1 |
| 0.034 | 4 | 1 | 1 | 0 |

At **0.025** and at **0.034** the passing set is identical: $\alpha=1, 1.1,
1.5, 2$; the air $c/n$ substitution ($\delta_s=0.06\%$, a wrong model that
passes $\delta$ and is rejected by verification $V$); and ideal
electron–positron annihilation ($\delta_s=0$). No production, storage, or
transfer case passes at either line.

At **0.058** exactly one case joins: electricity transmission &
distribution ($\delta_s=5\%$). That is the only verdict change among the
three ratios, because the only flip point between 0.025 and 0.058 is
$\delta_{\max}=0.05$; 0.034 lies in the same flat band as 0.025, so
widening the line from 2.5% to 3.4% admits nothing new, while widening to
5.8% admits transfer alone. The nearest case still outside at 0.058 is
lithium-ion storage at $\delta_s=17\%$.

For the $c$-moving experiment, the three lines allow $c$ to fall by
1.26%, 2.94%, and 1.71% respectively before the same mass fails; at each
boundary the same energy needs 1.0256×, 1.0616×, and 1.0352× the mass.

Reproduction: `run_ratios.py` over `input-cases.json` writes `sweep.csv`
(26 cases × 3 ratios) and `summary.json`.
