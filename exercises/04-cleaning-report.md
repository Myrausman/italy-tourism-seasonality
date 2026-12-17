# Exercise 4: Quality Assessment and Cleaning of Your Data

**Data Visualization 2026/27** · University of Milano-Bicocca

**Name:** Maira Usman  
**Project:** Beyond Summer: Visualizing Tourism Seasonality Across Italian Regions (2020–2025)

**Cleaning plan · In progress** · Updated 17 December 2026

[Exercise instructions](https://elearning.unimib.it/mod/page/view.php?id=1727294) · [Module 5 templates](https://elearning.unimib.it/mod/page/view.php?id=1727291)

## 1. Cleaning plan

### About my data

I chose Eurostat because it covers all 21 Italian NUTS 2 regions and Italy as a whole for 2020–2025. ISTAT adds monthly guest arrivals for the same 21 areas.

| [Source](../data/README.md) | Coverage | Rows | Columns |
| --- | --- | ---: | ---: |
| [Eurostat regional](../data/raw/eurostat/2026-12-16/tour_occ_nin2m.csv) | 21 regions, 2020–2025 | 4,536 | 12 |
| [Eurostat national](../data/raw/eurostat/2026-12-16/tour_occ_nim.csv) | Italy, 2020–2025 | 216 | 11 |
| [ISTAT arrivals](../data/raw/istat/2026-12-17/arrivals.csv) | 21 areas, 2020–2025 | 4,536 | 30 |

### Initial inspection

The [inspection script](check_ex04.py) randomly selected five complete rows from each Eurostat file and checked all rows for missing values and duplicates. The [exploration notebook](../notebooks/01_initial_exploration.ipynb) shows the results in more detail.

ISTAT was added later. Section 4 of the notebook covers its columns and codes. The [ISTAT checks](../exercises/03-opensdmx.md#istat-arrivals-for-q1) cover all arrival counts. Random sampling of ISTAT rows is still pending.

**The Eurostat files have no missing overnight counts or duplicate records.** The main checks are to read the dates correctly and avoid counting the same nights twice.

### Eurostat regional overnight stays

The [regional notebook](../notebooks/02a_clean_eurostat_regional.ipynb) shows five randomly selected complete rows (`random_state=42`) and checks all 4,536 records. Each row gives the nights spent in one area during one month for one residence group. All 21 areas have all 72 months from January 2020 through December 2025.

The file supports comparisons of summer and winter shares and monthly variation. For Q1, the comparison with guest arrivals also requires ISTAT data. A guest staying five nights contributes five nights to this measure.

| Problem | Task (checklist item) | Priority |
| --- | --- | --- |
| Five fields have the same non-empty value in every row. | **1. Overall structure** — Preserve the dataset identifier, update time, frequency, accommodation classification and unit in the archive. Omit them from the analysis table only if their values remain traceable. | Low |
| Year and month are separate. The notebook reads all counts as text. | **2. Type and format** — Add a `YYYY-MM` period from `TIME_PERIOD` and `month`. Keep both source fields and convert the validated `OBS_VALUE` counts to integers in the working copy. | High |
| Domestic and foreign nights sum to the published total in all 1,512 area-months. Adding all three categories doubles the count. | **3. Measuring conventions** — Keep all three categories. Select only `TOTAL` when calculating overall nights. | High |
| Both status fields are blank in every row. No overnight counts are missing. | **4. NULL values** — Check the definitions of `OBS_FLAG` and `CONF_STATUS` before deciding whether to omit them from the analysis table. Keep every observation. | Medium |
| `I551-I553` represents a combined accommodation category. | **5. Multiple values in one cell** — Keep the category intact. The file gives no separate counts for its components. | Low |
| No differences in case or spacing were found in the codes. | **6. Spelling, wording and capitalisation** — Keep the original spellings. | Low |
| Area codes can be hard to interpret. Trento and Bolzano are separate areas. | **7. Disambiguation** — Use the [archived code list](../data/raw/eurostat/2026-12-16/manifest.json) for labels and retain `geo` as the identifier. | Medium |
| No repeated rows or duplicate observation keys were found. | **8. Duplicates** — Check `geo`, `TIME_PERIOD`, `month` and `c_resid` together after all changes. Inspect each matching pair before removing any record. | Low |

Start from the [original CSV](../data/raw/eurostat/2026-12-16/tour_occ_nin2m.csv) and save a version before each irreversible step. After cleaning, compare all 4,536 keys and their night counts with the original. Record each change and its effect in the log below.

### Eurostat national overnight stays

The [national notebook](../notebooks/02b_clean_eurostat_national.ipynb) shows five randomly selected complete rows (`random_state=42`) and checks all 216 records. Each of the 72 months from January 2020 through December 2025 has three residence categories. This file provides the national benchmark for comparing winter tourism across Italy and its regions in Q3.

| Problem | Task (checklist item) | Priority |
| --- | --- | --- |
| Six non-empty fields are constant, including `geo`. | **1. Overall structure** — Keep `geo` to identify Italy in comparisons. Preserve the other five fields in the archive if omitted from the analysis table. | Low |
| `TIME_PERIOD` already uses `YYYY-MM`. The notebook reads counts as text. | **2. Type and format** — Use the existing month values directly and convert validated `OBS_VALUE` counts to integers in the working copy. | Medium |
| `DOM + FOR = TOTAL` in all 72 months. Summing all three doubles the count. | **3. Measuring conventions** — Retain all groups and select only `TOTAL` for national indicators. | High |
| Both status fields are blank across all 216 rows. All overnight counts are present. | **4. NULL values** — Check the metadata before omitting `OBS_FLAG` or `CONF_STATUS`. Keep every observation. | Medium |
| `I551-I553` represents one combined accommodation category. | **5. Multiple values in one cell** — Keep the code intact because the file gives no separate counts. | Low |
| No case or spacing variants were found. | **6. Spelling, wording and capitalisation** — Keep the original codes. | Low |
| `IT` covers the whole country, including all 21 regional areas. | **7. Disambiguation** — Label `IT` as Italy and compare it separately with regional figures to avoid counting the same nights twice. | High |
| No exact duplicates or repeated observation keys were found. | **8. Duplicates** — Recheck `geo`, `TIME_PERIOD` and `c_resid` together after all changes. Inspect matching pairs before removing any record. | Low |

Start from the [original CSV](../data/raw/eurostat/2026-12-16/tour_occ_nim.csv) and save a copy before each irreversible step. Log each change below and verify that all 216 keys and overnight counts still match the original.

The [preliminary indicators](../docs/data-trail.md) were calculated before this plan. No original records have been changed.

## 2. Cleaning log

Use [one notebook per dataset](../docs/roadmap.md#cleaning-notebooks). In this shared log, identify the dataset for each step and record the effect of the change.

| Step | What changed and why | Rows or cells affected | File version (before → after) |
| --- | --- | --- | --- |
| | | | |

## 3. Before and after

[Original files](../data/raw/) · Comparison pending.

| File | Rows before → after | Columns before → after | Missing counts before → after | Duplicate keys before → after |
| --- | --- | --- | --- | --- |
| Eurostat regional | 4,536 → | 12 → | 0 → | 0 → |
| Eurostat national | 216 → | 11 → | 0 → | 0 → |
| ISTAT arrivals | 4,536 → | 30 → | 0 → | 0 → |

## 4. Limits of my data

- **Potential biases.** Overnight stays give longer trips more weight. Day visits are outside the measure.
- **Inaccuracies.** [Italy’s metadata](https://ec.europa.eu/eurostat/cache/metadata/EN/tour_occ_esmssp_it.htm) describe estimates for non-response. Blank flags cannot rule these out.
- **Changes in methodology.** Changes in accommodation classifications can affect comparisons over time. The metadata do not identify specific affected rows here.
- **Missing information.** The tables count check-ins and nights. They cannot identify unique visitors or link each arrival to a particular stay.
