"""Jessie's leak sketch: minimum night flow as a leak proxy.

'Yee-haw! Somethin's leakin' out on the range.'
"""
from pathlib import Path
import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    files = sorted(Path("data/raw").glob("*.csv"))
    if not files:
        raise SystemExit("No data -- run: python src/simulate.py")
    df = pd.concat((pd.read_csv(f) for f in files), ignore_index=True)
    df["hour"] = pd.to_datetime(df["timestamp"]).dt.hour
    # Night window: deepest quiet hours on the range
    night = df[df["hour"].between(1, 4)]
    mnf = night.groupby("station")["flow_m3ph"].min().sort_values()
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.barh(mnf.index, mnf.values, color="#d62728", alpha=0.8)
    ax.set_xlabel("Minimum night flow 01:00-04:00 (m3/h)  --  leak proxy")
    ax.set_title("Jessie: minimum night flow by station")
    ax.grid(alpha=0.3, axis="x"); fig.tight_layout()
    Path("figures").mkdir(exist_ok=True)
    fig.savefig("figures/jessie_leaks.png", dpi=130)
    print("jessie: wrote figures/jessie_leaks.png")


if __name__ == "__main__":
    main()
