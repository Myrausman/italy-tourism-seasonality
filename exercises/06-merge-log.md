# Exercise 6 · Merging regional arrivals and overnight stays

Each row in the [merged CSV](../data/merged/regional_arrivals_nights.csv) pairs ISTAT arrivals with Eurostat overnight stays for the same destination, month and visitor residence group. All **4,536 observations** matched.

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

## 2. Merge results

| Check | Initial join | Saved CSV checked against both inputs |
| --- | ---: | ---: |
| Matched keys | 4,536 | 4,536 |
| ISTAT only | 0 | 0 |
| Eurostat only | 0 | 0 |
| Unmatched codes | None | None |
| Duplicate keys | 0 | 0 |
| Duplicate rows | 0 | 0 |
| Observations | 4,536 | 4,536 |

## 3. Corrections

No corrections were needed. [Exercise 4](04-cleaning-report.md) had already aligned the destination codes, month formats and residence labels. No rows were dropped or recoded. Both cleaned files had identical checksums before and after the merge.

## 4. Verification

The saved file covers 21 destinations × 72 months (January 2020 through December 2025) × 3 residence groups = **4,536 observations**. Every combination occurs once. The script reopened the CSV and compared all 4,536 arrivals and all 4,536 overnight stays with their source records by key. All values agreed.

For analysis, use either `TOTAL` or the two component groups. Adding all three would count visitors and nights twice.

### Five records for a manual check

The script selected these rows with `sample(n=5, random_state=42)`. Find each key in both input files and compare the two counts.

| geo | period | residence | arrivals | nights |
| --- | --- | --- | ---: | ---: |
| ITF3 | 2021-01 | TOTAL | 51,299 | 106,337 |
| ITF6 | 2022-03 | FOR | 2,858 | 11,831 |
| ITI3 | 2022-06 | TOTAL | 381,552 | 1,565,168 |
| ITH3 | 2021-01 | TOTAL | 111,283 | 489,229 |
| ITG2 | 2020-05 | DOM | 6,387 | 23,837 |

AI assisted with the merge and automated checks. The independent verification was subsequently completed by comparing the merged dataset against both original cleaned datasets. All 4,536 records matched by key, and all arrivals and overnight stays values agreed with their corresponding source records. The five selected sample records were also checked manually. No unmatched records, duplicate keys, missing values or value discrepancies were found.