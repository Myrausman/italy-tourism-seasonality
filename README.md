# Beyond Summer: Visualizing Tourism Seasonality Across Italian Regions (2020–2025)

Individual Data Visualization project · MSc in Data Science · University of Milano-Bicocca · 2026/27

**Current stage** — [Exercises 1–3](exercises/README.md) are complete under the available instructions. The [initial exploration notebook](notebooks/01_initial_exploration.ipynb) profiles all four raw datasets separately. I am working through [Exercise 4](exercises/04-cleaning-report.md). The existing working copies and indicators are preliminary. No charts or trend interpretations have been produced.

## Current research questions

1. Which Italian NUTS 2 regions depend most on summer tourism, measured by the share of annual overnight stays in June–August?
2. How do Lombardy’s monthly shares of annual overnight stays compare with those of Liguria and Puglia?
3. How did winter tourism evolve nationally and regionally from winter 2020/21 to winter 2024/25, in nights and as a share of annual nights?
4. Which regions have the lowest annual coefficient of variation (CV) across the twelve monthly overnight-stay totals?

The [measurement decisions](docs/indicator-options.md) cover 2020–2025 with a separate 2022–2025 comparison. RQ3 uses complete December–February seasons, giving five winters in the full period and three in the shorter period. Winter shares use July–June totals. Summer shares, monthly profiles and the annual CV use January–December.

## Repository guide

| Location | Purpose |
| --- | --- |
| [Roadmap](docs/roadmap.md) | Stages, methodological choices and checks |
| [Exercise tracker](exercises/README.md) | Status and links to evidence |
| [Source register](data/README.md) | Provenance, terms of use and acquisition instructions |
| [Raw data](data/raw/) | Unchanged originals where redistribution is permitted |
| [Cleaned data](data/cleaned/) | Earlier trial copies, pending replacement |
| [Notebooks](notebooks/) | Ordered Python, pandas and Jupyter workflows for quality checks, cleaning and analysis |
| [Processed data](data/processed/) | Reproducible outputs, including the table behind each chart |
| [Visualizations](visualizations/) | Editable chart files or code references and exported graphics |
| [Report](report/README.md) | PDF outline, [About the data](report/about-the-data.md) and submission checks |
| [AI log](ai/README.md) | Actual interactions, verification and conversation records for Appendix A |

## Initial exploration

Open [01 · Initial exploration](notebooks/01_initial_exploration.ipynb) to review saved outputs. Sections 1–2 explore the Eurostat regional and national tables. Section 3 checks numeric completeness, residence totals and agreement between the regional and national figures. Sections 4–5 explore Lombardia and Piemonte from CKAN. Section 6 compares all four files. All four archived CSVs are read locally. The notebook keeps the original years, labels, codes and flags.

Tested with Python 3.13.9, pandas 3.1.2 and JupyterLab 4.7.0. From the repository root, create a local environment once, then start JupyterLab.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pandas==3.1.2 jupyterlab==4.7.0
jupyter lab notebooks/01_initial_exploration.ipynb
```

For later sessions, activate the environment and run the last command. Select **Restart Kernel and Run All Cells** to reproduce the tables. No data downloads are needed.

## Cleaning in progress

Start from the original CSVs in [data/raw](data/raw/). The [working notebook](notebooks/02a_cleaning.ipynb) is being revised one dataset at a time. The existing [indicator tables](data/processed/README.md) will need to be regenerated and checked after cleaning decisions are finalized.

## Source checks

Run `python3 scripts/validate_eurostat.py` to check the archived Eurostat snapshot offline. The [OpenSDMX guide](exercises/03-opensdmx.md) explains how to download a fresh copy and reproduce the checks.

Run `python3 exercises/check_ckan.py` from the repository root to reproduce the preliminary [coverage checks](data/README.md). The CKAN files remain supplementary and do not enter these indicators.

## Sources and licences

The [source register](data/README.md) links the Eurostat tables retrieved with OpenSDMX and the regional datasets found through CKAN to their respective reuse terms and chart credits.

**Proposed licence for the original report and visualizations** — [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). This would allow sharing and adaptation, including commercial reuse, with attribution. The author has yet to adopt a licence. The proposal excludes third-party data, software and project code.
