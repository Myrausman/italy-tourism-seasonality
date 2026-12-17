# Project roadmap

Track evidence separately in the [exercise tracker](../exercises/README.md). These are proposed working steps. Consult each exercise's official instructions before starting it.

1. **Agree on AI use (1).** Read the course agreement, decide how to use AI, finish the personal statement and check the first conversation record.
2. **Check feasibility (2, 3).** Explore the portals and record searches, including unsuccessful ones. Check whether a source offers monthly observations for 2020–2025 by region and visitor residence. Verify definitions, reuse rights and how to repeat the download.
3. **Assess quality (4, 5).** Compare the publisher’s quality notes with checks for missing months, flags, duplicate keys, changes in geography and units. Distinguish missing observations from zero. Preserve originals and document the effect of each cleaning step.
4. **Review the questions (8).** The student selected [summer concentration](../README.md#current-research-questions) as Q1. Record each revision and its reason. Revisit this record as analysis progresses.
5. **Analyse (Module 6).** Keep any useful join in a separate integration notebook for Exercise 6. Calculate and check the indicators for all four questions in the analysis notebook. The [data trail](data-trail.md) identifies which tables each question needs.
6. **Test and communicate (7, 9, 10, 11).** Compare tools on the same small table. Use at least two visualization tools in the project. Choose an audience and message, make an alternative output and check accessibility. Record changes made after testing.
7. **Prepare the [PDF](../report/README.md).** Rerun from the original inputs, check a reported number by hand, open the evidence links and rehearse explaining choices and limitations without AI.

## Cleaning notebooks

Maira will clean each dataset separately. The proposed filenames follow the exploration order. The existing local draft `02a_cleaning.ipynb` still contains material from several sources.

| Planned notebook under `notebooks/` | Original file |
| --- | --- |
| `02a_clean_eurostat_regional.ipynb` | `tour_occ_nin2m.csv` |
| `02b_clean_eurostat_national.ipynb` | `tour_occ_nim.csv` |
| `02c_clean_istat_arrivals.ipynb` | `arrivals.csv` |
| `02d_clean_lombardia.ipynb` | `lombardia.csv` |
| `02e_clean_piemonte.ipynb` | `piemonte.csv` |

Each notebook should run independently from its [original input](data-trail.md). Keep cross-source joins for integration. Record checks and any changes in the [Exercise 4 log](../exercises/04-cleaning-report.md).

## Measurement decisions

See the [indicator notes](indicator-options.md) for the agreed periods, coastal cases, winter definition and measure of evenness. Winter shares use July–June. Summer shares, monthly profiles and evenness use January–December. The choice of multi-year summaries remains open.
