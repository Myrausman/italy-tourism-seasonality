# How my research questions changed

Exercise 8 | Beyond Summer | Data Visualization 2026/27

## My question before charting

Which Italian regions show the highest concentration of tourism during the summer months (June–August)? I initially planned to measure the share of annual nights.

## The changes

The first three charts helped me compare regions and measures. The fourth led me to a secondary question about guest residence.

The residence comparison uses average monthly seasonality indices for 2022–2025, rather than separate regional comparisons.

| Chart I made | What I saw | Question before | Question after | What I did next |
| --- | --- | --- | --- | --- |
| [Regional summer concentration heatmap (Matplotlib)](../visualisations/matplotlib/regional_summer_concentration_2020_2025.png) | Calabria had the highest summer shares of both arrivals and overnight stays in all six years. Shares varied considerably across regions. | Which regions have the highest summer share of overnight stays? | Do the same regions show high summer concentration for both arrivals and overnight stays? | I compared both measures across all 21 regions and six years. |
| [Regional summer concentration small multiples (RAWGraphs)](../visualisations/rawgraphs/regional_summer_concentration.jpg) | The yearly bar charts made it easier to compare regional rankings and see how the gaps changed over time. | Which regions have the highest summer concentration? | Are the regional rankings consistent from year to year? | I compared regional arrival shares across 2020–2025. |
| [Summer arrivals versus overnight stays scatterplot (RAWGraphs)](../visualisations/rawgraphs/summer_arrivals_vs_nights_scatterplot.jpg) | Across the 126 region-year comparisons (21 regions over six years), the summer share of overnight stays was higher than the summer share of arrivals in 123 cases. | Do arrivals and overnight stays show similar summer concentration? | How often is the summer share of overnight stays higher than the share of arrivals? | I checked the underlying percentages for all 126 observations. |
| [Domestic versus foreign monthly seasonality (Matplotlib)](../visualisations/matplotlib/overnight_stays_by_residence_2022_2025.png) | Domestic overnight stays peaked sharply in August, while foreign overnight stays peaked in July and remained relatively high in September. | Do domestic and foreign tourists follow the same seasonal pattern? | How does seasonality differ according to guest residence? | I compared the two groups’ monthly seasonality indices for overnight stays over 2022–2025. |

## Reflection

The [monthly trends](../visualisations/matplotlib/italy_monthly_tourism_2020_2025.png) also showed that tourism in Italy follows a recurring seasonal pattern, with peaks generally occurring in July or August. This helped establish the wider national context before comparing summer concentration across individual regions. Both arrivals and overnight stays recovered after the sharp downturn in 2020.

The regional heatmaps and yearly bar charts showed how much summer concentration varied across Italy. Calabria had the highest summer share of both arrivals and overnight stays in every year. Yet the two measures tell different stories even within Calabria. In 2024, June to August accounted for 59.43% of arrivals and 72.33% of overnight stays.

The scatterplot made me look beyond the regional rankings. When I checked the [underlying percentages](../data/processed/regional_summer.csv), the summer share of overnight stays was higher than the share of arrivals in 123 of the 126 region-year observations. Measuring seasonality through nights generally gives summer more weight.

## My final primary research question

**Which Italian regions have the highest summer concentration of tourism, and how do the results differ between guest arrivals and overnight stays?**

## Four questions guiding my analysis

1. When is tourism in Italy busiest, and how has it changed between 2020 and 2025?
2. Which Italian regions have the highest summer concentration of tourism?
3. How do summer concentration patterns differ between guest arrivals and overnight stays?
4. Do domestic and foreign tourists follow different seasonal patterns in Italy?

The first question establishes the national context. The second and third address my primary research question by identifying regional differences and comparing arrivals with overnight stays. The fourth provides a secondary perspective by examining differences between domestic and foreign overnight stays. The [2022–2025 national monthly profiles](../data/processed/residence_indices_2022_2025.csv) show that domestic overnight stays peaked in August, while foreign overnight stays peaked in July and remained relatively high in September.

[Chart experiments and decisions](exercise_7_visualisation_log.md)

**AI usage** — Present phase, Allowed. [Critical feedback](https://chatgpt.com/s/t_6b2ad3aa708881918d5a64a263cbb646) on the student's Exercise 8 draft. Numerical results and linked charts were not independently verified.
