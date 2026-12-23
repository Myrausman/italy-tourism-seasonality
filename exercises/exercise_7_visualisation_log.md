# Exercise 7 – Visualisation Tools and Experiments

I tested 11 charts using RAWGraphs, Matplotlib and Tableau Cloud. The first six tests appear in the initial log. I later added four seasonal charts and a Tableau scatterplot. Exercise 11 checks all eight figures retained for the project and video. The original paper sketch and all test exports are still available.

## Final chart selection

**Six figures for the project PDF.** The national time series (4), regional heatmaps (5), Tableau scatterplot (11) and guest residence profiles (6) answer the [four revised questions](08-research-questions.md). I kept both summer comparisons because the heatmaps identify regions and the scatterplot shows the relationship across all 126 observations. The regional winter ranking (8) and three tourism calendars (10) close the discussion by showing how seasons differ across regions. The revised Tableau labels pass the checks in [Exercise 11](exercise_11_accessibility_report.md).

**For the [Exercise 9 video](09-alternative-output/README.md)**, I reused the national series and regional heatmaps, then added four charts (7–10) to examine winter and monthly variation.

**Two supplementary figures.** I kept the national winter trend (7) for pandemic context. The regional ranking answers the geographical question more directly. The coefficient of variation heatmap (9) compares six years, while the calendars show when peaks occurred in 2024. The [figure index](07-tools-and-libraries/README.md) connects these tests to the eight review pages.

**Three earlier experiments.** I retained the RAWGraphs bars (1) for exploration, dropped the arrivals-only chart (2) and replaced the colour-only scatterplot (3) with Tableau. All three original exports remain available.

## Initial paper sketch for the regional comparison

The sketch addressed my original question about summer concentration. After Exercise 8, the regional comparison became Q2 and Q3.

In my [2024 regional comparison sketch](../visualisations/paper%20sketch.jpeg), I drew two horizontal bars per region on the same percentage scale. Placing the June–August shares of arrivals and overnight stays side by side makes it easy to see how far apart they are within a region. The sketch illustrates the layout. I use the [regional data](../data/processed/regional_summer.csv) for the exact values.

## Log of chart tests

On 21 December I kept five of the first six tests. The decisions below show how I used them after the later comparisons. Dates for tests 7–11 refer to the local exports.

