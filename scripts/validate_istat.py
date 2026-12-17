"""Check an archived ISTAT response offline, without modifying the files."""
import argparse
import csv
import hashlib
import json
from collections import Counter
from itertools import product
from pathlib import Path

SNAPSHOT = Path(__file__).resolve().parents[1] / "data/raw/istat/2026-12-17"
AREAS = """ITC1 ITC2 ITC3 ITC4 ITD1 ITD2 ITD3 ITD4 ITD5 ITE1 ITE2 ITE3 ITE4
           ITF1 ITF2 ITF3 ITF4 ITF5 ITF6 ITG1 ITG2""".split()
MONTHS = [f"{year}-{month:02}" for year in range(2020, 2026) for month in range(1, 13)]
RESIDENCES = ["IT", "WRL_X_ITA", "WORLD"]


def validate(folder):
    manifest = json.loads((folder / "manifest.json").read_text())
    for name in ("arrivals.csv", "metadata.xml"):
        digest = hashlib.sha256((folder / name).read_bytes()).hexdigest()
        if digest != manifest["files"][name]["sha256"]:
            raise ValueError(f"Checksum mismatch for {name}")

    with (folder / "arrivals.csv").open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))
    print("Rows:", len(rows), "Expected:", len(AREAS) * len(MONTHS) * len(RESIDENCES))
    print("Residence:", Counter(row["COUNTRY_RES_GUESTS"] for row in rows))
    print("Observation flags:", Counter(row["OBS_STATUS"] for row in rows))
    fixed = {k: v for k, v in manifest["filters"].items() if isinstance(v, str)}
    counts = Counter()
    values = {}
    invalid, wrong_series = [], []
    for row in rows:
        key = row["REF_AREA"], row["TIME_PERIOD"], row["COUNTRY_RES_GUESTS"]
        counts[key] += 1
        if any(row[k] != v for k, v in fixed.items()):
            wrong_series.append(key)
        value = row["OBS_VALUE"]
        if value and value.isdecimal():
            values[key] = int(value)
        else:
            invalid.append((key, value))

    expected = set(product(AREAS, MONTHS, RESIDENCES))
    issues = {
        "Missing keys": sorted(expected - counts.keys()),
        "Unexpected keys": sorted(counts.keys() - expected),
        "Duplicate keys": [k for k in counts if counts[k] > 1],
        "Wrong series": wrong_series,
        "Missing or invalid counts": invalid,
    }
    differences = []
    checked = 0
    for area, month in product(AREAS, MONTHS):
        keys = [(area, month, r) for r in RESIDENCES]
        if all(counts[k] == 1 and k in values for k in keys):
            domestic, foreign, total = [values[k] for k in keys]
            checked += 1
            if domestic + foreign != total:
                differences.append((area, month, domestic, foreign, total))
    print("Residence totals compared:", checked)
    issues["Residence differences"] = differences
    for label, items in issues.items():
        print(label, len(items), items[:5] if items else "")
    if any(issues.values()):
        raise SystemExit("Review discrepancies before analysis.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, nargs="?", default=SNAPSHOT)
    validate(parser.parse_args().folder)
