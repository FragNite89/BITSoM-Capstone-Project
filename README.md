# Swiggy Restaurant Catalog Decision Pack

BITSoM Business Analytics with Gen and Agentic AI, capstone brief: Swiggy restaurant catalog. This repository is a Decision Pack for Swiggy's category team. It is built from synthetic data only; nothing here reflects Swiggy's real restaurants, ratings, order volumes or policies.

## The decision

I play a junior analyst on the category team, which decides which restaurants are listed, which cuisines are featured and where new restaurants are onboarded. The pack answers three open questions:

1. Can the restaurant listing extract be trusted?
2. Which cuisines and which price tiers drive the most orders across the eight Tier-1 cities?
3. Which three cuisines deserve more catalog investment, and how much does that answer depend on the weights chosen?

Part A cleans the data and defines the metrics. Part B shows where orders sit and tests two manager claims. Part C scores the twelve cuisines and stress-tests the top three. Part D wraps the numbers in a governed AI assistant, a chart specification and an executive memo. Each Part reuses the cleaned data and the numbers of earlier Parts, and no written file quotes a number the code did not produce.

## Repository layout

```
README.md                  this file: run order, fingerprint, rules, results, AI-help note
requirements.txt           pandas, numpy and scipy versions used
generate_data.py           provided data generator, committed unchanged
helpers.py                 provided helper functions, committed unchanged
code/
  part_a.py                cleaning function, fingerprint, Part A results
  part_b.py                cuisine, tier and cell tables, two Welch tests
  part_c.py                z-scores, investment score, weight stress test
outputs/
  fingerprint.txt
  part_a_results.txt
  part_a_is_chain_check.txt  is_chain values other than exactly Yes or No (for the data dictionary)
  part_b_results.txt
  part_b_cuisine_table.csv
  part_b_tier_table.csv
  part_b_cell_table.csv
  part_c_results.txt
  part_c_scores.csv
docs/
  kpi_tree.md              Part A: North Star, influencers, guardrails, owners
  data_dictionary.md       Part A: one row per raw column with its defect
  part_b_findings.md       Part B: findings and test interpretation
  part_c_findings.md       Part C: recommendation, stability, caveats
  chart_spec.md            Part D: three chart specifications and dashboard layout
  executive_memo.md        Part D: memo to the category lead, under 300 words
agent/
  agent_spec.md            Part D: assistant specification, autonomy level, guardrails
  grounding_pack.md        Part D: sourced facts, decision guidelines, guardrails
  baseline_run.md          Part D: chat without the grounding pack, verbatim
  run_1.md                 Part D: chat with the specification and grounding pack, verbatim
  verification_log.md      Part D: claims checked against outputs, defects, comparison
```

The data/ folder is not committed. Anyone can rebuild it with generate_data.py.

## The data

generate_data.py writes data/restaurants_raw.csv: 1665 rows, one per restaurant listing, with 9 columns.

| column | meaning |
|---|---|
| restaurant_id | Listing number |
| restaurant_name | Name of the restaurant |
| city | City of the listing (spelled inconsistently) |
| cuisine | Main cuisine (spelled inconsistently) |
| price_for_two | Typical price for two people, in INR |
| rating | Average customer rating, 0 to 5 (some blank, some impossible) |
| rating_count | Number of ratings behind rating |
| monthly_orders | Orders received in one month |
| is_chain | Whether the restaurant belongs to a chain (Yes/No in several spellings) |

The extract holds 12 cities. Eight are Tier-1 and in scope (Mumbai, Delhi, Bengaluru, Hyderabad, Chennai, Kolkata, Pune, Ahmedabad). Four are Tier-2 and out of scope (Jaipur, Lucknow, Indore, Kochi). The full column-by-column defect list is in docs/data_dictionary.md.

## Setup

You need Python 3.9 or newer and three free packages. No API key, paid tool or cloud service is used.

pip install -r requirements.txt

I ran everything on Python 3.13 with pandas 3.0.5, numpy 2.5.3 and scipy 1.18.1, which is one of the two package stacks the brief lists as giving the reference numbers.

## Run order

Run every command from the repository root, in this order:

1. python3 generate_data.py
2. python3 code/part_a.py
3. python3 code/part_b.py
4. python3 code/part_c.py

