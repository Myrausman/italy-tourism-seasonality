# Exercise 8 · How my research questions changed

## Before making the charts

Which Italian regions have the highest summer concentration of tourism, and how do the results differ between guest arrivals and overnight stays?

I also planned to compare Lombardia with Liguria and Puglia, track winter tourism and identify the regions where nights were most evenly spread across the year. I kept those analyses in [Notebook 04, Section 4](../notebooks/04_indicators_and_analysis.ipynb) as supplementary evidence.

## What changed after Exercise 7

| Chart I made | What I saw | Question before | Question after | What I did next |
| --- | --- | --- | --- | --- |
| [Paired regional heatmaps](../visualisations/matplotlib/regional_summer_concentration_2020_2025.png) | Calabria led both measures every year. In 2020, Marche came second for arrivals and seventh for nights. | Which regions have the highest summer shares? | **Q1** Do the same regions show high summer concentration for both arrivals and overnight stays? | I compared the top three regions for each measure. Two appeared on both lists each year from 2020 to 2024, and all three did in 2025. |
| [Yearly arrival shares](../visualisations/rawgraphs/regional_summer_concentration.jpg) | Puglia was ahead of Abruzzo in 2020. Abruzzo moved ahead in 2021. | Which region leads in a given year? | **Q2** Are the regional rankings consistent from year to year? | I sorted the unrounded shares within each year, separately for arrivals and nights. |
| [Arrivals versus nights](../visualisations/rawgraphs/summer_arrivals_vs_nights_scatterplot.jpg) | The shares generally rose together. Overlapping points made the exceptions hard to count. | Do high arrival shares tend to coincide with high night shares? | **Q3** How often is the summer share of overnight stays higher than the share of arrivals? | I compared the two percentages in all 126 rows of the [regional table](../data/processed/regional_summer.csv). Nights had the higher share in 123. |
| [National trends](../visualisations/matplotlib/italy_monthly_tourism_2020_2025.png) and [residence profiles](../visualisations/matplotlib/overnight_stays_by_residence_2022_2025.png) | National nights peaked in August every year. In the 2022–2025 average profiles, foreign nights peaked in July and domestic nights in August. | When do overnight stays peak in Italy? | **Q4** How does seasonality differ according to guest residence? | I compared each group with its own monthly average and checked how the summer shares differed across regions in [Section 5](../notebooks/04_indicators_and_analysis.ipynb). |

## Reflection

The scatterplot changed my approach the most. The points rose together, but I needed the paired values to see how often a region’s summer share was higher for nights. My main question is now **Do the same regions show high summer concentration for both arrivals and overnight stays?** The other three [questions](../README.md#current-research-questions) help me check how stable the comparison is, how often the gap goes in the same direction and whose seasonal patterns the totals hide.

See the [Exercise 7 log](exercise_7_visualisation_log.md) for all six chart tests.
