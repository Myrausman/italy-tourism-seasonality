"""Read-only comparison of Exercise 4 exports with the archived source observations."""
import json
from pathlib import Path
from xml.etree import ElementTree as ET

import pandas as pd

data = Path(__file__).resolve().parents[1] / "data"
euro = data / "raw/eurostat/2026-12-16"
istat = data / "raw/istat/2026-12-17"
key = ["geo", "period", "residence"]


def check_crosswalk():
    mapping = pd.read_csv(data / "istat_eurostat_crosswalk.csv", dtype=str)
    labels = json.loads((euro / "manifest.json").read_text(encoding="utf-8"))["regional_geo_constraints"]
    areas = ET.parse(istat / "metadata.xml").find(".//{*}Codelist[@id='CL_ITTER107']")
    names = {item.get("id"): item.findtext("{*}Name") for item in areas.findall("{*}Code")}
    assert len(mapping) == 21 and mapping.notna().all().all()
    assert mapping.original_code.is_unique and mapping.standardised_code.is_unique
    assert set(mapping.standardised_code) == set(labels)
    assert set(mapping.original_code) == set(pd.read_csv(istat / "arrivals.csv")["REF_AREA"])

    # Check each pair against the archived labels and independently reverse the nine code changes.
    for row in mapping.itertuples():
        assert names[row.original_code] == row.original_name
        assert labels[row.standardised_code] == row.standardised_name
        expected = row.standardised_code.replace("ITH", "ITD").replace("ITI", "ITE")
        assert expected == row.original_code, row
    print("All 21 code pairs and both sets of names match the archived metadata and reviewed mapping.")
    return mapping.set_index("standardised_code")["original_code"]


original_codes = check_crosswalk()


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
        lookup["geo"] = lookup.geo.map(original_codes)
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
published = national.loc["IT"].sort_index()
assert len(italy) == 216 and italy.index.equals(published.index)
gap = italy - published
print("Mismatches by residence:", gap.ne(0).groupby(level="residence").sum().to_dict())
pd.testing.assert_series_equal(italy, published)
print("All source counts, keys, residence totals and 216 regional-to-national comparisons match.")
