# Exercise 4: Quality Assessment and Cleaning of Your Data

**Data Visualization 2026/27** · University of Milano-Bicocca

**Name:** Maira Usman  
**Project:** Beyond Summer: Visualizing Tourism Seasonality Across Italian Regions (2020–2025)

**Cleaning plan** · 18 December 2026

[Exercise instructions](https://elearning.unimib.it/mod/page/view.php?id=1727294) · [Module 5 templates](https://elearning.unimib.it/mod/page/view.php?id=1727291)

## 1. Cleaning plan

### What the data can tell me

I want to find out how much tourism is concentrated in summer and how that pattern varies across Italy. A guest who checks into a hotel once and stays for five nights contributes one arrival to ISTAT and five nights to Eurostat. Comparing the summer share of each measure will help me see whether arrivals and nights peak to the same extent.

The [initial exploration](../notebooks/01_initial_exploration.ipynb) covers January 2020 to December 2025. All three files contain 72 months. Each row gives one count for a destination, a month and a group of guests defined by where they live.

### Eurostat regional overnight stays

I will use the [regional file](../data/raw/eurostat/2026-12-16/tour_occ_nin2m.csv) to compare summer and winter shares and see how evenly overnight stays are distributed across the year in each of the 21 areas. The [regional notebook](../notebooks/02a_clean_eurostat_regional.ipynb) shows why the date needs special care. For example, October 2022 appears as `2022` and `M10` in separate columns.

### Eurostat national overnight stays

The [national file](../data/raw/eurostat/2026-12-16/tour_occ_nim.csv) gives me a benchmark for winter tourism in Italy. The [national notebook](../notebooks/02b_clean_eurostat_national.ipynb) shows that the same October appears as `2022-10`. I will keep the country code `IT` even though it is constant, so I can tell the national figures apart from regional figures. Adding Italy to the regional sum would count the same nights twice.

### ISTAT guest arrivals

I will use the [arrivals file](../data/raw/istat/2026-12-17/arrivals.csv) to compare June–August arrivals with overnight stays in the same 21 areas. The [ISTAT notebook](../notebooks/02c_clean_istat_arrivals.ipynb) checks the destination, month, guest residence and arrival count. These are the only four fields that vary. Nine destinations have different codes in ISTAT and Eurostat, so I will check the names before matching the two sources.

### What the inspection showed

Each notebook selects five complete rows at random using `random_state=42`, so the same 15 rows can be reviewed again. Checks across all rows found no missing counts, missing months or duplicate observations. The main risks are confusing empty notes with missing counts, matching the wrong destinations and adding a total to its parts.

### Cleaning priorities

I will follow the eight checklist items in order for each file. High priority means a mistake could change the results. Medium priority covers decisions that affect how the data are read or interpreted. Low priority means the inspection found no issue requiring a correction.

| Problem | Task (checklist item) | Priority |
| --- | --- | --- |
| Several columns repeat the same information on every row. | **1. Overall structure** — Keep the fields listed below in each analysis table. Record the names and values of the constant fields I leave out so the source, units and accommodation categories remain clear. | Medium |
| The regional file splits the date across two columns. The notebooks initially read all counts as text. | **2. Type and format** — Check that every count is a whole number of zero or more, then convert it to an integer. Keep the original date fields. For comparisons, combine the regional year and month into a temporary `YYYY-MM` date to match the other files. | High |
| Every file includes a total alongside domestic and foreign guests. | **3. Measuring conventions** — Keep all three groups. Check that `DOM + FOR = TOTAL` for nights and `IT + WRL_X_ITA = WORLD` for arrivals. Use only `TOTAL` or `WORLD` for overall figures. | High |
| Both Eurostat files have two empty status fields. ISTAT has 16 empty fields, including notes and status information. | **4. NULL values** — Check that each of these fields is empty throughout the file before leaving it out. If a flag or note contains a value, keep it and check its meaning. Never substitute zero for a missing count. | Medium |
| The accommodation codes `I551-I553` and `551_553` each describe several accommodation types together. | **5. Multiple values in one cell** — Treat each code as one published category. The files give no separate counts for its components. | Low |
| The codes appear consistent in spelling and capitalisation. | **6. Spelling, wording and capitalisation** — Check for differences in spaces or letter case. Keep the published codes unless the metadata confirm an error. | Low |
| Nine area codes differ between sources. Also, `IT` identifies a destination in Eurostat and a guest residence in ISTAT. | **7. Disambiguation** — Compare destination names using the [code comparison](../notebooks/01_initial_exploration.ipynb) in section 4.3. Keep the original codes and use a separate lookup when matching areas. Keep Trento and Bolzano separate. | High |
| Removing columns could make different records look identical. | **8. Duplicates** — Check for identical rows and repeated combinations of destination, month and residence after all other steps. Compare each pair with the original before removing anything. Investigate conflicting counts individually. | Low |

### Planned analysis tables

I expect to keep every row. The first columns in each list identify one observation. The last column, `OBS_VALUE`, holds the count.

| File | Columns to keep | Expected rows | Columns before → planned |
| --- | --- | ---: | ---: |
| Eurostat regional | `geo`, `TIME_PERIOD`, `month`, `c_resid`, `OBS_VALUE` | 4,536 | 12 → 5 |
| Eurostat national | `geo`, `TIME_PERIOD`, `c_resid`, `OBS_VALUE` | 216 | 11 → 4 |
| ISTAT arrivals | `REF_AREA`, `TIME_PERIOD`, `COUNTRY_RES_GUESTS`, `OBS_VALUE` | 4,536 | 30 → 4 |

### How I will check the results

I will leave the [original files](../data/raw/) untouched, work on separate copies and save a version before each irreversible step. I will record each change in the log below, including which columns I removed and how many rows or cells were affected.

For each file, I will match every observation back to the original using the identifying columns above and compare the counts. I will check that all 72 months are still present for each destination and residence group, then compare the sum of regional nights with the national total for each month. Finally, I will recalculate the [preliminary indicators](../docs/data-trail.md) and investigate any differences before using them in the report.

## 2. Cleaning log

I will use [one notebook per dataset](../docs/roadmap.md#cleaning-notebooks) and record the steps for all three files here.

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
