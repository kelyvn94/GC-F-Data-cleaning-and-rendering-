# Gold Price Data Cleaning & Rendering

A small end-to-end pipeline that takes raw, messy gold (XAU/USD) OHLCV price data and turns it into a clean dataset and an interactive candlestick chart — practice in the kind of data-cleaning work that sits underneath any real market-analysis tool.

## Pipeline

1. **Clean** (`main.py`) — loads tab-separated raw price data, strips stray quotes/commas from numeric fields, coerces types, drops incomplete rows, and sorts by date.
2. **Export** — writes the cleaned series to `gold_cleaned.csv`, then reshapes it into `Web/gold_cleaned.json` in the `{time, open, high, low, close}` format TradingView's charting library expects.
3. **Render** (`Web/index.html`) — loads the JSON and renders it as an interactive candlestick chart using [TradingView Lightweight Charts](https://github.com/tradingview/lightweight-charts).

## Tech stack

- **Data cleaning:** Python, pandas
- **Charting:** TradingView Lightweight Charts (vanilla JS, no build step)

## Running it

```bash
pip install pandas plotly
python main.py
```

Then open `Web/index.html` in a browser (serve the folder locally, e.g. `npx serve Web`, so the `fetch('gold_cleaned.json')` call works).

## Files

| File                    | Purpose                                      |
| ----------------------- | --------------------------------------------- |
| `gold_raw.csv`          | Unprocessed source data                       |
| `main.py`               | Cleaning + export pipeline                    |
| `gold_cleaned.csv`      | Cleaned, sorted output                        |
| `Web/gold_cleaned.json` | Chart-ready JSON for the frontend             |
| `Web/index.html`        | Candlestick chart renderer                    |
