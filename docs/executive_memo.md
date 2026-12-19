# Memo: where to add restaurants next

To: Category Lead, Swiggy restaurant catalog
From: Junior Analyst, Category Planning
Date: 19 December 2026

## Problem

We need to choose three cuisines for more catalog investment in the eight Tier-1 cities. Onboarding effort is limited, so backing the wrong cuisines wastes it on listings that sell little.

## Challenge

The extract was not usable as delivered. Of 1665 rows, 45 were exact duplicates, 109 ratings were blank, and cities came in 24 spellings for 12 real cities. After cleaning, 1257 Tier-1 listings remain. Totals also mislead: North Indian leads on total orders (97609) only because it has the most listings. The fair measure is orders per restaurant. Two claims also needed testing. Premium restaurants average 325.3695 orders against 433.1409 for Mid (p = 0.0000), so the "premium drives volume" claim fails. Pizza (332.1134) and Mughlai (332.2267) differ by 332.2267 − 332.1134 = 0.1133 orders with p = 0.4979; that is not proven different, which is not the same as equal.

## Resolution

Invest first in Biryani: 590.3534 orders per restaurant, score 0.8050, and it stays in the top three under every weight set we tried. South Indian (score 0.3730) and Mughlai (score 0.2326) follow, but each holds its place under only one of the three alternative weight sets, and Mughlai sits just 0.2326 − 0.2063 = 0.0263 above Desserts. Treat those two as conditional.

The caveat that could change this: the data is one month of listings and shows correlation only. Whether new listings add orders or split existing demand is cause unknown.

Next step: the Restaurant Onboarding lead funds a first Biryani tranche and a smaller South Indian and Mughlai pilot, then reruns this pack on January data by 31 January 2027.
