📊 Quant Analytics Dashboard
Real-Time Pair Trading Analytics with Adaptive Hedge Modeling

🔍 Overview
The Quant Analytics Dashboard is a real-time quantitative trading analytics platform designed to analyze pair relationships, detect mean-reversion opportunities, and evaluate strategy performance using live market data.

This project goes beyond basic visualization and implements core concepts used in professional quantitative trading systems, including:
Real-time market data ingestion
Pair trading analytics (Spread, Z-Score, Correlation)
Mean-Reversion Strategy Backtesting
Adaptive Hedge Ratio using Kalman Filter
Alerting, exportability, and clean dashboard design

🎯 Key Objectives
Analyze relative pricing between correlated assets
Detect mean-reversion signals
Compare static vs adaptive hedge models
Validate signals using backtesting
Present results in a professional, intuitive dashboard

🧠 Core Features
1. Real-Time Market Data
Live trade data ingested via Binance WebSocket
Tick-level data normalized and stored in memory
Resampling to configurable timeframes

2. Single Asset Analytics
Price chart
Volume bar chart
Last traded price
Rolling volatility
CSV export of resampled price & volume

3. Pair Analytics
For any selected asset pair:
OLS Hedge Ratio (β)
R² (goodness of fit)
Spread computation
Rolling correlation
CSV export of pair statistics

4. Spread & Z-Score Analysis
Spread = y − βx
Z-Score = standardized deviation of spread
Used as a mean-reversion signal
Configurable rolling window & threshold
CSV export of spread and Z-score

5. Alerting System
Alerts triggered when |Z-Score| > threshold
Real-time warning banners
Alert history tracking

6. Mean-Reversion Strategy Backtest
A lightweight but realistic backtest engine:
Strategy Logic
Entry: |Z| > threshold
Long spread if Z < −threshold
Short spread if Z > +threshold
Exit when Z → 0
Outputs:
Cumulative PnL curve
Total PnL
Win rate
Sharpe ratio

This validates whether the statistical signal translates into tradable performance.

7. Hedge Ratio Modeling (Major Differentiator)
🔹 OLS Hedge Ratio
Single static hedge ratio
Recomputed from regression

🔹 Kalman Filter Hedge Ratio
Time-varying hedge ratio
Adapts smoothly to market regime changes
Does not refit from scratch

🔹 OLS vs Kalman Comparison
Side-by-side chart
Numeric summary (latest, mean, std, min, max)
This highlights the difference between static and adaptive models, a key concept in professional quant systems.

8. ADF Stationarity Test
Augmented Dickey-Fuller test on spread
Evaluates whether the pair is mean-reverting
Test statistic, p-value, and critical values
CSV export of ADF results

9. Data Export
All major outputs can be downloaded as CSV:
Prices & volume
Spread
Z-score
Pair statistics
ADF test results

▶️ How to Run
1️⃣ Create virtual environment
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

2️⃣ Install dependencies
pip install -r requirements.txt

3️⃣ Run the application
streamlit run app.py

Open in browser:
http://localhost:8501

🧪 Running Tests
pytest tests/test_analytics.py
All analytics components are unit-tested to ensure correctness.

🧠 Design Philosophy
Correctness over complexity
Behavioral validation over curve-fitting
Adaptive models over static assumptions
Clear visualization over clutter
Research-grade logic with production awareness

🚀 Future Enhancements
Transaction costs & slippage modeling
OLS vs Kalman PnL comparison
Walk-forward / out-of-sample backtesting
Regime-shift detection
Risk-based position sizing
Persistent storage (Redis / TimescaleDB)

✅ Final Note
This project demonstrates:
Strong quantitative foundations
Clean software design
Real-world trading intuition
Ability to communicate complex ideas clearly