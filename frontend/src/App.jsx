import { useEffect, useState } from "react";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from "recharts";

import "./App.css";

const API_URL = "http://127.0.0.1:8000";

function App() {
  const [cities, setCities] = useState([]);
  const [selectedCity, setSelectedCity] = useState("Bengaluru");
  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    fetch(`${API_URL}/optimize`)
      .then((response) => {
        if (!response.ok) {
          throw new Error("Failed to connect to backend");
        }

        return response.json();
      })
      .then((data) => {
        setCities(data.results);
      })
      .catch((err) => {
        setError(err.message);
      });
  }, []);

  async function runAnalysis() {
    setLoading(true);
    setError("");

    try {
      const response = await fetch(
        `${API_URL}/optimize/${selectedCity}`
      );

      if (!response.ok) {
        throw new Error("Analysis failed");
      }

      const result = await response.json();

      setAnalysis(result);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="app">

      {/* HEADER */}

      <header className="header">

        <div>
          <div className="eyebrow">
            DECISION INTELLIGENCE PLATFORM
          </div>

          <h1>
            EV Market Entry
            <span> Strategy Simulator</span>
          </h1>

          <p>
            Evaluate markets, model financial outcomes,
            and identify the optimal expansion strategy.
          </p>
        </div>

        <div className="status">
          <span></span>
          SYSTEM ONLINE
        </div>

      </header>


      {/* CONTROL PANEL */}

      <section className="control-panel">

        <div className="control">

          <label>
            Target Market
          </label>

          <select
            value={selectedCity}
            onChange={(event) =>
              setSelectedCity(event.target.value)
            }
          >

            {cities.map((city) => (
              <option
                key={city.city}
                value={city.city}
              >
                {city.city}
              </option>
            ))}

          </select>

        </div>


        <button
          onClick={runAnalysis}
          disabled={loading}
        >
          {loading
            ? "ANALYZING..."
            : "RUN ANALYSIS →"}
        </button>

      </section>


      {/* ERROR */}

      {error && (
        <div className="error">
          {error}
        </div>
      )}


      {/* DASHBOARD */}

      {analysis && (

        <main>

          {/* RECOMMENDATION */}

          <section className="recommendation">

            <div>

              <div className="eyebrow">
                RECOMMENDED MARKET
              </div>

              <h2>
                {analysis.city}
              </h2>

              <p>
                Recommended entry strategy
              </p>

              <strong>
                {analysis.recommended_strategy
                  .replace("_", " ")
                  .toUpperCase()}
              </strong>

            </div>


            <div className="score">

              <div className="score-value">
                {analysis.strategy_score}
              </div>

              <div className="score-label">
                STRATEGY
                <br />
                SCORE
              </div>

            </div>

          </section>


          {/* METRICS */}

          <section className="metrics">

            <Metric
              title="Expected ROI"
              value={`${analysis.strategies[0].expected_roi}%`}
            />

            <Metric
              title="Success Probability"
              value={`${analysis.strategies[0].probability_of_success}%`}
            />

            <Metric
              title="Probability of Loss"
              value={`${analysis.strategies[0].probability_of_loss}%`}
            />

            <Metric
              title="Risk Level"
              value={analysis.strategies[0].risk_level}
            />

          </section>


          {/* STRATEGY TABLE */}

          <section className="panel">

            <div className="eyebrow">
              STRATEGIC OPTIONS
            </div>

            <h3>
              Entry Strategy Comparison
            </h3>

            <div className="table">

              <div className="table-row table-header">

                <span>Strategy</span>
                <span>Investment</span>
                <span>ROI</span>
                <span>Success</span>
                <span>Risk</span>

              </div>


              {analysis.strategies.map((item) => (

                <div
                  className="table-row"
                  key={item.strategy}
                >

                  <span className="strategy-name">
                    {item.strategy
                      .replace("_", " ")
                      .toUpperCase()}
                  </span>

                  <span>
                    ₹{(
                      item.investment / 1_000_000
                    ).toFixed(1)}M
                  </span>

                  <span>
                    {item.expected_roi}%
                  </span>

                  <span>
                    {item.probability_of_success}%
                  </span>

                  <span>
                    {item.risk_level}
                  </span>

                </div>

              ))}

            </div>

          </section>


          {/* MARKET RANKING */}

          <section className="panel">

            <div className="eyebrow">
              MARKET LANDSCAPE
            </div>

            <h3>
              Market Attractiveness
            </h3>

            <div className="chart">

              <ResponsiveContainer
                width="100%"
                height={350}
              >

                <BarChart
                  data={cities}
                  layout="vertical"
                  margin={{
                    left: 30,
                    right: 30,
                  }}
                >

                  <CartesianGrid
                    strokeDasharray="3 3"
                  />

                  <XAxis
                    type="number"
                    domain={[0, 100]}
                  />

                  <YAxis
                    type="category"
                    dataKey="city"
                    width={90}
                  />

                  <Tooltip />

                  <Bar
                    dataKey="strategy_score"
                    radius={[0, 5, 5, 0]}
                  />

                </BarChart>

              </ResponsiveContainer>

            </div>

          </section>

        </main>

      )}


      {/* EMPTY STATE */}

      {!analysis && !loading && !error && (

        <div className="empty">

          <div className="empty-number">
            01
          </div>

          <h2>
            Select a market
          </h2>

          <p>
            Run the analysis to generate a
            market-entry recommendation.
          </p>

        </div>

      )}

    </div>
  );
}


function Metric({ title, value }) {

  return (

    <div className="metric">

      <div className="metric-title">
        {title}
      </div>

      <div className="metric-value">
        {value}
      </div>

    </div>

  );
}


export default App;