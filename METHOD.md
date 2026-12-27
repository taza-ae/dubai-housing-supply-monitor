# Taza Housing Supply Monitor

## Reading the series

A monthly observation is the sum of declared units plus villas in projects marked `FINISHED` whose registered completion dates fall in the last three complete calendar months. The unit of measure is a **project unit**, including non-residential units. The measure is a gross count, with no seasonal adjustment, rebasing, occupancy assumption or extrapolation. The start month of the underlying totals is January 2022. The first three-month observation ends in March 2022.

[Dubai Land Department](https://dubailand.gov.ae/en/open-data/real-estate-data/) supplies [Real Estate Projects, Dubai Data dataset 467654](https://data.dubai/en/l/467654). Use the full Projects CSV.GZ export from the dataset. The first edition uses the 1 December 2026 load, whose compressed file has SHA-256 `08bb68bb0b5909f6175a954c2358f04ebef6e9cb9a56e24aa61e3c11da4dd25d`. The source contains 3,505 unique projects, 1,701 marked finished, seven of those without a completion date. There are 710 dated finished projects from January 2022 through November 2026. The 59 calendar months produce 57 rolling observations.

[inputs/aggregate.json](inputs/aggregate.json) records the edition used by the current build. The fields `load_timestamp`, `sha256_gzip`, `projects`, `finished` and `undated` identify the source load, compressed export digest, register row count, finished count and number of finished projects missing a completion date. The `months` array holds citywide counts only. Its first two rows have null three-month measures and supply the opening months for the first full window. [inputs/aggregate.sha256](inputs/aggregate.sha256) pins the canonical JSON input. The upstream file is excluded from this release.

## From register to monthly totals

1. Read the UTF-8 compressed CSV, allowing a byte order mark. Check `project_id` for uniqueness in memory. Do not join plots, developers or phases. Require one `load_timestamp` across all rows. The last allowed month is the month immediately before the register load month, even for a load on the last day of a month. Use the date as supplied by DLD.
2. Take `project_status` exactly equal to `FINISHED` with a nonempty ISO `completion_date`. Group by that date’s calendar month. A planned end date, a construction percentage or the day a file was retrieved has no role in assigning completions. The other recognised statuses are ACTIVE, PENDING, FRIEZED, NOT_STARTED and CONDITIONAL_ACTIVATING.
3. Sum the non-negative integer fields `no_of_units` and `no_of_villas` for each project, then sum across projects. Both fields contribute if both are populated. A project declaring zero in both fields contributes one project and zero units. Each project enters only one underlying month. The register does not provide a check for duplicate physical units across project phases.
4. Keep dated finished projects with a `cancellation_date` in the main measure. The file does not establish how the status history developed. Repeat the count without those projects in `no_cancel`.
5. For sensitivity checks, combine `project_description_en` and `project_description_ar` with a space, trim the result and lowercase it. The exact expressions are in [refresh.py](refresh.py). A housing cue is a positive villa field or a match for housing terms such as residential, residence, apartment, flat, villa, townhouse, home, housing, سكني, شقق, فيلا or فلل. The narrower filter also requires the absence of a second set of cues including retail, commercial, hotel, serviced, business, industrial, shop, office, showroom, restaurant, clinic, تجاري, فندق and مكاتب. English terms use word boundaries and the specified variants. Arabic matches use literal substrings.
6. The filters include or exclude **entire projects**. Descriptions can omit a use, mention adjacent facilities, contain spelling variants or describe plans that changed. No model allocates units within a project. A missing cue cannot establish absence of housing. Both screens can include business space and exclude real homes. The villa column is the only direct villa count and is already included in the overall series.

## Output definitions

[data.csv](data.csv) and [records.json](records.json) contain identical observations ordered by end month. A blank CSV value or JSON null means that a full comparison is unavailable or the denominator is zero.

| Field | Definition |
|---|---|
| `month` | End month M in YYYY-MM format |
| `monthly_projects`, `monthly_units` | Projects and project units for M alone |
| `projects`, `project_units` | Sums of the two monthly counts from M−2 through M inclusive |
| `positive_projects` | Projects in those three months with at least one declared unit or villa |
| `units_per_project` | Three-month units divided by all three-month projects |
| `villas` | Sum of the villa field over those three months |
| `housing_cue`, `narrow_cue`, `no_cancel` | Three-month project units under the respective filters above |
| `prior_3m_pct` | Change in project units from the three-month total ending M−3 |
| `year_ago_pct` | Change in project units from the three-month total ending M−12 |
| `units_12m` | Sum of monthly project units from M−11 through M |

[windows.csv](windows.csv) holds one row per `end_month`, window length in `months` and `measure`. Each measure uses its corresponding field above. For N equal to 3, 6 or 12 months, add disjoint three-month blocks ending at M, M−3 and so on through M−N+3. Compute `units` for M, `year_ago` for M−12 and `previous` for M−N. The corresponding changes are `year_ago_pct` and `previous_pct`. Every change is 100 × (current − comparison) ÷ comparison. Ratios and percentages use unrounded counts and are stored to three decimals. The explorer applies the same arithmetic to any end month with two full years of underlying data from December 2023 onward. It displays percentages to at most two decimals.

## Reproduce and refresh

From the repository root, using Python 3.9 or later with the standard library, run

```sh
python3 build.py --check
python3 notebook.py
```

The offline check verifies the bundled input digest, coverage, count identities and subset constraints. It recomputes the two tables, JSON observations, controls, metadata and three SVGs and compares the bytes. Run `python3 build.py` to rewrite those outputs. The notebook independently recombines single months and measures each month's contribution to the annual difference. To audit project selection itself, obtain the matching original export. The bundled aggregates cannot reconstruct raw descriptions.

Use a separate copy to update. Running `python3 refresh.py` alone verifies the local edition and prints the source address. Download the full [DLD export](https://data.dubai/en/l/467654) separately and supply its actual filename to the following command.

```sh
python3 refresh.py --projects-csv projects.csv.gz
python3 build.py --check
```

The updater performs the selection in memory, validates the candidate, then uses the same build functions to replace the aggregates and outputs. The compressed digest must match for an unchanged load. A later load can revise prior months. The release preserves the original feature as a dated analysis, while the tables, graphics and latest reading describe the current input. Use the same release when quoting a chart and a table.

The following safeguards stop an update for review. They are editorial checks against incomplete files and unusual changes. They cannot certify completeness or detect every late registration.

- Reject missing or duplicated columns required by the reader, malformed rows, invalid counts, duplicate or missing IDs, unrecognised statuses, inconsistent loads, future loads in Dubai time, finished dates beyond the load or a stale edition.
- Require fewer than 2% of finished projects to lack dates. In every published source month require at least three projects, positive total units and at most 20% with both descriptions blank. Require a completion on or after day 21 in the latest complete month.
- Require at least 98% of the previous register and finished row counts. Within the common history, retain at least 97% of the aggregate counts of both projects and units. Monthly revisions must remain between 60% and 200% of each prior monthly count. For new months, require both counts to fall between 20% and eight times their trailing twelve-month medians.

These rules can flag a real slowdown or an unusually large project. Review any failure against the source before changing a rule. The monitor does not insert a zero or carry forward an earlier reading to fill a missing month. Even accepted histories describe one register snapshot. They do not reproduce what observers knew at each historical date.

## Credit and scope

Dubai Land Department, Real Estate Projects, via [Dubai Data](https://data.dubai/en/l/467654), adapted by Taza under the Dubai Open Data Licence. Retain the source and identify adaptations. No government endorsement is implied. Taza works in Dubai real estate and has a commercial interest in how the market is understood. The project register measures neither household formation nor net housing stock. It cannot establish delivery of keys, occupancy, new rental listings or a causal effect on prices.
