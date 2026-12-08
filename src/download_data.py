"""Download raw datasets from the City of Vancouver Open Data API."""
from pathlib import Path

import requests

BASE_URL = "https://opendata.vancouver.ca/api/explore/v2.1/catalog/datasets"
RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"

DATASETS = [
    "business-licences-2013-to-2024",
    "business-licences",
]


def download(dataset_id: str) -> None:
    url = f"{BASE_URL}/{dataset_id}/exports/csv"
    out_path = RAW_DIR / f"{dataset_id}.csv"
    print(f"Downloading {dataset_id}...")

    with requests.get(url, params={"delimiter": ","}, stream=True, timeout=300) as r:
        r.raise_for_status()
        with open(out_path, "wb") as f:
            for chunk in r.iter_content(chunk_size=1024 * 1024):
                f.write(chunk)

    size_mb = out_path.stat().st_size / 1024 / 1024
    print(f"  Saved {out_path.name} ({size_mb:.1f} MB)")


if __name__ == "__main__":
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    for dataset_id in DATASETS:
        download(dataset_id)
    print("Done.")