"""Download raw datasets from the City of Vancouver Open Data API."""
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

if __name__ == "__main__":
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    # Pass dataset ids as arguments to download only those; no arguments downloads all.
    for dataset_id in sys.argv[1:] or DATASETS:
        download(dataset_id, DATASETS[dataset_id])
    print("Done.")