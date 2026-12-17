# Beyond Summer: Visualizing Tourism Seasonality Across Italian Regions (2020–2025)

Individual Data Visualization project · MSc in Data Science · University of Milano-Bicocca · 2026/27

**Current stage** — [Exercises 1–3](exercises/README.md) are complete under the available instructions. The [initial exploration notebook](notebooks/01_initial_exploration.ipynb) profiles all five datasets, including ISTAT arrivals and the geographical codes used by ISTAT and Eurostat. I am working through [Exercise 4](exercises/04-cleaning-report.md). The existing working copies and indicators are preliminary. No charts or trend interpretations have been produced.

## Current research questions

**Q1 · Primary question**

Which Italian regions have the highest summer concentration of tourism, and how do the results differ between guest arrivals and overnight stays?

For each year from 2020 to 2025, compare the June–August share of each region’s annual arrivals with its share of annual nights. [ISTAT arrivals](docs/data-trail.md#istat-arrivals-for-q1) will be compared with Eurostat nights. The draft calculations currently cover nights only.

**Why it matters**

Regional tourism planners need to know when demand peaks to plan staffing and services. A small destination can have a very concentrated summer season even if it hosts fewer guests than a larger destination. Overnight stays capture both how many guests arrive and how long they stay. Day trips are outside this measure.

**Secondary questions**

- **Q2** How does Lombardia’s monthly tourism pattern compare with those of Liguria and Puglia?
- **Q3** How did winter tourism change across Italy and its regions from winter 2020/21 to 2024/25, in nights and as a share of the July–June total?
- **Q4** Which regions have the most evenly distributed overnight stays across the twelve months of each year?

The [measurement decisions](docs/indicator-options.md) cover 21 NUTS 2 areas, with Trento and Bolzano/Bozen reported separately. Compare the full period with 2022–2025 to see how including the pandemic years affects the picture. The choice of how to summarise several years remains open.

## Repository guide

| Location | Purpose |
| --- | --- |
| [Roadmap](docs/roadmap.md) | Stages, methodological choices and checks |
| [Exercise tracker](exercises/README.md) | Status and links to evidence |
| [Source register](data/README.md) | Provenance, terms of use and acquisition instructions |
| [Raw data](data/raw/) | Unchanged originals where redistribution is permitted |
| [Data trail](docs/data-trail.md) | Follow each source through inspection, cleaning and analysis |
| [Notebooks](notebooks/) | Ordered Python, pandas and Jupyter workflows for quality checks, cleaning and analysis |
| [Processed data](data/processed/) | Planned location for checked indicator and chart tables |
| [Visualizations](visualizations/) | Editable chart files or code references and exported graphics |
| [Report](report/README.md) | PDF outline, [About the data](report/about-the-data.md) and submission checks |
| [AI log](ai/README.md) | Actual interactions, verification and conversation records for Appendix A |

## Initial exploration

Open [01 · Initial exploration](notebooks/01_initial_exploration.ipynb) to review saved outputs. Sections 1–2 explore the Eurostat regional and national tables. Section 3 checks numeric completeness, residence totals and agreement between the regional and national figures. Section 4 explores ISTAT columns, destination codes, residence categories and arrival counts. Sections 5–6 explore Lombardia and Piemonte from CKAN. Section 7 compares all five files. All five archived CSVs are read locally. The notebook keeps the original years, labels, codes and flags.

Tested with Python 3.13.9, pandas 3.1.2 and JupyterLab 4.7.0. From the repository root, create a local environment once, then start JupyterLab.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pandas==3.1.2 jupyterlab==4.7.0
jupyter lab notebooks/01_initial_exploration.ipynb
```

For later sessions, activate the environment and run the last command. Select **Restart Kernel and Run All Cells** to reproduce the tables. No data downloads are needed.

## Cleaning in progress

Start from the original CSVs in [data/raw](data/raw/). Each dataset will have its own [cleaning notebook](docs/roadmap.md#cleaning-notebooks) and an entry in the shared [Exercise 4 log](exercises/04-cleaning-report.md). The preliminary [indicator tables described here](docs/data-trail.md) will need to be regenerated and checked after cleaning decisions are finalized.

## Source checks

Run `python3 scripts/validate_istat.py` to check the [ISTAT snapshot](data/raw/istat/2026-12-17/). See [Exercise 3](exercises/03-opensdmx.md#istat-arrivals-for-q1) for download instructions.

Run `python3 scripts/validate_eurostat.py` to check the archived Eurostat snapshot offline. The [OpenSDMX guide](exercises/03-opensdmx.md) explains how to download a fresh copy and reproduce the checks.

Run `python3 exercises/check_ckan.py` from the repository root to reproduce the preliminary [coverage checks](data/README.md). The CKAN files remain supplementary and do not enter these indicators.

## Sources and licences

The [source register](data/README.md) links the Eurostat and ISTAT tables retrieved with OpenSDMX and the regional datasets found through CKAN to their respective reuse terms and chart credits.

**Proposed licence for the original report and visualizations** — [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). This would allow sharing and adaptation, including commercial reuse, with attribution. The author has yet to adopt a licence. The proposal excludes third-party data, software and project code.
