# EV Market Entry Strategy Simulator

A decision-intelligence platform for evaluating EV charging market opportunities and identifying optimal market-entry strategies.

The application combines market attractiveness scoring, financial modeling, Monte Carlo risk simulation, and strategy optimization into an interactive web dashboard.

---

## Overview

Entering a new EV charging market involves balancing market potential, investment requirements, expected returns, and risk.

This project simulates that decision-making process by allowing users to:

- Evaluate different Indian markets
- Compare market attractiveness
- Estimate financial outcomes
- Simulate investment risk using Monte Carlo analysis
- Compare multiple market-entry strategies
- Generate a recommended entry strategy
- Visualize the results through an interactive dashboard

The goal is to demonstrate how quantitative analysis can support strategic business decisions.

---

## Key Features

### Market Analysis

Evaluates cities using a market-attractiveness scoring framework and ranks potential markets.

### Financial Modeling

Estimates:

- Initial investment
- Revenue
- Operating costs
- Profitability
- Expected ROI

for different entry strategies.

### Monte Carlo Risk Simulation

Simulates uncertain business outcomes to estimate:

- Expected ROI
- Probability of profit
- Probability of loss
- ROI percentiles
- Risk levels

### Strategy Optimization

Compares four market-entry strategies:

- Direct Entry
- Partnership
- Joint Venture
- Acquisition

The system evaluates each strategy and produces a strategy score to identify the strongest option.

### Interactive Dashboard

The React frontend provides a visual interface for:

- Selecting a target market
- Running analysis
- Comparing strategies
- Viewing financial metrics
- Understanding market rankings

---

## Architecture

```text
                    ┌─────────────────────┐
                    │   React Frontend    │
                    │                     │
                    │ Interactive         │
                    │ Decision Dashboard  │
                    └──────────┬──────────┘
                               │
                               │ REST API
                               ▼
                    ┌─────────────────────┐
                    │    FastAPI Backend  │
                    └──────────┬──────────┘
                               │
              ┌────────────────┼────────────────┐
              │                │                │
              ▼                ▼                ▼
       Market Analysis   Financial Model   Risk Simulation
              │                │                │
              └────────────────┼────────────────┘
                               ▼
                    Strategy Optimizer
                               │
                               ▼
                    Market Entry Decision
