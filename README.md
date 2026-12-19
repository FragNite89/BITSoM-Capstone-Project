# Swiggy Restaurant Catalog Decision Pack

This repository answers three questions for the Swiggy category team, using synthetic data only. Can the restaurant extract be trusted? Which cuisines and price tiers drive Tier-1 orders? Which three cuisines deserve more catalog investment?

Everything is text. The code lives in code/, every number it computes lands in outputs/, and the written answers sit in docs/ and agent/.

## Run order

Run every command from the repository root. The scripts in code/ start with `sys.path.insert(0, ".")` so they can find helpers.py and the data/ folder; running them from inside code/ will fail.

1. python3 generate_data.py (writes data/restaurants_raw.csv; the data/ folder is not committed)
2. python3 code/part_a.py (writes outputs/fingerprint.txt and outputs/part_a_results.txt)
3. python3 code/part_b.py (writes outputs/part_b_results.txt and the three part_b CSV tables)
4. python3 code/part_c.py (writes outputs/part_c_results.txt and outputs/part_c_scores.csv)

Part B imports the cleaning function from code/part_a.py, and Part C imports the cuisine table from code/part_b.py. All file writes sit under `if __name__ == "__main__":`, so an import never rewrites another Part's outputs.

Tested with Python 3.13 and the package versions in requirements.txt (pandas 3.0.5, numpy 2.5.3, scipy 1.18.1).

## Fingerprint

These lines come from code/part_a.py and are also in outputs/fingerprint.txt. They match the brief, so this is the reference data.

restaurants_raw.csv rows = 1665
sum of monthly_orders = 538485
sum of price_for_two = 800700

## Why each cleaning rule is reasonable

1. Duplicates: an exact copy of a row is the same listing counted twice, so it is dropped (keeping the first copy and the file order) while a blank cell is a missing value on a real listing and is kept.
2. Defect counts: counting blanks, impossible values and raw spellings before touching them records how dirty the extract was, which no later step can recover.
3. Text standardisation: Bangalore, bengaluru and "Bengaluru " are one city, so stripping, lower-casing and mapping old names to current ones stops a single city or cuisine from splitting into several groups.
4. Impossible values: a rating of 45, a price with an extra zero or a negative order count is a typing error, and the median of the valid values is a safe stand-in that outliers do not pull around.
5. Blank ratings: filling with the observed mean keeps the listing and its orders in the analysis without moving the average rating.
6. Scope: the question is about Tier-1 cities, so the four Tier-2 cities are removed only after all city-level statistics used for cleaning are fixed.
7. Price tier: fixed INR bands (Budget below 300, Mid 300 to 599, Premium 600 to 999, Luxe 1000 or more) turn a continuous price into groups a category manager can act on.

Values computed before they were used to replace anything: median_valid_rating (4.1000), median_valid_price (370.0000) and median_valid_orders (278.0000) were computed on the de-duplicated table, all 12 cities, from valid non-blank values only, before any replacement. mean_rating_observed (4.0911) was computed after the impossible ratings were replaced and before any blank was filled. All defect counts in outputs/part_a_results.txt were taken after de-duplication and before any replacement.

## Where the answers are

Part A: outputs/part_a_results.txt, docs/kpi_tree.md, docs/data_dictionary.md
Part B: outputs/part_b_results.txt, outputs/part_b_cuisine_table.csv, outputs/part_b_tier_table.csv, outputs/part_b_cell_table.csv, docs/part_b_findings.md
Part C: outputs/part_c_results.txt, outputs/part_c_scores.csv, docs/part_c_findings.md
Part D: agent/agent_spec.md, agent/grounding_pack.md, agent/baseline_run.md, agent/run_1.md, agent/verification_log.md, docs/chart_spec.md, docs/executive_memo.md

## AI help

An AI coding assistant (Claude) helped draft and debug code/part_a.py, code/part_b.py and code/part_c.py and helped draft the written files. generate_data.py and helpers.py are the provided scripts, committed unchanged. I ran every script, checked the fingerprint, and every number in the written files comes from the committed outputs/ files or from a ratio or difference of them with the arithmetic shown. I can explain every line.
