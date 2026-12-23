# Project roadmap

Track evidence separately in the [exercise tracker](../exercises/README.md). These are proposed working steps. Consult each exercise's official instructions before starting it.

1. **Agree on AI use (1).** Read the course agreement, decide how to use AI, finish the personal statement and check the first conversation record.
2. **Check feasibility (2, 3).** Explore the portals and record searches, including unsuccessful ones. Check whether a source offers monthly observations for 2020–2025 by region and visitor residence. Verify definitions, reuse rights and how to repeat the download.
3. **Assess quality (4, 5).** Compare the publisher’s quality notes with checks for missing months, flags, duplicate keys, changes in geography and units. Distinguish missing observations from zero. Preserve originals and document the effect of each cleaning step.
4. **Review the questions (8).** [Exercise 8](../exercises/08-research-questions.md) connects the chart tests to the [revised questions](../README.md#current-research-questions).
5. **Analyse (Module 6).** The [Exercise 6 script](../scripts/merge_regional.py) pairs regional arrivals and nights by destination, month and residence. The [merge log](../exercises/06-merge-log.md) records the checks. [Notebook 03](../notebooks/03_descriptive_analysis.ipynb) identifies annual leaders. [Notebook 04](../notebooks/04_indicators_and_analysis.ipynb) covers national trends in Section 2 (Q1), regional summer shares in Section 3 (Q2–Q3) and national monthly profiles by residence in Section 5.1 (Q4). Sections 4 and 5.2 preserve supplementary analyses. The [data trail](data-trail.md) maps questions to calculations.
6. **Test and communicate (7, 9, 10, 11).** The [Exercise 7 log](../exercises/exercise_7_visualisation_log.md) compares RAWGraphs, Matplotlib and Tableau Cloud. The PDF plan uses five Matplotlib figures and one Tableau scatterplot. The [video](../exercises/09-alternative-output/README.md) includes two supplementary figures. Confirm the [communication plan](../exercises/10-communication-plan.md) and finish the [accessibility review](../exercises/exercise_11_accessibility_report.md).
7. **Prepare the [PDF](../report/README.md).** Rerun from the original inputs, check a reported number by hand, open the evidence links and rehearse explaining choices and limitations without AI.

## Cleaning notebooks

Each of the three analysis tables has a separate cleaning notebook. The earlier combined draft is outside this workflow.

| Notebook under `notebooks/` | Original file |
| --- | --- |
| [02a_clean_eurostat_regional.ipynb](../notebooks/02a_clean_eurostat_regional.ipynb) | `tour_occ_nin2m.csv` |
| [02b_clean_eurostat_national.ipynb](../notebooks/02b_clean_eurostat_national.ipynb) | `tour_occ_nim.csv` |
| [02c_clean_istat_arrivals.ipynb](../notebooks/02c_clean_istat_arrivals.ipynb) | `arrivals.csv` |

Each notebook should run independently from its [original input](data-trail.md). Keep cross-source joins for integration. Record checks and any changes in the [Exercise 4 log](../exercises/04-cleaning-report.md).

## Measurement decisions

See the [indicator notes](indicator-options.md) for the agreed periods, coastal cases, winter definition and measure of evenness. Winter shares use July–June. Summer shares, monthly profiles and evenness use January–December. Annual national shares and the 2022–2025 residence profiles give each year equal weight. [Notebook 04](indicator-options.md#notebook-04) also checks sensitivity to including 2025.
