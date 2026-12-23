# Exercise 7 · Visualisation tools

The [experiment log](../exercise_7_visualisation_log.md) records each test, data source, date and decision. The numbers below match the log. I tested seven charts in Matplotlib, three in RAWGraphs and one in Tableau Cloud.

## Selected for the project PDF

| Test | Question | Chart | Tool |
| --- | --- | --- | --- |
| 4 | Q1 · When does tourism peak in Italy? | [Monthly arrivals and nights](../../visualisations/matplotlib/italy_monthly_tourism_2020_2025.png) | Matplotlib |
| 5 | Q2 and Q3 · Which regions have the highest summer shares for each measure? | [Regional heatmaps](../../visualisations/matplotlib/regional_summer_concentration_2020_2025.png) | Matplotlib |
| 11 | Q3 · How do the two summer shares compare? | [Arrivals versus overnight stays](../../visualisations/tableau/summer_concentration_arrivals_vs_nights.png) | Tableau Cloud |
| 6 | Q4 · When do domestic and foreign nights peak? | [Guest residence profiles](../../visualisations/matplotlib/overnight_stays_by_residence_2022_2025.png) | Matplotlib |
| 8 | How much of July–June tourism falls in winter? | [Regional winter shares](../../visualisations/matplotlib/regional_winter_share_2024_25.png) | Matplotlib |
| 10 | When do the three regions peak? | [Three calendars](../../visualisations/matplotlib/three_tourism_calendars_2024.png) | Matplotlib |

The [accessibility report](../exercise_11_accessibility_report.md) covers all eight charts. The six main figures correspond to review pages 1, 2, 4, 3, 6 and 8 in project order. Pages 5 and 7 are supplementary. Use its [print versions](../../visualisations/checked/) and [export list](../11-checks/exports.json) when preparing the PDF. The links above preserve the original Matplotlib experiments.

## Supplementary figures

The [video](../09-alternative-output/README.md) uses tests 4, 5, 7, 8, 9 and 10. The two figures below provide additional evidence for the video and remain outside the main PDF.

| Test | Chart | Comparison |
| --- | --- | --- |
| 7 | [Five complete winters](../../visualisations/matplotlib/italy_winter_nights_and_shares.png) | National winter counts and shares of July–June nights |
| 9 | [Monthly variation](../../visualisations/matplotlib/regional_overnight_cv.png) | Relative variation in monthly nights across six calendar years |

## Earlier experiments

The [paper sketch](../../visualisations/paper%20sketch.jpeg) compares two summer shares within each region. I retained all three RAWGraphs exports as evidence of the original tests.

| Test | Chart | Decision |
| --- | --- | --- |
| 1 | [Regional small multiples](../../visualisations/rawgraphs/regional_summer_concentration.jpg) | Kept for exploring changes in arrival rankings. |
| 2 | [Monthly arrivals](../../visualisations/rawgraphs/Monthly%20Tourist%20Arrivals%20in%20Italy%20%282020%E2%80%932025%29.jpg) | Dropped because test 4 also shows overnight stays. |
| 3 | [Original scatterplot](../../visualisations/rawgraphs/summer_arrivals_vs_nights_scatterplot.jpg) | Initially kept, then replaced by test 11 for its additional shape key. |

## Data and credits

[Notebook 05](../../notebooks/05_visualizations.ipynb) draws the seven Matplotlib figures using the [prepared tables](../../data/processed/README.md) and [cleaned regional nights](../../data/cleaned/v1/regional_nights.csv). The [residence CSV](residence_nights.csv) contains the indices for test 6 and remains available for an optional Datawrapper import.

Tests 1–5 and 11 use ISTAT arrivals (17 December 2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Tests 3–11 use Eurostat nights ([TOUR_OCC_NIN2M](https://doi.org/10.2908/TOUR_OCC_NIN2M), 16 December 2026). Charts and calculations by Maira Usman with [AI assistance](../../ai/README.md). Eurostat bears no responsibility for these calculations or their interpretation. See the [source register](../../report/sources-and-licences.md).
