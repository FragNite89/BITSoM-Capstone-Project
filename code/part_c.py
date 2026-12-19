# Part C: score the 12 cuisines with the pinned formula and test how stable the top 3 is.
# Run from the repository root: python3 code/part_c.py
import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

import pandas as pd
from helpers import fmt
from part_b import get_cuisine_table

BASE_WEIGHTS = (0.50, 0.30, -0.20)
ALT_WEIGHTS = {
    "demand": (0.70, 0.20, -0.10),
    "quality": (0.30, 0.50, -0.20),
    "headroom": (0.40, 0.20, -0.40),
}


def zscore(series):
    # z = (value - mean) / std, pandas default std (sample, ddof=1)
    return (series - series.mean()) / series.std()


def z_table(cuis):
    # standardise the three columns across the 12 cuisines (full precision, in memory)
    return pd.DataFrame({
        "z_mean_orders": zscore(cuis["mean_orders"]),
        "z_mean_rating": zscore(cuis["mean_rating"]),
        "z_restaurants": zscore(cuis["restaurants"]),
    })


def score(z, weights):
    # weights are (w_mean_orders, w_mean_rating, w_restaurants); w_restaurants is negative
    w_o, w_r, w_n = weights
    return w_o * z["z_mean_orders"] + w_r * z["z_mean_rating"] + w_n * z["z_restaurants"]


def top3(z, weights):
    return list(score(z, weights).sort_values(ascending=False).head(3).index)


def build_part_c():
    cuis = get_cuisine_table()
    z = z_table(cuis)
    z["score"] = score(z, BASE_WEIGHTS)
    scores = z.sort_values(by="score", ascending=False)

    picks = list(scores.head(3).index)
    res = {}
    for i, name in enumerate(picks, start=1):
        res["pick_" + str(i)] = name
    for i, name in enumerate(picks, start=1):
        res["pick_" + str(i) + "_score"] = float(scores.loc[name, "score"])

    # stress test: top 3 under each alternative weight set
    alt_tops = {}
    for set_name, weights in ALT_WEIGHTS.items():
        alt_tops[set_name] = top3(z, weights)
        res["top3_" + set_name] = "; ".join(alt_tops[set_name])

    # a pick is stable when it stays in the top 3 under all three alternative sets
    stable = [p for p in picks if all(p in t for t in alt_tops.values())]
    res["stable_in_all_four"] = "; ".join(stable) if stable else "none"
    res["count_stable_in_all_four"] = len(stable)
    return scores, res


if __name__ == "__main__":
    scores, res = build_part_c()
    scores.to_csv("outputs/part_c_scores.csv", index_label="cuisine", float_format="%.4f")
    with open("outputs/part_c_results.txt", "w") as f:
        for key, value in res.items():
            f.write(key + " = " + fmt(value) + "\n")
    print("Part C outputs written")
