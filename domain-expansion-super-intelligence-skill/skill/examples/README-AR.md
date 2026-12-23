# معادلة القصور — سكريبتات قابلة للتشغيل لأمثلة النجاح والفشل

سكريبتات مستقلة يقدر أي شخص يشغّلها ويعيد تجربتها، بلا أي مكتبات خارج بايثون 3.
كل مجلد فيه فقط `run.py` (السكريبت) و`problem.txt` (نص المسألة التي تجرب عليها).
لا توجد سجلات تجارب ولا نتائج محسوبة مسبقًا: كل رقم تراه ينتجه تشغيلك أنت.
كل تشغيل يطبع الحالات (مسألة × ميل)
موسومة **SUCCESS** أو **FAILURE** عند نسبة القصور المسموحة التي تضبطها.

المعادلة: `G = (mu, gamma, A, delta_max, pi)` — الميل والهدف والأرشيف والقصور
المسموح المثبت من الخارج قبل القياس والغلاف. الحالة تنجح عندما يكون قصورها
المقاس `delta <= delta_max`، والكفاءة `eta = 1 - delta`. الافتراضي
`delta_max = 0.0001` أي 0.01% وكفاءة 99.99%.

## تشغيل الكل

```bash
python3 run_all.py                 # كل الأمثلة عند قصور 0.01%
python3 run_all.py --delta-max 0.67   # نفس المسائل وخط القصور عند 67%
python3 test_examples.py           # التحقق أن كل سكريبت يعمل بثبات
```

## تشغيل مثال واحد

| المجلد | نوع المسألة | الأمر |
|---|---|---|
| sat | SAT (satisfiability) | `cd sat && python3 run.py` |
| unsat | UNSAT (unsatisfiability) | `cd unsat && python3 run.py` |
| knapsack | Knapsack | `cd knapsack && python3 run.py` |
| subset-sum | Subset-sum | `cd subset-sum && python3 run.py` |
| tsp | TSP (travelling salesman) | `cd tsp && python3 run.py` |
| graph-colouring | Graph colouring | `cd graph-colouring && python3 run.py` |
| exact-cover | Exact cover | `cd exact-cover && python3 run.py` |
| sudoku | Sudoku | `cd sudoku && python3 run.py` |

خيارات كل سكريبت: `python3 run.py [problem.txt] [--delta-max X]`.
جرّب مسألتك: انسخ مجلدًا واستبدل `problem.txt` مع الحفاظ على الصيغة المشروحة في
تعليق رأسه، وأعد التشغيل. وجرّب خطًا آخر: `python3 run.py --delta-max 0.01`
(1%) أو `--delta-max 0.67` (67%) وشاهد الحالات تنتقل بين الفشل والنجاح.

## كيف يُقاس القصور هنا

- مسائل الأمثلية (الحقيبة والمجموع الجزئي وTSP): قصور القيمة عن الأمثل الدقيق
  الذي يحسبه الحلال المرجعي في السكريبت.
- مسائل القرار (SAT وUNSAT والتلوين والتغطية الدقيقة والسودوكو): قصور الجهد
  `1 - reference_ops/ops`، والمرجع أقل عمليات بين الميول المختبرة على المسألة
  نفسها؛ والحكم الخاطئ قصوره واحد.
- العمليات معدودة بالنموذج المعلن في كل سكريبت، لا بزمن جداري.
