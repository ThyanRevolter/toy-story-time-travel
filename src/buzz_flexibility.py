"""Buzz's energy-flexibility analysis (WIP).

'To infinity -- and off-peak!'

Sketch: sum peak-window kWh per station. Figure comes next.
"""
from __future__ import annotations
from pathlib import Path
import pandas as pd
from utils import is_peak, peak_label

STEP_H = 15 / 60.0


def main():
    files = sorted(Path("data/raw").glob("*.csv"))
    if not files:
        raise SystemExit("No data -- run: python src/simulate.py")
    df = pd.concat((pd.read_csv(f) for f in files), ignore_index=True)
    df["hour"] = pd.to_datetime(df["timestamp"]).dt.hour
    df["energy_kwh"] = df["power_kw"] * STEP_H
    flex = (df[df["hour"].map(is_peak)]
            .groupby("station")["energy_kwh"].sum()
            .sort_values(ascending=False))
    print(f"buzz WIP: peak window = {peak_label()}")
    print(flex.to_string())


if __name__ == "__main__":
    main()
