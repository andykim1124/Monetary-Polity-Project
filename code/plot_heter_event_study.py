import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

DATA_PATH = Path("data/clean/event_study_panel.csv")

df = pd.read_csv(DATA_PATH)

RATE_SENSITIVE = {"XLF", "XLRE", "XLU"}
DEFENSIVE      = {"XLP", "XLV"}
CYCLICAL       = {"XLE", "XLI", "XLB", "XLY"}
GROWTH_OTHER   = {"XLK", "XLC"}  

def label_group(ticker: str) -> str:
    if ticker in RATE_SENSITIVE:
        return "Rate-sensitive"
    if ticker in DEFENSIVE:
        return "Defensive"
    if ticker in CYCLICAL:
        return "Cyclical"
    if ticker in GROWTH_OTHER:
        return "Growth/Other"
    return "Other"

df["group"] = df["ticker"].apply(label_group)

VOL_COL = "vol_20d_ann"


avg = (
    df.groupby(["event_time", "group"])[VOL_COL]
      .mean()
      .reset_index()
      .sort_values(["group", "event_time"])
)


plt.figure()
for g, sub in avg.groupby("group"):
    plt.plot(sub["event_time"], sub[VOL_COL], label=g)

plt.axvline(0)
plt.xlabel("Event Time (Days)")
plt.ylabel("Average Volatility (20d, annualized)")
plt.title("Equity Volatility Around FOMC Announcements (Heterogeneity)")
plt.legend()
plt.show()
