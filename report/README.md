# Final PDF outline

- Cover
- [Research questions](../README.md#current-research-questions) and [draft communication plan](../exercises/10-communication-plan.md)
- [About the data](about-the-data.md) · [Cleaning report](../exercises/04-cleaning-report.md) · [Quality comparison](../exercises/05-quality-comparison.pdf) · [Merge log](../exercises/06-merge-log.md)
- [Sources and licences](sources-and-licences.md) · [Chart credit examples](../data/README.md#chart-credits-for-the-report)
- [Methodology and worked example](../docs/data-trail.md) · [Indicator definitions](../docs/indicator-options.md)
- [Findings for Q1–Q4](#findings-by-research-question)
- [Visualisations and story](../exercises/09-alternative-output/beyond-summer.md)
- Answer and limits
- [Exercises and evidence links](../exercises/README.md) · [Accessibility report and figure descriptions](../exercises/exercise_11_accessibility_report.md)
- [Licence of this work](../LICENSE.md) · © 2026 Maira Usman · [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) for original content and [MIT](../LICENSE) for original code. Source data retain their own terms.
- [Appendix A · Generative AI Usage](../ai/appendix-a.md)
- Appendix B: Changes after feedback (optional)

Use the course template. Check slide numbers, English text, a consistent accessible repository link, the CC BY-NC-ND 4.0 notice, and a source, licence and tool credit under each chart. Link each completed exercise to its proof. Build Appendix A from the [AI log](../ai/README.md) and test each conversation link.


## Chart versions for the PDF

Use the [eight-page chart review](checked-charts.pdf) and [export list with alternative text](../exercises/11-checks/exports.json) for the six selected figures in presentation order (pages 1, 2, 4, 3, 6 and 8). Pages 5 and 7 remain supplementary for Exercise 9. Page 4 uses the equal-scale Tableau plot. Its horizontal tick labels still need stronger contrast. Run the [PDF checks](../exercises/exercise_11_accessibility_report.md#pdf-and-submission-checks) on the final export.

## Findings by research question

**Which Italian regions have the highest summer concentration of tourism, and how do the results differ between guest arrivals and overnight stays?**

### Q1 · When is tourism in Italy busiest, and how has it changed between 2020 and 2025?

Overnight stays peaked in August every year. Arrivals peaked in July in 2022 and 2023 and in August in the other four years. Both measures recovered after the sharp downturn in 2020. The [national chart](../visualisations/matplotlib/italy_monthly_tourism_2020_2025.png) shows this recovery, although the 2025 coverage change complicates comparisons.

### Q2 · Which Italian regions have the highest summer concentration of tourism?

Calabria had the highest summer shares of both arrivals and nights in every year. In [2024](../docs/data-trail.md#calabria-in-2024), the shares were 59.43% and 72.33% respectively.

Using the top three places as an example of high concentration, two regions appeared in both lists each year from 2020 through 2024. In 2025, the lists contained the same three regions in different orders. In 2020, Sardegna ranked third on both measures, while Marche ranked second for arrivals and seventh for nights.

Only 3 of 21 regions kept the same rank for arrivals across all six years. For nights, 4 did. Calabria stayed first on both measures. Puglia ranked fourth for arrivals in 2020 and fifth in 2021. Abruzzo moved from fifth to third. For nights, Sardegna moved from third to fourth over the same years. These ranks use the [unrounded summer shares](../data/processed/regional_summer.csv) in descending order within each year.

### Q3 · How do summer concentration patterns differ between guest arrivals and overnight stays?

In **123 of 126 region-year observations**, June–August accounted for a larger share of annual overnight stays than of annual arrivals. The exceptions were Valle d’Aosta in 2020 and 2024 and Lazio in 2025.

The [Tableau scatterplot](../visualisations/tableau/summer_concentration_arrivals_vs_nights.png) shows that the two summer shares generally rise together. Comparing the unrounded percentages in the [regional table](../data/processed/regional_summer.csv) adds a practical point. Looking at check-ins alone would usually understate how concentrated overnight accommodation use was in summer. The data do not link individual arrivals to nights, so this finding cannot establish how long each guest stayed.

### Q4 · Do domestic and foreign tourists follow different seasonal patterns in Italy?

In the [2022–2025 monthly profiles](../data/processed/residence_indices_2022_2025.csv), foreign nights peaked in July and domestic nights in August. In September, foreign nights were still 54% above their own monthly mean, compared with 10% for domestic nights. Each index compares a month with the same group’s mean month in that year, then averages across the four years.

## Further regional comparisons

### Regional comparisons by residence

[Notebook 04 §5.2](../notebooks/04_indicators_and_analysis.ipynb) compares regional summer shares. In Puglia, summer accounted for about 70% of domestic nights and 47% of foreign nights. In Piemonte the shares were 32% and 43%.

### Monthly profiles

In [Notebook 04](../notebooks/04_indicators_and_analysis.ipynb), Section 4.1, the average August index for nights in 2022–2025 was 1.56 in Lombardia, 2.25 in Liguria and 3.22 in Puglia. Puglia had the sharpest peak relative to its own monthly average. These indices do not rank the regions by tourism volume.

## Beyond Summer

### [Winter tourism](../visualisations/matplotlib/italy_winter_nights_and_shares.png)

Italy recorded 11.49 million winter nights in 2020/21 and 64.86 million in 2024/25. Winter’s share of [July–June nights](../docs/data-trail.md#winter-nights-in-202425) rose from 5.42% to 13.15%. Starting in 2022/23 instead reduces the increase from 7.73 to 0.74 percentage points. The first comparison includes an unusually quiet pandemic winter.

From 2022/23 to 2024/25, winter nights increased in 20 of the 21 regions. The winter share rose in 19. In the [2024/25 regional ranking](../visualisations/matplotlib/regional_winter_share_2024_25.png) it ranged from 2.47% in Sardegna to 33.39% in Valle d’Aosta. COVID-19 restrictions affected 2020/21. January and February 2025 follow ISTAT’s coverage expansion, whose effect on Eurostat nights is uncertain. These counts include all types of overnight stays, so I cannot isolate ski tourism.

### [Year-round balance](../visualisations/matplotlib/regional_overnight_cv.png)

Piemonte had the lowest coefficient of variation for nights in 2020. Lazio had the lowest in every subsequent year, including 2024 (0.219). A lower CV means nights were spread more evenly across months. It does not measure tourism performance.

The [2025 sensitivity comparison](../docs/data-trail.md#including-2025) shows why I treat changes across the coverage expansion cautiously. The data cannot isolate the effect of the change, and it is unclear whether Eurostat nights were affected.

### What the national peak hides

Italy’s national peak is in August. The [2024 regional profiles](../visualisations/matplotlib/three_tourism_calendars_2024.png) show why a single summer staffing plan would miss important differences. Calabria had its strongest demand in summer, Valle d’Aosta had a second busy period in winter and Lazio had comparatively steady overnight demand. A summer share alone cannot distinguish the latter two patterns.
