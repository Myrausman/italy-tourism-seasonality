"""Archive ISTAT arrivals unchanged with uv run scripts/download_istat.py."""
# /// script
# requires-python = ">=3.11"
# dependencies = ["opensdmx==0.35.0"]
# ///
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree

import opensdmx
from opensdmx.base import sdmx_request
from opensdmx.utils import make_url_key

ROOT = Path(__file__).resolve().parents[1] / "data/raw/istat"
FLOW = "122_54_DF_DCSC_TUR_3"
REGIONS = """ITC1 ITC2 ITC3 ITC4 ITD1 ITD2 ITD3 ITD4 ITD5 ITE1 ITE2 ITE3 ITE4
             ITF1 ITF2 ITF3 ITF4 ITF5 ITF6 ITG1 ITG2""".split()
# ISTAT dimension order, checked against the data structure before requesting data.
FILTERS = dict(FREQ="M", REF_AREA=REGIONS, DATA_TYPE="AR", ADJUSTMENT="N",
               TYPE_ACCOMMODATION="ALL", ECON_ACTIVITY_NACE_2007="551_553",
               COUNTRY_RES_GUESTS=["IT", "WRL_X_ITA", "WORLD"], LOCALITY_TYPE="ALL",
               URBANIZ_DEGREE="ALL", COASTAL_AREA="ALL", SIZE_BY_NUMBER_ROOMS="TOT")


def download(folder):
    if folder.exists():
        raise FileExistsError(f"Snapshot already exists. Choose a new --out path: {folder}")
    opensdmx.set_provider("istat")
    folder.parent.mkdir(parents=True, exist_ok=True)
    files = {}
    with TemporaryDirectory(dir=folder.parent) as tmp:
        def archive(name, path, **params):
            print("Requesting", name, flush=True)
            response = sdmx_request(path, _timeout=120, **params)
            response.raise_for_status()
            content = response.content
            (Path(tmp) / name).write_bytes(content)
            files[name] = dict(url=str(response.url), retrieved_utc=datetime.now(timezone.utc).isoformat(),
                               sha256=hashlib.sha256(content).hexdigest())
            return content

        xml = archive("metadata.xml", f"dataflow/IT1/{FLOW}/1.0", references="all")
        dims = ElementTree.fromstring(xml).findall(".//{*}DimensionList/{*}Dimension")
        if [d.get("id") for d in dims] != list(FILTERS):
            raise ValueError(f"Review ISTAT dimensions: {[d.get('id') for d in dims]}")
        key = make_url_key(FILTERS)
        data = archive("arrivals.csv", f"data/IT1,{FLOW},1.0/{key}", _is_data=True,
                       startPeriod="2020-01", endPeriod="2025-12", format="csv")
        if not data or b"OBS_VALUE" not in data.splitlines()[0]:
            raise ValueError("Expected an ISTAT SDMX CSV response")
        manifest = dict(provider="ISTAT", opensdmx="0.35.0", flow=FLOW, filters=FILTERS, files=files)
        (Path(tmp) / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        Path(tmp).rename(folder)
    print("Archived", folder)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / datetime.now(timezone.utc).date().isoformat())
    download(parser.parse_args().out)
