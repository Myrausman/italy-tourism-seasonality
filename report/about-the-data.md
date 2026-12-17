# 2 · About the data

## Datasets

The project measures **guest arrivals and overnight stays** in hotels, holiday and other short-stay accommodation, and campsites and similar facilities. One guest staying three nights at one establishment contributes one arrival and three overnight stays. Guests checking into multiple establishments can be counted more than once. Day trips and unpaid stays with relatives are outside these series.

Eurostat publishes the two overnight-stay tables. I used OpenSDMX to retrieve monthly counts (`NR`) for accommodation group `I551-I553` from January 2020 to December 2025. Each series distinguishes guests living in Italy (`DOM`), guests living abroad (`FOR`) and all guests (`TOTAL`). Residence refers to where guests live, regardless of citizenship.

| Dataset | Extract used in the initial checks |
| --- | --- |
| [Regional overnight stays · TOUR_OCC_NIN2M](https://ec.europa.eu/eurostat/databrowser/view/tour_occ_nin2m/default/table) | 4,536 observations across all 21 Italian NUTS 2 destinations. Each row gives the number of nights for one destination, year, month and residence category. Bolzano/Bozen and Trento appear separately. |
| [National overnight stays · TOUR_OCC_NIM](https://ec.europa.eu/eurostat/databrowser/view/tour_occ_nim/default/table) | 216 observations for Italy (`IT`). Each row gives the published national count for one year-month and residence category. This series provides the national comparison for the winter question. |
| [ISTAT regional arrivals · 122_54_DF_DCSC_TUR_3](../data/raw/istat/2026-12-17/arrivals.csv) | 4,536 monthly observations across the same 21 areas from January 2020 through December 2025. Each row gives arrivals for one destination, month and residence category. The extract covers residents of Italy (`IT`), residents abroad (`WRL_X_ITA`) and all origins (`WORLD`). |

Q1 will compare the summer share of ISTAT arrivals (`WORLD`) with the summer share of Eurostat nights (`TOTAL`). This distinguishes when guests check in from how many nights they spend.

## Quality and limits

The [initial checks](../notebooks/01_initial_exploration.ipynb) found all 72 months in every series, with no missing counts or duplicate observation keys. Both Eurostat status fields were blank throughout. Domestic and foreign nights added up to the published total in every comparison. The 21 regional totals matched Italy’s national figure in each month.

The [ISTAT checks](../exercises/03-opensdmx.md#istat-arrivals-for-q1) found that domestic and foreign arrivals matched the published totals in all 1,512 area-months. Sixteen columns were entirely blank, including status and notes. All arrival counts were present.

[Italy’s metadata, sections 5, 13 and 15](https://ec.europa.eu/eurostat/cache/metadata/EN/tour_occ_esmssp_it.htm), describe how provisional figures can be estimated when providers do not respond and how changes in accommodation classifications can interrupt regional series. The report refers to 2021. It does not identify which observations, if any, were affected across 2020–2025. Blank flags and matching totals cannot rule out these issues.

## Cleaning and merge

The [cleaning log](../exercises/04-cleaning-report.md) is in progress. The original files remain unchanged. Nine [destination codes](../docs/data-trail.md#istat-arrivals-for-q1) differ between ISTAT and Eurostat. No join has been performed.

## Why these sources

The [CKAN search](../exercises/02-ckan.md) found provincial arrivals and overnight stays for Lombardy (2019–2025) and Piedmont (2020–2023). Neither file covers all Italian destinations. Eurostat provides the same measure across all 21 units and a national series for the full six years. The CKAN files remain supplementary exploration material.
