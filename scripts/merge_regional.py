"""Rebuild the Exercise 6 regional arrivals and overnight stays table."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data"
CLEAN = DATA / "cleaned" / "v1"
OUTPUT = DATA / "merged" / "regional_arrivals_nights.csv"
KEY = ["geo", "period", "residence"]


def verify_saved(path, expected):
    saved = pd.read_csv(path)
    if saved.isna().any().any() or saved.duplicated(KEY).any():
        raise ValueError(f"Missing values or duplicate keys in {path}")
    pd.testing.assert_frame_equal(
        saved.sort_values(KEY, ignore_index=True), expected, check_exact=True
    )
    print(len(saved), "verified rows, 0 missing values, 0 duplicate rows, 0 duplicate keys")
    print("All arrivals and nights match the cleaned inputs.")
    print(saved.sample(n=5, random_state=42).to_string(index=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify the existing CSV without writing")
    args = parser.parse_args()
    arrivals = pd.read_csv(CLEAN / "regional_arrivals.csv")
    nights = pd.read_csv(CLEAN / "regional_nights.csv")
    for name, table, measure in [("ISTAT", arrivals, "arrivals"), ("Eurostat", nights, "nights")]:
        if list(table.columns) != KEY + [measure]:
            raise ValueError(f"Unexpected columns in {name}")
        print(name, len(table), "rows,", table.duplicated(KEY).sum(), "duplicate keys")
        if table.isna().any().any():
            raise ValueError(f"Missing data in {name}")
        if not pd.api.types.is_integer_dtype(table[measure]) or (table[measure] < 0).any():
            raise ValueError(f"Expected non-negative integer counts in {name}")

    joined = arrivals.merge(nights, on=KEY, how="outer", validate="one_to_one",
                            indicator=True, sort=True)
    print(joined["_merge"].value_counts())
    unmatched = joined.loc[joined["_merge"] != "both", KEY + ["_merge"]]
    if not unmatched.empty:
        raise ValueError(unmatched.to_string(index=False))

    result = joined.drop(columns="_merge")
    months = pd.period_range("2020-01", "2025-12", freq="M").astype(str)
    areas = sorted(pd.read_csv(DATA / "istat_eurostat_crosswalk.csv")["standardised_code"])
    expected = pd.MultiIndex.from_product([areas, months, ["DOM", "FOR", "TOTAL"]], names=KEY)
    if len(areas) != 21 or not result.set_index(KEY).index.equals(expected):
        raise ValueError("Unexpected regional, monthly or residence coverage")

    for source in [arrivals, nights]:
        pd.testing.assert_frame_equal(
            result[source.columns], source.sort_values(KEY, ignore_index=True), check_exact=True
        )

    if args.check:
        verify_saved(OUTPUT, result)
        return

    # Keep the existing file intact until the replacement passes every check.
    OUTPUT.parent.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=OUTPUT.parent) as folder:
        candidate = Path(folder) / OUTPUT.name
        result.to_csv(candidate, index=False)
        verify_saved(candidate, result)
        candidate.replace(OUTPUT)


if __name__ == "__main__":
    main()
