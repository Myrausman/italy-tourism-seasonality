"""Read-only checks on an archived Eurostat snapshot. No third-party packages."""
import argparse
import csv
import hashlib
import json
from collections import Counter
from itertools import product
from pathlib import Path

SNAPSHOT = Path(__file__).resolve().parents[1] / "data/raw/eurostat/2026-12-16"
YEARS = [str(y) for y in range(2020, 2026)]
MONTHS = [f"{m:02}" for m in range(1, 13)]
RESIDENCES = ["DOM", "FOR", "TOTAL"]


def check_csv(path, geos, regional):
    # Compare raw keys, keeping the regional year and month separate.
    dimensions = dict(geo=geos, c_resid=RESIDENCES, unit=["NR"], nace_r2=["I551-I553"])
    if regional:
        dimensions.update(freq=["A"], TIME_PERIOD=YEARS, month=["M" + m for m in MONTHS])
    else:
        dimensions.update(freq=["M"], TIME_PERIOD=[y + "-" + m for y, m in product(YEARS, MONTHS)])
    expected = set(product(*dimensions.values()))
    observed = Counter()
    issues = []
    missing_values = flagged = 0
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        required = set(dimensions) | {"DATAFLOW", "OBS_VALUE", "OBS_FLAG", "CONF_STATUS"}
        absent = required.difference(reader.fieldnames or [])
        if absent:
            return [f"{path.name} missing columns {sorted(absent)}"]
        for line, row in enumerate(reader, 2):
            if None in row or None in row.values():
                issues.append(f"line {line}: malformed CSV row")
                continue
            key = tuple(row[d] for d in dimensions)
            observed[key] += 1
            if row["DATAFLOW"].split("(")[0] != "ESTAT:" + path.stem.upper():
                issues.append(f"line {line}: unexpected dataflow {row['DATAFLOW']}")
            value = row["OBS_VALUE"].strip()
            if value.lower() in {"", ":", "na", "nan", "null", ".."}:
                missing_values += 1
                issues.append(f"line {line}: missing value {key}")
            elif not value.isdecimal():
                issues.append(f"line {line}: unexpected count {value!r} {key}")
            if row["OBS_FLAG"] or row["CONF_STATUS"]:
                flagged += 1
                print(f"  Review line {line} {key}: OBS_FLAG={row['OBS_FLAG']!r}, "
                      f"CONF_STATUS={row['CONF_STATUS']!r}")

    missing = expected.difference(observed)
    extra = observed.keys() - expected
    duplicates = {k: n for k, n in observed.items() if n > 1}
    issues.extend(f"missing key {key}" for key in sorted(missing))
    issues.extend(f"unexpected key {key}" for key in sorted(extra))
    issues.extend(f"duplicate key {key} ({n} rows)" for key, n in duplicates.items())
    print(f"{path.name}: {observed.total()} rows, {len(expected)} expected, "
          f"{len(missing)} absent, {len(extra)} unexpected, {len(duplicates)} duplicate keys, "
          f"{missing_values} missing values, {flagged} rows with flags or confidentiality codes")
    print("  Geography:", " ".join(sorted({k[0] for k in observed})))
    print("  Residence:", " ".join(sorted({k[1] for k in observed})))
    return issues


def validate(folder):
    manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
    issues = []
    for name, metadata in manifest["files"].items():
        path = folder / name
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != metadata["sha256"]:
            issues.append(f"Missing file or checksum mismatch: {name}")
    regions = manifest["regional_geo_constraints"]
    requested = set(manifest["queries"]["TOUR_OCC_NIN2M"][0]["geo"])
    if len(regions) != 21 or set(regions) != requested or not all(regions.values()):
        issues.append(f"Review regional codes and labels: {regions}, requested {sorted(requested)}")
    for code, geos, regional in [("tour_occ_nin2m", regions, True), ("tour_occ_nim", ["IT"], False)]:
        path = folder / (code + ".csv")
        if path.is_file():
            errors = check_csv(path, geos, regional)
            issues.extend(f"{code}: {error}" for error in errors)
        else:
            issues.append(f"Missing CSV: {path}")
    if issues:
        print(*issues, sep="\n")
        raise SystemExit(1)
    print("Checksums and coverage passed. No source files changed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, nargs="?", default=SNAPSHOT)
    validate(parser.parse_args().folder)
