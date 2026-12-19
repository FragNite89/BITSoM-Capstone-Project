# Part C findings: which three cuisines to invest in

Numbers come from outputs/part_c_results.txt, outputs/part_c_scores.csv and outputs/part_b_cuisine_table.csv. The score is 0.50 × z_mean_orders + 0.30 × z_mean_rating − 0.20 × z_restaurants across the 12 cuisines in the 1257 Tier-1 listings.

## (a) Recommendation

| rank | cuisine | mean_orders | mean_rating | restaurants | score |
|---|---|---|---|---|---|
| 1 | Biryani | 590.3534 | 4.1004 | 116 | 0.8050 |
| 2 | South Indian | 442.5410 | 4.1838 | 122 | 0.3730 |
| 3 | Mughlai | 332.2267 | 4.2032 | 75 | 0.2326 |

Biryani leads on demand per restaurant by a wide margin. South Indian pairs solid demand with a good rating. Mughlai gets in on rating and headroom: only 75 listings, so it is not crowded. North Indian has more total orders than any of them but drops to sixth (score 0.0914) because 192 listings leave little headroom; crowded cuisines lack room for new listings.

## (b) How stable the picks are

Biryani is the only stable pick (stable_in_all_four = Biryani, count_stable_in_all_four = 1). It is in the top three under all three alternative weight sets:

- demand (0.70, 0.20, −0.10): Biryani; North Indian; South Indian
- quality (0.30, 0.50, −0.20): Desserts; Bakery; Biryani
- headroom (0.40, 0.20, −0.40): Biryani; Mughlai; Bakery

South Indian survives only the demand set, and Mughlai survives only the headroom set. I would commit to Biryani now and treat South Indian and Mughlai as conditional picks: fund them in a smaller first tranche, and confirm them with a second month of data before scaling. If the category lead cares most about rating, Desserts and Bakery are the cuisines that would replace them.

## (c) The gap between third and fourth

Mughlai (0.2326) sits only 0.2326 − 0.2063 = 0.0263 above fourth-placed Desserts (0.2063), far smaller than the 0.8050 − 0.3730 = 0.4320 gap between first and second, so the third slot is close to a tie and a small change in weights or data could swap it.

## (d) Caveat and limitation

The score ranks cuisines by how they correlate with orders and ratings; it does not show that adding listings in a cuisine will cause more orders, and new restaurants may simply split existing demand (cause unknown). The data is also a single monthly snapshot of listings, so seasonal swings, recent openings and festival months are invisible, and one month cannot show whether a cuisine is growing or fading.
