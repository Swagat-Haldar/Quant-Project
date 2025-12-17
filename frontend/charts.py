# frontend/charts.py

import plotly.graph_objects as go
import pandas as pd


def price_chart(df, symbol):
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=df["price"],
            mode="lines",
            name=symbol
        )
    )
    fig.update_layout(
        title=f"Price – {symbol.upper()}",
        xaxis_title="Time",
        yaxis_title="Price",
        height=300
    )
    return fig


def spread_chart(spread):
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=spread.index,
            y=spread.values,
            mode="lines",
            name="Spread"
        )
    )
    fig.update_layout(
        title="Spread",
        xaxis_title="Time",
        height=300
    )
    return fig


def zscore_chart(zscore, threshold):
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=zscore.index,
        y=zscore.values,
        mode="lines",
        name="Z-Score"
    ))

    fig.add_hline(y=threshold, line_dash="dash", line_color="red")
    fig.add_hline(y=-threshold, line_dash="dash", line_color="red")

    fig.update_layout(
        title="Z-Score",
        xaxis_title="Time",
        height=300
    )
    return fig


def correlation_chart(corr):
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=corr.index,
            y=corr.values,
            mode="lines",
            name="Rolling Correlation"
        )
    )
    fig.update_layout(
        title="Rolling Correlation",
        xaxis_title="Time",
        height=300,
        yaxis=dict(range=[-1, 1])
    )
    return fig

def hedge_ratio_comparison_chart(
    kalman_beta: pd.Series,
    ols_beta: float
):
    fig = go.Figure()

    # Kalman (time-varying)
    fig.add_trace(
        go.Scatter(
            x=kalman_beta.index,
            y=kalman_beta.values,
            mode="lines",
            name="Kalman Hedge Ratio",
            line=dict(width=2)
        )
    )

    # OLS (constant)
    fig.add_trace(
        go.Scatter(
            x=kalman_beta.index,
            y=[ols_beta] * len(kalman_beta),
            mode="lines",
            name="OLS Hedge Ratio",
            line=dict(dash="dash")
        )
    )

    fig.update_layout(
        title="OLS vs Kalman Hedge Ratio",
        xaxis_title="Time",
        yaxis_title="Hedge Ratio (β)",
        template="plotly_dark",
        height=350
    )

    return fig
