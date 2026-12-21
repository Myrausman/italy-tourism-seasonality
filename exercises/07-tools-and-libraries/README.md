# Exercise 7 · Visualisation tools

[Notebook 05](../../notebooks/05_visualizations.ipynb) draws three figures from the [prepared tables](../../data/processed/README.md). The [Matplotlib PNGs](../../visualisations/matplotlib/) are stored with the project figures.

| Question | Matplotlib figure |
| --- | --- |
| Do arrivals and nights peak together? | [Monthly tourism in Italy](../../visualisations/matplotlib/italy_monthly_tourism_2020_2025.png) |
| Where is summer concentration highest? | [Regional summer shares](../../visualisations/matplotlib/regional_summer_concentration_2020_2025.png) |
| When do domestic and foreign nights peak? | [Seasonality by residence](../../visualisations/matplotlib/overnight_stays_by_residence_2022_2025.png) |

The [RAWGraphs charts](../../visualisations/rawgraphs/) show regional summer shares and national monthly arrivals. The [visualisation log](../exercise_7_visualisation_log.md) records the data and chart choices for each tool.

For a manual comparison in Datawrapper, import [residence_nights.csv](residence_nights.csv) as a line chart. Use January through December in order, plot Domestic and Foreign, and mark 1 as the average month. The CSV contains the same indices as the third figure.

## Sources

The first two figures use ISTAT monthly arrivals (17 December 2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)) and Eurostat regional nights ([TOUR_OCC_NIN2M](https://doi.org/10.2908/TOUR_OCC_NIN2M), 16 December 2026). The third uses Eurostat nights only. Maira Usman’s charts show regional counts summed for Italy, summer shares and mean monthly indices. Eurostat bears no responsibility for these calculations or their interpretation. See the [source register](../../report/sources-and-licences.md).
