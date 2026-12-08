# Steeped in Data: Where Should Vancouver's Next Bubble Tea Shop Open?

A site-selection analysis using 13 years of City of Vancouver business licence data, census demographics and SkyTrain locations to find the neighbourhoods where a new bubble tea shop is most likely to succeed.

![Dashboard](dashboard/dashboard.png)
<!-- TODO: add dashboard screenshot -->

## Key Findings

<!-- TODO: replace with real results -->
- **Recommendation:** open in **[A]**, **[B]** or **[C]**.
- Bubble tea shops grew from **[X]** in 2013 to **[Y]** in 2026.
- Shops within 400 m of SkyTrain had **[X]%** higher 3-year survival.
- **[D]** looks attractive but is saturated, with **[X]** shops per 10,000 residents.

Full write-up: [docs/report.md](docs/report.md)

## Approach

1. **Combined** pre- and post-2024 licence data, mapping 181 historic business categories to the City's 94 streamlined categories introduced in May 2024.
2. **Identified** bubble tea shops by matching names against keywords and known chains, then verified by hand. <!-- TODO: add precision -->
3. **Estimated survival** from the first and last year each shop held a licence.
4. **Measured transit access** as distance to the nearest SkyTrain station (GeoPandas).
5. **Scored neighbourhoods** on young-adult population, competition, survival and transit access, with a sensitivity check on the weights.

**Limitations:** closures are inferred from licence renewals, shops are classified by name, and rent and foot-traffic data are not publicly available.

## Data

| Dataset | Source |
|---|---|
| Business licences (2013–2024, 2024–present) | [City of Vancouver Open Data](https://opendata.vancouver.ca/explore/dataset/business-licences/) |
| Census local area profiles, local area boundaries | [City of Vancouver Open Data](https://opendata.vancouver.ca/) |
| Transit stops (GTFS) | [TransLink](https://www.translink.ca/about-us/doing-business-with-translink/app-developer-resources/gtfs/gtfs-data) |

Contains information licensed under the Open Government Licence – Vancouver.

## Tech Stack

Python (pandas, GeoPandas, matplotlib) · PostgreSQL · Power BI

## How to Run

Requires Python 3.10+ and PostgreSQL 14+.

```bash
git clone https://github.com/BenNguyen0204/vancouver-bubble-tea-analysis.git
cd vancouver-bubble-tea-analysis
python -m venv venv
.\venv\Scripts\Activate.ps1        # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
```

1. Copy `.env.example` to `.env` and add your PostgreSQL password.
2. Run the pipeline:
   ```bash
   python src/download_data.py   # downloads datasets into data/raw/
   python src/setup_db.py        # creates the database
   python src/clean.py           # cleans data and loads it into PostgreSQL
   ```
3. Explore `notebooks/` and `sql/`, or open `dashboard/bubble_tea.pbix` in Power BI.

## Project Structure

```
├── data/          # raw and cleaned data (not committed)
├── notebooks/     # exploration and analysis
├── sql/           # analysis queries
├── src/           # download, setup and cleaning scripts
├── dashboard/     # Power BI file and screenshots
└── docs/          # full report
```

---

**Ben Nguyen** · Software Systems, SFU · [GitHub](https://github.com/BenNguyen0204) · [LinkedIn](https://linkedin.com/in/bennguyen0204)
