# 2 · About the data

## Datasets

The project measures **overnight stays** in hotels, holiday and other short-stay accommodation, and campsites and similar facilities. One guest staying three nights contributes three overnight stays. Day trips fall outside this measure.

Eurostat publishes both tables. I used OpenSDMX to retrieve monthly counts (`NR`) for accommodation group `I551-I553` from January 2020 to December 2025. Each series distinguishes guests living in Italy (`DOM`), guests living abroad (`FOR`) and all guests (`TOTAL`). Residence refers to where guests live, regardless of citizenship.

| Dataset | Extract used in the initial checks |
| --- | --- |
| [Regional overnight stays · TOUR_OCC_NIN2M](https://ec.europa.eu/eurostat/databrowser/view/tour_occ_nin2m/default/table) | 4,536 observations across all 21 Italian NUTS 2 destinations. Each row gives the number of nights for one destination, year, month and residence category. Bolzano/Bozen and Trento appear separately. |
| [National overnight stays · TOUR_OCC_NIM](https://ec.europa.eu/eurostat/databrowser/view/tour_occ_nim/default/table) | 216 observations for Italy (`IT`). Each row gives the published national count for one year-month and residence category. This series provides the national comparison for the winter question. |

## Quality and limits

The [initial checks](../notebooks/01_initial_exploration.ipynb) found all 72 months in every series, with no missing counts or duplicate observation keys. Both status fields were blank throughout. Domestic and foreign nights added up to the published total in every comparison. The 21 regional totals matched Italy’s national figure in each month.

[Italy’s metadata, sections 5, 13 and 15](https://ec.europa.eu/eurostat/cache/metadata/EN/tour_occ_esmssp_it.htm), describe how provisional figures can be estimated when providers do not respond and how changes in accommodation classifications can interrupt regional series. The report refers to 2021. It does not identify which observations, if any, were affected across 2020–2025. Blank flags and matching totals cannot rule out these issues.

## Cleaning and merge

The [cleaning log](../exercises/04-cleaning-report.md) is in progress. The original files remain unchanged.

## Why these sources

The [CKAN search](../exercises/02-ckan.md) found provincial arrivals and overnight stays for Lombardy (2019–2025) and Piedmont (2020–2023). Neither file covers all Italian destinations. Eurostat provides the same measure across all 21 units and a national series for the full six years. The CKAN files remain supplementary exploration material.
