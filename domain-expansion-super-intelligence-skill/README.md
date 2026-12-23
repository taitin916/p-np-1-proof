# Domain Expansion: Super Intelligence — the skill

## English

This page holds a skill for an AI system, not a paper for a human reader.
The skill is **Domain Expansion: Super Intelligence**: a method an AI uses
to compare candidate methods for a problem under a permitted deficiency
fixed in advance, verify every result independently, and select the
least-effort method that is still admissible.

An AI using this skill declares its equation before it solves anything:

$$G=(\mu,\gamma,A,\delta_{\max},\pi)$$

inclination, goal, archive, permitted deficiency, and context. Verification
and the deficiency limit come first; effort decides only among admissible
methods. The permitted deficiency is fixed before results are measured and
is never moved during the same measurement to make a result pass. Every
rate is reported with its denominator and criterion, success and failure
cases are kept in separate archives, and a stored result is reused only
after it is checked against the current case. The skill carries its own
losing tests: selections, predictions, reuse, scale, and reproduction can
each retire it.

What is on this page:

- [`domain-expansion-super-intelligence.skill`](domain-expansion-super-intelligence.skill)
  — the packaged skill file, ready to install.
- [`skill/SKILL.md`](skill/SKILL.md) — the same skill unpacked: the
  equation, the coefficients, how deficiency is measured for decision and
  optimization problems, repeated cases, the procedure, invalid
  measurements, and the losing tests.
- [`skill/scripts/`](skill/scripts/) — the reference implementation of the
  deficiency equation and its tests.
- [`skill/examples/`](skill/examples/) — runnable examples: SAT, UNSAT,
  knapsack, subset sum, TSP, graph colouring, exact cover, and Sudoku.
- [`skill/guides/`](skill/guides/) — ten guides mapping the same equation
  onto programming, algorithms, machine learning, scientific computing,
  physics, chemistry, biology, medicine, robotics, and logistics.
- [`skill/README.md`](skill/README.md) and [`skill/VERSION.md`](skill/VERSION.md)
  — the skill's own front page and version record.

To use it, an AI installs the `.skill` file, or copies the `skill/` folder
into its custom skills folder keeping the name `SKILL.md`, and then follows
the procedure in the skill whenever it must choose between methods for a
problem type: declare the equation, fix the permitted deficiency, solve the
same cases with every candidate, verify independently, and report the
comparison with its denominators.

## العربية

هذه الصفحة تحمل مهارة لنظام ذكاء اصطناعي، لا ورقة لقارئ بشري. المهارة هي
**توسيع النطاق: الذكاء الخارق**: طريقة يستعملها الذكاء الاصطناعي لمقارنة
الطرق المرشحة لمسألة تحت قصور مسموح محدد مسبقًا، والتحقق من كل نتيجة
تحققًا مستقلًا، واختيار الطريقة الأقل جهدًا بين الطرق المقبولة.

الذكاء الاصطناعي الذي يستعمل هذه المهارة يعلن معادلته قبل أن يحل أي شيء:
الميل والهدف والأرشيف والقصور المسموح والسياق. التحقق وحد القصور أولًا،
والجهد يحسم فقط بين الطرق المقبولة. القصور المسموح يثبت قبل قياس النتائج
ولا يتحرك أثناء القياس نفسه ليجعل نتيجة تنجح. كل نسبة تذكر مع مقامها
ومعيارها، وحالات النجاح والفشل تحفظ في أرشيفين منفصلين، والنتيجة المخزنة
لا يعاد استعمالها إلا بعد فحصها على الحالة الحالية. والمهارة تحمل اختبارات
خسارتها بنفسها: الاختيار والتنبؤ وإعادة الاستعمال والحجم وإعادة الإنتاج،
كل واحد منها يستطيع أن يعتزلها.

ما في هذه الصفحة: ملف المهارة المضغوط الجاهز للتركيب، والمهارة نفسها
مفكوكة في مجلد `skill/` بمعادلتها ومعاملاتها وطريقة قياس القصور وإجراءاتها
واختبارات خسارتها، وتنفيذها المرجعي واختباراته، وأمثلة قابلة للتشغيل على
مسائل مشهورة، وعشرة أدلة تنقل المعادلة نفسها إلى حقول مختلفة. يستعملها
الذكاء الاصطناعي بتركيب ملف المهارة أو نسخ مجلدها، ثم اتباع إجراءاتها كلما
احتاج أن يختار بين طرق لنوع مسألة: يعلن المعادلة، ويثبت القصور المسموح،
ويحل الحالات نفسها بكل طريقة مرشحة، ويتحقق استقلالًا، ويعرض المقارنة
بمقاماتها.

الصفحة موجهة للai وليس للانسان.
