# Data sources, retrieval tools and licences

The first four sources were accessed on 16 December 2026. OpenSDMX 0.35.0 retrieved the two Eurostat tables. The CKAN MCP search identified the two regional datasets archived for Exercise 2.

## Eurostat data for the regional and national comparisons

### Source 1 · Nights spent at tourist accommodation establishments by month and NUTS 2 region (from 2020 onwards)

**Published by:** Eurostat · **Data page:** [TOUR_OCC_NIN2M](https://ec.europa.eu/eurostat/databrowser/view/tour_occ_nin2m/default/table) · [DOI 10.2908/TOUR_OCC_NIN2M](https://doi.org/10.2908/TOUR_OCC_NIN2M)

**Licence:** Eurostat free reuse policy for statistical data and metadata. The notice gives no separate licence version for this table.

**Terms of use:** Eurostat allows publication of the Italian extract in the repository and reuse in charts with source acknowledgement. Identify modifications and state that Eurostat bears no responsibility for them. · [Eurostat copyright and reuse notice](https://ec.europa.eu/eurostat/web/main/help/copyright-notice)

**Written permission:** Not needed for this use under the published terms.

### Source 2 · Nights spent at tourist accommodation establishments – monthly data

**Published by:** Eurostat · **Data page:** [TOUR_OCC_NIM](https://ec.europa.eu/eurostat/databrowser/view/tour_occ_nim/default/table) · [DOI 10.2908/TOUR_OCC_NIM](https://doi.org/10.2908/TOUR_OCC_NIM)

**Licence:** Eurostat free reuse policy for statistical data and metadata. The notice gives no separate licence version for this table.

**Terms of use:** The national series may be shared in the repository and adapted for charts with credit to Eurostat. Disclose changes and state that Eurostat bears no responsibility for them. · [Eurostat copyright and reuse notice](https://ec.europa.eu/eurostat/web/main/help/copyright-notice)

**Written permission:** Not needed for this use under the published terms.

## Supplementary datasets archived for Exercise 2

### Source 3 · Flussi turistici per mese nelle province lombarde

**Published by:** Regione Lombardia · **Data page:** [Regional portal, xzck-giqt](https://www.dati.lombardia.it/d/xzck-giqt) · [National catalogue record](https://www.dati.gov.it/view-dataset/dataset?id=511cf2de-57ea-4547-bdee-4555e1ec3677)

**Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0) as stated for the CSV in the national catalogue. The [regional portal policy](https://www.dati.lombardia.it/legale/normativa) names Italian Open Data License 2.0 (IODL 2.0) as its default, subject to exceptions.

**Terms of use:** Both notices allow redistribution and adaptation with credit. Credit Regione Lombardia and Polis Lombardia – ISTAT, link the original dataset and licence, and identify any changes. · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [Regional terms](https://www.dati.lombardia.it/legale/normativa) · [Catalogue terms](https://www.dati.gov.it/note-legali)

**Written permission:** Not needed for attributed repository publication and visualization under either notice.

### Source 4 · Arrivi, presenze, pernottamenti mensili in Piemonte

**Published by:** Regione Piemonte · **Data page:** [National catalogue record](https://www.dati.gov.it/view-dataset/dataset?id=917aabd7-1b3d-4dac-adfe-dc09c30ee917) · [Publisher metadata, resource 30734](https://api.smartdatanet.it/metadataapi/api/v02/detail/Flussi_turistici_api4_endpoint5_30734)

**Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0), confirmed in the publisher metadata and catalogue record.

**Terms of use:** The CSV may be redistributed in the repository and adapted into charts. Credit Regione Piemonte, link the dataset and licence, and identify any changes. · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [Catalogue terms](https://www.dati.gov.it/note-legali)

**Written permission:** Not needed for this use under CC BY 4.0.

## ISTAT arrivals for the summer comparison

### Source 5 · Monthly guest arrivals by accommodation type

**Published by** Istituto Nazionale di Statistica (ISTAT) · [Survey page](https://www.istat.it/informazioni-sulla-rilevazione/movimento-dei-clienti-negli-esercizi-ricettivi/) · [Selected data (CSV)](https://esploradati.istat.it/SDMXWS/rest/data/IT1,122_54_DF_DCSC_TUR_3,1.0/M.ITC1+ITC2+ITC3+ITC4+ITD1+ITD2+ITD3+ITD4+ITD5+ITE1+ITE2+ITE3+ITE4+ITF1+ITF2+ITF3+ITF4+ITF5+ITF6+ITG1+ITG2.AR.N.ALL.551_553.IT+WRL_X_ITA+WORLD.ALL.ALL.ALL.TOT?startPeriod=2020-01&endPeriod=2025-12&format=csv) · Flow `122_54_DF_DCSC_TUR_3`, version 1.0, retrieved 17 December 2026 with OpenSDMX 0.35.0.

**Licence** · [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). [ISTAT Open Data](https://www.istat.it/dati/open-data/) covers the dissemination databases.

**Terms of use** · [ISTAT’s legal notice](https://www.istat.it/note-legali/) permits redistribution in the repository and adaptation for charts. Credit ISTAT, link the licence and identify changes. Avoid implying endorsement or imposing additional restrictions.

**Written permission** · No separate permission is needed for these uses under CC BY 4.0.

## How the datasets were found

In [Exercise 2](../exercises/02-ckan.md), searches of the Italian CKAN catalogue identified the two regional datasets. In [Exercise 3](../exercises/03-opensdmx.md), a search for `nights spent` in [OpenSDMX](https://github.com/ondata/opensdmx) identified the regional Eurostat table. Both Eurostat tables were inspected and retrieved through OpenSDMX with explicit geography, time, residence, unit and accommodation filters. A search for “Movimento dei clienti” with the ISTAT provider identified the monthly arrivals flow. The [OpenSDMX 0.35.0 package](https://pypi.org/project/opensdmx/0.35.0/) declares MIT for its software. This licence applies to the software only.

## Chart credits for the report

Use the relevant source line below and replace the bracketed text with the actual charting tool and any changes. For a chart combining both Eurostat tables, include both DOIs. Keep the licence link in the PDF.

For a Q1 comparison, include both the ISTAT arrivals and Eurostat regional nights credits.

- **Regional arrivals** — ISTAT, [monthly guest arrivals](https://www.istat.it/informazioni-sulla-rilevazione/movimento-dei-clienti-negli-esercizi-ricettivi/), `122_54_DF_DCSC_TUR_3`, accessed 17 December 2026 · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [Changes] · Chart by Maira Usman using [tool].
- **Regional nights** — Eurostat, [10.2908/TOUR_OCC_NIN2M](https://doi.org/10.2908/TOUR_OCC_NIN2M), accessed 16 December 2026 · [Eurostat reuse policy](https://ec.europa.eu/eurostat/web/main/help/copyright-notice) · Retrieved with OpenSDMX · Chart by Maira Usman using [tool].
- **National nights** — Eurostat, [10.2908/TOUR_OCC_NIM](https://doi.org/10.2908/TOUR_OCC_NIM), accessed 16 December 2026 · [Eurostat reuse policy](https://ec.europa.eu/eurostat/web/main/help/copyright-notice) · Retrieved with OpenSDMX · Chart by Maira Usman using [tool].
- **If Eurostat values are transformed** — Maira Usman calculated [measure] from Eurostat data. Eurostat bears no responsibility for these calculations or their interpretation.

For either CKAN candidate, credit the publisher and linked dataset title above, include [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), describe any adaptations and name the charting tool. Only credit datasets actually used in that chart.

## Eurostat · accessed 16 December 2026

- [Eurostat, 10.2908/TOUR_OCC_NIN2M](https://doi.org/10.2908/TOUR_OCC_NIN2M) · Nights spent at tourist accommodation establishments by month and NUTS 2 region (from 2020 onwards). [Regional extract](raw/eurostat/2026-12-16/tour_occ_nin2m.csv).
- [Eurostat, 10.2908/TOUR_OCC_NIM](https://doi.org/10.2908/TOUR_OCC_NIM) · Nights spent at tourist accommodation establishments - monthly data. [Italy extract](raw/eurostat/2026-12-16/tour_occ_nim.csv).

[Original metadata and files](raw/eurostat/2026-12-16/) include both SDMX structures and dataflows, their version identifiers and the [reference methodology](raw/eurostat/2026-12-16/tour_occ_esms.htm). See the [request manifest](raw/eurostat/2026-12-16/manifest.json) for exact URLs, retrieval timestamps and geographic labels, and [Exercise 3](../exercises/03-opensdmx.md) for variable definitions, filters, checks and reproduction.

**Reuse terms** — [Eurostat’s copyright and free reuse notice](https://ec.europa.eu/eurostat/web/main/help/copyright-notice) permits reuse of published statistical data and metadata with source acknowledgement, subject to the listed exceptions. Credit Eurostat with the relevant dataset DOI and access date. Identify any changes and state that Eurostat is not responsible for the resulting analysis. The notice specifies CC BY 4.0 for website editorial content. No separate Creative Commons licence is assumed for these statistics.

## CKAN candidates retrieved 16 December 2026

The repository preserves unchanged publisher CSV responses under local filenames. The source entries above document the applicable terms and the difference between the Lombardy notices.

- **Regione Lombardia · Polis Lombardia – ISTAT** — [Flussi turistici per mese nelle province lombarde](https://www.dati.gov.it/view-dataset/dataset?id=511cf2de-57ea-4547-bdee-4555e1ec3677), publisher ID `xzck-giqt`. [Original snapshot](raw/ckan/lombardia.csv), comma-separated. The catalogue CSV link returned HTTP 410. Use the same dataset's [CSV API](https://www.dati.lombardia.it/resource/xzck-giqt.csv?$limit=500000) instead. The request limit of 500,000 exceeds the publisher metadata count of 75,172 at retrieval. Check this if refreshing.
- **Regione Piemonte** — [Arrivi, presenze, pernottamenti mensili in Piemonte](https://www.dati.gov.it/view-dataset/dataset?id=917aabd7-1b3d-4dac-adfe-dc09c30ee917), resource 30734. [Original snapshot](raw/ckan/piemonte.csv), semicolon-separated. [Full download](https://api.smartdatanet.it/api/Flussi_turistici_api4_endpoint5_30734/download/30734/all).

Both report monthly arrivals and visitor nights at province level. See [search notes](../exercises/02-ckan.md) for time coverage and category differences. No geographic or date filters were applied at download.

## CKAN reproduction

From the repository root, verify the archived snapshots and count observed months and province labels using Python 3 and its standard library.

```bash
sha256sum -c data/raw/ckan/SHA256SUMS
python3 exercises/check_ckan.py
```

To retrieve fresh copies without overwriting the originals, run these commands in a new empty directory. Live responses may change over time.

```bash
curl -fLsS 'https://www.dati.lombardia.it/resource/xzck-giqt.csv?$limit=500000' -o lombardia.csv
curl -fLsS 'https://api.smartdatanet.it/api/Flussi_turistici_api4_endpoint5_30734/download/30734/all' -o piemonte.csv
```

## ISTAT · accessed 17 December 2026

[Archived arrivals CSV](raw/istat/2026-12-17/arrivals.csv) · [Metadata and code lists](raw/istat/2026-12-17/metadata.xml) · [Request URLs, timestamps and checksums](raw/istat/2026-12-17/manifest.json) · [Reproduction and filters](../exercises/03-opensdmx.md#istat-arrivals-for-q1).

The [initial coverage check](../docs/data-trail.md#istat-arrivals-for-q1) on 16 December used temporary total-only extracts. The archived arrivals file includes all three residence categories.
