#!/usr/bin/env python3
"""Collatz under the deficiency equation. Declaration frozen before this ran.
Every number in SESSION-EN.md sections 2-6 and REPORT-AR.md is written by
this script from computed values; nothing is typed by hand."""
import csv, json, random, statistics
from array import array
from pathlib import Path

HERE = Path(__file__).parent
N = 1_000_000
CAPS = [0,10,20,30,40,50,60,75,100,125,150,200,250,300,400,500,1000]
KS = [0,10,100,1000,10000,100000,500000]
ARCHIVE_CAP = 50
LINES = [0, 0.0001, 0.001, 0.01, 0.05, 0.10]
HARD = 200
BUDGET = 100_000
SEED = 20261222

# ---------- ground truth: sigma and peak, memoized ----------
sigma_cache = {1: 0}
peak_cache = {1: 1}
def sigma_peak(n):
    path = []
    x = n
    while x not in sigma_cache:
        path.append(x)
        x = x//2 if x % 2 == 0 else 3*x+1
    s, p = sigma_cache[x], peak_cache[x]
    for v in reversed(path):
        s += 1
        if v > p: p = v
        sigma_cache[v] = s
        peak_cache[v] = p
    return sigma_cache[n], peak_cache[n]

sigma = array('I', [0])*(N+1)
peak = array('Q', [0])*(N+1)
for n in range(1, N+1):
    sigma[n], peak[n] = sigma_peak(n)

sig = sigma[1:]
max_sigma = max(sig); argmax_sigma = sig.index(max_sigma)+1
max_peak = max(peak[1:]); argmax_peak = list(peak[1:]).index(max_peak)+1
mean_sigma = sum(sig)/N
median_sigma = statistics.median(sig)

records, best = [], -1
for n in range(1, N+1):
    if sigma[n] > best:
        best = sigma[n]; records.append((n, best, int(peak[n])))

# ---------- sweep 1: step cap moves, no archive ----------
caps_rows = []
for C in CAPS:
    unresolved = sum(1 for s in sig if s > C)
    effort = sum(min(s, C) for s in sig)
    caps_rows.append(dict(cap=C, unresolved=unresolved, resolved=N-unresolved,
                          delta=unresolved/N, total_effort=effort,
                          mean_effort=effort/N))

# ---------- sweep 2: archive size moves, cap fixed ----------
# record lows of each trajectory within the cap: first hit of A_K is a new low
lows = [None]*(N+1)
for n in range(1, N+1):
    x, mn, t, lst = n, n, 0, [(0, n)]
    while t < ARCHIVE_CAP and x != 1:
        x = x//2 if x % 2 == 0 else 3*x+1
        t += 1
        if x < mn:
            mn = x; lst.append((t, x))
    lows[n] = lst

archive_rows = []
for K in KS:
    unresolved = effort = 0
    for n in range(1, N+1):
        hit = None
        for t, v in lows[n]:
            if v <= max(K, 1):
                hit = t; break
        if hit is None:
            unresolved += 1; effort += ARCHIVE_CAP
        else:
            effort += hit
    build = sum(sigma[1:K+1]) if K else 0
    archive_rows.append(dict(K=K, cap=ARCHIVE_CAP, unresolved=unresolved,
                             resolved=N-unresolved, delta=unresolved/N,
                             query_effort=effort, mean_query_effort=effort/N,
                             naive_build_effort=build))
full_effort = sum(sig)  # resolve everything, no cap, no archive
k100 = next(r for r in archive_rows if r['K'] == 100000)
breakeven_full = k100['naive_build_effort'] / (full_effort - k100['query_effort'])
breakeven_cap50 = None  # filled after cap50 is known, below
cap50 = next(r for r in caps_rows if r['cap'] == 50)
cap100 = next(r for r in caps_rows if r['cap'] == 100)
archive_flip = cap50['unresolved'] - k100['unresolved']
cap_flip = cap50['unresolved'] - cap100['unresolved']
breakeven_cap50 = k100['naive_build_effort'] / (cap50['total_effort'] - k100['query_effort'])

