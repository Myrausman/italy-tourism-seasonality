# Exercise 4: Quality Assessment and Cleaning of Your Data

**Data Visualization 2026/27** · University of Milano-Bicocca

**Name:** Maira Usman  
**Project:** Beyond Summer: Visualizing Tourism Seasonality Across Italian Regions (2020–2025)

**Cleaning report · v1** · 18 December 2026 · Checks updated 20 December 2026

[Exercise instructions](https://elearning.unimib.it/mod/page/view.php?id=1727294) · [Module 5 templates](https://elearning.unimib.it/mod/page/view.php?id=1727291)

## 1. Cleaning plan

### What I needed from the data

A guest who checks in once and stays five nights contributes one arrival and five nights. I needed both measures to see whether summer accounts for a larger share of nights than of arrivals.

I used three files covering January 2020 to December 2025. Each row represents one destination, one month and one residence group. The regional files cover 21 areas because Trento and Bolzano/Bozen are reported separately. The national file lets me check the regional figures for all 72 months. I kept the Lombardia and Piemonte provincial files for [Exercise 2](02-ckan.md) only.

| Original dataset | Publisher | Rows | Columns | Purpose |
| --- | --- | ---: | ---: | --- |
| [Regional nights](../data/raw/eurostat/2026-12-16/tour_occ_nin2m.csv) | Eurostat | 4,536 | 12 | Regional shares for Q2–Q3 and aggregated totals for Q1 and Q4 |
| [National nights](../data/raw/eurostat/2026-12-16/tour_occ_nim.csv) | Eurostat | 216 | 11 | Cross-checks for Q1 and Q4 and the five complete winters |
| [Regional arrivals](../data/raw/istat/2026-12-17/arrivals.csv) | ISTAT | 4,536 | 30 | National arrivals for Q1 and regional summer shares for Q2–Q3 |

### Initial inspection

I used [pandas in Jupyter](../notebooks/01_initial_exploration.ipynb) to inspect columns, types, categories, empty fields and numerical ranges. In each cleaning notebook I selected five whole rows with `sample(n=5, random_state=42)`. I also checked every observation key, month and residence group. All counts were present. The main risks were mixing up geographical codes, losing dates and adding published totals to their components.

### Cleaning plan before changing the data

The original plan is preserved in Git commit `3893848` (`git show 3893848:exercises/04-cleaning-report.md`). This shorter version clarifies the difference between selecting working columns and exporting the final tables.

| Problem | Task (checklist item) | Priority |
| --- | --- | --- |
| Several fields repeat in every row. | **1. Overall structure** — Check what is constant. Keep the national code `IT` and preserve metadata in the originals. | Medium |
| Regional Eurostat dates are split. Counts are read as text. | **2. Type and format** — Validate monthly dates and whole numbers. Use `YYYY-MM` and integer counts. | High |
| Residence codes differ and totals include both groups. | **3. Measuring conventions** — Check the units and residence totals. Use common labels while keeping arrivals and nights separate. | High |
| Empty status fields can look like missing counts. | **4. NULL values** — Check blanks and missing-value markers across all rows. Investigate any populated flag or missing count. | Medium |
| Accommodation codes cover several types together. | **5. Multiple values in one cell** — Check the metadata before deciding whether a value should be split. | Low |
| Inconsistent code formatting could prevent matches. | **6. Spelling, wording and capitalisation** — Check spaces and case in area and residence codes. | Low |
| Nine destinations have different identifiers. | **7. Disambiguation** — Compare names and verify a one-to-one code correspondence. Keep Trento and Bolzano/Bozen separate. | High |
| Recoding could make two records share a key. | **8. Duplicates** — Check exact rows and keys again at the end. Inspect any repeated pair before removal. | Low |

## 2. Cleaning log

I kept the dated raw files unchanged. Each notebook creates a working copy and a separate table called `clean` in memory. The three four-column CSVs in [v1](../data/cleaned/v1/) are analytical copies. They retain every count and use standardised keys. The [raw files](../data/raw/) retain the source codes, flags, notes and original column names. The crosswalk is a separate lookup table. The log distinguishes these in-memory steps from saved versions.

| Step | What changed | Rows or cells affected | File version (before → after) |
| --- | --- | --- | --- |
| 1a | Selected regional night fields. Kept year and month separately for step 2. | 7 columns excluded across 4,536 rows | Raw → working copy |
| 1b | Selected national night fields, including `geo=IT`. | 7 columns excluded across 216 rows | Raw → working copy |
| 1c | Selected destination, period, residence and arrivals. | 26 columns excluded across 4,536 rows | Raw → working copy |
| 2a | Combined year and month, e.g. `2022` and `M10` became `2022-10`. Validated the other two date fields without changing their values. | 4,536 dates combined, 4,752 checked unchanged | Working copy → clean in memory |
| 2b | Standardised headers. Converted digit-only counts to integers in pandas. | 9,288 counts converted, zero count values changed | Raw and working copies retained |
| 3 | Mapped ISTAT residence codes `IT → DOM`, `WRL_X_ITA → FOR`, `WORLD → TOTAL`. Eurostat codes already matched. | 1,512 of each label, 4,536 cells in total | Clean in memory, raw retained |
| 4 | Checked original columns for blanks and missing markers. Empty fields were already excluded in step 1. | 0 partially missing columns, 0 imputations | No file change |
| 5 | Confirmed that `I551-I553` and `551_553` each describe one combined accommodation group. | 0 cells split | No file change |
| 6 | Checked area and residence codes for outer spaces and unexpected case. | 0 corrections | No file change |
| 7 | Used [matching area names](../docs/data-trail.md#istat-arrivals) to map ISTAT `ITD1–ITD5 → ITH1–ITH5` and `ITE1–ITE4 → ITI1–ITI4` in order. | 9 areas × 72 months × 3 groups = 1,944 cells | Clean in memory, original codes retained in working copy |
| 8 | Checked the final key `geo + period + residence`, totals and coverage. | 9,288 rows checked, 0 duplicates removed | No file change |
| 9 | Saved three separate four-column CSVs after review. | All 9,288 rows retained | Dated raw files → cleaned v1 |

**What stays in the archive.** Both Eurostat files retain `DATAFLOW`, `LAST UPDATE`, `freq` (regional `A` with a separate month, national `M`), `unit=NR`, `nace_r2=I551-I553`, `OBS_FLAG` and `CONF_STATUS`. The last two were blank. ISTAT retains the flow, monthly frequency, arrivals measure, adjustment, accommodation, activity, locality, urbanisation, coastal and room-size fields. Its 16 empty fields were `OBS_STATUS`, 12 note columns, `BASE_PER`, `UNIT_MEAS` and `UNIT_MULT`. The notebooks display the excluded fields and values. The [source register](../data/README.md) records the metadata and terms.

**Versioning.** The source files are the saved copies before column selection. Every later step can be reconstructed from them. No source was overwritten and no intermediate CSV versions were created. The export cells use `mode='x'` to create missing files. If a file already exists, they compare it with the reconstructed table and stop on a difference without overwriting it. Keep v1 before revising any transformation and write later revisions to a new folder such as `v2`. Preserve a copy before any future irreversible edit.

## 3. Before and after

| Original data | Cleaning notebook | Cleaned data |
| --- | --- | --- |
| [Regional nights](../data/raw/eurostat/2026-12-16/tour_occ_nin2m.csv) | [02a](../notebooks/02a_clean_eurostat_regional.ipynb) | [regional_nights.csv](../data/cleaned/v1/regional_nights.csv) |
| [National nights](../data/raw/eurostat/2026-12-16/tour_occ_nim.csv) | [02b](../notebooks/02b_clean_eurostat_national.ipynb) | [national_nights.csv](../data/cleaned/v1/national_nights.csv) |
| [Regional arrivals](../data/raw/istat/2026-12-17/arrivals.csv) | [02c](../notebooks/02c_clean_istat_arrivals.ipynb) | [regional_arrivals.csv](../data/cleaned/v1/regional_arrivals.csv) |

I kept every observation. The reduction in columns reflects the metadata I left in the original files and the two date fields I combined in the regional nights file. Each cell shows **before → after**.

| Quality measure | Regional nights | National nights | Regional arrivals |
| --- | ---: | ---: | ---: |
| Rows | 4,536 → 4,536 | 216 → 216 | 4,536 → 4,536 |
| Columns | 12 → 4 | 11 → 4 | 30 → 4 |
| Blank cells | 9,072 → 0 | 432 → 0 | 72,576 → 0 |
| Missing observation counts | 0 → 0 | 0 → 0 | 0 → 0 |
| Exact duplicates | 0 → 0 | 0 → 0 | 0 → 0 |
| Duplicate observation keys | 0 → 0 | 0 → 0 | 0 → 0 |
| Months per destination and residence group | 72 → 72 | 72 → 72 | 72 → 72 |

### Why no values were filled

All 82,080 blank cells belonged to entirely empty metadata columns. No column was partly empty. The notebooks read blanks as empty strings (`keep_default_na=False`) and explicitly checked for blanks and markers such as `:`, `..`, `NA` and `NULL`. Every expected destination, month and residence combination was present, and all 9,288 counts were numeric.

I excluded the empty columns from the analysis copies and kept the originals. I did not fill any cells or delete any rows. A zero would mean a recorded count of zero. Calling a blank flag “confirmed” would claim a status the file does not establish.

The regional nights file lost one additional column when year and month became one field. The exports contain `geo`, `period`, `residence` and either `nights` or `arrivals`. A CSV stores text, so check the inferred count type when reopening it.

### Checking destination names

The [geographical crosswalk](../data/istat_eurostat_crosswalk.csv) records the original ISTAT code and name and the corresponding Eurostat code and name for all 21 destinations. Nine codes differ. Comparing the [ISTAT labels](../data/raw/istat/2026-12-17/metadata.xml) with the [Eurostat labels](../data/raw/eurostat/2026-12-16/manifest.json) after ignoring case and repeated whitespace gave 18 matching names. I checked the three remaining labels separately.

| Pair | Reason for the difference |
| --- | --- |
| ITC2 → ITC2 | Valle d’Aosta/Vallée d’Aoste uses different apostrophes and spacing around the slash. |
| ITD1 → ITH1 | Eurostat includes “di” in the name of the autonomous province of Bolzano/Bozen. The slash spacing also differs. |
| ITD2 → ITH2 | Eurostat includes “di” in the name of the autonomous province of Trento. |

Both notebooks display the full table and check these exact exceptions before accepting the correspondence. Each code appears once on each side. The names support the pairing but cannot establish whether boundaries changed over time.

### Verification against the originals

Run `python exercises/check_v1.py` from the repository root with pandas installed. The [read-only verification script](check_v1.py) checks the crosswalk against both sets of archived names, then translates each saved key back to its source format and compares the count with the original. It also prints the 15 seeded sample pairs. Examples below use zero-based pandas row indices.

| Original row | Source fields | Saved fields | Count before → after |
| --- | --- | --- | ---: |
| Regional nights 1334 | ITH1, 2022, M11, DOM | ITH1, 2022-11, DOM | 249,090 → 249,090 |
| National nights 201 | IT, 2024-10, TOTAL | IT, 2024-10, TOTAL | 31,416,979 → 31,416,979 |
| Regional arrivals 1334 | ITD3, 2023-03, IT | ITH3, 2023-03, DOM | 463,466 → 463,466 |

For example, the March 2023 record for domestic arrivals in Veneto changed from `ITD3` and `IT` to `ITH3` and `DOM`. The count stayed at 463,466. All 9,288 counts matched. Domestic and foreign counts added up to the total for every destination-month. Regional nights summed to the national figure in all 216 month and residence combinations. The [exploration notebook](../notebooks/01_initial_exploration.ipynb) checks the raw files in section 3.3. The script repeats the comparison on v1. Both found zero differences in 72 domestic, 72 foreign and 72 total comparisons. The two regional files have identical sets of 4,536 keys. Exercise 4 ended with three separate cleaned tables. [Exercise 6](06-merge-log.md) subsequently joined the two regional tables.

I ran the cleaning cells and reviewed their outputs. Codex helped with pandas, metadata, documentation and verification. Codex also reproduced the four notebooks in a separate folder and obtained byte-identical exports. The [AI log](../ai/README.md) distinguishes these automated checks from my own review.

## 4. Limits of my data

- **Potential biases.** Nights give longer stays more weight. A guest changing hotels can generate several arrivals. Day trips and unpaid stays with relatives are outside these accommodation statistics. The pandemic years may distort seasonal comparisons, so I will also examine 2022–2025.
- **Inaccuracies.** [Italy’s Eurostat quality report, section 18](https://ec.europa.eu/eurostat/cache/metadata/EN/tour_occ_esmssp_it.htm) describes estimates for non-response. Blank flags and matching totals cannot establish that every count is final or error-free.
- **Change in ISTAT coverage from January 2025.** The [monthly dataflow description](../data/raw/istat/2026-12-17/metadata.xml) for [122_54_DF_DCSC_TUR_3](https://esploradati.istat.it/SDMXWS/rest/dataflow/IT1/122_54_DF_DCSC_TUR_3/1.0?references=all) says holiday dwellings now include short-term or tourist rentals run on a non-business basis. ISTAT identifies a break in the non-hotel series and the totals. Our arrivals extract uses all accommodation types combined, so the change affects the scope of the 2025 figures. An increase could partly reflect wider reporting. Even the summer share could change if these rentals have a different seasonal pattern. The file cannot isolate their contribution. I kept all 2025 observations and will flag this limitation when comparing years. The archived Eurostat files do not establish whether the same change applies to nights.
- **Missing information.** These tables cannot identify unique visitors, link arrivals to departure dates or separate the accommodation types within the published total. A stay starting in May can contribute nights in June. A difference between summer shares alone cannot establish its cause.
