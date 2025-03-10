"""Rex's resilience check: worst tank drawdown per station.

'I don't think I can take this kind of pressure!'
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
    draw = df.groupby("station")["tank_level_m"].min().sort_values()
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(draw.index, draw.values, color="#2ca02c", alpha=0.8)
    ax.set_ylabel("Lowest tank level reached (m)")
    ax.axhline(2.0, color="#555", ls="--", lw=1, label="alarm (2 m)")
    ax.legend()
    ax.set_title("Rex: worst-case tank drawdown by station")
    ax.grid(alpha=0.3, axis="y"); fig.tight_layout()
    Path("figures").mkdir(exist_ok=True)
    fig.savefig("figures/rex_resilience.png", dpi=130)
    print("rex: wrote figures/rex_resilience.png")


if __name__ == "__main__":
    main()