Each script in code/ starts with `import sys` and `sys.path.insert(0, ".")`, so Python finds helpers.py and the data/ folder from the root. Running a script from inside code/ will fail.

What each step does:

- generate_data.py writes data/restaurants_raw.csv and prints the row count (1665).
- code/part_a.py writes outputs/fingerprint.txt and outputs/part_a_results.txt. It also prints the fingerprint lines and the number of de-duplicated rows whose is_chain value is anything other than exactly Yes or No (89), and saves that count in outputs/part_a_is_chain_check.txt so the figure quoted in docs/data_dictionary.md traces to an output file.
- code/part_b.py imports the cleaning function from code/part_a.py and writes outputs/part_b_results.txt and the three part_b CSV tables.
- code/part_c.py imports the full-precision cuisine table from code/part_b.py and writes outputs/part_c_results.txt and outputs/part_c_scores.csv.

Every file write sits under `if __name__ == "__main__":`, so importing one Part from another never rewrites its outputs. I checked that a fresh clone, run in this order, regenerates every file in outputs/ with no differences.

## Fingerprint

These lines are printed by code/part_a.py and saved in outputs/fingerprint.txt. They match the brief exactly, so this is the reference data.

restaurants_raw.csv rows = 1665
sum of monthly_orders = 538485
sum of price_for_two = 800700

## Cleaning rules and why each is reasonable

The rules run in this order inside build_clean_table() in code/part_a.py. Counts come from outputs/part_a_results.txt.

1. Duplicates. An exact copy of a row is the same listing counted twice, so it is dropped (keeping the first copy and the file order), while a blank cell is a missing value on a real listing and is kept. 45 duplicate rows were removed, leaving 1620.
2. Defect counts. Counting problems before fixing them records how dirty the extract was, which no later step can recover. On the 1620 rows: 109 blank ratings, 14 ratings above 5, 13 prices above INR 3000, 13 negative order counts, 24 raw city spellings and 21 raw cuisine spellings.
3. Text standardisation. Bangalore, bengaluru and "Bengaluru " are one city, so stripping spaces, lower-casing and mapping old names (bangalore, new delhi, bombay, calcutta, madras) to current ones stops one city or cuisine from splitting into several groups. After this step there are exactly 12 cities and 12 cuisines; is_chain becomes 1 for yes or y and 0 otherwise.
4. Impossible values. A rating of 45, a price typed with an extra zero or a negative order count is a typing error, and the median of the valid values is a stand-in that outliers do not pull around. The medians are rating 4.1000, price INR 370 and orders 278.0000.
5. Blank ratings. Filling with the observed mean (4.0911) keeps each listing and its orders in the analysis without shifting the average rating.
6. Scope. The question is about Tier-1 cities, so the 363 Tier-2 rows are removed, leaving 1257 Tier-1 rows; the medians and mean above were fixed on all cities before this step, as the brief pins.
7. Price tier. Fixed INR bands turn a continuous price into groups a category manager can act on: Budget below INR 300 (427 rows), Mid INR 300 to 599 (582), Premium INR 600 to 999 (203), Luxe INR 1000 or more (45).

Values computed before they were used to replace anything: median_valid_rating (4.1000), median_valid_price (370.0000) and median_valid_orders (278.0000) were computed on the de-duplicated table, all 12 cities, from valid non-blank values only, before any replacement. mean_rating_observed (4.0911) was computed after the impossible ratings were replaced and before any blank was filled. All defect counts were taken after de-duplication and before any replacement.

## Headline results

Part A, the clean foundation (outputs/part_a_results.txt). After cleaning, 1257 Tier-1 listings carry 480255 monthly orders, an average of 382.0644 orders per restaurant, with a mean rating of 4.0872. 245 of them are chains. The KPI tree in docs/kpi_tree.md breaks the North Star into 1257 × 382.0644 = 480254.9508, with the gap to 480255 due only to rounding.

Part B, where the orders are (outputs/part_b_results.txt and the part_b CSVs). North Indian is first by total orders (97609), but Biryani is first per restaurant (590.3534), because North Indian simply has more listings (192 against 116). Totals mislead; orders per restaurant is the fair comparison. Mid is the strongest price tier at 433.1409 orders per restaurant, and the best cuisine-and-price cell is Biryani | Mid at 627.2469 across 81 restaurants.

