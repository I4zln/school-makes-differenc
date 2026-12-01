<div align="center">

<picture>
<source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg">
<img src="./assets/hero-dark.svg" width="100%" alt="هل المدرسة تصنع الفرق؟ — تحليل العوامل المرتبطة بالأداء الأكاديمي">
</picture>

<em>Every school has a story in its numbers. We went looking for this one.</em>

</div>

<br />

<div dir="rtl">

<picture>
<source media="(prefers-color-scheme: dark)" srcset="./assets/stats-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="./assets/stats-light.svg">
<img src="./assets/stats-dark.svg" width="100%" alt="متوسط GP 12.61 مقابل MS 11.35 · النجاح 92.7% مقابل 74.5% · ثلثا الفجوة تبقى بين طلاب متشابهين · 51.7% رسبوا ممن درجتهم في الفترة الأولى أقل من 10">
</picture>

<br />

<picture>
<source media="(prefers-color-scheme: dark)" srcset="./assets/title-question-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="./assets/title-question-light.svg">
<img src="./assets/title-question-dark.svg" width="100%" alt="السؤال والجهة المستفيدة">
</picture>

> **هل يرجع فرق الأداء بين مدرستين إلى المدرسة نفسها، أم إلى خصائص الطلاب الملتحقين بها؟**

**الجهة المستفيدة:** إدارة التعليم وقيادة مدرسة **MS**، وهي المدرسة الأقل أداءً.
**القرار الذي ندعمه:** أين تُوجَّه جهود الدعم الأكاديمي، ومتى تبدأ.

<br />

<picture>
<source media="(prefers-color-scheme: dark)" srcset="./assets/title-data-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="./assets/title-data-light.svg">
<img src="./assets/title-data-dark.svg" width="100%" alt="مصدر البيانات">
</picture>

