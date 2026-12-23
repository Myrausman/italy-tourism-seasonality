# Beyond Summer · My project progress

22 December 2026

## Where I am now

I’m in Module 8, *Present*. I’ve prepared evidence for [Exercises 1–8](../exercises/README.md). [Exercise 8](../exercises/08-research-questions.md) connects my chart experiments to the [revised questions](../README.md#current-research-questions).

**Primary research question**

**Which Italian regions have the highest summer concentration of tourism, and how do the results differ between guest arrivals and overnight stays?**

**Four questions guiding the analysis**

- **Q1** When is tourism in Italy busiest, and how has it changed between 2020 and 2025?
- **Q2** Which Italian regions have the highest summer concentration of tourism?
- **Q3** How do summer concentration patterns differ between guest arrivals and overnight stays?
- **Q4** Do domestic and foreign tourists follow different seasonal patterns in Italy?

## What I’ve completed

I collected monthly tourism data from ISTAT and Eurostat for 2020–2025. I cleaned the three datasets and matched arrivals with overnight stays by region, month and guest residence. All 4,536 regional records [matched](../exercises/06-merge-log.md).

In [Notebook 03](../notebooks/03_descriptive_analysis.ipynb), I explored monthly tourism activity and identified the regions with the highest summer shares. In [Notebook 04](../notebooks/04_indicators_and_analysis.ipynb), I compared seasonal patterns across all 21 regions, examined five complete winters and looked at how domestic and foreign tourism differed.

One [finding](README.md#findings-by-research-question) I want to discuss is that overnight stays were more concentrated in summer than arrivals in **123 of 126 region-year observations**. This helps explain why I chose to compare both measures.

For [Exercise 7](../exercises/exercise_7_visualisation_log.md), I tested three charts in Matplotlib and three in RAWGraphs. I kept five and dropped the RAWGraphs arrivals-only chart because the Matplotlib version also showed overnight stays. I later added four seasonal Matplotlib charts for Exercise 9 and the Tableau Cloud scatterplot for Q3. The log now covers 11 tests across three tools.

For Exercise 8, I used the national trends to establish context for Q1. I compared regional rankings and the gap between measures for Q2 and Q3. I also compared the July peak for foreign nights with the August peak for domestic nights in the 2022–2025 national profiles for Q4. Regional differences by residence, the three-region comparison, winter results, year-round balance and sensitivity checks remain available as supplementary analysis.

## What I still need to verify

An automated rerun reproduced the cleaned data, merged table, chart inputs and Matplotlib figures exactly. A separate calculation also checked all 110 winter results. I still need to verify the AI-assisted findings myself, including the 123 out of 126 comparison, and record how I checked them in [Appendix A](../ai/appendix-a.md).

## What I’ll do next

For [Exercise 9](../exercises/09-alternative-output/README.md), I selected the 90-second seasonal video. The story, captions and four stills are in the repository. The video and production files stay local. The latest [Beyond Summer story](../exercises/09-alternative-output/beyond-summer.md) adds five winters and year-round variation to the national and regional comparisons. Notebook 05 now includes a [ranking of all 21 regions](../visualisations/matplotlib/regional_winter_share_2024_25.png) by the share of July 2024–June 2025 overnight stays that fell in December–February. Automated checks against Eurostat reproduced 110 winter results and 126 regional CVs. I still need to listen to the narration, check the captions and decide on the output licence. Exercise 10 is an optional communication plan.

1. **Prepare the four selected charts.** I chose the three Matplotlib charts for national trends, regional summer shares and guest residence. The Tableau scatterplot replaces the earlier RAWGraphs experiment for Q3.
2. **Complete [Exercise 11](../exercises/exercise_11_accessibility_report.md).** Automated checks flagged three Tableau marker colours and the horizontal tick labels. I’ll revise the Tableau export, verify the measurements personally and check the alternative text and chart legibility in the PDF. The [regional table](../exercises/11-checks/regional-shares.md) gives readers the percentages without relying on shading or tooltips.
3. **Prepare my draft PDF.** I’ll follow the 2026/27 template, answer each question, show one worked calculation and link my exercise evidence in Section 8. I’ll also choose a compatible Creative Commons licence and credit the sources and tools for each chart.
4. **Finish my AI appendix and submit the draft.** I’ll add the missing conversation records, explain why I used AI for restricted tasks and test the links. I’ll allow up to seven days for feedback before revising and submitting my final PDF.
