# Exercise 2 · Finding tourism data with CKAN MCP

## What I wanted to find

I wanted monthly arrivals and overnight stays for all Italian regions from January 2020 to December 2025. On 16 December 2026, I used Codex with `ckan-mcp-server` to search Italy’s national open data catalogue.

## How I searched

I searched [Italy’s national open data portal](https://www.dati.gov.it/) using `ckan_package_search`. The Italian terms *arrivi* and *presenze* refer to arrivals and overnight stays.

| Search terms | Filter | Catalogue matches |
| --- | --- | ---: |
| `movimento clienti esercizi ricettivi` | None | 75 |
| `presenze turistiche mensili` | None | 180 |
| `arrivi presenze mese` | `res_format:CSV` | 314 |

The search covered the first 30 results for each query. I used `ckan_package_show` to check the publisher, geographic coverage, licence and download links of promising datasets. A separate search for `presenze turistiche` on [Tuscany’s portal](https://dati.toscana.it/) returned one dataset about tourism zones in Florence.

## What the downloads covered

Two datasets from the national portal contained monthly figures by destination province. Both catalogue records list [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [source register](../data/README.md) also documents Lombardy’s different portal default and the attribution requirements.

| Dataset and publisher | Downloaded coverage | Available data |
| --- | --- | --- |
| [Flussi turistici per mese nelle province lombarde](https://www.dati.gov.it/view-dataset/dataset?id=511cf2de-57ea-4547-bdee-4555e1ec3677) · Regione Lombardia | 2019–2025, 12 provinces per month | Arrivals and overnight stays by visitor origin and accommodation type |
| [Arrivi, presenze, pernottamenti mensili in Piemonte](https://www.dati.gov.it/view-dataset/dataset?id=917aabd7-1b3d-4dac-adfe-dc09c30ee917) · Regione Piemonte | 2020–2023, 8 provinces per month | Arrivals and overnight stays split by resident and non-resident visitors |

The [downloaded files](../data/README.md) were checked with a [Python script](check_ckan.py). Lombardy covers all 72 months of the study period. Piedmont covers 48 months, ending in December 2023.

## Why I chose other files for the regional comparison

I could compare these two regions over 2020–2023. My search did not identify one file covering all 21 destinations for the full six years. I kept the provincial downloads for this exercise and used ISTAT and Eurostat for the national and regional analysis.
