import yfinance as yf
import pandas as pd
from pathlib import Path

SECTOR_ETFS = [
    "XLK", "XLF", "XLE", "XLI", "XLY", "XLP",
    "XLV", "XLU", "XLB", "XLRE", "XLC"
]

START_DATE = "2018-01-01"
END_DATE = "2025-01-01"

data = yf.download(
    SECTOR_ETFS,
    start=START_DATE,
    end=END_DATE,
    auto_adjust=True,
    progress=False,
    group_by="ticker"
)


rows = []
for tkr in SECTOR_ETFS:
    if tkr in data.columns.get_level_values(0):
        close = data[tkr]["Close"].rename("adj_close")
    else:
        close = data["Close"][tkr].rename("adj_close")
    tmp = close.reset_index().rename(columns={"Date": "date"})
    tmp["ticker"] = tkr
    rows.append(tmp)

prices_long = pd.concat(rows, ignore_index=True)
prices_long["date"] = pd.to_datetime(prices_long["date"])
prices_long = prices_long.dropna(subset=["adj_close"]).sort_values(["date", "ticker"])


outpath = Path("data/raw/prices.csv")
outpath.parent.mkdir(parents=True, exist_ok=True)
prices_long.to_csv(outpath, index=False)
prices_long = prices_long.reset_index(drop=True)

print(f"✅ Saved {len(prices_long):,} rows to {outpath}")
print(prices_long.head(11))
