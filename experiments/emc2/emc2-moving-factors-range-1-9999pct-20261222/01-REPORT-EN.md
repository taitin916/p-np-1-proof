# Moving the Factors of E = mc² — δmax from 0.01 (1%) to 99.99%

The same 26 moving-factor cases re-judged across
$\delta_{\max}\in[0.01,\ 0.9999]$, endpoints and every flip point included.
Signed deficiency $\delta_s=1-f/f^*$; pass when $\delta_s\le\delta_{\max}$.
No case was re-measured; only the line moved. The preceding 0.01%–1%
sweep and the single ratio 0.01 were both finished and reported; nothing
from them was left unreported, and this sweep starts exactly where they
ended (6/26 at 1%).

*Reservation, stated once here: complete verdicts for these 26 cases in
this range, not new measurements, and the wide end of the range judges
almost nothing — see the last rows. Try them, discuss them with
scientists, researchers, or other trusted sources, and return with what
you find.*

## Every flip point, in order

| $\delta_{\max}$ | case entering | pass / 26 |
|---:|---|---:|
| 1% (start) | — ($\alpha\ge1$, air substitution, annihilation already in) | 6 |
| 5% | transfer: electricity T&D | 7 |
| 17% | store: lithium-ion | 8 |
| 19% | $\alpha=0.9$ | 9 |
| 20% | store: pumped hydro | 10 |
| 43.7219% | water $c/n$ substitution (wrong model, $V$ rejects) | 11 |
| 43.75% | $\alpha=0.75$ | 12 |
| 56.7175% | crown-glass $c/n$ substitution (wrong model, $V$ rejects) | 13 |
| 64.9% | store: hydrogen, low power | 14 |
| 67.3274% | produce electricity: nuclear | 15 |
| 67.67% | $\alpha=0.568595$ (the original session's boundary case) | 16 |
| 70% | produce motion: gasoline vehicle, upper end | 17 |
| 71.7% | store: hydrogen, full power | 18 |
| 75% | $\alpha=0.5$ | 19 |
| 80% | produce electricity: solar panel | 20 |
| 82.9247% | diamond $c/n$ substitution (wrong model, $V$ rejects) | 21 |
| 93.75% | $\alpha=0.25$ | 22 |
| 99% | $\alpha=0.1$ | 23 |
| 99.6244% | D–T fusion extraction | 24 |
| 99.9086% | U-235 fission extraction | 25 |
| 99.99% (end) | — nothing new enters | 25 |

Between flip points the verdicts are constant. The order is the content:
transfer enters first, then storage, then the wrong medium models and
production, and extraction of rest energy enters last, only when the line
permits losing more than 99.6% of the reference. The one case that never
passes, even at 99.99%, is TNT chemical energy against $mc^2$
($\delta_s\approx100\%$, ratio $4.66\times10^{-11}$): a line that accepts
it would have to permit essentially the whole reference as deficiency.

For the $c$-moving experiment, $\alpha_{\min}=\sqrt{1-\delta_{\max}}$
falls from 0.994987 at 1% to exactly 0.01 at 99.99% — at the wide end,
$c$ could fall by 99% and the same mass would still "pass", needing
10,000× the mass for the same energy. That is the wide line's verdict on
itself: past roughly the production band, passing stops discriminating,
which is why the informative lines in this whole series were the tight
ones and why verification $V$ must stay in front of $\delta$.

Reproduction: `run_range.py` over `input-cases.json` writes `sweep.csv`
(26 cases × 21 thresholds) and `summary.json`.
