# Exercise 3 · Retrieving tourism statistics with OpenSDMX

**16–17 December 2026** · Extraction and coverage checks completed under the available exercise description. Independent student verification remains pending.

## Which series did I need?

I needed arrivals and overnight stays for the same destinations and months. I also wanted an independently published national total to check the sum of regional nights.

## Eurostat overnight stays

Searching Eurostat with `uvx opensdmx@0.35.0 search "nights spent"` identified the regional table. The project's two selected tables provide a regional comparison and a directly published national series. Eurostat's [occupancy methodology](https://ec.europa.eu/eurostat/cache/metadata/en/tour_occ_esms.htm) defines overnight stays by guest and night. A guest staying three nights contributes three overnight stays.

| Source and data browser | Time encoding | Archived response |
| --- | --- | --- |
| [TOUR_OCC_NIN2M](https://ec.europa.eu/eurostat/databrowser/view/tour_occ_nin2m/default/table) · NUTS 2 by month | Annual reporting frequency `A`, year in `TIME_PERIOD`, month in `M01`–`M12` | [Regional CSV](../data/raw/eurostat/2026-12-16/tour_occ_nin2m.csv) |
| [TOUR_OCC_NIM](https://ec.europa.eu/eurostat/databrowser/view/tour_occ_nim/default/table) · national monthly series | Monthly frequency `M`, `TIME_PERIOD` from `2020-01` through `2025-12` | [National CSV](../data/raw/eurostat/2026-12-16/tour_occ_nim.csv) |

Both requests select `unit=NR` for counts and `nace_r2=I551-I553` for hotels and similar establishments, holiday and other short-stay accommodation, and camping grounds and parks for recreational vehicles or trailers. Residence refers to where guests live. `DOM` means resident in Italy, `FOR` resident abroad and `TOTAL` all residences. A visitor from Sicily staying in Lombardy is domestic. The total is already published and must not be added to its components.

The regional request selects only the twelve named months at source, excluding the annual total. Bolzano/Bozen (`ITH1`) and Trento (`ITH2`) remain separate. The national request selects Italy (`IT`) directly. No units were merged.

## Reproduce from the repository root

Use Python 3.11 or later and [uv](https://docs.astral.sh/uv/). Tested with Python 3.13.9 and [OpenSDMX 0.35.0](https://github.com/ondata/opensdmx). The offline validator needs only Python.

```bash
python3 scripts/validate_eurostat.py
```

To inspect the catalogue and repeat the download in a new directory, run the following. Choose a fresh directory name on subsequent runs. The downloader refuses to overwrite an existing folder.

```bash
uvx opensdmx@0.35.0 info TOUR_OCC_NIN2M
uvx opensdmx@0.35.0 info TOUR_OCC_NIM
uvx opensdmx@0.35.0 constraints TOUR_OCC_NIN2M geo
uv run scripts/download_eurostat.py --out data/raw/eurostat/recheck
python3 scripts/validate_eurostat.py data/raw/eurostat/recheck
```

The [downloader](../scripts/download_eurostat.py) loads the dimensions from OpenSDMX, sets filters and uses its lower-level SDMX request function to save the CSV response before dataframe conversion. It archives the dataflow and structure XML for each table and downloads the shared methodology page directly from Eurostat. The [manifest](../data/raw/eurostat/2026-12-16/manifest.json) records the URLs, UTC times, SHA-256 hashes, query parameters and all 21 Italian regional codes with their names. A fresh request can reflect later revisions.

## Validation of the archived files

The [validator](../scripts/validate_eurostat.py) compares the requested regional codes with Eurostat's available four-character Italian geographic codes. It checks every expected combination of geography, time, residence, frequency, unit and accommodation category, then checks the observation field separately. A zero is a recorded value. An absent row and a present row with a blank value generate different messages.

| Check | Regional | National |
| --- | ---: | ---: |
| Geographic units | 21 | 1 |
| Months per unit and residence group | 72 | 72 |
| Residence groups | 3 | 3 |
| Expected rows | 4,536 | 216 |
| Received rows | 4,536 | 216 |
| Absent combinations | 0 | 0 |
| Unexpected combinations | 0 | 0 |
| Duplicate combinations | 0 | 0 |
| Missing observation values | 0 | 0 |
| Populated observation or confidentiality flags | 0 | 0 |

All seven response checksums passed. A second retrieval returned byte-identical CSVs. A temporary copy with deliberately altered records triggered reports for missing, duplicate and unexpected keys, a blank observation, a flag and a checksum mismatch. No test alterations were made to the archived files.

The two CSVs report different release dates in the `LAST UPDATE` column, 20 October 2026 for regional data and 30 November 2026 for national data. The checks establish coverage. They do not establish numerical agreement between national and regional series. No observations were changed, imputed or aggregated.

## Independent review

In the two browser links above, match the unit, accommodation category and residence filters. Compare a regional row such as `ITC4`, `2020`, `M01`, `DOM` and a national row such as `IT`, `2025-12`, `FOR` to the corresponding CSV values and flags. Record the date, selections and any differences in the [AI log](../ai/README.md). Check for a newer Eurostat release if a value differs.

See the [source register](../data/README.md) for attribution and reuse terms.

## ISTAT arrivals

On 17 December 2026 OpenSDMX 0.35.0 retrieved [monthly guest arrivals](../data/raw/istat/2026-12-17/arrivals.csv) from ISTAT flow `122_54_DF_DCSC_TUR_3` (IT1, version 1.0). The [download script](../scripts/download_istat.py) selects provider `istat`, checks the dimension order in the [structure and code lists](../data/raw/istat/2026-12-17/metadata.xml), builds the key with `make_url_key` and uses `sdmx_request` to preserve the original response. The [manifest](../data/raw/istat/2026-12-17/manifest.json) records filters, URLs, UTC times and SHA-256 checksums.

The request selects monthly unadjusted arrivals (`AR`) in accommodation group `551_553` across 21 areas, January 2020 through December 2025. In `COUNTRY_RES_GUESTS`, `IT` means residents of Italy, `WRL_X_ITA` residents abroad and `WORLD` all origins. Use only `WORLD` for overall arrivals in Q1–Q3. It already includes both residence groups. Keep the original ISTAT codes until [geographical alignment](../docs/data-trail.md#istat-arrivals).

The [offline check](../scripts/validate_istat.py) found 4,536 observations, one per area, month and residence category. All counts were present and numeric. All 1,512 residence sums matched the published totals. All `OBS_STATUS` fields were blank. Independent student review remains pending.

Run the offline check from the repository root with `python3 scripts/validate_istat.py`. To retrieve and check a fresh copy, use an unused folder. These commands require uv for the download.

```bash
uv run scripts/download_istat.py --out /tmp/istat-arrivals-repeat
python3 scripts/validate_istat.py /tmp/istat-arrivals-repeat
```

Without `--out`, the download uses the current UTC date under `data/raw/istat/` and refuses to replace an existing folder.
