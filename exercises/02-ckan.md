# Exercise 2 · Finding tourism data with CKAN MCP

On 16 December 2026, I used Codex with `ckan-mcp-server` to look for monthly tourist arrivals and overnight stays across Italian regions from 2020 to 2025.

## How I used CKAN

I searched [Italy’s national open data portal](https://www.dati.gov.it/) using `ckan_package_search`. The Italian terms *arrivi* and *presenze* refer to arrivals and overnight stays.

| Search terms | Filter | Catalogue matches |
| --- | --- | ---: |
| `movimento clienti esercizi ricettivi` | None | 75 |
| `presenze turistiche mensili` | None | 180 |
| `arrivi presenze mese` | `res_format:CSV` | 314 |

The search covered the first 30 results for each query. I used `ckan_package_show` to check the publisher, geographic coverage, licence and download links of promising datasets. A separate search for `presenze turistiche` on [Tuscany’s portal](https://dati.toscana.it/) returned one dataset about tourism zones in Florence.

## What I found

Two datasets from the national portal contained monthly figures by destination province. Both catalogue records list [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [source register](../data/README.md) also documents Lombardy’s different portal default and the attribution requirements.

| Dataset and publisher | Downloaded coverage | Available data |
| --- | --- | --- |
| [Flussi turistici per mese nelle province lombarde](https://www.dati.gov.it/view-dataset/dataset?id=511cf2de-57ea-4547-bdee-4555e1ec3677) · Regione Lombardia | 2019–2025, 12 provinces per month | Arrivals and overnight stays by visitor origin and accommodation type |
| [Arrivi, presenze, pernottamenti mensili in Piemonte](https://www.dati.gov.it/view-dataset/dataset?id=917aabd7-1b3d-4dac-adfe-dc09c30ee917) · Regione Piemonte | 2020–2023, 8 provinces per month | Arrivals and overnight stays split by resident and non-resident visitors |

The [downloaded files](../data/README.md) were checked with a [Python script](check_ckan.py). Lombardy covers all 72 months of the study period. Piedmont covers 48 months, ending in December 2023. Together, these files allow a comparison of two regions during 2020–2023. The search did not identify a single dataset covering all Italian destination regions.

## Decision after extraction

I downloaded and checked both provincial files for this optional exercise. My questions compare regions and Italy as a whole. Eurostat and ISTAT already cover all 21 areas for 2020–2025, so I decided to spend my remaining time on those comparisons. I kept the original downloads and coverage checks here and excluded the provincial files from the project cleaning plan and analysis.