Part B, two claims tested with a one-tailed Welch test at alpha 0.05:

| test | claim | mean a | mean b | t | p (one-tailed) | reject H0 |
|---|---|---|---|---|---|---|
| 1 | Premium restaurants are where the volume is (a = Premium, b = Mid) | 325.3695 | 433.1409 | -6.6342 | 0.0000 | yes |
| 2 | Pizza and Mughlai are equally popular (a = Pizza, b = Mughlai) | 332.1134 | 332.2267 | -0.0053 | 0.4979 | no |

Premium restaurants sell fewer orders than Mid ones, so the first claim fails. The second test does not show a difference, but "not proven" is not the same as "equal". The cause of the tier gap is unknown; cuisine mix is a likely lurking variable.

Part C, the investment score (outputs/part_c_results.txt and outputs/part_c_scores.csv). Score = 0.50 × z_mean_orders + 0.30 × z_mean_rating − 0.20 × z_restaurants. The minus sign means a crowded cuisine, with little headroom for new listings, scores lower.

| rank | cuisine | score |
|---|---|---|
| 1 | Biryani | 0.8050 |
| 2 | South Indian | 0.3730 |
| 3 | Mughlai | 0.2326 |

Under the three alternative weight sets the top three are: demand, Biryani; North Indian; South Indian. Quality, Desserts; Bakery; Biryani. Headroom, Biryani; Mughlai; Bakery. Only Biryani stays in the top three every time (count_stable_in_all_four = 1), so South Indian and Mughlai are conditional picks. Mughlai leads fourth-placed Desserts by only 0.2326 − 0.2063 = 0.0263.

## Where the written answers are

| Part | brief item | file |
|---|---|---|
| A | A.1 load, fingerprint, clean | code/part_a.py, outputs/fingerprint.txt, outputs/part_a_results.txt, this README |
| A | A.2 KPI tree | docs/kpi_tree.md |
| A | A.3 data dictionary | docs/data_dictionary.md |
| B | B.1 and B.2 tables and tests | code/part_b.py, outputs/part_b_results.txt, outputs/part_b_cuisine_table.csv, outputs/part_b_tier_table.csv, outputs/part_b_cell_table.csv |
| B | B.3 findings | docs/part_b_findings.md |
| C | C.1 and C.2 score and stability | code/part_c.py, outputs/part_c_results.txt, outputs/part_c_scores.csv |
| C | C.3 recommendation | docs/part_c_findings.md |
| D | D.1 agent specification and grounding | agent/agent_spec.md, agent/grounding_pack.md |
| D | D.2 runs and verification | agent/baseline_run.md, agent/run_1.md, agent/verification_log.md |
| D | D.3 chart specification | docs/chart_spec.md |
| D | D.4 executive memo | docs/executive_memo.md |

## Conventions followed

- Results files use one `key = value` line per key, in the order the brief gives, formatted with fmt() from helpers.py: counts and totals as integers, decimals to 4 places, yes/no values as yes or no.
- Every CSV uses the exact header from the brief and float_format="%.4f".
- Aggregation uses groupby on one column at a time; the cell table uses a derived key, cuisine + " | " + price_tier.
- Part C works from the full-precision cuisine table in memory, not the rounded CSV, and uses pandas std() with no arguments.
- Money is written in INR. No file contains a link; files are named by plain path.
- Only .py, .txt, .csv and .md files are committed. No images, PDFs, slides or data files.

## Limitations

The data is synthetic and covers a single month of listings, so it cannot show seasonality or whether a cuisine is growing. Every pattern in this pack is a correlation; where the data does not show a cause, the written files say "cause unknown". Two of the three picks change when the weights change, so the recommendation is firm for Biryani and conditional for the other two.

## AI help

An AI coding assistant (Claude) helped draft and debug code/part_a.py, code/part_b.py and code/part_c.py and helped draft the written files in docs/ and agent/. generate_data.py and helpers.py are the provided scripts, committed unchanged. I ran every script myself, checked the fingerprint, and checked that every number in the written files comes from the committed outputs/ files or from a ratio or difference of them with the arithmetic shown. The two chat runs in agent/baseline_run.md and agent/run_1.md were done by me in the free plan of ChatGPT and pasted verbatim. I can explain every line.
