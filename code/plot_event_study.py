
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

DATA_PATH = Path("data/clean/event_study_panel.csv")

df = pd.read_csv(DATA_PATH)

avg = (
    df.groupby("event_time")["vol_20d_ann"]
      .mean()
      .reset_index()
)

plt.figure()
plt.plot(avg["event_time"], avg["vol_20d_ann"])
plt.axvline(0)
plt.xlabel("Event Time (Days)")
plt.ylabel("Average Volatility (20d, annualized)")
plt.title("Equity Volatility Around FOMC Announcements")
plt.show()