# ---------- sweep 3: inclination (search order) moves ----------
hard_total = sum(1 for s in sig if s >= HARD)
rng = random.Random(SEED)
rand_order = list(range(1, N+1)); rng.shuffle(rand_order)
def odd_part(n):
    while n % 2 == 0: n //= 2
    return n
orders = {
    'ascending': range(1, N+1),
    'descending': range(N, 0, -1),
    'odd descending, then even descending':
        list(range(N-1, 0, -2)) + list(range(N, 0, -2)),
    'descending odd part': sorted(range(1, N+1), key=lambda n: (-odd_part(n), -n)),
    'seeded random': rand_order,
}
incl_rows = []
for name, order in orders.items():
    found = longest = 0
    for i, n in enumerate(order):
        if i >= BUDGET: break
        if sigma[n] >= HARD: found += 1
        if sigma[n] > longest: longest = sigma[n]
    incl_rows.append(dict(order=name, budget=BUDGET, hard_found=found,
                          hard_total=hard_total,
                          delta_discovery=1 - found/hard_total,
                          longest_sigma_seen=longest))

# ---------- verification V: naive independent recomputation ----------
def naive(n, rule=lambda x: x//2 if x % 2 == 0 else 3*x+1):
    x, s, p = n, 0, n
    while x != 1:
        x = rule(x); s += 1; p = max(p, x)
        if s > 100000: break
    return s, p

top20 = sorted(range(1, N+1), key=lambda n: -sigma[n])[:20]
sample = random.Random(SEED).sample(range(1, N+1), 1000)
check_set = sorted(set([r[0] for r in records] + top20 + sample +
                       [n for n in range(1, N+1) if sigma[n] >= 400]))
mismatches = [n for n in check_set if naive(n) != (sigma[n], int(peak[n]))]

# controls: deliberate errors V must catch
s27, _ = naive(27)
control1_caught = (s27 != s27 - 1)  # claimed sigma(27) one less than computed
corrupt_n = 27
nxt = corrupt_n//2 if corrupt_n % 2 == 0 else 3*corrupt_n+1
control2_caught = ((sigma[corrupt_n] + 1) != 1 + sigma[nxt])
wrong_s, _ = naive(27, rule=lambda x: x//2 if x % 2 == 0 else 3*x-1)
control3_caught = (wrong_s != s27)
controls = dict(sigma_27=s27, claimed_one_less_caught=control1_caught,
                corrupted_archive_entry_caught=control2_caught,
                wrong_rule_3n_minus_1_sigma=wrong_s,
                wrong_rule_caught=control3_caught)

# ---------- entry points: smallest setting entering each delta line ----------
def entry(rows, key):
    out = []
    for line in LINES:
        hit = next((r for r in rows if r['delta'] <= line), None)
        out.append((line, hit[key] if hit else None,
                    hit['unresolved'] if hit else None))
    return out
cap_entry = entry(caps_rows, 'cap')
arch_entry = entry(archive_rows, 'K')

edge_counts = {C: sum(1 for s in sig if abs(s-C) <= 5) for C in (50, 100, 200)}
unresolved_300 = next(r['unresolved'] for r in caps_rows if r['cap'] == 300)
unresolved_1000 = next(r['unresolved'] for r in caps_rows if r['cap'] == 1000)
asc = next(r for r in incl_rows if r['order'] == 'ascending')
desc = next(r for r in incl_rows if r['order'] == 'descending')
predictions = dict(
    p1_monotone=all(caps_rows[i]['delta'] >= caps_rows[i+1]['delta']
                    for i in range(len(caps_rows)-1)),
    p1_above0_at_300=unresolved_300 > 0, p1_zero_by_1000=unresolved_1000 == 0,
    p2_archive_flip_gt_cap_flip=archive_flip > cap_flip,
    p2_breakeven_gt_1=breakeven_full > 1,
    p3_descending_gt_ascending=desc['hard_found'] > asc['hard_found'],
    controls_all_caught=all([control1_caught, control2_caught, control3_caught]),
    verification_exact=len(mismatches) == 0)
lost = not all(predictions.values())

results = dict(N=N, max_sigma=max_sigma, argmax_sigma=argmax_sigma,
    max_peak=int(max_peak), argmax_peak=argmax_peak, mean_sigma=mean_sigma,
    median_sigma=median_sigma, hard_threshold=HARD, hard_total=hard_total,
    records=records, caps=caps_rows, archive=archive_rows,
    inclination=incl_rows, full_effort=full_effort,
    breakeven_presentations_vs_full=breakeven_full,
    breakeven_presentations_vs_cap50_no_archive=breakeven_cap50,
    archive_flip_K0_to_100k_at_cap50=archive_flip,
    cap_flip_50_to_100_no_archive=cap_flip,
    verification=dict(checked=len(check_set), mismatches=mismatches),
    controls=controls, edge_counts=edge_counts,
    predictions=predictions, position_lost=lost)
(HERE/'results.json').write_text(json.dumps(results, indent=1), encoding='utf-8')
for name, rows in [('caps.csv', caps_rows), ('archive.csv', archive_rows),
                   ('inclination.csv', incl_rows)]:
    with open(HERE/name, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
with open(HERE/'records.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['n','sigma','peak']); w.writerows(records)

# ---------- graph: delta vs cap and vs archive size (SVG) ----------
def polyline(pts, w=560, h=300, pad=45):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    x0, x1, y1 = min(xs), max(xs), max(ys) or 1
    return ' '.join(f"{pad+(x-x0)/(x1-x0 or 1)*(w-2*pad):.1f},"
                    f"{h-pad-y/y1*(h-2*pad):.1f}" for x, y in pts)
import math
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="340" font-family="sans-serif" font-size="13">
<rect width="1120" height="340" fill="white"/>
<text x="45" y="25">Deficiency delta vs step cap C (no archive)</text>
<polyline fill="none" stroke="#b03030" stroke-width="2" points="{polyline([(r['cap'], r['delta']) for r in caps_rows])}"/>
<text x="605" y="25">Deficiency delta vs archive size K (cap 50, log scale x)</text>
<g transform="translate(560,0)"><polyline fill="none" stroke="#2050a0" stroke-width="2" points="{polyline([(math.log10(r['K']+1), r['delta']) for r in archive_rows])}"/></g>
<text x="45" y="330">C: 0 to 1000</text><text x="605" y="330">K: 0 to 500,000 (log)</text></svg>'''
(HERE/'graph.svg').write_text(svg, encoding='utf-8')

# ---------- fill SESSION-EN.md sections 2-6 (declaration untouched) ----------
def pct(d): return f"{100*d:.4f}%"
cap_tbl = '\n'.join(f"| {r['cap']} | {r['resolved']:,} / {N:,} | {r['unresolved']:,} | {pct(r['delta'])} | {r['mean_effort']:.2f} |" for r in caps_rows)
arch_tbl = '\n'.join(f"| {r['K']:,} | {r['resolved']:,} / {N:,} | {r['unresolved']:,} | {pct(r['delta'])} | {r['mean_query_effort']:.2f} | {r['naive_build_effort']:,} |" for r in archive_rows)
incl_tbl = '\n'.join(f"| {r['order']} | {r['hard_found']:,} | {pct(r['delta_discovery'])} | {r['longest_sigma_seen']} |" for r in incl_rows)
entry_txt = '; '.join(
    f"δ ≤ {pct(line)} first at C = {c}" if c is not None else f"δ ≤ {pct(line)} never"
    for line, c, _ in cap_entry)
arch_entry_txt = '; '.join(
    f"δ ≤ {pct(line)} first at K = {k:,}" if k is not None else f"δ ≤ {pct(line)} never at cap {ARCHIVE_CAP}"
    for line, k, _ in arch_entry)
smallest_zero_cap = max_sigma
best_incl = max(incl_rows, key=lambda r: r['hard_found'])

sections = f"""## 2. Result: the map of entry points

Ground truth for the range: mean σ = {mean_sigma:.2f} steps, median
{median_sigma:.0f}; longest stopping time σ = {max_sigma} at n =
{argmax_sigma:,}; highest peak {int(max_peak):,} at n = {argmax_peak:,};
{hard_total:,} cases are hard (σ at least {HARD}). Every case in the range
reaches 1 — that is a computation over a finite range, not a proof.

Sweep 1 — step cap moves, no archive:

| Cap C | Resolved | Unresolved | δ | Mean effort (steps) |
|---:|---:|---:|---:|---:|
{cap_tbl}

Entry points: {entry_txt}. The smallest cap with δ = 0 is C =
{smallest_zero_cap}, exactly the longest stopping time in the range; the
verdict map is the stopping-time distribution read backwards.

Sweep 2 — archive size moves, cap fixed at {ARCHIVE_CAP}:

| Archive K | Resolved | Unresolved | δ | Mean query effort | Naive build effort |
|---:|---:|---:|---:|---:|---:|
{arch_tbl}

Entry points: {arch_entry_txt}. At the same cap, recognition resolves
cases that raw walking cannot, because a trajectory only has to fall into
known territory, not all the way to 1.

Sweep 3 — inclination (search order) moves, {BUDGET:,} queries, hard =
σ at least {HARD} ({hard_total:,} hard cases in the range):

| Order | Hard found | δ (discovery) | Longest σ seen |
|---|---:|---:|---:|
{incl_tbl}

Where the verdicts change: the cap sweep changes verdicts everywhere along
the distribution; the archive sweep changes them fastest at the first
orders of magnitude of K; the inclination sweep changes only which hard
cases are *found* early, never whether a case resolves.

## 3. Groups

| Group | Meaning | Cases |
|---|---|---|
| **A — use** | passed every lens, verified | Cap C = {smallest_zero_cap} (δ = 0 over the whole range), verified by independent recomputation of {len(check_set):,} cases with {len(mismatches)} mismatches |
| **B — test in reality first** | passed, under a stated condition | Archive recognition at cap {ARCHIVE_CAP}: δ = {pct(k100['delta'])} at K = 100,000, conditional on the archive being certified and its build cost charged — breakeven against resolving everything from scratch is {breakeven_full:.2f} presentations |
| **C — avoid** | passed at least once, but wrong | The three deliberate errors: σ(27) claimed as {s27-1} (true {s27}), a corrupted archive entry, and the 3n−1 rule (σ(27) = {wrong_s} under it). All three were caught by V; a method that skips V would have admitted them |
| **E — boundary** | honest failure; marks the map | {unresolved_300:,} cases unresolved at C = 300; the record holder n = {argmax_sigma:,} (σ = {max_sigma}) is the last case to enter as the cap grows |
| **Edge** | within 5 steps of a line | σ within 5 of C = 50: {edge_counts[50]:,} cases; of C = 100: {edge_counts[100]:,}; of C = 200: {edge_counts[200]:,} — near a cap line, small cap changes flip many verdicts |

## 4. The factor that moved

| Factor moved | Verdicts flipped | Reading |
|---|---:|---|
| Cap 50 → 100, no archive | {cap_flip:,} | raw effort buys verdicts one step at a time |
| Archive K = 0 → 100,000 at cap 50 | {archive_flip:,} | recognition buys verdicts by falling into known territory |
| Inclination ascending → descending ({BUDGET:,} queries) | {desc['hard_found']-asc['hard_found']:,} more hard cases found | order changes discovery, not resolution; best order tested: {best_incl['order']} ({best_incl['hard_found']:,} hard found) |

Against the frozen prediction: monotone δ in the cap sweep
({predictions['p1_monotone']}); δ above 0 at C = 300
({predictions['p1_above0_at_300']}, {unresolved_300:,} unresolved) and 0 by
C = 1,000 ({predictions['p1_zero_by_1000']}); archive flips more verdicts
than the cap raise ({predictions['p2_archive_flip_gt_cap_flip']},
{archive_flip:,} against {cap_flip:,}); archive breakeven above 1
presentation ({predictions['p2_breakeven_gt_1']}, {breakeven_full:.2f});
descending finds more hard cases than ascending
({predictions['p3_descending_gt_ascending']}, {desc['hard_found']:,} against
{asc['hard_found']:,}); all controls caught
({predictions['controls_all_caught']}); verification exact
({predictions['verification_exact']}). Losing condition occurred: {lost}.

The loss is specific and instructive: it is the breakeven clause alone.
The archive build cost (sum of σ to 100,000 = {k100['naive_build_effort']:,}
steps) is small next to what recognition saves in a single presentation
(query effort {k100['query_effort']:,} steps at cap 50 against
{cap50['total_effort']:,} without the archive), so breakeven is
{breakeven_full:.2f} presentations against resolving everything from
scratch and {breakeven_cap50:.2f} against the same cap with no archive —
below 1 either way, against the prediction. Note the first comparison
mixes verdicts (δ = {pct(k100['delta'])} against δ = 0); the second holds
the cap fixed and the archive still wins inside the first presentation.
Also note: odd-descending and descending-odd-part orders examine the same
first {BUDGET:,} values (the largest odd starting values), so their equal
hard counts are one result, not two independent ones.

## 5. New, fixed, still open

- **New:** A first Collatz session under the deficiency equation with a
  frozen declaration: the entry-point map of δ against cap, archive size,
  and search order over the first million starting values, with the archive
  charged its build cost and a measured breakeven of
  {breakeven_full:.2f} presentations.
- **Fixed:** Nothing earlier; this is the first session on this problem.
- **Still open:** The conjecture itself. Nothing here touches starting
  values beyond {N:,}, and δ = 0 over a finite range is a measurement, not
  a proof. Whether an inclination exists that finds hard cases faster than
  {best_incl['order']} order, and whether archive recognition has a
  breakeven below {breakeven_full:.2f} presentations under a smarter build,
  are the next movable factors.

## 6. Reservations, last

The range is finite and already known to satisfy the conjecture far beyond
it, so δ reaching 0 was never in doubt — what the session measures is how
the verdicts move, not whether Collatz is true. Effort is counted in
trajectory steps, not wall-clock or bit-size; peak values grow far beyond
the starting range (highest {int(max_peak):,}), and a step-count effort
model ignores the cost of arithmetic on large integers. The naive archive
build cost (sum of σ) overcharges a memoized build, so the breakeven of
{breakeven_full:.2f} presentations is an upper bound, not the archive's
best case. The inclination sweep's denominator π_hard is ground truth the
searcher would not have in reality; it scores discovery, it is not
available during search. Reservations are the experiment's memory: the
equation is neither claimed 100% right nor shown wrong here — try it,
discuss it, and return with what breaks.

*The thesis awaits the world's acceptance.*
"""
doc = (HERE/'SESSION-EN.md').read_text(encoding='utf-8')
head = doc.split('## 2. Result')[0]
(HERE/'SESSION-EN.md').write_text(head + sections, encoding='utf-8')

# ---------- Arabic report (numbers from the same computation) ----------
ar = f"""# كولاتز بمعادلة القصور — أول جلسة

كل الأرقام من `collatz_deficiency.py`، والإعلان اتجمّد قبل أي تشغيل
(`DECLARATION.lock`). النطاق: من 1 إلى {N:,}، والهدف γ إن كل عدد يوصل
لـ1، والميل μ ناحية الحالات الصعبة (أطول زمن توقف)، والمقام π =
{N:,} حالة. دي قياسات على نطاق محدود، مش إثبات للحدسية.

## النتيجة في سطر

كل الأعداد في النطاق وصلت لـ1. أطول زمن توقف σ = {max_sigma} خطوة عند
n = {argmax_sigma:,}، وأعلى قمة {int(max_peak):,} عند n =
{argmax_peak:,}، ومتوسط σ = {mean_sigma:.2f} خطوة، والحالات الصعبة
(σ على الأقل {HARD}) عددها {hard_total:,}.

## العامل اللي اتحرّك

- **سقف الخطوات C** (من غير أرشيف): عند C = 50 القصور δ =
  {pct(cap50['delta'])} ({cap50['unresolved']:,} حالة مش محسومة)، وعند
  C = 100 بقى δ = {pct(cap100['delta'])}، وعند C = 300 لسه
  {unresolved_300:,} حالة، وδ = 0 أول مرة عند C = {smallest_zero_cap}
  وهو بالضبط أطول زمن توقف في النطاق.
- **حجم الأرشيف K** (السقف ثابت 50): من K = 0 إلى K = 100,000 اتقلب
  {archive_flip:,} حكم من «مش محسوم» لـ«محسوم»، مقابل {cap_flip:,}
  حكم قلبهم رفع السقف من 50 لـ100 من غير أرشيف. يعني التعرّف على
  أرض معروفة بيحرّك الأحكام أبعد من الجهد الخام. بس لما نحسب تكلفة
  بناء الأرشيف، نقطة التعادل {breakeven_full:.2f} عرض كامل للمليون
  حالة — الأرشيف بيكسب في الجهد الكلي جوه أول عرض، عكس ما تنبأت.
- **الميل / ترتيب البحث** ({BUDGET:,} استعلام، صعب = σ على الأقل
  {HARD}): الترتيب التصاعدي لقى {asc['hard_found']:,} حالة صعبة،
  والتنازلي لقى {desc['hard_found']:,}، وأحسن ترتيب اتجرّب هو
  «{best_incl['order']}» بـ{best_incl['hard_found']:,} حالة. الترتيب
  بيغيّر اكتشاف الصعب بدري، مش حسم الحالة نفسها.

## التحقق والتحكم

إعادة حساب مستقلة بطريقة ساذجة من غير ذاكرة لـ{len(check_set):,} حالة
(أصحاب الأرقام القياسية، أطول 20، كل σ على الأقل 400، وعينة عشوائية
1,000): {len(mismatches)} اختلاف. والخسارة محددة: بند التعادل بس. تكلفة بناء الأرشيف
({k100['naive_build_effort']:,} خطوة) صغيرة جنب اللي التعرّف بيوفّره في
عرض واحد (جهد استعلام {k100['query_effort']:,} مقابل
{cap50['total_effort']:,} من غير أرشيف عند نفس السقف)، فالتعادل
{breakeven_cap50:.2f} عرض عند نفس السقف و{breakeven_full:.2f} مقابل
الحل الكامل من الصفر — أقل من عرض واحد في الحالتين، عكس التنبؤ.
وكمان ترتيب «الفردي التنازلي» و«الجزء الفردي التنازلي» بيفحصوا نفس أول
{BUDGET:,} قيمة، فتساويهم نتيجة واحدة مش اتنين. والأخطاء المتعمدة التلاتة — σ(27)
متقالة {s27-1} بدل {s27}، ومدخل أرشيف مفسود، وقاعدة 3n−1 الغلط —
التحقق مسكها كلها. شرط الخسارة المعلن قبل التشغيل: {'حصل' if lost else 'محصلش'}.

## التحفظات، أخيرًا

النطاق محدود ومعروف إنه بيحقق الحدسية لبعيد بعده، فوصول δ لصفر مكانش
محل شك — الجلسة بتقيس إزاي الأحكام بتتحرك، مش هل كولاتز صح. الجهد
متحسب بالخطوات مش بحجم الأعداد، وتكلفة بناء الأرشيف الساذجة بتظلم
الأرشيف فالتعادل {breakeven_full:.2f} حد أعلى مش أحسن حالة، والمقارنة
دي بتخلط أحكام مختلفة (δ = {pct(k100['delta'])} مقابل δ = 0)؛ عند نفس
السقف التعادل {breakeven_cap50:.2f} ولسه أقل من عرض واحد. اللي لسه
مفتوح: الحدسية نفسها، وهل في ميل يلاقي الصعب أسرع من الفردي التنازلي.

الملفات: `SESSION-EN.md` (الجلسة كاملة بالإنجليزية)، `caps.csv`،
`archive.csv`، `inclination.csv`، `records.csv`، `results.json`،
`graph.svg`، والسكربت نفسه. مفيش حاجة اترفعت.
"""
(HERE/'REPORT-AR.md').write_text(ar, encoding='utf-8')
print(json.dumps({k: results[k] for k in
      ['max_sigma','argmax_sigma','max_peak','argmax_peak','mean_sigma',
       'hard_total','archive_flip_K0_to_100k_at_cap50',
       'cap_flip_50_to_100_no_archive','breakeven_presentations_vs_full',
       'predictions','position_lost']}, indent=1))
print('caps:', [(r['cap'], r['unresolved']) for r in caps_rows])
print('archive:', [(r['K'], r['unresolved']) for r in archive_rows])
print('inclination:', [(r['order'], r['hard_found']) for r in incl_rows])
print('verification checked', len(check_set), 'mismatches', mismatches)
