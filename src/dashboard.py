import plotly.graph_objects as go
from dash import Dash, dcc, html

from main import INTERVAL_LABEL, LOOKBACK_LABEL, build_market_snapshot

snapshot = build_market_snapshot()
instrument = snapshot["instrument"]["ticker"]
benchmark = snapshot["benchmark"]["ticker"]

provider = snapshot["provider"]
if snapshot["access_mode"]:
    provider = f"{provider} ({snapshot['access_mode']})"

figure = go.Figure()
for ticker, series in (
    (instrument, snapshot["instrument_base_100"]),
    (benchmark, snapshot["benchmark_base_100"]),
):
    figure.add_scatter(
        x=[row["date"] for row in series],
        y=[row["value"] for row in series],
        mode="lines",
        name=ticker,
    )

figure.update_layout(
    title="Instrument vs Benchmark",
    xaxis_title="Date",
    yaxis_title="Base 100",
    template="plotly_white",
)

app = Dash(__name__)
app.title = "MarketPulse"
app.layout = html.Main(
    [
        html.H1("MarketPulse"),
        html.H2(f"{instrument} vs {benchmark}"),
        html.P(f"Data provider: {provider}"),
        html.P(f"Period: {LOOKBACK_LABEL} | Interval: {INTERVAL_LABEL}"),
        html.Ul(
            [
                html.Li(f"{instrument} return: {snapshot['instrument_return']:+.2f}%"),
                html.Li(f"{benchmark} return: {snapshot['benchmark_return']:+.2f}%"),
                html.Li(f"Relative performance: {snapshot['relative_performance']:+.2f} pp"),
            ]
        ),
        dcc.Graph(figure=figure),
    ]
)

if __name__ == "__main__":
    app.run(debug=False)
