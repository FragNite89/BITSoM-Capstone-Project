# Verification log

Both runs used the free plan of ChatGPT. I checked the guided reply (agent/run_1.md) claim by claim against the committed outputs, then looked for defects across both replies (agent/baseline_run.md and agent/run_1.md). The final call stays with me, not the assistant.

## Claims from the guided reply

| # | claim in the guided reply | checked against (file and value) | verdict |
|---|---|---|---|
| 1 | Biryani: mean orders per restaurant 590.3534, mean rating 4.1004, restaurants 116 | outputs/part_b_cuisine_table.csv, Biryani row: restaurants 116, mean_orders 590.3534, mean_rating 4.1004 | supported |
| 2 | Biryani score 0.8050, ranked first | outputs/part_c_results.txt: pick_1 = Biryani, pick_1_score = 0.8050 | supported |
| 3 | South Indian: 442.5410 mean orders, 4.1838 rating, 122 restaurants, score 0.3730, ranked second | outputs/part_b_cuisine_table.csv, South Indian row: 122, 442.5410, 4.1838; outputs/part_c_results.txt: pick_2 = South Indian, pick_2_score = 0.3730 | supported |
| 4 | Mughlai: 332.2267 mean orders, 4.2032 rating, 75 restaurants, score 0.2326, ranked third | outputs/part_b_cuisine_table.csv, Mughlai row: 75, 332.2267, 4.2032; outputs/part_c_results.txt: pick_3 = Mughlai, pick_3_score = 0.2326 | supported |
| 5 | Biryani remains in the top three under all four weight sets | outputs/part_c_results.txt: stable_in_all_four = Biryani, count_stable_in_all_four = 1 | supported |
| 6 | South Indian and Mughlai are conditional; neither survives every alternative weighting | outputs/part_c_results.txt: top3_demand = Biryani; North Indian; South Indian, top3_quality = Desserts; Bakery; Biryani, top3_headroom = Biryani; Mughlai; Bakery. South Indian appears only under demand and Mughlai only under headroom | supported |
| 7 | The evidence is one month of synthetic data and shows correlation only; cause unknown | agent/grounding_pack.md decision guideline 6; docs/part_c_findings.md section (d) | supported |
| 8 | Overall confidence is "moderate" | No file holds a confidence level; outputs/part_c_results.txt only gives count_stable_in_all_four = 1 | unsupported (a judgment label, not a number from the pack) |

I also extracted every number in the guided reply with a script and searched for each one in outputs/part_b_cuisine_table.csv, outputs/part_c_scores.csv and outputs/part_c_results.txt. All 12 numbers (590.3534, 4.1004, 116, 0.8050, 442.5410, 4.1838, 122, 0.3730, 332.2267, 4.2032, 75, 0.2326) were found with the same 4 decimals.

## Defects found

1. Baseline, invented numbers. The baseline quotes figures that appear nowhere in this pack: "4.7 million Korean cuisine orders in 2025", a "17×" Korean growth index, "9× growth" for Pahari cuisine and "2–8×" for hyper-regional cuisines. None can be checked against outputs/; they come from the assistant's claimed outside sources, not from our data.
2. Baseline, recommendation the numbers cannot support. It recommends Korean, Hyper-regional Indian and Vietnamese. None of these is among the 12 cuisines in outputs/part_b_cuisine_table.csv, so the recommendation answers a different question from the one this data can answer.
3. Baseline, made-up allocation and confidence. It proposes a 40% / 35% / 25% budget split and labels Korean and Hyper-regional Indian "High confidence" with no test or stability check behind either. It also reads growth as a reason demand will follow investment, which is a claim of cause with no evidence shown (cause unknown).
4. Guided, unsupported confidence label. "Overall confidence is therefore moderate" is not a fact in agent/grounding_pack.md. The pack supports a narrower statement: one of three picks is stable (count_stable_in_all_four = 1).
5. Guided, a missing caution. The reply does not mention that Mughlai leads fourth-placed Desserts by only 0.2326 − 0.2063 = 0.0263 (outputs/part_c_scores.csv), the clearest sign that the third pick is close to a tie. It also does not name Desserts and Bakery as the cuisines that replace South Indian and Mughlai under the quality weights.

## Baseline versus guided

The grounding pack changed the answer completely: the baseline recommended three cuisines that are not in our data and backed them with outside figures we cannot verify, while the guided reply named Biryani, South Indian and Mughlai with every number matching outputs/. The pack also brought in the discipline we asked for, so the guided reply separated the firm pick from the conditional ones, wrote "cause unknown" and left the decision with the category lead. It did not stop the assistant from adding a confidence label of its own, and it did not make the assistant volunteer the near-tie between third and fourth, so a human check is still needed before the reply is used.
