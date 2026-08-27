from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.services.market_analysis import (
    analyze_city,
    rank_cities
)

from app.services.financial_model import (
    calculate_financials
)

from app.services.monte_carlo import (
    run_monte_carlo
)

from app.services.strategy_optimizer import (
    optimize_city,
    optimize_all_markets
)


# ============================================================
# APPLICATION
# ============================================================

app = FastAPI(
    title="EV Market Entry Strategy Simulator",
    description="Decision intelligence platform for EV charging market entry.",
    version="1.0.0"
)


# ============================================================
# CORS
# ============================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================
# BASIC ENDPOINTS
# ============================================================

@app.get("/")
def root():

    return {
        "project": "EV Market Entry Strategy Simulator",
        "status": "running"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


# ============================================================
# MARKET ANALYSIS
# ============================================================

@app.get("/market/{city}")
def get_market_analysis(city: str):

    try:

        return analyze_city(city)

    except ValueError as error:

        raise HTTPException(
            status_code=404,
            detail=str(error)
        )


# ============================================================
# MARKET RANKING
# ============================================================

@app.get("/markets/ranking")
def get_market_ranking():

    return {
        "ranking": rank_cities()
    }


# ============================================================
# FINANCIAL ANALYSIS
# ============================================================

@app.get("/financials/{city}")
def get_financial_analysis(
    city: str,
    strategy: str = "partnership"
):

    try:

        market = analyze_city(city)

        financials = calculate_financials(
            market_score=market["market_score"],
            strategy=strategy.lower()
        )

        return {
            "market": market,
            "financials": financials
        }

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


# ============================================================
# MONTE CARLO RISK ANALYSIS
# ============================================================

@app.get("/risk/{city}")
def get_risk_analysis(
    city: str,
    strategy: str = "partnership"
):

    try:

        market = analyze_city(city)

        financials = calculate_financials(
            market_score=market["market_score"],
            strategy=strategy.lower()
        )

        assumptions = {
            "base_sessions": 100 * 8 * 365,
            "base_revenue_per_session": 350,
            "base_operating_cost_per_session": 120,
            "fixed_cost": 8_000_000,
        }

        strategy_multipliers = {
            "direct": 1.15,
            "partnership": 0.90,
            "joint_venture": 1.00,
            "acquisition": 1.30,
        }

        strategy_key = strategy.lower()

        if strategy_key not in strategy_multipliers:

            raise HTTPException(
                status_code=400,
                detail=(
                    "Invalid strategy. Choose from: "
                    "direct, partnership, joint_venture, acquisition"
                )
            )

        revenue_multiplier = strategy_multipliers[
            strategy_key
        ]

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

            revenue_multiplier=revenue_multiplier
        )

        return {

            "city": city,

            "strategy": strategy_key,

            "market_score": market[
                "market_score"
            ],

            "financials": financials,

            "risk_simulation": simulation
        }

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


# ============================================================
# CITY STRATEGY OPTIMIZATION
# ============================================================

@app.get("/optimize/{city}")
def get_city_optimization(city: str):

    try:

        return optimize_city(city)

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


# ============================================================
# ALL-MARKET OPTIMIZATION
# ============================================================

@app.get("/optimize")
def get_market_optimization():

    try:

        return {
            "results": optimize_all_markets()
        }

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )