# KPI tree: monthly orders across Tier-1 listings

All values come from outputs/part_a_results.txt and outputs/part_b_tier_table.csv. Ratios show their arithmetic.

## North Star

- total_monthly_orders = 480255 (sum of monthly_orders over the 1257 cleaned Tier-1 rows). Owner: Category Lead, Tier-1 restaurant catalog.
  - The North Star splits into two factors: tier1_rows × mean_monthly_orders = 1257 × 382.0644 = 480254.9508. The gap to 480255 is only rounding, because mean_monthly_orders is printed to 4 decimals.

## Influencing metrics (they move the North Star)

- Listed Tier-1 restaurants: tier1_rows = 1257. Owner: Restaurant Onboarding team.
  - Each extra listing adds its own orders, so at the current average one more restaurant adds about 382 orders a month to the North Star.
- Orders per restaurant: mean_monthly_orders = 382.0644 (total_monthly_orders / tier1_rows = 480255 / 1257). Owner: Category Merchandising team (featured cuisines and placement).
  - Raising average demand per listing lifts the North Star without adding crowding, and it is the fair way to compare cuisines because totals reward cuisines that simply have more restaurants.
- Mid-tier share of listings: tier_Mid / tier1_rows = 582 / 1257 = 0.4630. Owner: Pricing and Partner Growth team.
  - Mid-tier restaurants average 433.1409 orders against 325.3695 for Premium (mean_orders_Mid and mean_orders_Premium), so a mix that tilts towards Mid raises mean_monthly_orders; the cause of that gap is unknown.
- Top-cuisine share of orders: top_cuisine_total_orders / total_monthly_orders = 97609 / 480255 = 0.2032 (North Indian, from outputs/part_b_results.txt). Owner: Category Merchandising team.
  - Growth in the biggest cuisine moves the North Star most in absolute terms, but it also shows how much of the total rests on one cuisine.

## Guardrails (must not be harmed while the North Star is pushed)

- Customer rating: mean_rating_clean = 4.0872. Owner: Restaurant Quality and Ratings team.
  - Onboarding many restaurants fast to raise listings can let weaker kitchens in and pull the average rating down.
- Chain share: chain_restaurants / tier1_rows = 245 / 1257 = 0.1949. Owner: Partner Growth team (independent restaurants).
  - Signing large chains is the quickest way to add listings and orders, which can crowd out independent restaurants and narrow choice.
- Blank-rating share: blank_rating / rows_after_dedupe = 109 / 1620 = 0.0673 (all de-duplicated rows, all cities). Owner: Catalog Data Quality team.
  - New listings arrive with no ratings, so pushing listings hard raises the share of ratings that must be filled with a mean, which makes rating-based decisions less reliable.

## What kind of tree this is

This tree is descriptive: it records what happened in one month of listings and how the North Star breaks into its parts. Part C adds a prescriptive step, a weighted score that turns these descriptive numbers into a ranked recommendation of which cuisines to invest in next.
