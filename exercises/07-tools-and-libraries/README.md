# Exercise 7 · Visualisation tools

[Notebook 05](../../notebooks/05_visualizations.ipynb) draws three figures from the [prepared tables](../../data/processed/README.md). The [Matplotlib PNGs](../../visualisations/matplotlib/) are stored with the project figures.

| Question | Matplotlib figure |
| --- | --- |
| Do arrivals and nights peak together? | [Monthly tourism in Italy](../../visualisations/matplotlib/italy_monthly_tourism_2020_2025.png) |
| Where is summer concentration highest? | [Regional summer shares](../../visualisations/matplotlib/regional_summer_concentration_2020_2025.png) |
| When do domestic and foreign nights peak? | [Seasonality by residence](../../visualisations/matplotlib/overnight_stays_by_residence_2022_2025.png) |

The [Exercise 7 log](../exercise_7_visualisation_log.md) records all six tests. I kept the three Matplotlib charts, the RAWGraphs regional bars and the scatterplot. The [RAWGraphs folder](../../visualisations/rawgraphs/) also contains the arrivals-only line chart that I dropped.

The [residence CSV](residence_nights.csv) contains the same indices as the third figure. It is an optional input for Datawrapper. The two tools tested for this exercise were Matplotlib and RAWGraphs.

## Sources

The first two figures use ISTAT monthly arrivals (17 December 2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)) and Eurostat regional nights ([TOUR_OCC_NIN2M](https://doi.org/10.2908/TOUR_OCC_NIN2M), 16 December 2026). The third uses Eurostat nights only. Maira Usman’s charts show regional counts summed for Italy, summer shares and mean monthly indices. Eurostat bears no responsibility for these calculations or their interpretation. See the [source register](../../report/sources-and-licences.md).
