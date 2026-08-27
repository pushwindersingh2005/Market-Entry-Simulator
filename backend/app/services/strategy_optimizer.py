from app.services.market_analysis import analyze_city
from app.services.financial_model import calculate_financials
from app.services.monte_carlo import run_monte_carlo


STRATEGIES = [
    "direct",
    "partnership",
    "joint_venture",
    "acquisition",
]


def calculate_strategy_score(
    market_score: float,
    roi: float,
    probability_of_success: float,
    investment: float,
    risk_level: str,
):
    """
    Convert different business metrics into a single
    risk-adjusted strategy score.
    """

    # ROI contribution
    roi_score = min(max(roi, 0), 200) / 200 * 35

    # Probability contribution
    success_score = probability_of_success / 100 * 35

    # Market attractiveness contribution
    market_component = market_score / 100 * 20

    # Lower investment is preferred
    investment_score = max(
        0,
        10 - (investment / 100_000_000) * 10
    )

    # Risk penalty
    risk_penalty = {
        "LOW": 0,
        "MEDIUM": 3,
        "HIGH": 7,
    }.get(risk_level, 5)

    score = (
        roi_score
        + success_score
        + market_component
        + investment_score
        - risk_penalty
    )

    return round(max(score, 0), 2)


def optimize_city(city: str):

    market = analyze_city(city)

    results = []

    for strategy in STRATEGIES:

        financials = calculate_financials(
            market_score=market["market_score"],
            strategy=strategy,
        )

        assumptions = {
            "base_sessions": 100 * 8 * 365,
            "base_revenue_per_session": 350,
            "base_operating_cost_per_session": 120,
            "fixed_cost": 8_000_000,
        }

        revenue_multipliers = {
            "direct": 1.15,
            "partnership": 0.90,
            "joint_venture": 1.00,
            "acquisition": 1.30,
        }

        simulation = run_monte_carlo(
            initial_investment=financials[
                "initial_investment"
            ],

            base_sessions=assumptions[
                "base_sessions"
            ],

            base_revenue_per_session=assumptions[
                "base_revenue_per_session"
            ],

            base_operating_cost_per_session=assumptions[
                "base_operating_cost_per_session"
            ],

            fixed_cost=assumptions[
                "fixed_cost"
            ],

            revenue_multiplier=revenue_multipliers[
                strategy
            ],
        )

        strategy_score = calculate_strategy_score(
            market_score=market["market_score"],

            roi=simulation[
                "expected_roi"
            ],

            probability_of_success=simulation[
                "probability_of_roi_above_20"
            ],

            investment=financials[
                "initial_investment"
            ],

            risk_level=financials[
                "risk_level"
            ],
        )

        results.append({
            "strategy": strategy,
            "market_score": market["market_score"],
            "investment": financials[
                "initial_investment"
            ],
            "expected_roi": simulation[
                "expected_roi"
            ],
            "probability_of_success": simulation[
                "probability_of_roi_above_20"
            ],
            "probability_of_loss": simulation[
                "probability_of_loss"
            ],
            "risk_level": financials[
                "risk_level"
            ],
            "strategy_score": strategy_score,
        })

    results.sort(
        key=lambda x: x["strategy_score"],
        reverse=True
    )

    return {
        "city": city,
        "recommended_strategy": results[0]["strategy"],
        "strategy_score": results[0]["strategy_score"],
        "strategies": results,
    }


def optimize_all_markets():

    cities = [
        "Delhi",
        "Mumbai",
        "Bengaluru",
        "Hyderabad",
        "Pune",
        "Chennai",
        "Ahmedabad",
        "Kolkata",
    ]

    market_results = []

    for city in cities:

        result = optimize_city(city)

        best = result["strategies"][0]

        market_results.append({
            "city": city,
            "recommended_strategy": best[
                "strategy"
            ],
            "strategy_score": best[
                "strategy_score"
            ],
            "expected_roi": best[
                "expected_roi"
            ],
            "probability_of_success": best[
                "probability_of_success"
            ],
            "probability_of_loss": best[
                "probability_of_loss"
            ],
            "risk_level": best[
                "risk_level"
            ],
        })

    market_results.sort(
        key=lambda x: x["strategy_score"],
        reverse=True
    )

    return market_results