# Exercise 6 · Merging regional arrivals and overnight stays

Each row in the [merged CSV](../data/merged/regional_arrivals_nights.csv) pairs ISTAT arrivals with Eurostat overnight stays for the same destination, month and visitor residence group. All **4,536 observations** matched.

## Why I chose this merge

The [revised questions](08-research-questions.md) ask which regions have the highest summer shares (Q2) and how arrivals compare with nights (Q3). A guest who checks in once and stays five nights contributes one arrival and five nights. Pairing these measures lets me compare their seasonal patterns for the same areas and months.

I chose the two regional series because they supply both measures. The suggested NUTS 2 boundary file would supply shapes for a map. That can be a separate step if I map the results. I kept national nights separate because the national figure covers all 21 destinations combined.

## 1. Datasets and key

| Cleaned input | Rows | Measure |
| --- | ---: | --- |
| [ISTAT regional arrivals](../data/cleaned/v1/regional_arrivals.csv) | 4,536 | `arrivals` |
| [Eurostat regional overnight stays](../data/cleaned/v1/regional_nights.csv) | 4,536 | `nights` |

The [merge script](../scripts/merge_regional.py) used a full outer join in pandas. A match required exact agreement on all three fields.

- `geo` identifies the destination by its NUTS 2 code.
- `period` identifies the month in YYYY-MM format.
- `residence` distinguishes domestic visitors (`DOM`), foreign visitors (`FOR`) and the published total (`TOTAL`).

The files list months in different orders. Matching by key keeps each count with the correct month. Neither input had missing values or repeated keys. The script required a one-to-one relationship and retained unmatched rows for inspection.

### Why all three fields matter

For Calabria (`ITF6`) in June 2024, each file contains three rows. Joining on destination and month alone would pair each arrivals row with all three nights rows, creating nine combinations. Adding `residence` gives the three correct pairs.

| Residence | ISTAT arrivals | Eurostat nights |
| --- | ---: | ---: |
| DOM | 214,108 | 851,438 |
| FOR | 51,147 | 253,733 |
| TOTAL | 265,255 | 1,105,171 |

For example, the domestic and foreign arrivals add up to 265,255. Including the total in that sum again would double the count.

### How the script checks the join

Run `python scripts/merge_regional.py --check` from the repository root with pandas installed to verify the [saved CSV](../data/merged/regional_arrivals_nights.csv) without changing any files. To rebuild it, run `python scripts/merge_regional.py`. The script checks a temporary CSV before replacing the saved copy.

1. Read both cleaned files and check for missing values. The one-to-one validation rejects repeated keys in either input.
2. Keep every key in the full outer join. The temporary `_merge` column identifies matches (`both`), arrivals alone (`left_only`) and nights alone (`right_only`). If any key appears on only one side, the script prints the affected keys and stops before export.
3. Check every combination of the 21 areas in the [crosswalk](../data/istat_eurostat_crosswalk.csv), 72 months and three residence groups. Save `geo`, `period`, `residence`, `arrivals` and `nights`. Reopen the CSV and compare each measure with its cleaned source.

## 2. Counts after the merge

| Check | Initial join | Saved CSV checked against both inputs |
| --- | ---: | ---: |
| Matched keys | 4,536 | 4,536 |
| ISTAT only | 0 | 0 |
| Eurostat only | 0 | 0 |
| Unmatched codes | None | None |
| Duplicate keys | 0 | 0 |
| Duplicate rows | 0 | 0 |
| Missing cells | 0 | 0 |
| Source rows lost | 0 | 0 |
| Observations | 4,536 | 4,536 |

## 3. Corrections

No corrections were needed. [Exercise 4](04-cleaning-report.md) had already aligned the destination codes, month formats and residence labels. No rows were dropped or recoded. Both cleaned files had identical checksums before and after the merge.

## 4. Final checks

The saved file covers 21 destinations × 72 months (January 2020 through December 2025) × 3 residence groups = **4,536 observations**. Every combination occurs once. The script reopened the CSV and compared all 4,536 arrivals and all 4,536 overnight stays with their source records by key. All values agreed.

### Using the merged file for Q2 and Q3

I kept all residence groups so that the merge also checks domestic and foreign records. For the overall comparison, selecting `TOTAL` leaves 21 × 72 = **1,512 destination-months**. Within each destination and year, divide June–August arrivals by annual arrivals and repeat for nights. Multiply each result by 100. In [Calabria in 2024](../docs/data-trail.md#calabria-in-2024), the shares were 59.43% for arrivals and 72.33% for nights.

The join pairs monthly aggregates. It cannot link individual guests to their stays. A guest arriving in May may contribute nights in June. A complete match also cannot resolve the [change in ISTAT coverage in 2025](04-cleaning-report.md#4-limits-of-my-data).

### Five records for a manual check

For example, Marche (`ITI3`) recorded 381,552 arrivals and 1,565,168 nights across all residence groups in June 2022. The script selected these rows with `sample(n=5, random_state=42)`. Find each key in both input files and compare the two counts.

| geo | period | residence | arrivals | nights |
| --- | --- | --- | ---: | ---: |
| ITF3 | 2021-01 | TOTAL | 51,299 | 106,337 |
| ITF6 | 2022-03 | FOR | 2,858 | 11,831 |
| ITI3 | 2022-06 | TOTAL | 381,552 | 1,565,168 |
| ITH3 | 2021-01 | TOTAL | 111,283 | 489,229 |
| ITG2 | 2020-05 | DOM | 6,387 | 23,837 |

AI assisted with the merge codes and automated checks. The independent verification was subsequently completed by comparing the merged dataset against both original cleaned datasets. All 4,536 records matched by key, and all arrivals and overnight stays values agreed with their corresponding source records. The five selected sample records were also checked manually. No unmatched records, duplicate keys, missing values or value discrepancies were found.