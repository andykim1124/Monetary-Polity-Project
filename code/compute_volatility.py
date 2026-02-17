import pandas as pd
import numpy as np
from pathlib import Path

RAW_PATH = Path("data/raw/prices.csv")
OUT_PATH = Path("data/clean/volatility.csv")

WINDOWS = [5, 20, 60]          
ANNUALIZATION_DAYS = 252       

df = pd.read_csv(RAW_PATH)
df["date"] = pd.to_datetime(df["date"])
df = df.sort_values(["ticker", "date"]).reset_index(drop=True)


df["log_ret"] = df.groupby("ticker")["adj_close"].transform(lambda s: np.log(s).diff())


for w in WINDOWS:
    df[f"vol_{w}d"] = (
        df.groupby("ticker")["log_ret"]
          .rolling(window=w, min_periods=w)
          .std()
          .reset_index(level=0, drop=True)
    )


for w in WINDOWS:
    df[f"vol_{w}d_ann"] = df[f"vol_{w}d"] * np.sqrt(ANNUALIZATION_DAYS)

clean = df[
    ["date", "ticker", "adj_close", "log_ret"]
    + [f"vol_{w}d" for w in WINDOWS]
    + [f"vol_{w}d_ann" for w in WINDOWS]
].dropna(subset=["log_ret"])

OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
clean.to_csv(OUT_PATH, index=False)

print(f"✅ Saved {len(clean):,} rows to {OUT_PATH}")
print(clean.head(12))
print("\nTickers found:", sorted(clean["ticker"].unique()))
