# Beyond Summer · My project progress

24 December 2026

## Where I am now

I reviewed all seven notebooks and the [ten exercise reports](../exercises/README.md) covering Exercises 1–9 and 11. I skipped optional Exercise 10. Slide 17 of the [presentation](https://docs.google.com/presentation/d/1mgWUAJBPPLr6frgTN4HRSzDFIww5VvlA9VBgunC72HM/edit) links each report.

**Primary research question**

**Q1 · Which Italian regions have the highest summer concentration of tourism, and how do the results differ between guest arrivals and overnight stays?**

**Four questions guiding the analysis**

- **Q2** When is tourism in Italy busiest, and how has it changed between 2020 and 2025?
- **Q3** Which regions have the highest summer shares, and how stable are their rankings?
- **Q4** How frequently are overnight stays more concentrated in summer than arrivals?
- **Q5** Do domestic and foreign tourists follow different seasonal patterns in Italy?

## What I’ve completed

I collected monthly tourism data from ISTAT and Eurostat for 2020–2025. I cleaned the three datasets and matched arrivals with overnight stays by region, month and guest residence. All 4,536 regional records [matched](../exercises/06-merge-log.pdf).

In [Notebook 03](../notebooks/03_descriptive_analysis.ipynb), I explored monthly tourism activity and identified the regions with the highest summer shares. In [Notebook 04](../notebooks/04_indicators_and_analysis.ipynb), I compared seasonal patterns across all 21 regions, examined five complete winters and looked at how domestic and foreign tourism differed.

One [finding](README.md#findings-by-research-question) I want to discuss is that overnight stays were more concentrated in summer than arrivals in **123 of 126 region-year observations**. This helps explain why I chose to compare both measures.

For [Exercise 7](../exercises/07-visualisation-experiments.pdf), I tested three charts in Matplotlib and three in RAWGraphs. I kept five and dropped the RAWGraphs arrivals-only chart because the Matplotlib version also showed overnight stays. I later added four seasonal Matplotlib charts for Exercise 9 and the Tableau Cloud scatterplot for Q4. The log now covers 11 tests across three tools.

For Exercise 8, I used the national trends to establish context for Q2. I compared regional rankings and the gap between measures for Q3 and Q4. I also compared the July peak for foreign nights with the August peak for domestic nights in the 2022–2025 national profiles for Q5. The regional winter ranking and three 2024 calendars now close the main story. Regional differences by residence, national winter trends, the CV heatmap and sensitivity checks remain available for deeper analysis.

## Review and reproducibility

All seven notebooks ran in a separate repository copy. The cleaned data, merged table, chart inputs, Matplotlib figures and accessibility measurements matched the saved files exactly. The eight review figures and their alternative text passed the automated PDF check. [Appendix A](../ai/appendix-a.md) summarises the review and links the relevant conversations.

## Presentation progress

For [Exercise 9](../exercises/09-video-story-and-script.pdf), I selected the 90-second seasonal video. The [finished MP4](https://raw.githubusercontent.com/Myrausman/italy-tourism-seasonality/main/exercises/09-alternative-output/beyond-summer-seasons.mp4), timed script, captions and four stills are in the repository. Voice samples and production files stay private. The story adds five winters and year-round variation to the national and regional comparisons. Notebook 05 now includes a [ranking of all 21 regions](../visualisations/matplotlib/regional_winter_share_2024_25.png) by the share of July 2024–June 2025 overnight stays that fell in December–February. Automated checks against Eurostat reproduced 110 winter results and 126 regional CVs. I watched the final video. I chose [CC BY-NC-ND 4.0](../LICENSE.md) for my original report, charts, text and video. My original scripts and notebook code cells use the [MIT License](../LICENSE).

## Report and evidence

The presentation uses six charts. The national winter trend and coefficient-of-variation heatmap remain supplementary. [Exercise 11](../exercises/11-accessibility-report.pdf) covers all eight figures. The [final-report conversation](https://chatgpt.com/s/cx_6b2d0da4cfe88191ba474420f7ce0626) records how the presentation and its AI appendix were prepared.
