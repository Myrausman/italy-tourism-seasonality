"""Read-only evidence for Exercise 4, part 1. Run from the repository root."""
from pathlib import Path
import json
import pandas as pd

raw = Path(__file__).resolve().parents[1] / "data/raw"
euro = raw / "eurostat/2026-12-16"
markers = {"", "NULL", "N/A", "NA", ":", "-", "..", "NAN", "NONE"}
common = ["geo", "TIME_PERIOD", "freq", "c_resid", "unit", "nace_r2"]


def inspect(path, key, measures, sep=","):
    # Preserve all source text, including blanks, identifiers and punctuation.
    df = pd.read_csv(path, sep=sep, dtype=str, keep_default_na=False)
    print("\n", path.name, df.shape, "key", key)
    print(df.sample(n=5, random_state=42).to_string(index=True, max_cols=None))
    for col in df:
        values = df[col]
        tokens = values.str.strip().str.upper()
        hits = values[tokens.isin(markers)]
        if len(hits):
            print(col, "marker candidates", hits.value_counts().to_dict())
        for delimiter in [";", "|", ",", "/"]:
            matches = values[values.str.contains(delimiter, regex=False)]
            if len(matches):
                print(col, repr(delimiter), len(matches), "matches", matches.unique()[:3])
        if col in measures:
            print(col, "outside unsigned integer format", (~values.str.fullmatch(r"[0-9]+")).sum(),
                  "literal zeros", values.eq("0").sum())
        else:
            print(col, values.nunique(), "distinct", sorted(values.unique())[:12])
            # Compare label variants in memory only. Do not assign new labels.
            groups = values.groupby(values.str.strip().str.casefold()).unique()
            print("  case/space variants", [list(g) for g in groups if len(g) > 1])
    print("Exact duplicates", df.duplicated().sum(), "key duplicates", df.duplicated(key).sum())
    return df


regional = inspect(euro / "tour_occ_nin2m.csv", common + ["month"], ["OBS_VALUE"])
national = inspect(euro / "tour_occ_nim.csv", common, ["OBS_VALUE"])
names = json.loads((euro / "manifest.json").read_text(encoding="utf-8"))["regional_geo_constraints"]
print("Regional IDs match labels", set(regional.geo) == set(names), len(set(names.values())))
print("National period format exceptions", (~national.TIME_PERIOD.str.fullmatch(r"202[0-5]-(0[1-9]|1[0-2])")).sum())

lombardy = inspect(raw / "ckan/lombardia.csv", ["anno", "mese", "provincia", "provenienza_turisti"],
                   ["arrivi_totale", "presenze_totale", "arrivi_alberghiero", "presenze_alberghiero",
                    "arrivi_extra_alberghiero", "presenze_extra_alberghiero"])
print(lombardy.loc[lombardy.provincia.str.contains("Monza")].groupby(["provincia", "anno"]).size())
print("Zero arrivals with positive nights",
      (lombardy.arrivi_totale.eq("0") & pd.to_numeric(lombardy.presenze_totale).gt(0)).sum())

piedmont = inspect(raw / "ckan/piemonte.csv", ["anno", "mese", "istat_provincia"],
                   ["esercizi", "camere", "letti", "paese_origine_residente_arrivi",
                    "paese_origine_non_residente_arrivi", "paese_origine_residente_presenze",
                    "paese_origine_non_residente_presenze", "arrivi_totali", "presenza_totali"], sep=";")
print(piedmont.groupby(["istat_provincia", "cod_nuts", "nuts3"]).size())
