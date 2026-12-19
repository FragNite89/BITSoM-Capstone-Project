# Grounding pack: Swiggy catalog investment question

Paste this whole file, together with agent/agent_spec.md, as the first message of the chat. The data is synthetic. Treat every fact below as true and use no other numbers.

## Grounding data

| # | fact | value | source file |
|---|---|---|---|
| 1 | Raw extract rows; exact duplicates removed; rows after de-duplication | 1665; 45; 1620 | outputs/part_a_results.txt (raw_rows, duplicate_rows, rows_after_dedupe) |
| 2 | Tier-1 listings analysed; Tier-2 rows excluded | 1257; 363 | outputs/part_a_results.txt (tier1_rows, tier2_rows_excluded) |
| 3 | Blank ratings filled with the observed mean rating | 109 blanks, filled with 4.0911 | outputs/part_a_results.txt (blank_rating, mean_rating_observed) |
| 4 | Total Tier-1 monthly orders; mean orders per restaurant; mean rating after cleaning | 480255; 382.0644; 4.0872 | outputs/part_a_results.txt (total_monthly_orders, mean_monthly_orders, mean_rating_clean) |
| 5 | Top cuisine by total orders vs by mean orders per restaurant | North Indian with 97609 total; Biryani with 590.3534 per restaurant | outputs/part_b_results.txt |
| 6 | Mean orders per restaurant by price tier | Mid 433.1409; Budget 361.4941; Premium 325.3695; Luxe 172.4222 | outputs/part_b_results.txt |
| 7 | Test 1, Premium vs Mid (H1: Premium mean < Mid mean), alpha 0.05 | t = -6.6342, p = 0.0000, reject H0 = yes | outputs/part_b_results.txt |
| 8 | Test 2, Pizza vs Mughlai (H1: Pizza mean < Mughlai mean), alpha 0.05 | means 332.1134 vs 332.2267, p = 0.4979, reject H0 = no (not proven, not equal) | outputs/part_b_results.txt |
| 9 | Base score formula and top three | 0.50 × z_mean_orders + 0.30 × z_mean_rating − 0.20 × z_restaurants; Biryani 0.8050, South Indian 0.3730, Mughlai 0.2326 | outputs/part_c_results.txt |
| 10 | Pick details (mean_orders, mean_rating, restaurants) | Biryani 590.3534, 4.1004, 116; South Indian 442.5410, 4.1838, 122; Mughlai 332.2267, 4.2032, 75 | outputs/part_b_cuisine_table.csv |
| 11 | Fourth and sixth in the base ranking | Desserts 0.2063 (4th); North Indian 0.0914 (6th, 192 restaurants) | outputs/part_c_scores.csv |
| 12 | Top three under alternative weights | demand: Biryani; North Indian; South Indian. quality: Desserts; Bakery; Biryani. headroom: Biryani; Mughlai; Bakery | outputs/part_c_results.txt |
| 13 | Picks stable under all four weight sets | Biryani only (count 1) | outputs/part_c_results.txt (stable_in_all_four, count_stable_in_all_four) |

## Decision guidelines

1. Rank cuisines by orders per restaurant, not total orders. Totals reward cuisines that already have many listings.
2. A crowded cuisine has less headroom for new listings, so a high restaurant count lowers the case for investment even when total orders are high.
3. A difference counts as real only when a test rejects H0 at alpha 0.05. A test that fails to reject means "not proven", never "equal".
4. A pick counts as firm only if it stays in the top three under the base and all three alternative weight sets. Any other pick is conditional and should be funded in a smaller first step and rechecked.
5. Never recommend on one number alone: every recommended cuisine needs its mean orders, mean rating, restaurant count and score together.
6. The data is one month of synthetic listings and shows correlation only. Where a cause is not shown, say "cause unknown".

## Guardrails

1. Use only the numbers in this pack, exactly as printed. If a number is missing, say "not in the grounding pack".
2. Never claim that a cuisine or price tier causes orders.
3. Personally identifiable information: never request, repeat or store customer, owner or staff personal data (names, phones, addresses, emails). If any appears in the chat, ask for it to be removed and do not echo it. Only aggregated cuisine-level numbers belong here.
4. Write money as INR; never use a dollar sign.
5. Recommend only; the category lead makes the decision.
