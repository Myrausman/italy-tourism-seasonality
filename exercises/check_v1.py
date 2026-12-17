"""Read-only comparison of Exercise 4 exports with the archived source observations."""
from pathlib import Path
import pandas as pd

data = Path(__file__).resolve().parents[1] / "data"
euro = data / "raw/eurostat/2026-12-16"
istat = data / "raw/istat/2026-12-17"
key = ["geo", "period", "residence"]


def check(source, filename, measure, areas):
    raw = pd.read_csv(source, dtype=str, keep_default_na=False)
    saved = pd.read_csv(data / "cleaned/v1" / filename, dtype=str, keep_default_na=False)
    assert list(saved) == key + [measure]
    assert len(raw) == len(saved) == areas * 72 * 3
    assert not raw.duplicated().any() and not saved.duplicated().any()
    assert saved[measure].str.fullmatch("[0-9]+").all()

    # Translate saved keys back to the publisher's format for an independent lookup.
    lookup = saved[key].copy()
    if measure == "arrivals":
        source_key = ["REF_AREA", "TIME_PERIOD", "COUNTRY_RES_GUESTS"]
        lookup["geo"] = lookup.geo.str.replace("^ITH", "ITD", regex=True).str.replace("^ITI", "ITE", regex=True)
        lookup["residence"] = lookup.residence.map({"DOM": "IT", "FOR": "WRL_X_ITA", "TOTAL": "WORLD"})
    elif "month" in raw:
        source_key = ["geo", "TIME_PERIOD", "c_resid", "month"]
        lookup["month"] = "M" + lookup.period.str[5:]
        lookup["period"] = lookup.period.str[:4]
    else:
        source_key = ["geo", "TIME_PERIOD", "c_resid"]

    original = raw.set_index(source_key)["OBS_VALUE"]
    assert original.index.is_unique and not lookup.duplicated().any()
    lookup.columns = source_key
    original_values = original.loc[pd.MultiIndex.from_frame(lookup)].to_numpy()
    assert (original_values == saved[measure].to_numpy()).all(), filename

    counts = saved.set_index(key)[measure].astype(int)
    assert counts.index.is_unique
    months = pd.period_range("2020-01", "2025-12", freq="M").astype(str)
    grid = pd.MultiIndex.from_product([saved.geo.unique(), months, ["DOM", "FOR", "TOTAL"]])
    assert saved.geo.nunique() == areas and counts.index.symmetric_difference(grid).empty
    groups = counts.unstack("residence")
    assert (groups.DOM + groups.FOR == groups.TOTAL).all()

    print(filename, raw.shape, "->", saved.shape, "blank cells:", raw.eq("").sum().sum(), "->", saved.eq("").sum().sum())
    # Select the same source records as the notebooks, even if the export is reordered.
    for index, row in raw.sample(5, random_state=42).iterrows():
        match = lookup.eq(row[source_key], axis="columns").all(axis=1)
        assert match.sum() == 1
        print(index, *row[source_key], row.OBS_VALUE, "->", *saved.loc[match].iloc[0])
    return counts


regional = check(euro / "tour_occ_nin2m.csv", "regional_nights.csv", "nights", 21)
national = check(euro / "tour_occ_nim.csv", "national_nights.csv", "nights", 1)
arrivals = check(istat / "arrivals.csv", "regional_arrivals.csv", "arrivals", 21)
assert regional.index.symmetric_difference(arrivals.index).empty
italy = regional.groupby(level=["period", "residence"]).sum()
pd.testing.assert_series_equal(italy, national.loc["IT"].sort_index())
print("All source counts, keys, residence totals and 216 regional-to-national comparisons match.")
