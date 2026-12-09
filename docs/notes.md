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

### Notes for Phase 3–4
- Some shops have 2 licences in one year (one cancelled, one issued) → count DISTINCT shop_key, not rows.
- status has 5 values (Issued, Gone Out of Business, Pending, Cancelled, Inactive) → decide what counts as active.
- Some shops are missing coordinates → fill from other years before the spatial join.

## Lessons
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