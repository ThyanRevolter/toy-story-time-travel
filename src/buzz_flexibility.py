"""Buzz's energy-flexibility analysis.

'To infinity -- and off-peak!'

For each pump station, sum the electrical energy consumed inside the ToU peak
window. That peak-window energy is the load we could SHIFT: the flexibility
potential Buzz presents to the utility. Writes figures/buzz_flexibility.png.
"""
from __future__ import annotations
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from utils import is_peak, peak_label

STEP_H = 15 / 60.0


def main():
    files = sorted(Path("data/raw").glob("*.csv"))
    if not files:
        raise SystemExit("No data -- run: python src/simulate.py")
    df = pd.concat((pd.read_csv(f) for f in files), ignore_index=True)
    df["hour"] = pd.to_datetime(df["timestamp"]).dt.hour
    df["energy_kwh"] = df["power_kw"] * STEP_H
    df["peak"] = df["hour"].map(is_peak)

    flex = (df[df["peak"]].groupby("station")["energy_kwh"].sum()
            .sort_values(ascending=False))

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(flex.index, flex.values, color="#1f77b4", alpha=0.85)
    ax.set_ylabel("Peak-window energy over 14 days (kWh)")
    ax.set_title(f"Load-shifting potential by station  (ToU peak {peak_label()})")
    ax.grid(alpha=0.3, axis="y")
    for x, v in enumerate(flex.values):
        ax.text(x, v, f"{v:,.0f}", ha="center", va="bottom", fontsize=8)
    fig.tight_layout()
    Path("figures").mkdir(exist_ok=True)
    fig.savefig("figures/buzz_flexibility.png", dpi=130)

    top = flex.index[0]
    print(f"buzz: peak window = {peak_label()}")
    print(f"buzz: TOP station = {top} at {flex.iloc[0]:,.0f} kWh peak-window energy")
    print(f"buzz: fleet peak-window energy = {flex.sum():,.0f} kWh")


if __name__ == "__main__":
    main()
