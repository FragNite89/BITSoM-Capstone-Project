# Part B findings: where the Tier-1 orders are

Numbers come from outputs/part_b_results.txt, outputs/part_b_cuisine_table.csv, outputs/part_b_tier_table.csv and outputs/part_b_cell_table.csv. All figures cover the 1257 cleaned Tier-1 listings.

## (a) Total orders and orders per restaurant point to different cuisines

North Indian is first by total orders with 97609 (top_cuisine_total_orders). Biryani is first by mean orders per restaurant with 590.3534 (top_cuisine_mean_orders), against 508.3802 for North Indian, a gap of 590.3534 − 508.3802 = 81.9732 orders per restaurant. The two differ because North Indian has the most listings, 192 against 116 for Biryani (192 / 116 = 1.6552 times as many), so its total is large even though each restaurant sells less. Totals mislead here; orders per restaurant is the fair comparison.

## (b) Leading price tier and best cell

Mid is the leading price tier with 433.1409 mean orders per restaurant (top_price_tier_by_mean_orders = Mid). Budget follows at 361.4941, then Premium at 325.3695 and Luxe at 172.4222. Of the 26 cuisine-and-price cells with at least 10 restaurants (cells_with_10_or_more), the best is Biryani | Mid at 627.2469 mean orders across 81 restaurants (best_cell, best_cell_mean_orders).

## (c) Test 1: "premium restaurants are where the volume is"

- H0: mean monthly orders of Premium restaurants ≥ mean monthly orders of Mid-tier restaurants.
- H1: mean monthly orders of Premium restaurants < mean monthly orders of Mid-tier restaurants.
- Welch one-tailed test, alpha = 0.05. Premium mean 325.3695 (test1_mean_a), Mid mean 433.1409 (test1_mean_b), t = -6.6342, df = 414.6393, one-tailed p = 0.0000 when printed to 4 decimals (test1_p_one_tail).
- Decision: p < 0.05, so I reject H0 (test1_reject_h0 = yes). Premium restaurants average fewer orders than Mid-tier ones, by 433.1409 − 325.3695 = 107.7714 orders a month. The manager's claim is not supported.
- A Type I error here would mean concluding that Premium listings sell less than Mid listings when in truth they do not, which could lead the team to deprioritise Premium onboarding and give up real volume. With p this small the risk is low, though alpha caps it at 5% by design.

## (d) Test 2: "Pizza and Mughlai are equally popular"

- H0: mean monthly orders of Pizza restaurants ≥ mean monthly orders of Mughlai restaurants. H1: Pizza mean < Mughlai mean. Alpha = 0.05.
- Pizza mean 332.1134 (test2_mean_a), Mughlai mean 332.2267 (test2_mean_b), difference 332.2267 − 332.1134 = 0.1133 orders; t = -0.0053, df = 159.8311, one-tailed p = 0.4979.
- Decision: p ≥ 0.05, so I fail to reject H0 (test2_reject_h0 = no).
- Failing to reject H0 is not proof that Pizza does at least as well as Mughlai, and it is not proof that the two are equal. It only says this sample of 97 Pizza and 75 Mughlai listings does not give enough evidence that Pizza sells less. "Not proven" is not the same as "equal"; a real gap could be hidden by the spread in orders and the small group sizes.
- A Type II error here would mean missing a real shortfall: Pizza truly sells less per restaurant than Mughlai but the test does not detect it, so the team treats the two cuisines as interchangeable and spreads investment evenly when Mughlai deserved more.

## (e) A lurking variable

Cuisine mix is a lurking variable that could explain the price-tier pattern without price causing it: the high-demand cuisines cluster in the Mid tier (Biryani | Mid has 81 restaurants and North Indian | Mid has 121 in outputs/part_b_cell_table.csv), so Mid may lead because of which cuisines sit there, not because of its price; city size could act the same way. The data shows correlation, not causation, and the cause of the tier gap is unknown.
