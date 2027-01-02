<p align="center"><a href="https://taza.ae/research/studies/dubai-housing-supply-monitor/?utm_source=github&utm_medium=referral&utm_campaign=dubai-housing-supply-monitor&utm_content=cover"><img src="cover.jpg" alt="Dubai’s register shows 11,541 project units with completion dates from 2026-09 through 2026-11, against 16,494 one year earlier (−30.0%). The total includes declared villas and non-residential units." width="100%"></a></p>

# Taza Housing Supply Monitor

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25676970.svg)](https://doi.org/10.5281/zenodo.25676970) &nbsp; **2022-03 to 2026-11 · register loaded 2026-12-01** · [Dubai indices](https://taza-ae-dubai-indices.static.hf.space/) · [Read the study on Taza](https://taza.ae/research/studies/dubai-housing-supply-monitor/) · [Research library](https://taza.ae/research/studies/)

**[Open the calculator](https://taza.ae/research/desk/dubai-housing-supply-monitor/explore.html)** · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-housing-supply-monitor) · [Notebook](study.ipynb) · [Source CSV](data.csv) · [Method](METHOD.md) · [العربية](#بالعربية)

### Latest reading · 2026-11

**11,541 project units in 3 months** · Rolling three-month total incl. non-residential units

Dubai’s register shows 11,541 project units with completion dates from 2026-09 through 2026-11, against 16,494 one year earlier (−30.0%). The total includes declared villas and non-residential units.

Declared units plus villas, including non-residential units, by DLD completion date. [Latest reading and history in JSON](latest.json) · [Full index panel](https://taza-ae-dubai-indices.static.hf.space/)

> Declared units include non-residential space. Register completion dates do not establish handover, occupancy or net housing supply. Historical entries can change.

## Launch analysis · December 2026

**October alone accounts for more than the entire fall in Dubai’s three-month total of declared project units.** The Dubai Land Department register puts 11,541 project units in September through November 2026, down 4,953 from the same months in 2025. Take October out of both years and the remaining two months show a gain of 700.

That detail matters for anyone trying to read a change in the supply of homes. Over six months the register shows growth of 27.3%. Over twelve months it shows growth of 49.0%. All three results come from the same file, loaded on 1 December 2026, and all use the same definition. The choice of start date changes which part of a very uneven year enters the comparison.

A **project unit** here is one declared unit or villa in a project marked finished. A project can include offices, shops or hotel accommodation. The register gives a completion date for the project as a whole. It cannot say when a tenant could move in, whether an owner received keys or how many extra homes became available to rent. The monitor follows the timing and scale of recorded completions, one of the inputs to a housing market assessment.

![Three-month project units including non-residential space, with the latest window and the year-earlier window marked](chart.svg)

### Did completions fall in November itself?

It depends on the comparison. November 2026 contributed 3,324 project units, up 68 from October and down 493 from November 2025. Compare that 12.9% annual decline for November alone with the 30.0% decline for the three months together.

| Register completion month | 2025 units | 2026 units | Difference | Change |
|---|---:|---:|---:|---:|
| September | 3,768 | 4,961 | +1,193 | +31.7% |
| October | 8,909 | 3,256 | −5,653 | −63.5% |
| November | 3,817 | 3,324 | −493 | −12.9% |
| All three months | 16,494 | 11,541 | −4,953 | −30.0% |

October 2025 contributed 54% of that autumn’s three-month count. Its 8,909 units exceeded September and November combined by 1,324. In 2026 October contributed 28% of the total. A comparison with the unusually large October a year earlier gives that month considerable influence.

One way to check the influence of each month is to remove the same pair of months from both sides. Remove September and the gap widens to 6,146 units. Remove November and the gap shrinks to 4,460. Only the October omission reverses the sign. September and November together totalled 8,285 units in 2026 against 7,585 a year earlier, a 9.2% increase. All three months belong in the published measure. The omissions show how fragile a general claim of falling completions would be.

![Single-month comparisons by registered completion date for the last three months and a year earlier](months.svg)

There is another reason why November can rise on October while the monitor falls. A rolling total adds the newest month and removes the oldest. The October reading included August’s 3,586 units. November replaced those with 3,324. That lowered the reading by 262 units, from 11,803 to 11,541, even as the latest single month improved.

### How does a 30% decline fit inside a 49% increase?

Divide the twelve months ending in November into four blocks. Each month now appears exactly once in each year. The first comparison starts in December of the preceding calendar year.

| Three-month block | Earlier period | Project units | Later period | Project units | Difference |
|---|---|---:|---|---:|---:|
| Dec–Feb | 2024–25 | 6,610 | 2025–26 | 9,998 | +3,388 |
| Mar–May | 2025 | 4,278 | 2026 | 10,475 | +6,197 |
| Jun–Aug | 2025 | 3,006 | 2026 | 13,278 | +10,272 |
| Sep–Nov | 2025 | 16,494 | 2026 | 11,541 | −4,953 |
| Twelve months | Dec 2024–Nov 2025 | 30,388 | Dec 2025–Nov 2026 | 45,292 | +14,904 |

The biggest gain came in June through August. In the earlier year, only 14 projects carried completion dates in those months. A year later the number was 53. The gain of 10,272 project units more than covered the subsequent autumn decline. Add the two blocks together and the six-month comparison comes to 24,819 versus 19,500, a gain of 5,319.

The first six months of the twelve-month window contributed a further 9,585 units of growth. Those earlier gains will gradually leave the calculation. To see the effect already at work, the twelve-month total through September 2026 was 51,438. It fell to 45,785 in October as the 8,909 units from October 2025 dropped out and the latest 3,256 entered. November then brought it to 45,292.

A year-on-year decline can also sit alongside a relatively high level. Of the 57 rolling observations from March 2022 to November 2026, only nine exceeded 11,541. Looking just at September through November in each year gives 9,397 in 2022, 8,154 in 2023, 5,032 in 2024, 16,494 in 2025 and 11,541 in 2026. Five autumns give a sense of scale. They offer little basis for estimating a stable seasonal pattern.

### Were there fewer projects, or smaller ones?

Both contributed. For September through November the project count fell from 62 to 52. Mean declared units per project fell from 266 to 222. A decline of 16.1% in project numbers and 16.6% in average size combine multiplicatively to produce the 30.0% decline in units. The relationship follows directly from multiplying the project count by the unrounded mean.

The register includes projects declaring zero units and zero villas. Retaining them makes the project count easier to reconcile with the source, but it changes how much of the decline appears to come from the number of projects.

| September–November | 2025 | 2026 |
|---|---:|---:|
| All finished projects with a date in the window | 62 | 52 |
| Projects declaring a positive count | 55 | 51 |
| Mean units across all projects | 266.0 | 221.9 |
| Mean units across positive counts | 299.9 | 226.3 |

With the zero entries removed, project numbers fall only 7.3% and the average size falls 24.5%. The total stays unchanged. The difference cautions against using a count of finished projects as a substitute for the number of units they represent. The source does not explain those zero counts.

### Can we isolate housing?

The [Dubai Land Department register on Dubai Data](https://data.dubai/en/l/467654) supplies a villa count. The general unit field has no equivalent split between residential and other uses within each project. Subtracting villas would therefore leave a mixture of property types. Calling the remainder apartments would give it a precision the source lacks.

A useful test is to ask how much the conclusion changes when we keep only projects with some indication of residential use. The first filter accepts an explicit villa count or housing words in the English or Arabic project description. The second drops those projects if their descriptions also contain terms associated with retail, hotels, offices and other uses listed in the [method](METHOD.md). Both filters accept or reject the entire project. A residential tower with a few shops can disappear altogether under the narrower rule. A project with an incomplete description can pass even when it contains commercial premises.

| September–November measure | 2025 | 2026 | Annual change |
|---|---:|---:|---:|
| All declared units and villas | 16,494 | 11,541 | −30.0% |
| Projects with a housing cue | 13,749 | 8,927 | −35.1% |
| Housing cue without a second use cue | 8,249 | 6,021 | −27.0% |
| Villa field alone | 1,727 | 1,542 | −10.7% |
| All projects without a cancellation date | 16,494 | 11,132 | −32.5% |

The filters agree on the direction of the annual comparison across all three time windows. They disagree substantially on scale. For the full twelve months the narrower housing screen gives growth of 20.1%, less than half the 49.0% growth in the broad measure. The two screens cannot establish upper and lower bounds on true housing completions. Their errors can run in either direction.

![Changes in project units by measurement rule and comparison window, including a villa-only count](scope.svg)

The comparison with the **immediately preceding three months** is more sensitive still. Against June through August, the broad count fell 13.1%. Projects passing the narrow housing screen rose from 4,983 to 6,021 units, up 20.8%. The villa field fell from 2,412 to 1,542, down 36.1%. Anyone following a specific kind of housing should check that comparison before treating the broad total as representative.

### What should a reader check next month?

Start with the two dates in the release. The register load identifies the snapshot. The observation month identifies the last full calendar month used. A later snapshot may add earlier completions or revise unit counts. Compare overlapping rows across editions before attributing a change entirely to new construction. The [Dubai Land Department open data page](https://dubailand.gov.ae/en/open-data/real-estate-data/) and the [source record](https://data.dubai/en/l/467654) identify the upstream provider.

Then use the explorer to hold the end month fixed while changing the window. Choose the previous window to compare successive blocks of equal length. Choose one year ago to compare matching calendar months. At twelve months these comparisons coincide. To audit a move between consecutive readings, use the single-month columns in [data.csv](data.csv) and check which month entered and which left. Adding consecutive rolling totals would count most months three times.

Finally, keep the question aligned with the source. A completion date can concentrate an entire development in one month while actual moves extend over many months. Demolitions, conversions, existing vacancies and units held off the rental market all matter for available housing. A decision about a particular district or lease would also need local evidence on property type, asking rents, actual contracts and availability. This citywide series alone cannot establish a surplus, a shortage or a future rent change.

## بالعربية

سجّل مؤشر تازا 11,541 وحدة وفيلا في مشاريع تحمل تواريخ إنجاز بين سبتمبر ونوفمبر 2026، مقابل 16,494 في الأشهر نفسها من 2025، بانخفاض قدره 30.0%. وكان لأكتوبر الأثر الأكبر. فعند استبعاد أكتوبر من السنتين، ارتفع مجموع سبتمبر ونوفمبر بمقدار 700 وحدة، أي بنسبة 9.2%.

تختلف النتيجة حسب طول الفترة. ارتفع العدد خلال الأشهر الستة المنتهية في نوفمبر 2026 بنسبة 27.3% على أساس سنوي، وخلال اثني عشر شهراً بنسبة 49.0%. وفي المقابل، انخفض عدد الفلل المصرّح بها في الأشهر الثلاثة الأخيرة بنسبة 10.7%.

يعتمد الحساب على سجل المشاريع لدى دائرة الأراضي والأملاك في دبي بنسخة الأول من ديسمبر 2026. يشمل المجموع وحدات غير سكنية، ولا يمكن فصل الشقق بدقة عن المكاتب والمحلات داخل كل مشروع. يتيح الجدول مقارنة النتائج عند تغيير الفترة أو اختيار المشاريع التي ترد في أوصافها إشارات إلى الاستخدام السكني. ولا يحدّد تاريخ الإنجاز في السجل موعد تسليم المفاتيح أو الإشغال أو عدد المساكن المتاحة للإيجار.

## What is in this release

How does Dubai’s project unit total change with the time window and project mix? [Open the tool](https://taza-ae-dubai-indices.static.hf.space/dubai-housing-supply-monitor/explore.html) to change the inputs, download the selected rows or share the comparison. The [complete kit](https://taza-ae-dubai-indices.static.hf.space/dubai-housing-supply-monitor/dubai-housing-supply-monitor.zip) includes an offline copy in `explore.html`.

**Main table · 57 rows** · [CSV](data.csv) · [JSON](records.json) · [Parquet](data.parquet) · [Field definitions](DATA-DICTIONARY.md) · [Schema](datapackage.json)

- [windows.csv](windows.csv) · 15 rows

### Reproduce the analysis

Run `python3 build.py --check` from the extracted folder. [METHOD.md](METHOD.md) describes the inputs, requirements and checks. The [notebook](study.ipynb) works with the local tables. Run `python3 notebook.py` for the same calculation in a terminal.

### Updates and release policy

Taza checks for new observations each month. `latest_period` is the latest observation accepted for this series. A new check alone does not change that date. The feature above preserves the context of the first edition. For the current reading use [latest.json](latest.json) or the [live feed](https://taza-ae-dubai-indices.static.hf.space/dubai-housing-supply-monitor/latest.json). The series may lag the calendar when a source is delayed.

Run `python3 refresh.py` in a **separate working copy** for a source check and local rebuild. This command can update the working data files. The downloaded release remains a fixed, citable edition. Compare the result against the previous tables and review revisions before using a new observation.

### Charts and syndication

[High-resolution PNG](chart.png) · Editable SVGs · [Chart](chart.svg) · [Months](months.svg) · [Scope](scope.svg) · [Trend](trend.svg)

[Download the story metadata](story.json) for the key result, scope, limitations and attribution. Use the following HTML to publish a chart with a credit and a link to the interactive version.

```html
<iframe title="Taza Housing Supply Monitor" src="https://taza.ae/research/desk/dubai-housing-supply-monitor/embed.html" width="100%" height="720" loading="lazy" referrerpolicy="no-referrer" style="border:0"></iframe>
<p>Source · <a href="https://taza.ae/research/studies/dubai-housing-supply-monitor/">Taza Research (taza.ae)</a> · Taza Housing Supply Monitor<br>Data from Dubai Land Department · Projects via Dubai Data.</p>
```

> [Taza Research (taza.ae)](https://taza.ae/research/studies/dubai-housing-supply-monitor/), “Taza Housing Supply Monitor” v1.0.0. Data from Dubai Land Department · Projects via Dubai Data. https://doi.org/10.5281/zenodo.25676970

[Data and artwork terms](NOTICE.md) · [Software licence](LICENSE) · [Citation](CITATION.cff) · [File checksums](SHA256SUMS)

### Related Taza studies

- [Taza Rental Pressure Index](https://github.com/taza-ae/dubai-rental-pressure-index)
- [Taza Net Yield Index](https://github.com/taza-ae/dubai-net-yield-index)
- [How many project units did Dubai finish per 1,000 residents added?](https://github.com/taza-ae/dubai-completions-and-population)
- [Where half of Dubai lives, down to the last 966 residents](https://github.com/taza-ae/dubai-population-concentration)
- [When Dubai built up, where did green cover and light grow together?](https://github.com/taza-ae/dubai-growth-from-orbit)
- [Taza Data Desk · all studies and downloads](https://taza-ae-dubai-data-desk.static.hf.space/)
