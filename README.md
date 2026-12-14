# Vancouver Bubble Tea Market Analysis

I pulled every City of Vancouver business licence from 2013 to 2026 (about 990K rows), found the bubble tea shops by name, and checked the list by hand. Next I'm comparing shop counts by neighbourhood with census data.

Still in progress.

Stack: Python (requests, pandas), Jupyter.

## Questions

I'm treating this as if I were helping someone decide where to open a new bubble tea shop:

- How many bubble tea shops does Vancouver have, and how has that changed since 2013?
- How long do shops usually stay open?
- Which neighbourhoods have a lot of young people but not many shops?

The first one is answered below. The other two are next.

## What I found so far

- The final list has 135 shops. The number open each year went from 11 in 2013 to a peak of 69 in 2019, and has been slowly dropping since (54 in 2026).

  | 2013 | 2015 | 2017 | 2019 | 2021 | 2023 | 2025 | 2026 |
  |---|---|---|---|---|---|---|---|
  | 11 | 20 | 41 | 69 | 67 | 63 | 59 | 54 |

- 124 of the 126 keyword matches were real bubble tea shops (98% precision). I also went through 99 shops with "tea" in the name that the keywords missed and added 11.
- I checked 10 shops from Google Maps that I hadn't used to build the keywords, and 7 were in my list. That's a small sample, so it's a rough number.

The main caveats: shops whose names don't mention tea or a known brand get missed, so counts are probably a bit low, and the keywords lean towards newer brands, which could make the early growth look bigger than it was. More in [docs/notes.md](docs/notes.md).

## How it's built

- `src/download_data.py` downloads the licence data and local area boundaries from the City's Open Data API into `data/raw/`.
- `notebooks/01_explore` is where I looked at the data first. The City split its licence data in 2024 into an old file (2013 to May 2024) and a new one (2024 onward). 2024 is in both, so I keep one row per licence number per year.
- `notebooks/02_make_review` keeps restaurant and limited-service food licences and searches business and trade names for chain names (Gong Cha, Chatime, The Alley...) and keywords like "bubble tea" or "boba". Licence numbers change every year, so each shop is tracked by its name and cleaned-up address. It writes review files to `data/labels/`.
- I filled in y/n for every shop in those files by hand.
- `notebooks/03_build_list` builds the final list from my labels and calculates precision.
- `notebooks/04_check_recall` checks the list against the Google Maps sample in `data/labels/recall_check.csv`.

## Running it

```bash
git clone https://github.com/BenNguyen0204/VancouverBubbleTeaAnalysis.git
cd VancouverBubbleTeaAnalysis
pip install -r requirements.txt
python src/download_data.py
```

Then run the notebooks in order (01 to 04). My labels are already in `data/labels/`, so you don't need to label anything yourself.

## Data

- [Business licences](https://opendata.vancouver.ca/explore/dataset/business-licences/), 2013–2024 and 2024–present, City of Vancouver Open Data
- [Local area boundaries](https://opendata.vancouver.ca/explore/dataset/local-area-boundary/), City of Vancouver Open Data

Contains information licensed under the Open Government Licence – Vancouver.

## Next

- [ ] Match each shop to one of Vancouver's 22 local areas using its coordinates (the old file has no neighbourhood column)
- [ ] Work out how long shops stay open from their first and last licence year
- [ ] Add young-adult population per area from the census and compare shops per 10,000 young residents
- [ ] Map the results
