# Beyond Summer: Visualizing Tourism Seasonality Across Italian Regions (2020–2025)

Individual Data Visualization project · MSc in Data Science · University of Milano-Bicocca · 2026/27

**Current stage** — [Exercises 1–7](exercises/README.md) have deliverables in the repository. The [cleaning report](exercises/04-cleaning-report.md) accounts for all 9,288 source observations. The [quality comparison](exercises/05-quality-comparison.pdf) assesses both publishers. The [regional merge](#regional-merge) pairs arrivals and nights for all 4,536 keys. [Descriptive analysis](#descriptive-analysis) covers Q1. [Notebook 04](notebooks/04_indicators_and_analysis.ipynb) now covers all four research questions. I am moving from visual experiments to selecting the final figures, checking accessibility and preparing the PDF. See the [progress report](report/progress.md).

## Current research questions

**Q1 · Primary question**

Which Italian regions have the highest summer concentration of tourism, and how do the results differ between guest arrivals and overnight stays?

For each year from 2020 to 2025, the analysis compares the June–August share of each region’s annual [ISTAT arrivals](docs/data-trail.md#istat-arrivals-for-q1) with its share of annual Eurostat nights.

**Why it matters**

Regional tourism planners need to know when demand peaks to plan staffing and services. A small destination can have a very concentrated summer season even if it hosts fewer guests than a larger destination. Overnight stays capture both how many guests arrive and how long they stay. Day trips are outside this measure.

**Secondary questions**

- **Q2** How does Lombardia’s monthly tourism pattern compare with those of Liguria and Puglia?
- **Q3** How did winter tourism change across Italy and its regions from winter 2020/21 to 2024/25, in nights and as a share of the July–June total?
- **Q4** Which regions have the most evenly distributed overnight stays across the twelve months of each year?

The [measurement decisions](docs/indicator-options.md) cover 21 NUTS 2 areas, with Trento and Bolzano/Bozen reported separately. Compare the full period with 2022–2025 to see how including the pandemic years affects the picture. For Q1, the national averages give each year equal weight.

## Repository guide

| Location | Purpose |
| --- | --- |
| [Roadmap](docs/roadmap.md) | Stages, methodological choices and checks |
| [Exercise tracker](exercises/README.md) | Status and links to evidence |
| [Source register](data/README.md) | Provenance, terms of use and acquisition instructions |
| [Raw data](data/raw/) | Unchanged originals where redistribution is permitted |
| [Data trail](docs/data-trail.md) | Follow each source through inspection, cleaning and analysis |
| [Notebooks](notebooks/) | Ordered Python, pandas and Jupyter workflows for quality checks, cleaning and analysis |
| [Processed data](data/processed/) | Prepared inputs for the three Exercise 7 visualisations |
| [Exercise 7 figures](exercises/07-tools-and-libraries/README.md) | Matplotlib and RAWGraphs figures and the six-test visualisation log |
| [Report](report/README.md) | PDF outline, [About the data](report/about-the-data.md) and submission checks |
| [AI log](ai/README.md) | Actual interactions, verification and conversation records for Appendix A |

## Initial exploration

Open [01 · Initial exploration](notebooks/01_initial_exploration.ipynb) to review saved outputs. Sections 1–2 explore the Eurostat regional and national tables. Section 3 checks numeric completeness, residence totals and agreement between the regional and national figures. Section 4 explores ISTAT columns, destination codes, residence categories and arrival counts. Section 5 compares the coverage of the three local CSVs. The notebook keeps the original years, labels, codes and flags.

Tested with Python 3.13.9, pandas 3.1.2 and JupyterLab 4.7.0. From the repository root, create a local environment once, then start JupyterLab.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pandas==3.1.2 jupyterlab==4.7.0 matplotlib==3.11.2
jupyter lab notebooks/01_initial_exploration.ipynb
```

For later sessions, activate the environment and run the last command. Select **Restart Kernel and Run All Cells** to reproduce the tables. No data downloads are needed.

## Cleaning and verification

The three [cleaning notebooks](docs/roadmap.md#cleaning-notebooks) read the archived CSVs independently. See the [Exercise 4 report](exercises/04-cleaning-report.md) for the plan, log, samples and limits. The [v1 folder](data/cleaned/v1/) contains the analysis inputs.

With the environment above activated, run `python exercises/check_v1.py` from the repository root to verify the saved counts against the raw files. This command only reads data.

Run each cleaning notebook from start to finish with a fresh kernel. The last cell creates a missing export or checks the existing file without overwriting it. To regenerate v1 separately, copy `data/raw/`, the [geographical crosswalk](data/istat_eurostat_crosswalk.csv) and the notebooks into a fresh folder with the same relative paths. Save revisions under a new version folder.

## Regional merge

For [Exercise 6](exercises/06-merge-log.md), I chose to compare arrivals and overnight stays for the same destination, month and visitor residence group. The [merged CSV](data/merged/regional_arrivals_nights.csv) preserves all three groups. For Q1, select `residence=TOTAL` to obtain 1,512 destination-months. The [Calabria example](docs/data-trail.md#calabria-in-2024) shows how the two summer shares are calculated.

With the environment activated, run `python scripts/merge_regional.py` from the repository root. This regenerates the merged CSV and checks it against both cleaned inputs. The inputs stay unchanged.

## Descriptive analysis

[03 · Descriptive analysis](notebooks/03_descriptive_analysis.ipynb) verifies the cleaned tables against the archived sources, summarises monthly volumes and compares summer shares. With the environment above activated, run `jupyter lab notebooks/03_descriptive_analysis.ipynb` from the repository root and select **Restart Kernel and Run All Cells**. The notebook reads the archived files, crosswalk and v1 tables without modifying them.

Calabria recorded the highest summer shares for both measures in all six years. The [2024 calculation](docs/data-trail.md#calabria-in-2024) illustrates how to reproduce the figures. ISTAT’s [coverage change in 2025](exercises/04-cleaning-report.md#4-limits-of-my-data) limits comparisons across years.

## Indicators and analysis

[04 · Indicators and analysis](notebooks/04_indicators_and_analysis.ipynb) uses the merged regional data to compare monthly activity, summer concentration and year-round variation by region and guest residence. Section 4.4 compares five complete winters using the July–June reporting year. The notebook runs independently of Notebook 03. Open it in JupyterLab and select **Restart Kernel and Run All Cells**.

The [methods and results](docs/indicator-options.md#notebook-04) explain how the monthly index relates to the original share measure. Adding 2025 to the 2022–2024 comparison left the peak month unchanged in every region for both arrivals and nights. The [worked sensitivity check](docs/data-trail.md#including-2025) shows how the strength of the peak can still change.

## Visualisation · Exercise 7

[Notebook 05](notebooks/05_visualizations.ipynb) uses the [three prepared tables](data/processed/README.md) from Notebook 04. The [Exercise 7 log](exercises/exercise_7_visualisation_log.md) records three RAWGraphs and three Matplotlib tests. Five charts were kept. The dropped arrivals-only chart remains available for comparison.

## Source checks

Run `python3 scripts/validate_istat.py` to check the [ISTAT snapshot](data/raw/istat/2026-12-17/). See [Exercise 3](exercises/03-opensdmx.md#istat-arrivals-for-q1) for download instructions.

Run `python3 scripts/validate_eurostat.py` to check the archived Eurostat snapshot offline. The [OpenSDMX guide](exercises/03-opensdmx.md) explains how to download a fresh copy and reproduce the checks.

The provincial downloads for Lombardia and Piemonte are archived for [optional Exercise 2](exercises/02-ckan.md) only. Both regions remain in the Eurostat and ISTAT comparisons.

## Sources and licences

The [source register](data/README.md) lists the Eurostat and ISTAT tables, reuse terms and chart credits.

**Proposed licence for the original report and visualizations** — [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). This would allow sharing and adaptation, including commercial reuse, with attribution. The author has yet to adopt a licence. The proposal excludes third-party data, software and project code.
