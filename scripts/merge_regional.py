"""Rebuild the Exercise 6 regional arrivals and overnight stays table."""
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data"
CLEAN = DATA / "cleaned" / "v1"
OUTPUT = DATA / "merged" / "regional_arrivals_nights.csv"
KEY = ["geo", "period", "residence"]


def main():
    arrivals = pd.read_csv(CLEAN / "regional_arrivals.csv")
    nights = pd.read_csv(CLEAN / "regional_nights.csv")
    for name, table in [("ISTAT", arrivals), ("Eurostat", nights)]:
        print(name, len(table), "rows,", table.duplicated(KEY).sum(), "duplicate keys")
        if table.isna().any().any():
            raise ValueError(f"Missing data in {name}")

    joined = arrivals.merge(nights, on=KEY, how="outer", validate="one_to_one",
                            indicator=True, sort=True)
    print(joined["_merge"].value_counts())
    unmatched = joined.loc[joined["_merge"] != "both", KEY + ["_merge"]]
    if not unmatched.empty:
        raise ValueError(unmatched.to_string(index=False))

    result = joined.drop(columns="_merge")
    months = pd.period_range("2020-01", "2025-12", freq="M").astype(str)
    areas = sorted(result.geo.unique())
    expected = pd.MultiIndex.from_product([areas, months, ["DOM", "FOR", "TOTAL"]], names=KEY)
    if len(areas) != 21 or not result.set_index(KEY).index.equals(expected):
        raise ValueError("Unexpected regional, monthly or residence coverage")

    OUTPUT.parent.mkdir(exist_ok=True)
    result.to_csv(OUTPUT, index=False)
    saved = pd.read_csv(OUTPUT)
    for source in [arrivals, nights]:
        pd.testing.assert_frame_equal(saved[source.columns], source.sort_values(KEY, ignore_index=True))
    print(len(saved), "saved rows,", saved.duplicated().sum(), "duplicate rows,",
          saved.duplicated(KEY).sum(), "duplicate keys")
    print(saved.sample(n=5, random_state=42).to_string(index=False))


if __name__ == "__main__":
    main()
