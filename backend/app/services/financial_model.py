import numpy as np


# Base business assumptions
BASE_ASSUMPTIONS = {
    "initial_investment": 50_000_000,   # ₹50M
    "chargers": 100,
    "charger_cost": 3_500_000,
    "sessions_per_day": 8,
    "revenue_per_session": 350,
    "operating_cost_per_session": 120,
    "annual_fixed_cost": 8_000_000,
    "annual_growth": 0.15,
}


def calculate_financials(
    market_score: float,
    strategy: str = "partnership"
):

    assumptions = BASE_ASSUMPTIONS.copy()

    # Entry strategy changes investment and economics
    strategy_adjustments = {
        "direct": {
            "investment_multiplier": 1.40,
            "revenue_multiplier": 1.15,
            "fixed_cost_multiplier": 1.30,
        },
        "partnership": {
            "investment_multiplier": 0.70,
            "revenue_multiplier": 0.90,
            "fixed_cost_multiplier": 0.75,
        },
        "joint_venture": {
            "investment_multiplier": 0.85,
            "revenue_multiplier": 1.00,
            "fixed_cost_multiplier": 0.90,
        },
        "acquisition": {
            "investment_multiplier": 1.80,
            "revenue_multiplier": 1.30,
            "fixed_cost_multiplier": 1.20,
        },
    }

    if strategy not in strategy_adjustments:
        raise ValueError(
            "Strategy must be: direct, partnership, joint_venture, or acquisition"
        )

    adjustment = strategy_adjustments[strategy]

    initial_investment = (
        assumptions["initial_investment"]
        * adjustment["investment_multiplier"]
    )

    revenue_multiplier = adjustment["revenue_multiplier"]

    fixed_cost = (
        assumptions["annual_fixed_cost"]
        * adjustment["fixed_cost_multiplier"]
    )

    years = []

    current_sessions = (
        assumptions["chargers"]
        * assumptions["sessions_per_day"]
        * 365
    )

    for year in range(1, 6):

        # Demand grows every year
        if year > 1:
            current_sessions *= (
                1 + assumptions["annual_growth"]
            )

        revenue = (
            current_sessions
            * assumptions["revenue_per_session"]
            * revenue_multiplier
        )

        variable_cost = (
            current_sessions
            * assumptions["operating_cost_per_session"]
        )

        total_cost = variable_cost + fixed_cost

        profit = revenue - total_cost

        years.append({
            "year": year,
            "sessions": round(current_sessions),
            "revenue": round(revenue),
            "cost": round(total_cost),
            "profit": round(profit),
        })

    total_revenue = sum(
        year["revenue"] for year in years
    )

    total_profit = sum(
        year["profit"] for year in years
    )

    roi = (
        total_profit / initial_investment
    )

    # Break-even calculation
    cumulative_profit = 0
    break_even_year = None

    for year in years:

        cumulative_profit += year["profit"]

        if cumulative_profit >= initial_investment:
            break_even_year = year["year"]
            break

    # Market attractiveness affects execution risk
    if market_score >= 80:
        risk_level = "LOW"
    elif market_score >= 70:
        risk_level = "MEDIUM"
    else:
        risk_level = "HIGH"

    return {
        "strategy": strategy,
        "initial_investment": round(initial_investment),
        "five_year_revenue": round(total_revenue),
        "five_year_profit": round(total_profit),
        "roi": round(roi * 100, 2),
        "break_even_year": break_even_year,
        "risk_level": risk_level,
        "yearly_forecast": years,
    }