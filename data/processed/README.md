# Chart inputs for Exercises 7 and 9

[Notebook 04](../../notebooks/04_indicators_and_analysis.ipynb) calculates the indicators from the [Exercise 6 merge](../merged/regional_arrivals_nights.csv). Section 6 exports three Exercise 7 tables at their natural levels of detail. [Notebook 05](../../notebooks/05_visualizations.ipynb) handles display units, labels, layout and figure exports. Run Notebook 04 before Notebook 05 to refresh the figures after changing the data or definitions.

| Visual question | Notebook 04 result | File and unit of observation |
| --- | --- | --- |
| Do arrivals and nights peak together? | §2, `monthly` and `extremes` | [National trends](national_monthly.csv) · 72 months, January 2020 through December 2025 |
| How much activity falls in summer? | §3, `summer`, `order` and `short_names` | [Regional heatmap](regional_summer.csv) · 21 regions × 6 calendar years |
| When do domestic and foreign visitors travel? | §5.1, `typical` | [Datawrapper profiles](residence_indices_2022_2025.csv) · 12 calendar months averaged over 2022–2025 |

## Reading the files

- **National trends.** `period` is the first day of the reporting month. `arrivals` and `nights` are integer counts summed across the 21 regions using only `TOTAL`. The two `_peak` flags identify the annual maxima. The published Eurostat national series checks the sums of nights.
- **Regional heatmap.** `geo` and `year` identify a row. Use `region` for display. Both `arrivals_summer_pct` and `nights_summer_pct` express June–August activity as a percentage of the corresponding annual total. Values are already on a 0–100 scale. Preserve the region order, descending by mean summer share of nights in 2022–2025. Pivot by year without summing percentages.
- **Datawrapper profiles.** Keep `month` in calendar order. Select `DOM_nights_index` and `FOR_nights_index` for overnight stays, or `DOM_arrivals_index` and `FOR_arrivals_index` for check-ins. Each series compares a month with the same group's mean month in that year, then averages the four annual indices equally. A value of 1 represents an average month. These indices measure timing. They cannot establish which group contributes more nights.

## Scope of the export

Annual totals serve as denominators in Notebook 04. The regional monthly indices, CVs and coverage sensitivity results support the analysis in Section 4. The residence shares in Section 5 answer a different question about the composition of demand. Section 4.4 also reports winter nights and shares as supplementary analysis. The original Exercise 7 figures use the first three tables. Exercise 9 also uses the winter and CV exports below.

The two recent-period comparisons in [the data trail](../../docs/data-trail.md#including-2025) explain the 2025 coverage limitation. The residence profiles include 2025 and exclude the first two pandemic years. See the [source credits](../README.md#chart-credits-for-the-report) when adapting these tables.

## Beyond Summer · Exercise 9

[Notebook 04 §6.1](../../notebooks/04_indicators_and_analysis.ipynb) exports two more tables for [Notebook 05 §§4–6](../../notebooks/05_visualizations.ipynb).

- [Winter nights](winter_nights.csv) covers five winters for Italy and each of the 21 regions. Each row gives the July–June total, December–February total and winter percentage. The [2024/25 ranking](../../visualisations/matplotlib/regional_winter_share_2024_25.png) uses the national row as a reference line. Do not sum it with the regions.
- [Annual CV](annual_nights_cv.csv) covers six calendar years for each region. Divide the population standard deviation of monthly overnight counts by their mean. A lower value indicates less monthly variation. The measure is unitless.

Run `python3 scripts/check_seasons.py` from the repository root to verify all 110 winter and 126 CV records against archived Eurostat totals. The [calendar comparison](../../visualisations/matplotlib/three_tourism_calendars_2024.png) uses cleaned regional monthly nights for 2024, indexed to each region’s own mean.
