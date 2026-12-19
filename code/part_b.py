# Part B: where the Tier-1 orders sit (cuisine, price tier, cuisine-and-price cell)
# and two Welch t-tests. Run from the repository root: python3 code/part_b.py
import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

import pandas as pd
from helpers import fmt, welch_test
from part_a import get_tier1_table

TIER_ORDER = ["Budget", "Mid", "Premium", "Luxe"]


def cuisine_table(df):
    # one row per cuisine, sorted by total orders (highest first)
    table = pd.DataFrame({
        "restaurants": df.groupby("cuisine")["monthly_orders"].count(),
        "total_orders": df.groupby("cuisine")["monthly_orders"].sum(),
        "mean_orders": df.groupby("cuisine")["monthly_orders"].mean(),
        "mean_rating": df.groupby("cuisine")["rating"].mean(),
    })
    return table.sort_values(by="total_orders", ascending=False)


def tier_table(df):
    # one row per price tier, sorted by mean orders (highest first)
    table = pd.DataFrame({
        "restaurants": df.groupby("price_tier")["monthly_orders"].count(),
        "total_orders": df.groupby("price_tier")["monthly_orders"].sum(),
        "mean_orders": df.groupby("price_tier")["monthly_orders"].mean(),
    })
    return table.sort_values(by="mean_orders", ascending=False)


def cell_table(df):
    # combined key "cuisine | price_tier"; keep cells with at least 10 restaurants
    df = df.copy()
    df["cell"] = df["cuisine"] + " | " + df["price_tier"]
    table = pd.DataFrame({
        "restaurants": df.groupby("cell")["monthly_orders"].count(),
        "mean_orders": df.groupby("cell")["monthly_orders"].mean(),
    })
    table = table[table["restaurants"] >= 10]
    return table.sort_values(by="mean_orders", ascending=False)


def build_part_b():
    df = get_tier1_table()
    cuis = cuisine_table(df)
    tiers = tier_table(df)
    cells = cell_table(df)

    res = {}
    res["top_cuisine_by_total_orders"] = cuis.index[0]
    res["top_cuisine_total_orders"] = int(cuis["total_orders"].iloc[0])
    by_mean = cuis.sort_values(by="mean_orders", ascending=False)
    res["top_cuisine_by_mean_orders"] = by_mean.index[0]
    res["top_cuisine_mean_orders"] = float(by_mean["mean_orders"].iloc[0])
    res["top_price_tier_by_mean_orders"] = tiers.index[0]
    for name in TIER_ORDER:
        res["mean_orders_" + name] = float(tiers.loc[name, "mean_orders"])
    res["cells_with_10_or_more"] = len(cells)
    res["best_cell"] = cells.index[0]
    res["best_cell_mean_orders"] = float(cells["mean_orders"].iloc[0])

    # Test 1: H0 mean(Premium) >= mean(Mid); H1 mean(Premium) < mean(Mid)
    a = df.loc[df["price_tier"] == "Premium", "monthly_orders"]
    b = df.loc[df["price_tier"] == "Mid", "monthly_orders"]
    m_a, m_b, t, dof, p = welch_test(a, b)
    res["test1_mean_a"] = float(m_a)
    res["test1_mean_b"] = float(m_b)
    res["test1_t"] = float(t)
    res["test1_df"] = float(dof)
    res["test1_p_one_tail"] = float(p)
    res["test1_reject_h0"] = bool(p < 0.05)

    # Test 2: H0 mean(Pizza) >= mean(Mughlai); H1 mean(Pizza) < mean(Mughlai)
    a = df.loc[df["cuisine"] == "Pizza", "monthly_orders"]
    b = df.loc[df["cuisine"] == "Mughlai", "monthly_orders"]
    m_a, m_b, t, dof, p = welch_test(a, b)
    res["test2_mean_a"] = float(m_a)
    res["test2_mean_b"] = float(m_b)
    res["test2_t"] = float(t)
    res["test2_df"] = float(dof)
    res["test2_p_one_tail"] = float(p)
    res["test2_reject_h0"] = bool(p < 0.05)
    return cuis, tiers, cells, res


def get_cuisine_table():
    """Full-precision cuisine table for Part C."""
    return cuisine_table(get_tier1_table())


if __name__ == "__main__":
    cuis, tiers, cells, res = build_part_b()
    cuis.to_csv("outputs/part_b_cuisine_table.csv", index_label="cuisine", float_format="%.4f")
    tiers.to_csv("outputs/part_b_tier_table.csv", index_label="price_tier", float_format="%.4f")
    cells.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")
    with open("outputs/part_b_results.txt", "w") as f:
        for key, value in res.items():
            f.write(key + " = " + fmt(value) + "\n")
    print("Part B outputs written")
