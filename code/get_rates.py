import pandas as pd
from pandas_datareader import data as pdr
from pathlib import Path

START_DATE = "2018-01-01"
END_DATE   = "2025-01-01"

OUT_PATH = Path("data/clean/rates.csv")
OUT_PATH.parent.mkdir(parents=True, exist_ok=True)


rates = pdr.DataReader(["EFFR", "DGS10"], "fred", START_DATE, END_DATE).reset_index()
rates = rates.rename(columns={"DATE": "date", "EFFR": "effr", "DGS10": "dgs10"})
rates["date"] = pd.to_datetime(rates["date"])

rates.to_csv(OUT_PATH, index=False)

print(f"✅ Saved {len(rates):,} rows to {OUT_PATH}")
print(rates.head())
