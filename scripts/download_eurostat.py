"""Download a new, dated snapshot. Run with uv run scripts/download_eurostat.py."""
# /// script
# requires-python = ">=3.11"
# dependencies = ["opensdmx==0.35.0", "httpx==0.28.1"]
# ///
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from xml.etree import ElementTree

import httpx
import opensdmx
from opensdmx.base import sdmx_request
from opensdmx.utils import make_url_key

ROOT = Path(__file__).resolve().parents[1] / "data/raw/eurostat"
REGIONS = """ITC1 ITC2 ITC3 ITC4 ITF1 ITF2 ITF3 ITF4 ITF5 ITF6 ITG1 ITG2
             ITH1 ITH2 ITH3 ITH4 ITH5 ITI1 ITI2 ITI3 ITI4""".split()
COMMON = dict(c_resid=["DOM", "FOR", "TOTAL"], unit="NR", nace_r2="I551-I553")
QUERIES = {
    "TOUR_OCC_NIN2M": (dict(COMMON, freq="A", geo=REGIONS,
                            month=[f"M{i:02}" for i in range(1, 13)]), "2020", "2025"),
    "TOUR_OCC_NIM": (dict(COMMON, freq="M", geo="IT"), "2020-01", "2025-12"),
}


def download(folder):
    opensdmx.set_provider("eurostat")
    folder.mkdir(parents=True, exist_ok=False)
    files = {}

    def archive(filename, response):
        response.raise_for_status()
        content = response.content
        if filename.endswith(".xml"):
            ElementTree.fromstring(content)
        elif filename.endswith(".htm"):
            if b"<html" not in content.lower():
                raise ValueError(f"Expected HTML from {response.url}")
        elif b"OBS_VALUE" not in content.splitlines()[0]:
            raise ValueError(f"Expected SDMX CSV from {response.url}")
        (folder / filename).write_bytes(content)
        files[filename] = dict(url=str(response.url), retrieved_utc=datetime.now(timezone.utc).isoformat(),
                               sha256=hashlib.sha256(content).hexdigest())
        print(filename, len(content), "bytes", flush=True)

    for code, (filters, start, end) in QUERIES.items():
        dataset = opensdmx.load_dataset(code)
        for kind in ("dataflow", "datastructure"):
            archive(f"{code.lower()}_{kind}.xml", sdmx_request(f"{kind}/ESTAT/{code}"))

        # Use the same key builder and HTTP layer as OpenSDMX get_data.
        # Save the response before conversion to a typed, sorted dataframe.
        query = opensdmx.set_filters(dataset, **filters)
        key = make_url_key(query["filters"])
        response = sdmx_request(f"data/{code}/{key}", _is_data=True, format="SDMX-CSV",
                                startPeriod=start, endPeriod=end)
        archive(f"{code.lower()}.csv", response)

    # Shared reference metadata linked from both Eurostat dataflows.
    archive("tour_occ_esms.htm", httpx.get(
        "https://ec.europa.eu/eurostat/cache/metadata/en/tour_occ_esms.htm",
        follow_redirects=True, timeout=60))
    regional = opensdmx.load_dataset("TOUR_OCC_NIN2M")
    codes = opensdmx.get_available_values(regional)["geo"]["id"]
    names = dict(opensdmx.get_dimension_values(regional, "geo").rows())
    italian_units = {c: names.get(c) for c in sorted(codes) if c.startswith("IT") and len(c) == 4}
    manifest = dict(provider="Eurostat", opensdmx="0.35.0", files=files,
                    queries=QUERIES, regional_geo_constraints=italian_units)
    (folder / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
                                          encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / datetime.now(timezone.utc).date().isoformat())
    download(parser.parse_args().out)
