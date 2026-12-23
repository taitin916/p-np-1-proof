# SAT and UNSAT across the deficiency range 0 to 1

Two separate deficiency-equation sessions on one page. Each session froze its declaration before the run, moved only the permitted-deficiency line δmax across the full range from 0 to 1, kept verification V before δ, and can be rerun byte-identically from its own script.

## SAT

200 threshold cases, δ = unsatisfied clauses / 213. At the exactness gate δmax = 0, 114 of 200 cases reached δ = 0 and were verified independently; every case had entered by δmax = 0.0094, and from there to 1 nothing moved. Planted wrong keys were rejected 114 of 114. A δ above 0 is not unsatisfiability: it is the measured distance of the best assignment the declared effort reached.

![SAT chart](sat/chart.png)

[SVG chart](sat/chart.svg) · [session and frozen declaration](sat/SESSION.md) · [Arabic report](sat/REPORT-AR.md) · [try and avoid](sat/TRY-AND-AVOID-EN.md) / [Arabic](sat/TRY-AND-AVOID-AR.md) · [script](sat/run_session.py) · [results](sat/results.csv) · [sweep](sat/sweep.csv)

## UNSAT

400 verified UNSAT cases, 100 per stratum, read at 101 lines from δmax = 0.00 to 1.00. Every true case had entered by δmax = 0.07; from 0.08 to 1.00 the line distinguished nothing. At δmax = 0 no true case entered, while 100 planted wrong UNSAT claims passed the δ line alone at every line and passed after verification V at no line. The line alone ranks the wrong above the true; V carries the verdict.

![UNSAT chart](unsat/chart.png)

[SVG chart](unsat/chart.svg) · [session and frozen declaration](unsat/SESSION-EN.md) · [Arabic report](unsat/REPORT-AR.md) · [try and avoid](unsat/TRY-AND-AVOID-EN.md) / [Arabic](unsat/TRY-AND-AVOID-AR.md) · [script](unsat/run_session.py) · [results](unsat/results.json) · [sweep](unsat/sweep.csv)

## Why together

SAT shows the line saturating almost immediately once exactness is relaxed; UNSAT shows the line alone unable to separate a true refusal from a planted wrong one. Together they measure the same lesson from both sides: δ orders distance, V decides truth, and the human who declares the line before the run is part of the equation.

---

# SAT وUNSAT عبر نطاق القصور من 0 إلى 1

جلستان منفصلتان بمعادلة القصور في صفحة واحدة. كل جلسة قفلت إعلانها قبل التشغيل، وحرّكت خط القصور المسموح δmax وحده عبر النطاق الكامل من 0 إلى 1، وأبقت التحقق V قبل δ، ويمكن إعادة تشغيلها مطابقة بالبايت من سكريبتها.

في SAT: ‏114 من 200 حالة وصلت δ = 0 بتحقق مستقل، وكل الحالات دخلت عند 0.0094، ومن هناك إلى 1 لا حركة. وفي UNSAT: كل الحالات الحقيقية دخلت عند 0.07، وعند 0 لم تدخل حالة حقيقية بينما عدّت ادعاءات غلط خط δ وحده ولم يعدِّ أيٌّ منها بعد التحقق V. فالخط يرتّب المسافة، وV يحمل الحكم، والإنسان الذي يعلن الخط قبل التشغيل جزء من المعادلة.

قصورنا أننا لا نستطيع أن نجرب هذا عنك، فجرّبه بنفسك.