| Test | Date | Tool and version | Chart and data | Result | Decision and reason |
| --- | --- | --- | --- | --- | --- |
| 1 | 21 Dec 2026 | RAWGraphs 2.1 | Yearly horizontal bars of summer arrival shares across 21 regions · [regional_summer.csv](../data/processed/regional_summer.csv) | [Small multiples](../visualisations/rawgraphs/regional_summer_concentration.jpg) | **Kept for exploration.** The bars help compare close arrival shares. I chose test 5 for the PDF because it includes nights too. |
| 2 | 21 Dec 2026 | RAWGraphs 2.1 | Monthly arrivals in Italy, 2020–2025 · [national_monthly.csv](../data/processed/national_monthly.csv) | [Line chart](../visualisations/rawgraphs/Monthly%20Tourist%20Arrivals%20in%20Italy%20%282020%E2%80%932025%29.jpg) | **Dropped** — The Matplotlib chart shows the same trend more clearly and includes overnight stays. |
| 3 | 21 Dec 2026 | RAWGraphs 2.1 | Summer shares of arrivals and nights by region and year · [regional_summer.csv](../data/processed/regional_summer.csv) | [Scatterplot](../visualisations/rawgraphs/summer_arrivals_vs_nights_scatterplot.jpg) | **Replaced in the PDF by test 11.** I initially kept this plot for the upward trend. Overlapping points made the colour-only year key difficult to use. |
| 4 | 21 Dec 2026 | Matplotlib 3.11.2 | Monthly arrivals and nights in Italy, 2020–2025 · [national_monthly.csv](../data/processed/national_monthly.csv) | [Paired time series](../visualisations/matplotlib/italy_monthly_tourism_2020_2025.png) | **Kept for Q1 and the video.** The two panels show the recurring summer peaks and the recovery after the 2020 downturn. |
| 5 | 21 Dec 2026 | Matplotlib 3.11.2 | Summer shares of arrivals and nights across 21 regions and six years · [regional_summer.csv](../data/processed/regional_summer.csv) | [Regional heatmaps](../visualisations/matplotlib/regional_summer_concentration_2020_2025.png) | **Kept for Q2, Q3 and the video.** Matching scales and row order let me compare arrivals with nights for each region and year. |
| 6 | 21 Dec 2026 | Matplotlib 3.11.2 | Mean monthly overnight indices by residence, 2022–2025 · [residence_indices_2022_2025.csv](../data/processed/residence_indices_2022_2025.csv) | [Domestic and foreign profiles](../visualisations/matplotlib/overnight_stays_by_residence_2022_2025.png) | **Kept for Q4.** The two lines reveal differences in peak timing that the national totals hide. |
| 7 | 22 Dec 2026 | Matplotlib 3.11.2 | National overnight counts and winter shares for five December–February periods · [winter data](../data/processed/winter_nights.csv) | [Five winters](../visualisations/matplotlib/italy_winter_nights_and_shares.png) | **Supplementary and used in Exercise 9.** Separate scales show how the counts and the share of July–June nights changed after the pandemic winter. |
| 8 | 23 Dec 2026 | Matplotlib 3.11.2 | Ranked 2024/25 shares for all 21 regions · [winter data](../data/processed/winter_nights.csv) | [Regional winter shares](../visualisations/matplotlib/regional_winter_share_2024_25.png) | **Kept for the PDF and Exercise 9.** The national reference line puts Valle d’Aosta’s 33.39% and Sardegna’s 2.47% in context. |
| 9 | 22 Dec 2026 | Matplotlib 3.11.2 | Monthly variation in overnight stays by region and year · [annual CVs](../data/processed/annual_nights_cv.csv) | [Regional CV heatmap](../visualisations/matplotlib/regional_overnight_cv.png) | **Supplementary and used in Exercise 9.** The outlined minima identify the most even spread each year, independently of total volume. |
| 10 | 22 Dec 2026 | Matplotlib 3.11.2 | Indexed monthly nights in three regions in 2024 · [regional nights](../data/cleaned/v1/regional_nights.csv) | [Three calendars](../visualisations/matplotlib/three_tourism_calendars_2024.png) | **Kept for the PDF and Exercise 9.** Indexing each region to its own monthly mean reveals Calabria’s summer peak, Valle d’Aosta’s two busy seasons and Lazio’s more even profile. |
| 11 | 23 Dec 2026 | Tableau Cloud | Summer shares of arrivals and nights for 126 region-years · [regional data](../data/processed/regional_summer.csv) | [Tableau scatterplot](../visualisations/tableau/summer_concentration_arrivals_vs_nights.png) | **Selected for Q3 in the PDF.** Shape and colour both identify year. [Exercise 11](exercise_11_accessibility_report.md) records the improved contrast of the axis labels. |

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

**Reason for replacing this version**

I later chose the Tableau version in test 11 for the PDF because its six marker shapes help distinguish years. I kept the original RAWGraphs result in this log because it clearly shows a positive relationship. Regions with a higher summer share of arrivals generally also had a higher summer share of overnight stays.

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

## Experiment 7 – Matplotlib

### Five complete winters in Italy

How much of the rise in winter nights reflects an increase in winter’s share of tourism? I plotted the number of December–February nights alongside their percentage of all overnight stays from July through June. The reporting year keeps the three winter months together.

Winter nights rose from 11.49 million in 2020/21 to 64.86 million in 2024/25. The corresponding shares were 5.42% and 13.15%. COVID-19 restrictions affected the first winter. Starting the comparison in 2022/23 gives a much smaller change in share, from 12.41% to 13.15%. I kept both panels so viewers can see how much the starting year matters.

## Experiment 8 – Matplotlib

### Regional winter shares in 2024/25

The national trend left open a regional question. Where did winter account for the largest share of overnight stays? I sorted the 21 regions by winter share and marked Italy’s 13.15% with a dashed line. Each bar uses the region’s own July–June total.

