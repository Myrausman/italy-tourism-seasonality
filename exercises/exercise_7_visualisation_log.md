# Exercise 7 – Visualisation Tools and Experiments

## Initial paper sketch for Q1

**Decision — Kept as the initial design.**

In my [2024 regional comparison sketch](../visualisations/paper%20sketch.jpeg), I drew two horizontal bars per region on the same percentage scale. Placing the June–August shares of arrivals and overnight stays side by side makes it easy to see how far apart they are within a region. The sketch illustrates the layout. I use the [regional data](../data/processed/regional_summer.csv) for the exact values.

## Experiment 1 – RAWGraphs

### Summer concentration of tourist arrivals across Italian regions (2020–2025)

**Research question**

How has the summer concentration of tourist arrivals changed across Italian regions between 2020 and 2025?

| Detail | Experiment |
| --- | --- |
| Date | 21 December 2026 |
| Tool | RAWGraphs (web application) |
| Chart type | Small multiples of horizontal bar charts |
| Dataset | [regional_summer.csv](../data/processed/regional_summer.csv) |
| Variables | `region`, `year`, `arrivals_summer_pct` |
| Result | [Regional summer concentration (JPG)](../visualisations/rawgraphs/regional_summer_concentration.jpg) |
| Decision | **Kept** |

**Reason for keeping**

I used one panel per year to compare the share of annual arrivals recorded in June, July and August. The six panels use a common scale, and the horizontal bars leave room for all 21 regional labels.

**Observations**

Calabria had the highest summer share in every year, although its share fell from 66.0% in 2020 to 58.3% in 2025. Other regions changed rank. For example, Puglia had a higher summer share than Abruzzo in 2020, but Abruzzo was ahead in 2021.

**Limitations**

The six panels need enough space for the labels to remain readable. The regions stay in the same order across panels, so I can follow one region over time, but I need to compare bar lengths to see how its rank changed.

## Experiment 2 – RAWGraphs

### Monthly Tourist Arrivals in Italy (2020–2025)

**Research question**

How did monthly tourist arrivals in Italy change from January 2020 to December 2025?

| Detail | Experiment |
| --- | --- |
| Date | 21 December 2026 |
| Tool | RAWGraphs (web application) |
| Chart type | Time series line chart |
| Dataset | [national_monthly.csv](../data/processed/national_monthly.csv) |
| Variables | `period` on the horizontal axis and `arrivals` on the vertical axis |
| Result | [Monthly Tourist Arrivals in Italy (JPG)](../visualisations/rawgraphs/Monthly%20Tourist%20Arrivals%20in%20Italy%20%282020%E2%80%932025%29.jpg) |
| Decision | **Kept** |

**Reason for keeping**

I kept the line chart because it shows both the recurring summer peaks and the recovery in arrivals after 2020 in a single view.

**Observations**

Arrivals fell sharply in spring 2020 during COVID-19. They peaked in July or August every year, and the summer peaks generally grew over the period.

**Limitations**

The national total hides regional differences. [ISTAT expanded accommodation coverage in January 2025](04-cleaning-report.md#4-limits-of-my-data), so the chart alone cannot tell me how much of the increase in 2025 came from changes in tourism activity.

## Experiment 3 – RAWGraphs

### Relationship Between Summer Concentration of Tourist Arrivals and Overnight Stays Across Italian Regions (2020–2025)

**Research question**

Do regions with a high summer share of arrivals also record a high summer share of overnight stays?

| Detail | Experiment |
| --- | --- |
| Date | 21 December 2026 |
| Tool | RAWGraphs (web application) |
| Chart type | Scatter plot |
| Dataset | [regional_summer.csv](../data/processed/regional_summer.csv) |
| Horizontal axis (`arrivals_summer_pct`) | Percentage of annual arrivals occurring in June, July and August |
| Vertical axis (`nights_summer_pct`) | Percentage of annual overnight stays occurring in June, July and August |
| Legend | Colour represents the year (2020–2025) |
| Result | [Summer arrivals versus overnight stays (JPG)](../visualisations/rawgraphs/summer_arrivals_vs_nights_scatterplot.jpg) |
| Decision | **Kept** |

**Reason for keeping**

I kept the scatterplot because it clearly shows a positive relationship. Regions with a higher summer share of arrivals generally also had a higher summer share of overnight stays.

**Observations**

Each point represents one region in one year. Comparing the two percentages in the underlying table, I found that **overnight stays were more concentrated in summer than arrivals in 123 of the 126 region-year observations**.

**Limitations**

Some points overlap, and the colours identify years rather than regions. This makes it difficult to follow an individual region over time.

## Comparison with Matplotlib

The [Matplotlib heatmap](../visualisations/matplotlib/regional_summer_concentration_2020_2025.png) makes it easy to follow a region across years. The RAWGraphs bars make it easier to compare regions within one year. I use the arrivals panel of the heatmap for this comparison.

The RAWGraphs line chart focuses on arrivals. The [Matplotlib time series](../visualisations/matplotlib/italy_monthly_tourism_2020_2025.png) also shows overnight stays, so I can check whether the two measures peak in the same month.

[Notebook 05](../notebooks/05_visualizations.ipynb) also includes [overnight stays by residence](../visualisations/matplotlib/overnight_stays_by_residence_2022_2025.png). The [residence CSV](07-tools-and-libraries/residence_nights.csv) is available for a manual Datawrapper comparison.

[Sources and reuse terms](../report/sources-and-licences.md)
