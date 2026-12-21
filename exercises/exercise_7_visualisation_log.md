# Exercise 7 – Visualisation Tools and Experiments

I tested six charts in two tools and made the final selection myself. I kept five and dropped the RAWGraphs arrivals-only chart because the Matplotlib version also shows overnight stays. I used AI to help with the Matplotlib code, checks and documentation.

I will select charts for the final report according to how directly they answer the research questions.

## Initial paper sketch for Q1

**Decision — Kept as the initial design.**

In my [2024 regional comparison sketch](../visualisations/paper%20sketch.jpeg), I drew two horizontal bars per region on the same percentage scale. Placing the June–August shares of arrivals and overnight stays side by side makes it easy to see how far apart they are within a region. The sketch illustrates the layout. I use the [regional data](../data/processed/regional_summer.csv) for the exact values.

## Log of chart tests

| Test | Date | Tool and version | Chart and data | Result | Decision and reason |
| --- | --- | --- | --- | --- | --- |
| 1 | 21 Dec 2026 | RAWGraphs 2.1 | Yearly horizontal bars of summer arrival shares across 21 regions · [regional_summer.csv](../data/processed/regional_summer.csv) | [Small multiples](../visualisations/rawgraphs/regional_summer_concentration.jpg) | **Kept** — The common scale makes regional differences easy to compare within each year. |
| 2 | 21 Dec 2026 | RAWGraphs 2.1 | Monthly arrivals in Italy, 2020–2025 · [national_monthly.csv](../data/processed/national_monthly.csv) | [Line chart](../visualisations/rawgraphs/Monthly%20Tourist%20Arrivals%20in%20Italy%20%282020%E2%80%932025%29.jpg) | **Dropped** — The Matplotlib chart shows the same trend more clearly and includes overnight stays. |
| 3 | 21 Dec 2026 | RAWGraphs 2.1 | Summer shares of arrivals and nights by region and year · [regional_summer.csv](../data/processed/regional_summer.csv) | [Scatterplot](../visualisations/rawgraphs/summer_arrivals_vs_nights_scatterplot.jpg) | **Kept** — The upward pattern shows how the two summer shares vary together. |
| 4 | 21 Dec 2026 | Matplotlib 3.11.2 | Monthly arrivals and nights in Italy, 2020–2025 · [national_monthly.csv](../data/processed/national_monthly.csv) | [Paired time series](../visualisations/matplotlib/italy_monthly_tourism_2020_2025.png) | **Kept** — The two panels show the recurring summer peaks and the recovery after the 2020 downturn. |
| 5 | 21 Dec 2026 | Matplotlib 3.11.2 | Summer shares of arrivals and nights across 21 regions and six years · [regional_summer.csv](../data/processed/regional_summer.csv) | [Regional heatmaps](../visualisations/matplotlib/regional_summer_concentration_2020_2025.png) | **Kept** — Matching scales and row order let me compare arrivals with nights for each region and year, directly addressing Q1. |
| 6 | 21 Dec 2026 | Matplotlib 3.11.2 | Mean monthly overnight indices by residence, 2022–2025 · [residence_indices_2022_2025.csv](../data/processed/residence_indices_2022_2025.csv) | [Domestic and foreign profiles](../visualisations/matplotlib/overnight_stays_by_residence_2022_2025.png) | **Kept** — The two lines reveal differences in peak timing that the national totals hide. |

## Experiment 1 – RAWGraphs

### Summer concentration of tourist arrivals across Italian regions (2020–2025)

**Research question**

How has the summer concentration of tourist arrivals changed across Italian regions between 2020 and 2025?

**Reason for keeping**

I plotted `arrivals_summer_pct` by `region`, with one panel per `year`, to compare the share of annual arrivals recorded in June, July and August. The six panels use a common scale, and the horizontal bars leave room for all 21 regional labels.

**Observations**

Calabria had the highest summer share in every year, although its share fell from 66.0% in 2020 to 58.3% in 2025. Other regions changed rank. For example, Puglia had a higher summer share than Abruzzo in 2020, but Abruzzo was ahead in 2021.

