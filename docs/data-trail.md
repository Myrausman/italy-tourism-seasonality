# From the original files to the report

Use this page for the methodology section. The [source register](../data/README.md) records publishers, dates, terms and download instructions. The three original analysis files stay unchanged. The first cleaned version is available in [v1](../data/cleaned/v1/).

## Follow one dataset

| Source and original file | How it was obtained | Where to inspect it | Intended use |
| --- | --- | --- | --- |
| [Eurostat regional](../data/raw/eurostat/2026-12-16/tour_occ_nin2m.csv) | [OpenSDMX script](../scripts/download_eurostat.py) | Sections 1 and 3 | Q1–Q4, 21 NUTS 2 areas. Combine year in `TIME_PERIOD` with `month`. |
| [Eurostat Italy](../data/raw/eurostat/2026-12-16/tour_occ_nim.csv) | [OpenSDMX script](../scripts/download_eurostat.py) | Sections 2 and 3 | National checks and supplementary winter analysis. `TIME_PERIOD` already contains year and month. |
| [ISTAT guest arrivals](../data/raw/istat/2026-12-17/arrivals.csv) | [OpenSDMX script](../scripts/download_istat.py) | Section 4 · [Coverage checks](../exercises/03-opensdmx.md#istat-arrivals-for-q1) | Q1–Q3, all origins (`WORLD`) |

The section numbers refer to the [exploration notebook](../notebooks/01_initial_exploration.ipynb). The [Eurostat checks](../scripts/validate_eurostat.py) also run directly on the archived extracts.

## From inspection to analysis

1. **Cleaning.** The [three notebooks](roadmap.md#cleaning-notebooks) produce [regional nights](../data/cleaned/v1/regional_nights.csv), [national nights](../data/cleaned/v1/national_nights.csv) and [regional arrivals](../data/cleaned/v1/regional_arrivals.csv). The [Exercise 4 report](../exercises/04-cleaning-report.md) documents the changes and [verification script](../exercises/check_v1.py). Earlier trial files outside v1 are excluded.
2. **Integration.** [Exercise 6](../exercises/06-merge-log.md) joined both regional tables on `geo`, `period` and `residence`. Keeping all three residence groups until after the join allowed checks for domestic and foreign observations as well as totals. The [merged CSV](../data/merged/regional_arrivals_nights.csv) contains 4,536 unique matches. National nights remain separate because each count covers Italy as a whole.
3. **Descriptive analysis.** [Notebook 03](../notebooks/03_descriptive_analysis.ipynb) verifies all 4,536 regional keys across the two sources. Regional nights agree with Italy in all 216 month and residence combinations. Selecting only `TOTAL` leaves 1,512 area-months per measure. The notebook calculates regional shares separately and displays results without exporting a merged dataset.
4. **Indicators.** [Notebook 04](../notebooks/04_indicators_and_analysis.ipynb) checks the merged counts against both cleaned regional files and validates the monthly grid and residence totals. Section 6 saves [three Exercise 7 tables and two Exercise 9 tables](../data/processed/README.md). The [independent check](../scripts/check_seasons.py) recalculates winters and annual CVs from the archived Eurostat totals.
5. **Visualisation.** [Notebook 05](../notebooks/05_visualizations.ipynb) reads the five prepared tables and cleaned regional nights and saves the Matplotlib figures in [visualisations/matplotlib](../visualisations/matplotlib/). The [visualisation log](../exercises/exercise_7_visualisation_log.md) compares the RAWGraphs regional bars and national line chart with their Matplotlib counterparts. The [Datawrapper CSV](../exercises/07-tools-and-libraries/residence_nights.csv) uses the same two overnight indices as the third figure.

| Question or supplementary topic | Analysis | Calculation |
| --- | --- | --- |
| Q1 | Notebook 04 §2 | Sum regional totals for each month from January 2020 to December 2025. Compare peak months and changes in the [national series](../data/processed/national_monthly.csv). |
| Q2 | Notebook 03 §5 and Notebook 04 §3 | Divide June–August counts by calendar-year totals for each measure and multiply by 100. Rank the [regional shares](../data/processed/regional_summer.csv) from highest to lowest within each year and measure, then compare years. |
| Q3 | Notebook 04 §3 | Count the region-years with a strictly positive nights share minus arrivals share, using all 126 unrounded pairs. |
| Q4 | Notebook 04 §5.1 | Sum nights across Italy separately for domestic and foreign guests. Average each calendar month’s ratio to its own group’s annual monthly mean over 2022–2025. |
| Regional residence comparison | Notebook 04 §5.2 | Compare the groups’ mean annual summer shares by region over 2022–2025. |
| Regional profiles | Notebook 04 §4.1 | Monthly nights divided by the region’s monthly mean for the same year, then averaged by calendar month for Lombardia, Liguria and Puglia |
| [Winter](../data/processed/winter_nights.csv) | Notebook 04 §4.4 and Notebook 05 §4 | December–February nights and 100 × those nights / July–June nights. Winter 2020/21 runs from December 2020 through February 2021 within July 2020–June 2021. |
| [Evenness](../data/processed/annual_nights_cv.csv) | Notebook 04 §§4.2–4.3 and Notebook 05 §5 | Population standard deviation of the twelve monthly counts / their mean, by region and calendar year |

See the [indicator decisions](indicator-options.md) for limitations and the shorter comparison period.

## Calabria in 2024

To reproduce Notebook 03’s separate calculations from a single file, filter the [merged CSV](../data/merged/regional_arrivals_nights.csv) to `geo=ITF6`, `residence=TOTAL` and the twelve months of 2024. Divide the sum for June, July and August by the annual sum.

| Measure | June–August | Full year | Summer share |
| --- | ---: | ---: | ---: |
| Arrivals | 1,040,003 | 1,750,079 | 59.43% |
| Overnight stays | 5,890,673 | 8,143,970 | 72.33% |

For Italy, the notebook sums regional arrivals and uses published national nights. The gap in percentage points equals the nights share minus the arrivals share, calculated before rounding. The 2020–2025 and 2022–2025 comparisons average annual national shares with equal weight per year.

## Winter nights in 2024/25

For the supplementary winter comparison, I select `geo=IT` and `residence=TOTAL` from the [national nights series](../data/cleaned/v1/national_nights.csv). December 2024 through February 2025 accounted for 64,856,842 of the 493,132,697 nights from July 2024 through June 2025, or 13.15%. I repeat the calculation separately for each region. Regional counts sum to the national counts for both periods in each of the five winters.

The first complete reporting year starts in July 2020 and the last ends in June 2025. I exclude January–June 2020 and July–December 2025 only for this calculation. The [winter definition](indicator-options.md#rq3--how-did-winter-tourism-change-nationally-and-regionally) keeps December and the following January and February together.

## Including 2025

[Notebook 04, Section 4.3](../notebooks/04_indicators_and_analysis.ipynb) compares 2022–2024 with 2022–2025. Both periods exclude the first two years of COVID-19 disruption. The shorter period ends before [ISTAT expanded accommodation coverage](../exercises/04-cleaning-report.md#4-limits-of-my-data) in January 2025.

To reproduce the comparison for Calabria, use the same region and residence filter as above and retain January 2022 through December 2025.

1. For each calendar year, calculate the summer percentage and divide the population standard deviation of the twelve counts by their mean to obtain the CV.
2. Average each annual indicator over the first three years and then over all four years. Round only the final results.
3. For each month, average its annual indices over the same two periods. Find the highest of the twelve means in each period to identify the peak month.

| Calabria · mean annual indicator | 2022–2024 | 2022–2025 |
| --- | ---: | ---: |
| Summer arrivals (%) | 62.71 | 61.62 |
| Summer nights (%) | 75.30 | 74.17 |
| Arrivals CV | 0.972 | 0.945 |
| Nights CV | 1.343 | 1.307 |

Across all 21 regions the peak month remained unchanged for each measure. The degree of concentration still varied. Calabria’s mean summer share of nights fell by 1.14 percentage points using unrounded values. The overlapping periods show sensitivity to including 2025. They cannot isolate the effect of changes in coverage, and it remains unclear whether Eurostat nights reflect the same expansion as ISTAT arrivals.

## ISTAT arrivals for Q1

On 16 December 2026 Codex checked the [ISTAT accommodation survey](https://www.istat.it/informazioni-sulla-rilevazione/movimento-dei-clienti-negli-esercizi-ricettivi/) as a candidate. OpenSDMX identified monthly flow `122_54_DF_DCSC_TUR_3`. The coverage check used temporary responses from the ISTAT SDMX API. Maira chose to compare both measures. The [17 December snapshot](../data/raw/istat/2026-12-17/) includes all three residence categories. The links below describe the earlier total-only comparison.

- [Arrivals CSV](https://esploradati.istat.it/SDMXWS/rest/data/IT1,122_54_DF_DCSC_TUR_3,1.0/M..AR.N.ALL.551_553.WORLD.ALL.ALL.ALL.TOT?startPeriod=2020-01&endPeriod=2025-12&format=csv) · [Nights CSV](https://esploradati.istat.it/SDMXWS/rest/data/IT1,122_54_DF_DCSC_TUR_3,1.0/M..NI.N.ALL.551_553.WORLD.ALL.ALL.ALL.TOT?startPeriod=2020-01&endPeriod=2025-12&format=csv) · [ISTAT structure and area labels](https://esploradati.istat.it/SDMXWS/rest/dataflow/IT1/122_54_DF_DCSC_TUR_3/latest?references=all)
- Select monthly unadjusted counts for all guest origins (`WORLD`) and accommodation group `551_553`. Restrict the response to the 21 areas and January 2020–December 2025. Other geographical levels also appear in the response.
- Compare ISTAT `REF_AREA` labels with the [Eurostat geography labels](../data/raw/eurostat/2026-12-16/manifest.json). Twelve codes match directly. The other nine correspond in order as shown below. Preserve the original codes.

| Areas in order | ISTAT | Eurostat |
| --- | --- | --- |
| Bolzano/Bozen, Trento, Veneto, Friuli-Venezia Giulia, Emilia-Romagna | ITD1–ITD5 | ITH1–ITH5 |
| Toscana, Umbria, Marche, Lazio | ITE1–ITE4 | ITI1–ITI4 |

Each measure had 1,512 unique area-months with numeric values, no duplicates and no missing months. All 1,512 ISTAT nights counts matched the archived Eurostat regional `TOTAL` counts. This checks alignment of the two extracts. The counts may share an underlying source.

[Arrivals count guests checking in](https://www.istat.it/wp-content/uploads/2022/09/22_ISTAT_MILeS2022_Diceglie_Cavedo.pdf#page=4). Guests can check in more than once. Both measures exclude day trips. The [source register](../data/README.md) records reuse terms. Independent review remains pending.
