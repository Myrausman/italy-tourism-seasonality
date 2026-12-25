# Beyond Summer: Visualizing Tourism Seasonality Across Italian Regions (2020–2025)

**[Open the interactive report](https://myrausman.github.io/italy-tourism-seasonality/)** · **[Watch Beyond Summer (90 seconds)](https://raw.githubusercontent.com/Myrausman/italy-tourism-seasonality/main/exercises/09-alternative-output/beyond-summer-seasons.mp4)** · [Video story and script](exercises/09-video-story-and-script.pdf) · [English captions](exercises/09-alternative-output/seasons.srt) · [10 exercise PDFs](exercises/README.md)

Individual Data Visualization project · MSc in Data Science · University of Milano-Bicocca · 2026/27

I reviewed all ten [exercise reports](exercises/README.md) and all seven notebooks. [Exercise 11](exercises/11-accessibility-report.pdf) covers the six figures used in the presentation and two supplementary figures. The [chart review PDF](report/checked-charts.pdf) includes the revised Tableau scatterplot.

## Is summer the whole story?

Overnight stays in Italy peaked in August every year from 2020 through 2025. The [regional calendars](visualisations/matplotlib/three_tourism_calendars_2024.png) reveal three different patterns. Calabria had a sharp summer peak, Valle d’Aosta also had a busy winter and Lazio had the most even spread of nights in 2024.

The [Exercise 9 story](exercises/09-video-story-and-script.pdf) follows these differences from the [summer heatmaps](visualisations/matplotlib/regional_summer_concentration_2020_2025.png) through [five winters](visualisations/matplotlib/italy_winter_nights_and_shares.png) and [regional winter shares](visualisations/matplotlib/regional_winter_share_2024_25.png) to [year-round variation](visualisations/matplotlib/regional_overnight_cv.png).

## Current research questions

[Google Slides](https://docs.google.com/presentation/d/1mgWUAJBPPLr6frgTN4HRSzDFIww5VvlA9VBgunC72HM/edit) · [AI usage and conversations](ai/appendix-a.md) · [Final-report conversation](https://chatgpt.com/s/cx_6b2d0da4cfe88191ba474420f7ce0626)

The presentation numbers the primary question Q1. Earlier exercise reports and conversation records use Q1–Q4 for the supporting questions now numbered Q2–Q5.

**Primary research question**

**Q1 · Which Italian regions have the highest summer concentration of tourism, and how do the results differ between guest arrivals and overnight stays?**

**Four questions guiding the analysis**

- **Q2** When is tourism in Italy busiest, and how has it changed between 2020 and 2025?
- **Q3** Which regions have the highest summer shares, and how stable are their rankings?
- **Q4** How frequently are overnight stays more concentrated in summer than arrivals?
- **Q5** Do domestic and foreign tourists follow different seasonal patterns in Italy?

Q2 follows [monthly arrivals and overnight stays in Italy](data/processed/national_monthly.csv) from January 2020 through December 2025. Q3 and Q4 answer the primary question. I divide June–August [ISTAT arrivals](docs/data-trail.md#istat-arrivals) and Eurostat overnight stays by their respective calendar-year totals for each of 21 Italian NUTS 2 areas, with Trento and Bolzano/Bozen separate. I rank the shares separately each year from 2020 to 2025 and compare them before rounding. For Q5, I compare domestic and foreign overnight stays using [national monthly indices](data/processed/residence_indices_2022_2025.csv) averaged over 2022–2025.

**Why it matters**

Regional planners need to know when guests check in and when they occupy accommodation. Calabria led both measures in all six years, but the rankings differed elsewhere. Summer accounted for a larger share of nights than arrivals in **123 of 126 region-year comparisons**. The [findings](report/README.md#findings-by-research-question) include the exceptions and the different peak months by residence.

**Seasonal profiles and supplementary comparisons**

[Notebook 04, Sections 4 and 5.2](notebooks/04_indicators_and_analysis.ipynb) retains the Lombardia, Liguria and Puglia comparison, year-round evenness, the 2025 sensitivity check, five complete winters and regional comparisons by residence. The [indicator notes](docs/indicator-options.md) explain the original choices.

## Repository guide

| Location | Purpose |
| --- | --- |
| [Roadmap](docs/roadmap.md) | Stages, methodological choices and checks |
| [Exercise PDFs](exercises/README.md) | One PDF per exercise, video and captions |
| [Source register](data/README.md) | Provenance, terms of use and acquisition instructions |
| [Raw data](data/raw/) | Unchanged originals where redistribution is permitted |
| [Data trail](docs/data-trail.md) | Follow each source through inspection, cleaning and analysis |
| [Notebooks](notebooks/) | Ordered Python, pandas and Jupyter workflows for quality checks, cleaning and analysis |
| [Processed data](data/processed/) | Chart inputs for Exercises 7 and 9 |
| [Exercise 7 figures](exercises/07-visualisation-experiments.pdf) | 11 tests across Matplotlib, RAWGraphs and Tableau Cloud |
| [Report](report/README.md) | PDF outline, [About the data](report/about-the-data.md) and submission checks |
| [AI log](ai/README.md) | Actual interactions, verification and conversation records for Appendix A |

## Initial exploration

Open [01 · Initial exploration](notebooks/01_initial_exploration.ipynb) to review saved outputs. Sections 1–2 explore the Eurostat regional and national tables. Section 3 checks numeric completeness, residence totals and agreement between the regional and national figures. Section 4 explores ISTAT columns, destination codes, residence categories and arrival counts. Section 5 compares the coverage of the three local CSVs. The notebook keeps the original years, labels, codes and flags.

Tested with Python 3.13.9, pandas 3.1.2 and JupyterLab 4.7.0. From the repository root, create a local environment once, then start JupyterLab.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pandas==3.1.2 jupyterlab==4.7.0 matplotlib==3.11.2
# Additional packages for the accessibility and PDF checks
python -m pip install Pillow numpy colorspacious==1.1.2 PyMuPDF==1.25.5
jupyter lab notebooks/01_initial_exploration.ipynb
```

For later sessions, activate the environment and run the last command. Select **Restart Kernel and Run All Cells** to reproduce the tables. No data downloads are needed.

## Cleaning and verification

The three [cleaning notebooks](docs/roadmap.md#cleaning-notebooks) read the archived CSVs independently. See the [Exercise 4 report](exercises/04-cleaning-report.pdf) for the plan, log, samples and limits. The [v1 folder](data/cleaned/v1/) contains the analysis inputs.

With the environment above activated, run `python exercises/check_v1.py` from the repository root to verify the saved counts against the raw files. This command only reads data.

Run each cleaning notebook from start to finish with a fresh kernel. The last cell creates a missing export or checks the existing file without overwriting it. To regenerate v1 separately, copy `data/raw/`, the [geographical crosswalk](data/istat_eurostat_crosswalk.csv) and the notebooks into a fresh folder with the same relative paths. Save revisions under a new version folder.

## Regional merge

For [Exercise 6](exercises/06-merge-log.pdf), I chose to compare arrivals and overnight stays for the same destination, month and visitor residence group. The [merged CSV](data/merged/regional_arrivals_nights.csv) preserves all three groups. For Q2–Q4, select `residence=TOTAL` to obtain 1,512 destination-months. The [Calabria example](docs/data-trail.md#calabria-in-2024) shows how the two summer shares are calculated.

With the environment activated, run `python scripts/merge_regional.py` from the repository root. This regenerates the merged CSV and checks it against both cleaned inputs. The inputs stay unchanged.

## Descriptive analysis

[03 · Descriptive analysis](notebooks/03_descriptive_analysis.ipynb) verifies the cleaned tables against the archived sources, summarises monthly volumes and compares summer shares. With the environment above activated, run `jupyter lab notebooks/03_descriptive_analysis.ipynb` from the repository root and select **Restart Kernel and Run All Cells**. The notebook reads the archived files, crosswalk and v1 tables without modifying them.

Calabria recorded the highest summer shares for both measures in all six years. The [2024 calculation](docs/data-trail.md#calabria-in-2024) illustrates how to reproduce the figures. ISTAT’s [coverage change in 2025](exercises/04-cleaning-report.pdf) limits comparisons across years.

## Indicators and analysis

[04 · Indicators and analysis](notebooks/04_indicators_and_analysis.ipynb) uses the merged regional data to compare monthly activity, summer concentration and year-round variation by region and guest residence. Section 4.4 compares five complete winters using the July–June reporting year. The notebook runs independently of Notebook 03. Open it in JupyterLab and select **Restart Kernel and Run All Cells**.

The [methods and results](docs/indicator-options.md#notebook-04) explain how the monthly index relates to the original share measure. Adding 2025 to the 2022–2024 comparison left the peak month unchanged in every region for both arrivals and nights. The [worked sensitivity check](docs/data-trail.md#including-2025) shows how the strength of the peak can still change.

## Visualisation · Exercise 7

[Notebook 05](notebooks/05_visualizations.ipynb) uses the [five prepared tables](data/processed/README.md) from Notebook 04. The [Exercise 7 log](exercises/07-visualisation-experiments.pdf) records seven Matplotlib charts, three RAWGraphs experiments and one Tableau Cloud scatterplot. The PDF selection pairs the [Tableau scatterplot](visualisations/tableau/summer_concentration_arrivals_vs_nights.png) with five Matplotlib figures. The regional winter ranking and three tourism calendars appear in both the PDF plan and Exercise 9. The national winter trend and monthly variation heatmap remain supplementary.

## Source checks

Run `python3 scripts/validate_istat.py` to check the [ISTAT snapshot](data/raw/istat/2026-12-17/). See [Exercise 3](exercises/03-opensdmx.pdf) for download instructions.

Run `python3 scripts/validate_eurostat.py` to check the archived Eurostat snapshot offline. The [OpenSDMX guide](exercises/03-opensdmx.pdf) explains how to download a fresh copy and reproduce the checks.

The provincial downloads for Lombardia and Piemonte are archived for [optional Exercise 2](exercises/02-ckan.pdf) only. Both regions remain in the Eurostat and ISTAT comparisons.

## Sources and licences

The [source register](data/README.md) lists the Eurostat and ISTAT tables, reuse terms and chart credits.

**Open-source code.** The original Python scripts and Jupyter notebook code cells are available under the [MIT License](LICENSE).

**Project content.** © 2026 Maira Usman. The original report, charts, text and video are licensed under [Creative Commons Attribution–NonCommercial–NoDerivatives 4.0 International](https://creativecommons.org/licenses/by-nc-nd/4.0/) (CC BY-NC-ND 4.0). See [licence scope and suggested credit](LICENSE.md). Source data retain their own terms. Private voice samples are excluded.
