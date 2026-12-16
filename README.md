# Vancouver Bubble Tea Market Analysis

I pulled every City of Vancouver business licence from 2013 to 2026 (about 990K rows), found the bubble tea shops by name, and checked the list by hand. Then I matched each shop to a neighbourhood and compared shop counts with the 2021 Census. I also wrote a short [report](docs/insights_report.pdf) with what I found.

![Map of bubble tea shops per 10,000 young people](docs/map.png)

Stack: Python (requests, pandas, GeoPandas, matplotlib), Jupyter, Power BI.

## Questions

I'm treating this as if I were helping someone decide where to open a new bubble tea shop:

- How many bubble tea shops does Vancouver have, and how has that changed since 2013?
- How long do shops usually stay open?
- Which neighbourhoods have a lot of young people but not many shops?

## What I found

**Where to open: Mount Pleasant is the best candidate.** These areas have more young people (15 to 34) than the typical area and fewer shops per young person than the city average (2.2 per 10,000):

| | Area | Young people | Open shops | Shops per 10,000 | Survived 3 years |
|---|---|---|---|---|---|
| 1 | Mount Pleasant | 13,740 | 2 | 1.5 | 4 of 5 |
| 2 | Kitsilano | 14,725 | 1 | 0.7 | 2 of 4 (small sample) |
| 3 | Kensington-Cedar Cottage | 14,975 | 3 | 2.0 | 1 of 2 (small sample) |

- Mount Pleasant is the only one that does well on all three things I looked at. The other two have the people and little competition, but too few past shops to say if shops last there.
- Renfrew-Collingwood (5 of 5 survived) and Downtown (17 of 23) are good places for shops to last, but they already have more shops per young person than average.
- Hastings-Sunrise has no open shops in my list, but that isn't a clear gap: six have had a licence there since 2013 and all of them are gone.

**About two in three shops make it to 3 years.** Of the 94 shops that opened from 2014 to 2023, 63 (67%) still had a licence 3 years later.

![3-year survival by area](docs/survival_by_area.png)

**The number of shops grew fast, then levelled off.** It went from 11 in 2013 to a peak of 62 in 2019, dropped to 52 in 2021 and has stayed between 51 and 55 since. Of the 51 shops licensed in 2026, 46 are still open. The 2026 data is complete enough to compare: 3,688 food licences, against 3,656 in 2025.

![Licensed shops per year](docs/shops_per_year.png)

**How good is the shop list?** It has 135 shops, and 129 of them were actually issued a licence.

- 124 of the 126 keyword matches were real bubble tea shops (98% precision). I also went through 99 shops with "tea" in the name that the keywords missed and added 11.
- I checked 10 shops from Google Maps that I hadn't used to build the keywords, and 7 were in my list. That's a small sample, so it's a rough number.

## Dashboard

![Power BI dashboard](docs/dashboard.png)

Open `dashboard/BubbleTea.pbip` in Power BI Desktop and click **Refresh now**. If it asks how to sign in to GitHub, choose **Anonymous**. It reads the two result files in `data/clean/` from this repo, so you don't need to run the notebooks first.

## Caveats

- Shops whose names don't mention tea or a known brand get missed, so counts are probably a bit low. The keywords also lean towards newer brands, which could make the early growth look bigger than it was.
- Most areas have only a few shops, so one shop closing changes the survival rate a lot.
- A shop that changes owner counts as one closing and one opening, so real survival is probably higher than 67%.
- I only count young people who live in an area, not those who work, study or shop there. Rent isn't included either.

The [report](docs/insights_report.pdf) has the full write-up, and [docs/notes.md](docs/notes.md) has the technical notes.

## How it's built

- `src/download_data.py` downloads the licence data and local area boundaries from the City's Open Data API, and 2021 Census data from Statistics Canada, into `data/raw/`.
- `notebooks/01_explore` is where I looked at the data first. The City split its licence data in 2024 into an old file (2013 to May 2024) and a new one (2024 onward). 2024 is in both, so I keep one row per licence number per year.
- `notebooks/02_make_review` keeps restaurant and limited-service food licences and searches business and trade names for chain names (Gong Cha, Chatime, The Alley...) and keywords like "bubble tea" or "boba". Licence numbers change every year, so each shop is tracked by its name and cleaned-up address. It writes review files to `data/labels/`.
- I filled in y/n for every shop in those files by hand.
- `notebooks/03_build_list` builds the final list from my labels and calculates precision.
- `notebooks/04_check_recall` checks the list against the Google Maps sample in `data/labels/recall_check.csv`.
- `notebooks/05_add_areas` puts each shop in one of the 22 local areas using its coordinates (GeoPandas spatial join). It matches the City's own area column on all 157 rows that have both. Five shops have no coordinates, so I used the City's area for those. It also marks which licences were really issued, since about 14% of rows are applications that were cancelled, still pending, or never renewed.
- `notebooks/06_survival` works out 3-year survival from each shop's first and last licensed year. Shops from 2013 are left out because the data starts there and I can't tell when they opened.
- `notebooks/07_census` adds up the population aged 15 to 34 for each area and ranks the areas. The City hasn't published a 2021 census file by local area, so I added up Statistics Canada's small census areas. My total is 662,789, against the official 662,248.
- `notebooks/08_map` draws the map and charts in `docs/`.
- `dashboard/` is the Power BI project: two tables (shops and areas) joined on area, and four DAX measures. I checked its numbers against the notebooks.

## Running it

```bash
git clone https://github.com/BenNguyen0204/VancouverBubbleTeaAnalysis.git
cd VancouverBubbleTeaAnalysis
pip install -r requirements.txt
python src/download_data.py
```

Then run the notebooks in order (01 to 08), or run `python src/run.py 02 03 04 05 06 07 08`. My labels are already in `data/labels/`, so you don't need to label anything yourself.

The dashboard reads the data from GitHub, so new results only show up there after `data/clean/shops_with_areas.csv` and `data/clean/area_summary.csv` are pushed.

## Data

- [Business licences](https://opendata.vancouver.ca/explore/dataset/business-licences/), 2013–2024 and 2024–present, City of Vancouver Open Data
- [Local area boundaries](https://opendata.vancouver.ca/explore/dataset/local-area-boundary/), City of Vancouver Open Data
- [2021 Census Profile](https://www12.statcan.gc.ca/census-recensement/2021/dp-pd/prof/index.cfm?Lang=E) and dissemination area boundaries, Statistics Canada

Contains information licensed under the Open Government Licence – Vancouver and the Statistics Canada Open Licence.
