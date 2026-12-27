# Taza Housing Supply Monitor

Sum declared units and villas for projects marked FINISHED by completion date over three full calendar months. Move the window forward one month per reading. Description filters are sensitivity checks.

### Main table · 57 rows

Field | Type | Definition
---|---|---
| `month` | string | Last calendar month in the window, YYYY-MM |
| `monthly_projects` | integer | Projects marked FINISHED with completion date in this month alone |
| `monthly_units` | integer | Declared units plus villas in this month alone, including non-residential |
| `projects` | integer | Finished projects over three months, including zero counts |
| `project_units` | integer | Declared units plus villas over three months, including non-residential |
| `villas` | integer | Villa field alone over three months, included in project_units |
| `housing_cue` | integer | Three-month units plus villas in projects with a housing cue |
| `narrow_cue` | integer | Three-month housing cue total excluding projects with a second use cue |
| `no_cancel` | integer | Three-month units plus villas excluding projects with a cancellation date |
| `positive_projects` | integer | Three-month projects declaring at least one unit or villa |
| `units_per_project` | number | Three-month project units divided by all finished projects |
| `prior_3m_pct` | number | Percentage change from the preceding disjoint three months |
| `year_ago_pct` | number | Percentage change from the same three months one year earlier |
| `units_12m` | integer | Project units in the twelve months ending this month |

A blank CSV field or JSON null denotes missing or inapplicable data. [All tables and columns](tables.json) · [Method and definitions](METHOD.md)
