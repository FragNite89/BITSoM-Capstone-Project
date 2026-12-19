# Chart specification

Three charts carry the decision. None is drawn or submitted; each is defined by its specification and the table of values behind it, copied from outputs/.

## Chart 1: Orders per restaurant by price tier

- Question: which price tier gets the most orders per restaurant, and is Premium really where the volume is?
- Type and rule: vertical bar chart; the rule is comparison (one value across a few categories).
- Axes: x = price tier in order Budget, Mid, Premium, Luxe (ordered by price, not by value, so the reader sees the price ladder); y = mean monthly orders per restaurant, in orders per month.
- Baseline: the y axis starts at zero. Bar length encodes the value, so a cut axis would stretch the gap between Mid (433.1409) and Premium (325.3695) and push the lie factor above 1.
- Colour: one hue (a single blue) with saturation rising from Budget to Luxe, because the tiers are ordered; the palette is colour-blind safe and there is no rainbow. The Mid bar carries its value label.
- Values (outputs/part_b_tier_table.csv):

| price_tier | restaurants | total_orders | mean_orders |
|---|---|---|---|
| Budget | 427 | 154358 | 361.4941 |
| Mid | 582 | 252088 | 433.1409 |
| Premium | 203 | 66050 | 325.3695 |
| Luxe | 45 | 7759 | 172.4222 |

## Chart 2: Demand per restaurant against crowding, by cuisine

- Question: which cuisines sell well per restaurant without already being crowded?
- Type and rule: scatter plot, one point per cuisine; the rule is relationship (two measures against each other).
- Axes: x = number of Tier-1 restaurants (listings); y = mean monthly orders per restaurant (orders per month). Each point is labelled with its cuisine name.
- Baseline: both axes start at zero so distances from the origin are honest; a scatter compares position, so the lie factor stays at 1 as long as both axes use linear, uncut scales.
- Colour: hue marks category, with the three base picks in one colour-blind-safe hue (dark orange) and the other nine in neutral grey; no rainbow. A dashed line at the overall mean of 382.0644 orders (mean_monthly_orders) gives the reader a reference.
- Values (outputs/part_b_cuisine_table.csv):

| cuisine | restaurants | mean_orders |
|---|---|---|
| North Indian | 192 | 508.3802 |
| Fast Food | 155 | 465.7677 |
| Biryani | 116 | 590.3534 |
| South Indian | 122 | 442.5410 |
| Chinese | 141 | 380.2979 |
| Pizza | 97 | 332.1134 |
| Mughlai | 75 | 332.2267 |
| Desserts | 96 | 219.3750 |
| Street Food | 72 | 282.4583 |
| Bakery | 70 | 242.1571 |
| Continental | 65 | 160.9846 |
| Healthy Bowls | 56 | 150.2679 |

## Chart 3: Investment score by cuisine

- Question: which three cuisines rank highest on the pinned investment score, and how close is the third to the fourth?
- Type and rule: horizontal diverging bar chart sorted by score; the rule is comparison (ranking of categories).
- Axes: y = cuisine, sorted from highest to lowest score; x = score (a unitless weighted sum of z-scores).
- Baseline: zero is the centre, because a score of zero means an average cuisine; bars grow left or right from zero, so the lie factor is 1. Starting the axis anywhere else would make below-average cuisines look positive.
- Colour: a diverging, colour-blind-safe palette (blue for positive, orange for negative) with saturation growing with distance from zero; the three picks are outlined. No rainbow.
- Values (outputs/part_c_scores.csv):

| cuisine | score |
|---|---|
| Biryani | 0.8050 |
| South Indian | 0.3730 |
| Mughlai | 0.2326 |
| Desserts | 0.2063 |
| Bakery | 0.1634 |
| North Indian | 0.0914 |
| Pizza | -0.1612 |
| Healthy Bowls | -0.2448 |
| Fast Food | -0.2628 |
| Street Food | -0.2928 |
| Chinese | -0.3842 |
| Continental | -0.5259 |

## Dashboard layout

The three charts sit on one tiled dashboard, not a floating one, so nothing overlaps and the reading order is fixed: the score chart (Chart 3) runs down the left as the headline, with the scatter (Chart 2) and the price-tier bars (Chart 1) stacked on the right. Chart 3 acts as the filter for the others: clicking a cuisine highlights its point on the scatter and redraws the price-tier bars for that cuisine alone. The reader also gets one dashboard filter, a weight-set selector (base, demand, quality, headroom), which reorders Chart 3 so the reader can see for themselves how stable the top three is.
