import numpy as np


def run_monte_carlo(
    initial_investment: float,
    base_sessions: float,
    base_revenue_per_session: float,
    base_operating_cost_per_session: float,
    fixed_cost: float,
    revenue_multiplier: float = 1.0,
    simulations: int = 10_000,
    random_seed: int = 42,
):

    rng = np.random.default_rng(random_seed)

    # Uncertainty assumptions
    demand_growth = rng.normal(
        loc=0.15,
        scale=0.05,
        size=simulations
    )

    revenue_per_session = rng.normal(
        loc=base_revenue_per_session,
        scale=base_revenue_per_session * 0.10,
        size=simulations
    )

    operating_cost = rng.normal(
        loc=base_operating_cost_per_session,
        scale=base_operating_cost_per_session * 0.10,
        size=simulations
    )

    # Prevent impossible values
    demand_growth = np.clip(
        demand_growth,
        0.03,
        0.30
    )

    revenue_per_session = np.clip(
        revenue_per_session,
        base_revenue_per_session * 0.70,
        base_revenue_per_session * 1.30
    )

    operating_cost = np.clip(
        operating_cost,
        base_operating_cost_per_session * 0.70,
        base_operating_cost_per_session * 1.30
    )

    # Calculate five-year outcomes
    five_year_profits = []

    for i in range(simulations):

        sessions = base_sessions
        total_profit = 0

        for year in range(5):

            if year > 0:
                sessions *= (1 + demand_growth[i])

            revenue = (
                sessions
                * revenue_per_session[i]
                * revenue_multiplier
            )

            variable_cost = (
                sessions
                * operating_cost[i]
            )

            profit = (
                revenue
                - variable_cost
                - fixed_cost
            )

            total_profit += profit

        five_year_profits.append(total_profit)

    five_year_profits = np.array(
        five_year_profits
    )

    roi = (
        five_year_profits
        / initial_investment
    ) * 100

    return {
        "simulations": simulations,
        "expected_roi": round(float(np.mean(roi)), 2),
        "median_roi": round(float(np.median(roi)), 2),

        "probability_of_profit": round(
            float(np.mean(roi > 0) * 100),
            2
        ),

        "probability_of_roi_above_20": round(
            float(np.mean(roi > 20) * 100),
            2
        ),

        "probability_of_loss": round(
            float(np.mean(roi < 0) * 100),
            2
        ),

        "roi_percentiles": {
            "p10": round(float(np.percentile(roi, 10)), 2),
            "p25": round(float(np.percentile(roi, 25)), 2),
            "p50": round(float(np.percentile(roi, 50)), 2),
            "p75": round(float(np.percentile(roi, 75)), 2),
            "p90": round(float(np.percentile(roi, 90)), 2),
        }
    }