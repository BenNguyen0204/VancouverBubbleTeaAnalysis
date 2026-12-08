# Steeped in Data: Where Should Vancouver's Next Bubble Tea Shop Open?

A site-selection analysis of 13 years of City of Vancouver business licence data, combined with census demographics and SkyTrain locations, to recommend where a new bubble tea shop has the best chance of success.

![Dashboard screenshot](dashboard/dashboard.png)
<!-- TODO: add a screenshot of the Power BI dashboard -->

---

## The Question

Vancouver has seen a wave of bubble tea shops open over the past decade. If you were opening the next one, **which neighbourhood gives it the best chance to succeed?**

This project answers that by looking at:
- **Growth:** how the number of bubble tea shops has changed since 2013, overall and by neighbourhood
- **Survival:** how long shops stay open, and whether that differs by neighbourhood or distance to SkyTrain
- **Saturation:** how many shops each neighbourhood has relative to its population, especially residents aged 15–34
- **Opportunity:** a combined score that ranks every neighbourhood

## Key Findings

<!-- TODO: replace with real results once the analysis is done -->

1. **Recommendation:** Open in **[Neighbourhood A]**, **[Neighbourhood B]** or **[Neighbourhood C]**.
2. The number of bubble tea shops in Vancouver grew from **[X]** in 2013 to **[Y]** in 2026.
3. Shops within 400 m of a SkyTrain station had a **[X]%** higher 3-year survival rate.
4. **[Neighbourhood D]** looks attractive (young population, high foot traffic) but is already saturated, with **[X]** shops per 10,000 residents.
5. **[One more finding]**

Full write-up: [report.md](report.md)

---

## Data Sources

All data is public and free to use.

| Dataset | Source | Used for |
|---|---|---|
| Business licences (2013–2024) | [City of Vancouver Open Data](https://opendata.vancouver.ca/explore/dataset/business-licences-2013-to-2024/) | Identifying shops, openings and closures |
| Business licences (2024–present) | [City of Vancouver Open Data](https://opendata.vancouver.ca/explore/dataset/business-licences/) | Same, after the 2024 category change |
| Census local area profiles | [City of Vancouver Open Data](https://opendata.vancouver.ca/) | Population and age by neighbourhood |
| Local area boundaries | [City of Vancouver Open Data](https://opendata.vancouver.ca/) | Mapping and spatial joins |
| TransLink GTFS (stops) | [TransLink](https://www.translink.ca/about-us/doing-business-with-translink/app-developer-resources/gtfs/gtfs-data) | SkyTrain station locations |

Contains information licensed under the Open Government Licence – Vancouver.

## Tools

- **Python:** pandas, GeoPandas, matplotlib, Jupyter
- **PostgreSQL:** storage and analytical SQL (window functions, CTEs)
- **Power BI:** interactive dashboard

---

## Methodology

1. **Cleaning:** combined the pre- and post-2024 licence datasets. The City consolidated over 500 business categories into fewer than 100 in May 2024, so the two periods had to be aligned.
2. **Identifying bubble tea shops:** there is no "bubble tea" licence category, so shops were identified by matching business and trade names against keywords and known chains, then reviewed by hand. <!-- TODO: add precision, e.g. "92% of keyword matches were confirmed" -->
3. **Survival:** each licence is renewed yearly, so a shop's lifespan is estimated from the first and last year it held a licence.
4. **Transit access:** distance from each shop to the nearest SkyTrain station, calculated with GeoPandas.
5. **Scoring:** each neighbourhood was scored on young-adult population, competition, survival rate and transit access, with a sensitivity check on the weights.

### Limitations
- A licence that stops being renewed is treated as a closure, but some shops may have changed names or owners instead.
- Shops are classified by name, so some may be missed or misclassified.
- Census data is from a single year and doesn't capture recent population changes.
- Foot traffic and rent, two major factors for retail, are not included because no public data is available.

---

## Project Structure

```
vancouver-bubble-tea-analysis/
├── data/
│   ├── raw/            # downloaded datasets (not committed)
│   └── clean/          # cleaned outputs (not committed)
├── notebooks/          # exploration and analysis
├── sql/                # analysis queries
├── src/
│   ├── setup_db.py     # creates the PostgreSQL database
│   └── clean.py        # cleans data and identifies shops
├── dashboard/          # Power BI file and screenshots
├── report.md           # full write-up
├── requirements.txt
├── .env.example
└── README.md
```

---

## How to Run

### Prerequisites
- Python 3.10+
- PostgreSQL 14+
- Power BI Desktop (optional, to open the dashboard)

### Setup

**1. Clone the repo**
```bash
git clone https://github.com/BenNguyen0204/vancouver-bubble-tea-analysis.git
cd vancouver-bubble-tea-analysis
```

**2. Create a virtual environment and install packages**
```bash
python -m venv venv

# Windows (PowerShell)
.\venv\Scripts\Activate.ps1
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

**3. Set up the database connection**

Copy `.env.example` to `.env` and fill in your PostgreSQL password:
```
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/bubble_tea
```

**4. Download the data**

Download each dataset listed in [Data Sources](#data-sources) as CSV (or GeoJSON for boundaries) into `data/raw/`. For the GTFS file, unzip it into `data/raw/gtfs/`.

**5. Create the database and run the pipeline**
```bash
python src/setup_db.py
python src/clean.py
```

**6. Run the analysis**

Open the notebooks in `notebooks/` in order, or run the queries in `sql/` against the database.

**7. Open the dashboard**

Open `dashboard/bubble_tea.pbix` in Power BI Desktop.

---

## Author

**Ben Nguyen**
Software Systems, Simon Fraser University

[GitHub](https://github.com/BenNguyen0204) · [LinkedIn](https://linkedin.com/in/bennguyen0204)
