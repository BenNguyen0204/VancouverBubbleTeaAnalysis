# Project notes

## Phase 1: Data exploration (notebook 01)
- 2 files from Vancouver Open Data API: 2013–May 2024 (181 "*Historic*" categories) and 2024+ (94 categories).
- 2024 was in both files → dropped duplicates on licencenumber + folderyear.
- localarea missing 100% in old file → need spatial join.
- licencenumber changes yearly → shop_key = company name + address (standardized). Owner change = new shop_key; a rebrand under the same company stays one shop (e.g. Chatime → Fu Men Tang at 1545 W Broadway).

## Phase 2: Finding bubble tea shops

### Pipeline
1. `python src/run.py 02`: keep food-service licences, match keywords → review files in data/labels/ with empty y/n. Also saves data/clean/food_licences.csv for step 3.
2. I fill in y/n in data/labels/review_matches.csv (correct) and review_possible_misses.csv (bubble_tea).
3. `python src/run.py 03`: keep shops marked y → data/clean/bubble_tea_licences.csv.
4. `python src/run.py 04`: recall check against real shops from Google Maps (data/labels/recall_check.csv).
- Rerunning 02 keeps my labels and only adds new shops at the bottom.

### Method
- Known chains are registered as Limited Service or Restaurant → searched only those. Dropped Retail Food (tea-leaf stores).
- Matched keywords + chain names in business name OR trade name (word boundaries).
- Without the food-service filter, keywords also matched a shoe repair shop, a doctor and a bar.
- Added brands missing from the first keyword list after checking Google Maps (ChunFunHow, NUTTEA, CHAYAN, SWEET7, "bubble teahouse").
- Rule: counts if bubble tea is the main product. Unsure → n.

### Results
- **Precision:** 124/126 (98%). Only 2 keyword matches were not bubble tea shops.
- **Possible misses:** 99 "tea" shops reviewed, 11 added.
- **Recall:** 7/10 (70%) on a Google Maps sample not used to build the keyword list. Small sample, so this is a rough estimate.
- **Final list:** 135 shops, 674 shop-year rows.

### Notes for Phase 3–4 (done, see below)
- Some shops have 2 licences in one year (one cancelled, one issued) → count DISTINCT shop_key, not rows.
- status has 5 values (Issued, Gone Out of Business, Pending, Cancelled, Inactive) → decide what counts as active.
- Some shops are missing coordinates → fill from other years before the spatial join.

## Phase 3: Areas, survival, census, map (notebooks 05–08)
- 2026 is complete enough: 3,688 food licences vs 3,656 in 2025.
- **Licensed = issueddate is filled in.** 97 of 674 rows have none (pending, cancelled, or closed before renewing). Counting them made the 2019 peak 69 instead of 62.
- **Open now = 2026 licence with status Issued** (46 shops).
- Areas: spatial join matches the City's localarea on 157/157 rows. 5 shops have no coordinates in any year → used localarea, so they aren't dots on the map.
- Survival: 63/94 (67%) reached 3 years. Under 5 shops = small sample.
- Census: no 2021 local area file on Vancouver Open Data (latest is 2016) → Statistics Canada dissemination areas, added up by middle point.
- Ranking: average rank of young population, shops per 10,000 and survival. Small samples get the city survival rate. Then keep only areas with fewer shops than the city average and more young people than the median.
- 2 of the 3 recall misses (Milk & Sugar, M Cha Bar) are in Renfrew-Collingwood, so it has even more shops than the map shows.

## Phase 5: Power BI dashboard
- Tables: shops (one row per shop per year) and areas (one row per area), joined on area.
- Measures: Licensed Shops, Open Shops, Shops per 10k, Survival 3y. All match the notebooks (46 open, 2.2 per 10,000, 67%).
- Reads the CSVs from GitHub, not from my computer, so anyone can refresh it.
- Azure Maps needs a Microsoft sign-in → used a scatter chart instead; the map is in the README.

## Lessons
- Check what a status or empty date means before counting rows.
- Review files kept in two folders drifted apart → labels now live only in data/labels/.
- Measuring recall on the same shops used to fix the keywords overstates it → use a fresh sample.

## Limitations
- Shops whose names don't mention tea or a known brand are missed, so shop counts are underestimates.
- "Unsure → n" keeps precision high but costs recall.
- Google Maps samples favour popular, open shops; recall for older, closed shops is unknown.
- Growth over time may be partly because keywords favour newer brands.
- Owner changes split one shop into two.

## Open questions
- [ ] Recall misses: are they licensed? Under what name and category?
- [ ] Retail Food dropped ~1,020 → ~890 after 2024: why?