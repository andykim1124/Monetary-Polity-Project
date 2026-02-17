import pandas as pd
from pathlib import Path

IN_PATH  = Path("data/clean/event_study_panel.csv")
OUT_PATH = Path("data/clean/event_study_panel_with_dvol.csv")
OUT_PATH.parent.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(IN_PATH, parse_dates=["date", "event_date"])


base = (
    df.drop_duplicates(subset=["ticker", "date"])
      .sort_values(["ticker", "date"])
      .reset_index(drop=True)
)


base["d_vol_20d_ann"] = base.groupby("ticker")["vol_20d_ann"].diff()
base["d_vol_60d_ann"] = base.groupby("ticker")["vol_60d_ann"].diff()


df = df.merge(
    base[["ticker", "date", "d_vol_20d_ann", "d_vol_60d_ann"]],
    on=["ticker", "date"],
    how="left"
)

df.to_csv(OUT_PATH, index=False)

print(f"✅ Saved {len(df):,} rows to {OUT_PATH}")
print(df[["date","event_date","event_time","ticker","vol_20d_ann","d_vol_20d_ann","vol_60d_ann","d_vol_60d_ann"]].head(12))