Seven regions exceeded the national share. Valle d’Aosta led at 33.39%, followed by Trento at 29.15% and Bolzano/Bozen at 25.14%. Sardegna recorded 2.47%. I kept the ranking because the national figure alone hides this range. The measure cannot tell us why people travelled. January and February 2025 also follow ISTAT’s coverage expansion, whose effect on Eurostat nights is uncertain.

## Experiment 9 – Matplotlib

### Monthly variation in overnight stays

Does a smaller summer share mean a more even spread across the year? For each region and calendar year I divided the population standard deviation of the twelve monthly counts by their mean. The heatmap outlines the lowest coefficient of variation (CV) in each year.

Piemonte had the lowest CV in 2020. Lazio had the lowest in every year from 2021 to 2025. I kept the heatmap because the six columns show whether the same region leads over time. A low CV indicates less variation around a region’s own mean. It gives no measure of total visitor volume.

## Experiment 10 – Matplotlib

### Three regional calendars in 2024

The CV shows how much monthly counts vary. Which months account for that variation? I compared each month with the region’s own monthly mean in 2024, the last full calendar year before the coverage change. A bar at 1 represents an average month.

Calabria reached 3.86 times its mean in August. Valle d’Aosta reached 2.29 times its mean in August and 1.50 times its mean in February. Lazio peaked at 1.32 times its mean in July. I used these three examples to close the video because they show a sharp summer peak, a second busy season in winter and a more even calendar.

## Experiment 11 – Tableau Cloud

### Comparing summer arrivals and overnight stays

I revisited experiment 3 with the same 126 observations. Each point represents a region and year. The horizontal axis shows the summer share of arrivals and the vertical axis shows the summer share of overnight stays. I used a distinct marker shape for each year as well as colour.

I checked the unrounded percentages to count the exceptions. The share of nights exceeded the share of arrivals in 123 cases. The exceptions were Valle d’Aosta in 2020 and 2024 and Lazio in 2025.

I selected Tableau for Q3 because the shapes give readers another way to identify years. Some points still overlap. The [accessible table](11-checks/regional-shares.md) lets readers look up each pair without hovering. The [previous version](../visualisations/tableau/history/unequal-axis-ranges.png) used 25–70% for arrivals and 25–85% for nights. I chose 25–80% on both axes because the same distance now represents the same percentage-point change. All 126 points fit. The darker 2024 asterisk passes the contrast check. All 24 tick labels now pass the contrast check. The [original export](../visualisations/tableau/history/original.png) preserves the earlier colours.

## Tools and sources

- **Matplotlib.** [Notebook 05](../notebooks/05_visualizations.ipynb) produces seven PNGs locally. All seven PNGs identify Matplotlib 3.11.2 in their metadata.
- **RAWGraphs.** I used version 2.1 of the [web application](https://app.rawgraphs.io/). The application page identifies the release as 2.1.0. The [official site](https://www.rawgraphs.io/) describes free browser-based processing and raster and vector exports. The three JPEGs are saved in the repository, including the dropped experiment.
- **Tableau Cloud.** The PNG preserves both year keys. The [regional table](11-checks/regional-shares.md) supplies values for readers without interactive tooltips.
- **Data.** The [chart inputs](../data/processed/README.md) come from ISTAT regional arrivals and Eurostat regional overnight stays. See the [sources and reuse terms](../report/sources-and-licences.md).

Mauri, M., Elli, T., Caviglia, G., Uboldi, G., & Azzi, M. (2017). [RAWGraphs: A Visualisation Platform to Create Open Outputs](https://doi.org/10.1145/3125571.3125585). In *Proceedings of the 12th Biannual Conference on Italian SIGCHI Chapter* (pp. 28:1–28:5). ACM.

## AI usage

[Conversation C6](https://chatgpt.com/s/cx_6b295ce638208191ac66e85ffad8b81f) covers the original experiments. [Conversation C8](https://chatgpt.com/s/cx_6b2bc82ee8408191bee3f3fd16520cda) covers the seasonal figures, accessibility checks and advice on updating this log. Codex helped with Matplotlib code, calculations and drafting. The [AI usage log](../ai/README.md) records the checks that still need my review.
