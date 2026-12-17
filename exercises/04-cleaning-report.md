# Exercise 4: Quality Assessment and Cleaning of Your Data

**Data Visualization 2026/27** · University of Milano-Bicocca

**Name:** Maira Usman  
**Project:** Beyond Summer: Visualizing Tourism Seasonality Across Italian Regions (2020–2025)

**Cleaning plan · In progress** · Updated 17 December 2026

[Exercise instructions](https://elearning.unimib.it/mod/page/view.php?id=1727294) · [Module 5 templates](https://elearning.unimib.it/mod/page/view.php?id=1727291)

## 1. Cleaning plan

### About my data

I chose Eurostat because it covers all 21 Italian NUTS 2 regions and Italy as a whole for 2020–2025. The two datasets found through CKAN provide extra detail for individual provinces.

| [Source](../data/README.md) | Coverage | Rows | Columns |
| --- | --- | ---: | ---: |
| [Eurostat regional](../data/raw/eurostat/2026-12-16/tour_occ_nin2m.csv) | 21 regions, 2020–2025 | 4,536 | 12 |
| [Eurostat national](../data/raw/eurostat/2026-12-16/tour_occ_nim.csv) | Italy, 2020–2025 | 216 | 11 |
| [ISTAT arrivals](../data/raw/istat/2026-12-17/arrivals.csv) | 21 areas, 2020–2025 | 4,536 | 30 |
| [Regione Lombardia](../data/raw/ckan/lombardia.csv) | 12 provinces, 2019–2025 | 75,172 | 10 |
| [Regione Piemonte](../data/raw/ckan/piemonte.csv) | 8 provinces, 2020–2023 | 384 | 20 |

### Initial inspection

The [inspection script](check_ex04.py) randomly selected five complete rows from each of the four original files and checked all rows for missing values and duplicates. The [exploration notebook](../notebooks/01_initial_exploration.ipynb) shows the results in more detail.

ISTAT was added later. Section 4 of the notebook covers its columns and codes. The [ISTAT checks](../exercises/03-opensdmx.md#istat-arrivals-for-q1) cover all arrival counts. Random sampling of ISTAT rows is still pending.

**The Eurostat files have no missing overnight counts or duplicate records.** The main checks are to read the dates correctly and avoid counting the same nights twice.

### Proposed checks for review

| Problem or observation | Task (checklist item) | Priority |
| --- | --- | --- |
| A row can represent a region, a province or all of Italy. | **1. Overall structure** — Check what each row represents before adding counts. | High |
| Eurostat stores October 2022 as `2022` and `M10` in one file and `2022-10` in the other. | **2. Type and format** — Use the same month format in both working tables. | High |
| Eurostat’s total already includes domestic and foreign guests. | **3. Measuring conventions** — Use only `TOTAL` for overnight stays. | High |
| Eurostat’s status fields are blank. Lombardia records some zeros. | **4. NULL values** — Keep blank flags separate from missing counts. Check what zeros mean before changing them. | High |
| Lombardia groups Switzerland and Liechtenstein under one label. | **5. Multiple values in one cell** — Keep the group together because separate counts are unavailable. | Low |
| Monza appears as `Monza Brianza`, `Monza E Brianza` and `Monza e Brianza`. | **6. Spelling, wording and capitalisation** — Confirm they refer to the same province before renaming. | Medium |
| Piemonte uses both `001` and `ITC11` for Torino. | **7. Disambiguation** — Keep both codes as text to preserve leading zeros. | Medium |
| No duplicates were found in the four original files. | **8. Duplicates** — Check again after any changes and review matching rows before removal. | Low |

The [preliminary indicators](../docs/data-trail.md) were calculated before this plan. No original records have been changed.

## 2. Cleaning log

Local working notebook `notebooks/02a_cleaning.ipynb` · Record each decision here after checking its effect.

| Step | What changed and why | Rows or cells affected | File version (before → after) |
| --- | --- | --- | --- |
| | | | |

## 3. Before and after

[Original files](../data/raw/) · Comparison pending.

| File | Rows before → after | Columns before → after | Missing counts before → after | Duplicate keys before → after |
| --- | --- | --- | --- | --- |
| Eurostat regional | 4,536 → | 12 → | 0 → | 0 → |
| Eurostat national | 216 → | 11 → | 0 → | 0 → |
| Lombardia | 75,172 → | 10 → | 0 → | 0 → |
| Piemonte | 384 → | 20 → | 0 → | 0 → |

## 4. Limits of my data

- **Potential biases.** Overnight stays give longer trips more weight. Day visits are outside the measure.
- **Inaccuracies.** [Italy’s metadata](https://ec.europa.eu/eurostat/cache/metadata/EN/tour_occ_esmssp_it.htm) describe estimates for non-response. Blank flags cannot rule these out.
- **Changes in methodology.** Changes in accommodation classifications can affect comparisons over time. The metadata do not identify specific affected rows here.
- **Missing information.** Piemonte ends in 2023. [Lombardia’s metadata](https://www.dati.lombardia.it/api/views/xzck-giqt) do not clarify whether any zeros represent withheld counts.
