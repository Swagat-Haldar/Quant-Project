# frontend/dashboard.py

import pandas as pd
import streamlit as st

from frontend.widgets import sidebar_controls
from frontend.charts import (
    price_chart,
    spread_chart,
    zscore_chart,
    correlation_chart,
    hedge_ratio_comparison_chart,
)
from alerts.alert_models import AlertRule

from analytics.backtest import MeanReversionBacktest
from analytics.kalman_hedge import KalmanHedgeRatio


# =====================================================
# UI / CSS POLISH (SAFE)
# =====================================================


def render_dashboard(
    store,
    resampler,
    price_stats,
    hedge_ratio,
    spread_calc,
    zscore_calc,
    corr_calc,
    adf_tester,
    alert_engine,
):
    st.markdown(
    """
    <style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    h1, h2, h3 {
        letter-spacing: 0.5px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


    st.title("📊 Quant Analytics Dashboard")
    st.caption(
        "Real-time market analytics, pair trading signals, and adaptive hedge modeling."
    )

    available_symbols = store.get_available_symbols()
    if not available_symbols:
        st.info("Waiting for live market data...")
        return

    controls = sidebar_controls(available_symbols)

    symbols = controls["symbols"]
    window = controls["rolling_window"]
    z_threshold = controls["z_threshold"]
    timeframe = controls["timeframe"]

    backtester = MeanReversionBacktest()
    kalman = KalmanHedgeRatio()

    # =====================================================
    # 📈 SINGLE ASSET ANALYTICS
    # =====================================================
    st.header("📈 Single Asset Analytics")
    st.caption("Price action, liquidity, and volatility overview.")

    for symbol in symbols:
        df = resampler.resample(symbol, timeframe)
        if df.empty:
            continue

        st.subheader(symbol.upper())

        st.plotly_chart(price_chart(df, symbol), use_container_width=True)

        if "volume" in df.columns:
            st.caption("Traded volume aggregated by timeframe.")
            st.bar_chart(df["volume"], height=180)

       


        stats = price_stats.compute(symbol)
        if stats:
            col1, col2 = st.columns(2)
            col1.metric("Last Price", round(stats["last_price"], 2))
            col2.metric("Volatility", round(stats["volatility"], 4))

        st.download_button(
            label=f"⬇️ Download {symbol.upper()} Prices & Volume (CSV)",
            data=df.to_csv().encode("utf-8"),
            file_name=f"{symbol}_prices_volume.csv",
            mime="text/csv",
        )

        st.divider()

    # =====================================================
    # 🔀 PAIR ANALYTICS
    # =====================================================
    if len(symbols) < 2:
        return

    s1, s2 = symbols[:2]
    st.header("🔀 Pair Analytics")
    st.caption("Relative pricing, mean-reversion signals, and dependency analysis.")

    hedge = hedge_ratio.compute(s1, s2)
    if not hedge:
        st.info("Waiting for sufficient pair data...")
        return

    col1, col2 = st.columns(2)
    col1.metric("OLS Hedge Ratio (β)", round(hedge["beta"], 4))
    col2.metric("R²", round(hedge["r2"], 4))

    pair_stats_df = pd.DataFrame(
        [{
            "symbol_x": s1.upper(),
            "symbol_y": s2.upper(),
            "hedge_ratio_beta": hedge["beta"],
            "r_squared": hedge["r2"],
        }]
    )

    st.download_button(
        label="⬇️ Download Pair Stats (CSV)",
        data=pair_stats_df.to_csv(index=False).encode("utf-8"),
        file_name="pair_stats.csv",
        mime="text/csv",
    )

    # =====================================================
    # 📉 SPREAD & SIGNALS
    # =====================================================
    spread = spread_calc.compute(s1, s2, hedge["beta"])
    if spread is None:
        return

    st.subheader("📉 Spread")
    st.caption("Relative mispricing between the two assets.")
    st.plotly_chart(spread_chart(spread), use_container_width=True)

    st.download_button(
        label="⬇️ Download Spread (CSV)",
        data=spread.to_csv().encode("utf-8"),
        file_name="spread.csv",
        mime="text/csv",
    )

    zscore = zscore_calc.compute(spread, window)
    if zscore is None:
        return

    st.subheader("📊 Z-Score")
    st.caption("Standardized deviation of spread for mean-reversion signals.")
    st.plotly_chart(
        zscore_chart(zscore, z_threshold),
        use_container_width=True,
    )

    st.download_button(
        label="⬇️ Download Z-Score (CSV)",
        data=zscore.to_csv().encode("utf-8"),
        file_name="zscore.csv",
        mime="text/csv",
    )

    latest_z = zscore.iloc[-1]

    alert_engine.clear_rules()
    alert_engine.add_rule(
        AlertRule(
            name="Z-Score Threshold",
            metric="zscore",
            operator=">",
            threshold=z_threshold,
        )
    )
    alert_engine.evaluate("zscore", abs(latest_z))

    if abs(latest_z) > z_threshold:
        st.warning(f"⚠️ Z-Score Alert Triggered: {latest_z:.2f}")

    # =====================================================
    # 🔗 ROLLING CORRELATION
    # =====================================================
    corr = corr_calc.compute(s1, s2, window)
    if corr is not None:
        st.subheader("🔗 Rolling Correlation")
        st.caption("Stability of dependency between assets.")
        st.plotly_chart(correlation_chart(corr), use_container_width=True)

    # =====================================================
    # 📈 STRATEGY BACKTEST
    # =====================================================
    st.header("📈 Mean-Reversion Strategy Backtest")
    st.caption("Performance evaluation of Z-score based trading logic.")

    bt = backtester.run(
        spread=spread,
        zscore=zscore,
        entry_threshold=z_threshold,
        exit_threshold=0.0,
    )

    if bt:
        col1, col2, col3 = st.columns(3)
        col1.metric("Total PnL", round(bt["total_pnl"], 4))
        col2.metric("Win Rate", f"{bt['win_rate']*100:.1f}%")
        col3.metric("Sharpe Ratio", round(bt["sharpe"], 2))

        st.line_chart(bt["pnl"])

    # =====================================================
    # 🧠 HEDGE RATIO MODELING
    # =====================================================
    st.header("🧠 Hedge Ratio Modeling")
    st.caption("Static OLS vs adaptive Kalman filter hedge ratios.")

    px = store.get_ticks(s1)["price"].groupby(level=0).last()
    py = store.get_ticks(s2)["price"].groupby(level=0).last()

    kalman_beta = kalman.compute(px, py)

    if kalman_beta is not None and len(kalman_beta) > 0:
        st.plotly_chart(
            hedge_ratio_comparison_chart(
                kalman_beta=kalman_beta,
                ols_beta=hedge["beta"],
            ),
            use_container_width=True,
        )

        comparison_df = pd.DataFrame(
            {
                "Model": [
                    "OLS",
                    "Kalman (Latest)",
                    "Kalman (Mean)",
                    "Kalman (Std)",
                    "Kalman (Min)",
                    "Kalman (Max)",
                ],
                "Hedge Ratio (β)": [
                    hedge["beta"],
                    kalman_beta.iloc[-1],
                    kalman_beta.mean(),
                    kalman_beta.std(),
                    kalman_beta.min(),
                    kalman_beta.max(),
                ],
            }
        )

        st.subheader("📊 Hedge Ratio Summary")
        st.dataframe(
            comparison_df.style.format({"Hedge Ratio (β)": "{:.4f}"}),
            use_container_width=True,
        )

    # =====================================================
    # 📉 ADF TEST
    # =====================================================
    if controls["run_adf"]:
        adf = adf_tester.run(spread)
        if adf:
            st.header("📉 ADF Stationarity Test")
            st.caption("Tests whether the spread is mean-reverting.")
            st.json(adf)

            adf_df = pd.DataFrame([adf])
            st.download_button(
                label="⬇️ Download ADF Test Results (CSV)",
                data=adf_df.to_csv(index=False).encode("utf-8"),
                file_name="adf_test_results.csv",
                mime="text/csv",
            )

    # =====================================================
    # 🚨 ALERT HISTORY
    # =====================================================
    events = alert_engine.get_recent_events()
    if events:
        st.header("🚨 Alert History")
        for e in events:
            st.write(
                f"[{e.timestamp}] {e.rule_name}: "
                f"value={e.value:.2f}, threshold={e.threshold}"
            )











