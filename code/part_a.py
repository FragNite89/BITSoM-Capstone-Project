# Part A: load the raw extract, record the fingerprint, clean it with the pinned rules
# and write outputs/fingerprint.txt, outputs/part_a_results.txt and outputs/part_a_is_chain_check.txt.
# Run from the repository root: python3 code/part_a.py
import sys
sys.path.insert(0, ".")

from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

RAW_PATH = "data/restaurants_raw.csv"
TIER1_CITIES = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad"]
CITY_SYNONYMS = {"bangalore": "Bengaluru", "new delhi": "Delhi", "bombay": "Mumbai",
                 "calcutta": "Kolkata", "madras": "Chennai"}


def clean_city(value):
    # strip and lower-case, map the five old names, title-case the rest
    text = str(value).strip().lower()
    if text in CITY_SYNONYMS:
        return CITY_SYNONYMS[text]
    return text.title()


def clean_cuisine(value):
    # strip, lower-case, hyphen to space, fastfood to fast food, then title-case
    text = str(value).strip().lower().replace("-", " ")
    if text == "fastfood":
        text = "fast food"
    return text.title()


def clean_chain(value):
    # yes or y means a chain (1); anything else is 0
    text = str(value).strip().lower()
    if text in ("yes", "y"):
        return 1
    return 0


def price_tier(price):
    # price bands for two people, in INR
    if price < 300:
        return "Budget"
    if price < 600:
        return "Mid"
    if price < 1000:
        return "Premium"
    return "Luxe"


def fingerprint(raw):
    # the three lines that prove this is the reference data
    return [
        "restaurants_raw.csv rows = " + str(len(raw)),
        "sum of monthly_orders = " + str(int(raw["monthly_orders"].sum())),
        "sum of price_for_two = " + str(int(raw["price_for_two"].sum())),
    ]


def build_clean_table(path=RAW_PATH):
    """Apply the pinned cleaning rules in order.
    Returns (raw table, cleaned Tier-1 table, ordered dict of Part A results, non-Yes/No is_chain count)."""
    raw = load_csv(path)
    res = {}
    res["raw_rows"] = len(raw)

    # Rule 1: drop exact duplicates, keep the first, keep file order
    df = drop_exact_duplicates(raw).copy()
    res["duplicate_rows"] = len(raw) - len(df)
    res["rows_after_dedupe"] = len(df)

    # Rule 2: count defects on the de-duplicated table, before any replacement
    res["blank_rating"] = int(df["rating"].isna().sum())
    res["impossible_rating"] = int((df["rating"] > 5).sum())
    res["impossible_price"] = int((df["price_for_two"] > 3000).sum())
    res["negative_orders"] = int((df["monthly_orders"] < 0).sum())
    res["distinct_city_spellings_before"] = count_distinct(df["city"])
    res["distinct_cuisine_spellings_before"] = count_distinct(df["cuisine"])
    # is_chain values that are not exactly Yes or No (for the data dictionary, stdout only)
    chain_bad = int((~df["is_chain"].isin(["Yes", "No"])).sum())

    # Rule 3: standardise the text columns with .map and plain functions
    df["city"] = df["city"].map(clean_city)
    df["cuisine"] = df["cuisine"].map(clean_cuisine)
    df["is_chain"] = df["is_chain"].map(clean_chain)
    res["distinct_city_after"] = count_distinct(df["city"])
    res["distinct_cuisine_after"] = count_distinct(df["cuisine"])

    # Rule 4: medians of the valid values (blanks ignored), all cities, computed before replacing
    median_rating = df.loc[df["rating"] <= 5, "rating"].median()
    median_price = df.loc[df["price_for_two"] <= 3000, "price_for_two"].median()
    median_orders = df.loc[df["monthly_orders"] >= 0, "monthly_orders"].median()
    res["median_valid_rating"] = float(median_rating)
    res["median_valid_price"] = float(median_price)
    res["median_valid_orders"] = float(median_orders)
    df["rating"] = df["rating"].mask(df["rating"] > 5, median_rating)
    df["price_for_two"] = df["price_for_two"].mask(df["price_for_two"] > 3000, median_price)
    df["monthly_orders"] = df["monthly_orders"].mask(df["monthly_orders"] < 0, median_orders)

    # Rule 5: fill blank ratings with the mean of the non-blank ratings (after rule 4, before filling)
    mean_rating_observed = df["rating"].mean()
    res["mean_rating_observed"] = float(mean_rating_observed)
    df["rating"] = df["rating"].fillna(mean_rating_observed)

    # Rule 6: keep only the eight Tier-1 cities
    tier1 = df[df["city"].isin(TIER1_CITIES)].copy()
    res["tier1_rows"] = len(tier1)
    res["tier2_rows_excluded"] = len(df) - len(tier1)
    res["chain_restaurants"] = int(tier1["is_chain"].sum())

    # Rule 7: price tier from the cleaned price
    tier1["price_tier"] = tier1["price_for_two"].map(price_tier)
    for name in ["Budget", "Mid", "Premium", "Luxe"]:
        res["tier_" + name] = int((tier1["price_tier"] == name).sum())

    # Tier-1 totals after all cleaning
    res["total_monthly_orders"] = int(tier1["monthly_orders"].sum())
    res["mean_monthly_orders"] = float(tier1["monthly_orders"].mean())
    res["mean_rating_clean"] = float(tier1["rating"].mean())
    return raw, tier1, res, chain_bad


def get_tier1_table(path=RAW_PATH):
    """Cleaned Tier-1 table for Parts B and C."""
    return build_clean_table(path)[1]


if __name__ == "__main__":
    raw, tier1, res, chain_bad = build_clean_table()
    fp = fingerprint(raw)
    with open("outputs/fingerprint.txt", "w") as f:
        f.write("\n".join(fp) + "\n")
    with open("outputs/part_a_results.txt", "w") as f:
        for key, value in res.items():
            f.write(key + " = " + fmt(value) + "\n")
    # the is_chain count is not a Part A key, so it goes to stdout and its own small file
    with open("outputs/part_a_is_chain_check.txt", "w") as f:
        f.write("is_chain_not_exactly_yes_or_no = " + fmt(chain_bad) + "\n")
    for line in fp:
        print(line)
    print("is_chain values other than exactly Yes or No (de-duplicated rows) =", chain_bad)
    print("outputs/fingerprint.txt, outputs/part_a_results.txt and outputs/part_a_is_chain_check.txt written")