| | |
|:--|:--|
| **المصدر** | [UCI Machine Learning Repository — Student Performance](https://archive.ics.uci.edu/dataset/320/student+performance) |
| **الاستشهاد** | Cortez, P. & Silva, A. (2008) · [doi.org/10.24432/C5TG7T](https://doi.org/10.24432/C5TG7T) |
| **الترخيص** | CC BY 4.0: الاستخدام مسموح مع ذكر المصدر |
| **الحجم** | 649 طالباً × 33 عموداً ← 649 × 30 بعد التجهيز |
| **النطاق** | طلاب مادة اللغة البرتغالية في مدرستين ثانويتين: GP و MS (2005–2006) |
| **الخصوصية** | بيانات مجهولة الهوية أصلاً، وحذفنا الأعمدة الحساسة |

<br />

<picture>
<source media="(prefers-color-scheme: dark)" srcset="./assets/title-clean-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="./assets/title-clean-light.svg">
<img src="./assets/title-clean-dark.svg" width="100%" alt="الفحص والتنظيف">
</picture>

| # | ما وجدناه | ما فعلناه |
|:-:|:--|:--|
| 1 | 0 قيم فارغة · 0 صفوف مكررة | تحققنا منها قبل أي تحليل |
| 2 | درجتا G1 و G2 مخزنتان كنص | حوّلناهما إلى أرقام |
| 3 | **15 طالباً درجتهم النهائية 0** (14 منهم في MS) | عددناهم «لم يؤدِّ الاختبار»، وأضفنا عمود «حالة الإكمال»، واستبعدناهم من المتوسطات |
| 4 | أعمدة حساسة (الصحة، الكحول، العلاقات، الحالة الأسرية) | حذفنا 14 عموداً |
| 5 | قيم مرمّزة (U/R، yes/no، 1–4) | ترجمناها إلى تسميات عربية وأضفنا أعمدة مشتقة |

التوثيق الكامل في ورقة **سجل التنظيف** داخل [`excel/AlFarq_Data.xlsx`](excel/AlFarq_Data.xlsx).

<br />

<picture>
<source media="(prefers-color-scheme: dark)" srcset="./assets/title-insights-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="./assets/title-insights-light.svg">
<img src="./assets/title-insights-dark.svg" width="100%" alt="النتائج">
</picture>

**① الفجوة حقيقية.** متوسط GP **12.61** مقابل MS **11.35**، ونسبة النجاح **92.7%** مقابل **74.5%**. وفوق ذلك **6.2%** من طلاب MS لم يؤدّوا الاختبار النهائي، مقابل 0.2% في GP.

<img src="charts/1_gap.png" width="100%" alt="الفجوة بين المدرستين">

**② جزء من الفجوة سببه الطلاب.** نسبة من رسبوا سابقاً في MS ضعف نسبتهم في GP (**21.2%** مقابل **10.9%**)، والرسوب السابق أقوى عامل في البيانات: متوسط من لم يرسب 12.6، ومن رسب مرة واحدة 9.6.

<img src="charts/2_composition.png" width="100%" alt="تركيبة الطلاب">

**③ لكن المدرسة تصنع فرقاً.** حتى بين الطلاب الذين لم يرسبوا سابقاً، متوسط GP **12.96** ومتوسط MS **11.95**. وبعد ضبط سبعة عوامل يبقى نحو **0.8** من أصل 1.25 درجة.

<img src="charts/4_like_for_like.png" width="100%" alt="مقارنة طلاب متشابهين">

**④ الفترة الأولى تكشف المتعثرين مبكراً.** **51.7%** ممن درجتهم في الفترة الأولى أقل من 10 رسبوا في النهاية، مقابل 2.2% لغيرهم. و**38.2%** من طلاب MS في منطقة الإنذار.

<p align="center"><img src="charts/5_early_warning.png" width="70%" alt="الإنذار المبكر"></p>

<br />

<picture>
<source media="(prefers-color-scheme: dark)" srcset="./assets/title-rec-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="./assets/title-rec-light.svg">
<img src="./assets/title-rec-dark.svg" width="100%" alt="التوصية">
</picture>

> ### برنامج إنذار مبكر في مدرسة MS يبدأ بعد الفترة الأولى
> كل طالب درجته في الفترة الأولى أقل من 10، أو لديه رسوب سابق، يدخل خطة دعم أكاديمي فورية خلال الفترة الثانية، مع متابعة حضوره للاختبار النهائي.

<br />

<picture>
<source media="(prefers-color-scheme: dark)" srcset="./assets/title-dash-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="./assets/title-dash-light.svg">
<img src="./assets/title-dash-dark.svg" width="100%" alt="لوحة Power BI">
</picture>

لوحة تفاعلية من صفحتين، مع مرشحات مترابطة: المدرسة، الجنس، السكن، الرسوب السابق، الطموح للتعليم العالي.

| الصفحة | المحتوى |
|:--|:--|
| **الصورة العامة** | بطاقات المتوسط والنجاح وعدم الإكمال · مقارنة المدرستين · توزيع فئات الأداء |
| **لماذا؟** | المتوسط حسب الرسوب السابق والطموح ووقت المذاكرة · مصفوفة الإنذار المبكر |

للفتح: افتح `powerbi/AlFarq_Dashboard.pbip` في Power BI Desktop. البيانات مضمّنة داخل المشروع.

<br />

<picture>
<source media="(prefers-color-scheme: dark)" srcset="./assets/title-repo-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="./assets/title-repo-light.svg">
<img src="./assets/title-repo-dark.svg" width="100%" alt="محتويات المستودع">
</picture>

</div>

```text
school-makes-difference/
├── data/
│   ├── raw/            student-por.csv · البيانات الأصلية كما نُشرت
│   └── clean/          clean_data.csv · بعد التنظيف
├── excel/              AlFarq_Data.xlsx · البيانات · سجل التنظيف · القاموس · المؤشرات
├── powerbi/            مشروع Power BI (PBIP) · الثيم · مقاييس DAX · Power Query
├── presentation/       AlFarq_Presentation.pdf · .pptx
├── charts/             رسوم التحليل
└── scripts/            سكربتات Python لإعادة إنتاج التحليل
```

<div dir="rtl">

**حدود التحليل:** شمل التحليل مدرستين فقط في سنة دراسية واحدة، والبيانات ارتباطية (تُظهر العلاقة لا السببية)، ولا تتوفر بيانات عن المعلمين أو الموارد.

</div>

<br />

<picture>
<source media="(prefers-color-scheme: dark)" srcset="./assets/divider-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg">
<img src="./assets/divider-dark.svg" width="100%" alt="">
</picture>

<div align="center">

<picture>
<source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg">
<img src="./assets/footer-dark.svg" width="100%" alt="الفريق: عبدالعزيز المطرفي (الليدر) · أنس شقدار · عبدالملك خياط">
</picture>

</div>
