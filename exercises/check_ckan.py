"""Inspect the two original CKAN search candidates without changing them."""
import csv
from collections import defaultdict
from pathlib import Path

raw = Path(__file__).resolve().parents[1] / "data" / "raw" / "ckan"
for region, delimiter, province in [
    ("lombardia", ",", "provincia"),
    ("piemonte", ";", "istat_provincia"),
]:
    provinces = defaultdict(set)
    years = set()
    rows = target_rows = 0
    with (raw / f"{region}.csv").open(encoding="utf-8-sig", newline="") as source:
        for record in csv.DictReader(source, delimiter=delimiter):
            rows += 1
            year = int(record["anno"])
            years.add(year)
            if 2020 <= year <= 2025:
                target_rows += 1
                provinces[year, record["mese"]].add(record[province])
    print(region, sorted(years), rows, "rows in file")
    print(target_rows, "target rows,", len(provinces), "distinct year-months")
    print("Province counts per month:", sorted({len(p) for p in provinces.values()}))
    print("Distinct labels:", sorted(set().union(*provinces.values())))
