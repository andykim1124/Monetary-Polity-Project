import pandas as pd
import numpy as np
from pathlib import Path

PANEL_PATH = Path("data/clean/panel_with_shocks.csv")
OUT_PATH   = Path("data/clean/event_study_panel.csv")
OUT_PATH.parent.mkdir(parents=True, exist_ok=True)


df = pd.read_csv(PANEL_PATH, parse_dates=["date"])
df = df.sort_values(["ticker", "date"]).reset_index(drop=True)


event_dates = (
    df.loc[df["is_fomc"] == 1, "date"]
      .drop_duplicates()
      .sort_values()
      .reset_index(drop=True)
)


window = 10
rows = []

for event_date in event_dates:
    tmp = df.copy()
    tmp["event_date"] = event_date
    tmp["event_time"] = (tmp["date"] - event_date).dt.days

    tmp = tmp[(tmp["event_time"] >= -window) & (tmp["event_time"] <= window)]
    rows.append(tmp)

event_df = pd.concat(rows, ignore_index=True)


event_df.to_csv(OUT_PATH, index=False)

print(f"✅ Saved event study panel with {len(event_df):,} rows")
print(event_df[["date", "event_date", "event_time", "ticker", "vol_20d_ann"]].head(12))
