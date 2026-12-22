# Final PDF outline

- Cover
- [Research questions and draft audience context](../README.md#current-research-questions)
- [About the data](about-the-data.md) · [Cleaning report](../exercises/04-cleaning-report.md) · [Quality comparison](../exercises/05-quality-comparison.pdf) · [Merge log](../exercises/06-merge-log.md)
- [Sources and licences](sources-and-licences.md) · [Chart credit examples](../data/README.md#chart-credits-for-the-report)
- [Methodology and worked example](../docs/data-trail.md) · [Indicator definitions](../docs/indicator-options.md)
- [Findings for Q1–Q4](#findings-by-research-question)
- Visualisations and story
- Answer and limits
- [Exercises and evidence links](../exercises/README.md)
- Licence of this work (see the [proposed licence](../README.md#sources-and-licences), pending the author’s decision)
- [Appendix A · Generative AI Usage](../ai/appendix-a.md)
- Appendix B: Changes after feedback (optional)

Use the course template. Check slide numbers, English text, a consistent accessible repository link, a chosen Creative Commons licence for the work, and a source, licence and tool credit under each chart. Link each completed exercise to its proof. Build Appendix A from the [AI log](../ai/README.md) and test each conversation link.


## Findings by research question

### Q1 · Summer concentration of arrivals and overnight stays

Calabria had the highest summer shares of both arrivals and nights in every year. In [2024](../docs/data-trail.md#calabria-in-2024), the shares were 59.43% and 72.33% respectively.

In **123 of 126 region-year observations**, June–August accounted for a larger share of annual overnight stays than of annual arrivals. The exceptions were Valle d’Aosta in 2020 and 2024 and Lazio in 2025.

The [scatterplot](../visualisations/rawgraphs/summer_arrivals_vs_nights_scatterplot.jpg) shows that the two summer shares generally rise together. Comparing the unrounded percentages in the [regional table](../data/processed/regional_summer.csv) adds a practical point. Looking at check-ins alone would usually understate how concentrated overnight accommodation use was in summer. The data do not link individual arrivals to nights, so this finding cannot establish how long each guest stayed.

### Q2 · Monthly profiles

In [Notebook 04](../notebooks/04_indicators_and_analysis.ipynb), Section 4.1, the average August index for nights in 2022–2025 was 1.56 in Lombardia, 2.25 in Liguria and 3.22 in Puglia. Puglia had the sharpest peak relative to its own monthly average. These indices do not rank the regions by tourism volume.

### Q3 · Winter tourism

Italy recorded 11.49 million winter nights in 2020/21 and 64.86 million in 2024/25. Winter’s share of [July–June nights](../docs/data-trail.md#winter-nights-in-202425) rose from 5.42% to 13.15%. Starting in 2022/23 instead reduces the increase from 7.73 to 0.74 percentage points. The first comparison includes an unusually quiet pandemic winter.

From 2022/23 to 2024/25, winter nights increased in 20 of the 21 regions. The winter share rose in 19. In 2024/25 it ranged from 2.47% in Sardegna to 33.39% in Valle d’Aosta. These counts include all types of overnight stays, so I cannot isolate ski tourism.

### Q4 · Year-round balance

Piemonte had the lowest coefficient of variation for nights in 2020. Lazio had the lowest in every subsequent year, including 2024 (0.219). A lower CV means nights were spread more evenly across months. It does not measure tourism performance.

The [2025 sensitivity comparison](../docs/data-trail.md#including-2025) shows why I treat changes across the coverage expansion cautiously. The data cannot isolate the effect of the change, and it is unclear whether Eurostat nights were affected.
