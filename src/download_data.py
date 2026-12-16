"""Download raw data: City of Vancouver Open Data, plus the 2021 Census from Statistics Canada."""
import csv
import sys
from pathlib import Path

import requests

BASE_URL = "https://opendata.vancouver.ca/api/explore/v2.1/catalog/datasets"
RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"

# dataset id -> export format
DATASETS = {
    "business-licences-2013-to-2024": "csv",
    "business-licences": "csv",
    "local-area-boundary": "geojson",
}

# The City has no 2021 census file, so I get it from Statistics Canada by dissemination area
# (DA, a small area of about 400 to 700 people).
DA_URL = ("https://geo.statcan.gc.ca/geo_wa/rest/services/2021/"
          "Cartographic_boundary_files/MapServer/12/query")
CENSUS_URL = "https://api.statcan.gc.ca/census-recensement/profile/sdmx/rest/data/STC_CP,DF_DA"
VANCOUVER_BOX = "-123.23,49.19,-123.02,49.32"
# Census codes: 1 = total population, 14 to 17 = ages 15-19, 20-24, 25-29, 30-34
AGE_CODES = "1+14+15+16+17"

def download(dataset_id: str, fmt: str = "csv") -> None:
    url = f"{BASE_URL}/{dataset_id}/exports/{fmt}"
    out_path = RAW_DIR / f"{dataset_id}.{fmt}"
    params = {"delimiter": ","} if fmt == "csv" else {}
    print(f"Downloading {dataset_id}...")

    with requests.get(url, params=params, stream=True, timeout=300) as r:
        r.raise_for_status()
        with open(out_path, "wb") as f:
            for chunk in r.iter_content(chunk_size=1024 * 1024):
                f.write(chunk)

    size_mb = out_path.stat().st_size / 1024 / 1024
    print(f"  Saved {out_path.name} ({size_mb:.1f} MB)")

def download_census() -> None:
    print("Downloading census-2021...")
    params = {"where": "1=1", "geometry": VANCOUVER_BOX, "geometryType": "esriGeometryEnvelope",
              "inSR": 4326, "outSR": 4326, "outFields": "DAUID,DGUID", "f": "geojson"}
    r = requests.get(DA_URL, params=params, timeout=300)
    r.raise_for_status()
    (RAW_DIR / "census-2021-da-boundary.geojson").write_text(r.text, encoding="utf-8")
    da_ids = [f["properties"]["DGUID"] for f in r.json()["features"]]

    # Ask for 100 areas at a time so the URL doesn't get too long
    rows = []
    for i in range(0, len(da_ids), 100):
        key = f"A5.{'+'.join(da_ids[i:i + 100])}.1.{AGE_CODES}.1"
        r = requests.get(f"{CENSUS_URL}/{key}", timeout=300,
                         headers={"Accept": "application/vnd.sdmx.data+csv"})
        r.raise_for_status()
        rows += csv.DictReader(r.text.splitlines())

    with open(RAW_DIR / "census-2021-da-age.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["REF_AREA", "CHARACTERISTIC", "OBS_VALUE"],
                                extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    print(f"  Saved {len(da_ids)} areas, {len(rows)} rows")

if __name__ == "__main__":
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    # Pass dataset ids as arguments to download only those; no arguments downloads all.
    for dataset_id in sys.argv[1:] or [*DATASETS, "census-2021"]:
        if dataset_id == "census-2021":
            download_census()
        else:
            download(dataset_id, DATASETS[dataset_id])
    print("Done.")
