import pandas as pd
from pathlib import Path

VOL_PATH   = Path("data/clean/volatility.csv")
RATES_PATH = Path("data/clean/rates.csv")
FOMC_PATH  = Path("data/clean/fomc_dates.csv")
OUT_PATH   = Path("data/clean/panel_with_shocks.csv")
OUT_PATH.parent.mkdir(parents=True, exist_ok=True)


rates = pd.read_csv(RATES_PATH, parse_dates=["date"])
rates["date"] = pd.to_datetime(rates["date"]).dt.normalize()
rates = rates.sort_values("date")


rates["d_effr"] = rates["effr"].diff()
rates["d_10y"]  = rates["dgs10"].diff()

vol = pd.read_csv(VOL_PATH, parse_dates=["date"])
vol["date"] = pd.to_datetime(vol["date"]).dt.normalize()


fomc = pd.read_csv(FOMC_PATH)
fomc["date"] = pd.to_datetime(fomc["date"], errors="coerce").dt.normalize()
fomc = fomc.dropna(subset=["date"]).drop_duplicates()

df = vol.merge(
    rates[["date", "effr", "dgs10", "d_effr", "d_10y"]],
    on="date",
    how="left"
).sort_values(["ticker", "date"]).reset_index(drop=True)


df["is_fomc"] = df["date"].isin(fomc["date"]).astype(int)

df["shock_effr"] = df["is_fomc"] * df["d_effr"]
df["shock_10y"]  = df["is_fomc"] * df["d_10y"]


df.to_csv(OUT_PATH, index=False)

print(f"✅ Saved {len(df):,} rows to {OUT_PATH}")
print("FOMC rows:", df["is_fomc"].sum())
print("Unique FOMC dates:", df.loc[df["is_fomc"] == 1, "date"].nunique())
print(df.loc[df["is_fomc"] == 1, ["date", "ticker", "shock_effr", "shock_10y"]].head())