**Limitations**

The six panels need enough space for the labels to remain readable. The regions stay in the same order across panels, so I can follow one region over time, but I need to compare bar lengths to see how its rank changed.

## Experiment 2 – RAWGraphs

### Monthly Tourist Arrivals in Italy (2020–2025)

**Research question**

How did monthly tourist arrivals in Italy change from January 2020 to December 2025?

**Reason for dropping**

I plotted `arrivals` against `period`. The line showed the summer peaks, but it repeated the arrivals panel in Experiment 4. I kept the JPEG in the repository as evidence of this test.

**Observations**

Arrivals fell sharply in spring 2020 during COVID-19. They peaked in July or August every year, and the summer peaks generally grew over the period.

**Limitations**

The national total hides regional differences. [ISTAT expanded accommodation coverage in January 2025](04-cleaning-report.md#4-limits-of-my-data), so the chart alone cannot tell me how much of the increase in 2025 came from changes in tourism activity.

## Experiment 3 – RAWGraphs

### Relationship Between Summer Concentration of Tourist Arrivals and Overnight Stays Across Italian Regions (2020–2025)

**Research question**

Do regions with a high summer share of arrivals also record a high summer share of overnight stays?

**Reason for keeping**

I kept the scatterplot because it clearly shows a positive relationship. Regions with a higher summer share of arrivals generally also had a higher summer share of overnight stays.

**Observations**

Each point represents one region in one year. The horizontal axis shows `arrivals_summer_pct`, the vertical axis shows `nights_summer_pct`, and colour identifies the year. Comparing the two percentages in the underlying table, I found that **overnight stays were more concentrated in summer than arrivals in 123 of the 126 region-year observations**.

**Limitations**

Some points overlap, and the colours identify years rather than regions. This makes it difficult to follow an individual region over time.

## Experiment 4 – Matplotlib

### Monthly tourism trends in Italy

I plotted monthly arrivals and overnight stays in two panels with the same time axis. Overnight stays peaked in August every year, while arrivals peaked in July in 2022 and 2023. This difference is why I kept the paired chart over the arrivals-only version in Experiment 2. The vertical scales differ, so I compare the timing of the peaks across panels.

## Experiment 5 – Matplotlib

### Regional summer concentration

I used the same percentage scale for both heatmaps. Following a row across six years shows whether a region consistently depends on summer. For example, summer accounted for more than 70% of nights in Calabria every year. I also kept the RAWGraphs bars from Experiment 1 because bar lengths make it easier to compare regions with similar arrival shares within a single year.

## Experiment 6 – Matplotlib

### Domestic versus foreign seasonality

I compared `DOM_nights_index` and `FOR_nights_index` by calendar month. Each point averages the four annual indices from 2022 to 2025. Foreign nights peaked in July and domestic nights in August. The lines show how busy a month was relative to each group’s own average. They cannot tell me which group spent more nights in Italy.

## Tools and sources

- **Matplotlib.** [Notebook 05](../notebooks/05_visualizations.ipynb) produces all three PNGs locally. Its execution dates and the export records agree. The project environment and all three PNGs identify Matplotlib 3.11.2.
- **RAWGraphs.** I used version 2.1 of the [web application](https://app.rawgraphs.io/). The application page identifies the release as 2.1.0. The [official site](https://www.rawgraphs.io/) describes free browser-based processing and raster and vector exports. The three JPEGs are saved in the repository, including the dropped experiment.
- **Data.** The [chart inputs](../data/processed/README.md) come from ISTAT regional arrivals and Eurostat regional overnight stays. See the [sources and reuse terms](../report/sources-and-licences.md).

Mauri, M., Elli, T., Caviglia, G., Uboldi, G., & Azzi, M. (2017). [RAWGraphs: A Visualisation Platform to Create Open Outputs](https://doi.org/10.1145/3125571.3125585). In *Proceedings of the 12th Biannual Conference on Italian SIGCHI Chapter* (pp. 28:1–28:5). ACM.
