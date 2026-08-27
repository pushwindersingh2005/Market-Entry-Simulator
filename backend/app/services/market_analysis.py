import pandas as pd
from pathlib import Path


DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "cities.csv"


# Weight of each factor in the final market attractiveness score
WEIGHTS = {
    "ev_adoption": 0.15,
    "ev_growth": 0.15,
    "charging_gap": 0.15,
    "market_size": 0.15,
    "competition": 0.10,
    "income_index": 0.10,
    "operating_cost": 0.10,
    "regulatory_support": 0.10,
}


def load_market_data():
    return pd.read_csv(DATA_PATH)


def calculate_market_score(city_data):
    score = 0

    for factor, weight in WEIGHTS.items():

        value = city_data[factor]

        # Higher competition and higher operating costs
        # make a market less attractive.
        if factor in ["competition", "operating_cost"]:
            value = 100 - value

        score += value * weight

    return round(score, 2)


def analyze_city(city_name: str):

    df = load_market_data()

    city = df[
        df["city"].str.lower() == city_name.lower()
    ]

    if city.empty:
        raise ValueError(f"City '{city_name}' not found.")

    city_data = city.iloc[0]

    score = calculate_market_score(city_data)

    return {
        "city": city_data["city"],
        "market_score": score,
        "factors": {
            "ev_adoption": city_data["ev_adoption"],
            "ev_growth": city_data["ev_growth"],
            "charging_gap": city_data["charging_gap"],
            "market_size": city_data["market_size"],
            "competition": city_data["competition"],
            "income_index": city_data["income_index"],
            "operating_cost": city_data["operating_cost"],
            "regulatory_support": city_data["regulatory_support"],
        }
    }


def rank_cities():

    df = load_market_data()

    df["market_score"] = df.apply(
        calculate_market_score,
        axis=1
    )

    ranking = df[
        ["city", "market_score"]
    ].sort_values(
        by="market_score",
        ascending=False
    )

    return ranking.to_dict(orient="records")