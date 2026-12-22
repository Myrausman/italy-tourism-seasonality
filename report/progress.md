# Beyond Summer · My project progress

21 December 2026

## Where I am now

I’m at the end of Module 7, *Visualize*, and I’m moving into Module 8, *Present*. I’ve prepared the evidence for [Exercises 1–7](../exercises/README.md) and analysed all four [research questions](../README.md#current-research-questions). My focus now is deciding which findings to present and how to explain them clearly.

## What I’ve completed

I collected monthly tourism data from ISTAT and Eurostat for 2020–2025. I cleaned the three datasets and matched arrivals with overnight stays by region, month and guest residence. All 4,536 regional records [matched](../exercises/06-merge-log.md).

In [Notebook 03](../notebooks/03_descriptive_analysis.ipynb), I explored monthly tourism activity and identified the regions with the highest summer shares. In [Notebook 04](../notebooks/04_indicators_and_analysis.ipynb), I compared seasonal patterns across all 21 regions, examined five complete winters and looked at how domestic and foreign tourism differed.

One [finding](README.md#findings-by-research-question) I want to discuss is that overnight stays were more concentrated in summer than arrivals in **123 of 126 region-year observations**. This helps explain why I chose to compare both measures.

For [Exercise 7](../exercises/exercise_7_visualisation_log.md), I tested three charts in Matplotlib and three in RAWGraphs. I kept five and dropped the RAWGraphs arrivals-only chart because the Matplotlib version also showed overnight stays. I’ll make a separate selection for the final report.

## What I still need to verify

An automated rerun reproduced the cleaned data, merged table, chart inputs and Matplotlib figures exactly. A separate calculation also checked all 110 winter results. I still need to verify the AI-assisted findings myself, including the 123 out of 126 comparison, and record how I checked them in [Appendix A](../ai/appendix-a.md).

## What I’ll do next

1. **Review my research questions.** For Exercise 8, I’ll look back at my charts and document any changes they prompted in my questions. Exercises 8–10 are optional. The other two cover an alternative output and a communication plan.
2. **Choose my final charts.** I’ll include work from both Matplotlib and RAWGraphs and explain which question each chart answers. I can use the tables in Notebook 04 where a few numbers make the comparison clearer.
3. **Complete Exercise 11.** I’ll check contrast and colour-blind accessibility, write alternative text and document any changes. If I use the scatterplot, I’ll make sure readers can distinguish the years without relying on colour alone.
4. **Prepare my draft PDF.** I’ll follow the 2026/27 template, answer each question, show one worked calculation and link my exercise evidence in Section 8. I’ll also choose a compatible Creative Commons licence and credit the sources and tools for each chart.
5. **Finish my AI appendix and submit the draft.** I’ll add the missing conversation records, explain why I used AI for restricted tasks and test the links. I’ll allow up to seven days for feedback before revising and submitting my final PDF.
