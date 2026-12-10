# TD13 — MarketPulse Libraries and Dependencies

I checked the installed versions with `pip show` in a fresh clone using Python 3.14.2.

| Library | Tested version | Role in MarketPulse |
|---|---|---|
| `pandas` | 3.1.2 | Handles market data returned by Yahoo Finance. |
| `yfinance` | 1.8.0 | Retrieves historical market prices from Yahoo Finance. |
| `dash` | 4.5.2 | Provides the dashboard interface. |
| `plotly` | 7.2.0 | Plots the instrument and benchmark on a base-100 chart. |

MarketPulse imports all four libraries directly and lists them in `requirements.txt`. `pandas` is also installed through `yfinance`, and `plotly` through `dash`. `numpy` and `Flask` are examples of transitive dependencies.

The project uses `csv`, `json`, and `pathlib` from the Python standard library to read local data. Bloomberg `APPROVED_SAMPLE` mode reads the sample data shipped with the repository.

Running `pip check` in the virtual environment returned `No broken requirements found.`