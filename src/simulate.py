"""Woody's shared water-demand simulator for the Tri-County pump fleet.

Writes one raw CSV per station per day to data/raw/. Data is REGENERATED from
this code -- it is never committed (see .gitignore).
"""
from __future__ import annotations
from datetime import date, datetime, timedelta
from pathlib import Path
import numpy as np, pandas as pd
from utils import tariff_for_hour

SEED = 1995                     # Toy Story (1995). Same seed => same data.
N_DAYS = 14
START = date(2024, 10, 1)
STEP_MIN = 15

# Pump stations across Tri-County Water (rated kW, base demand m3/h, tank m2)
# (rated kW, base demand m3/h, tank m2, evening-demand bias)
STATIONS = {
    "PizzaPlanet":  (95.0, 200.0, 380.0, 1.9),   # dinner rush -> evening heavy
    "AndysRoom":    (60.0, 140.0, 260.0, 1.2),
    "Sunnyside":    (120.0, 255.0, 430.0, 0.5),   # daycare -> daytime heavy
    "AlsToyBarn":   (48.0, 120.0, 230.0, 1.5),
    "TriCountyLF":  (80.0, 190.0, 340.0, 1.0),
    "BonniesHouse": (40.0, 105.0, 210.0, 1.3),
}

# ---- Demand-shape parameters (Jessie, 2025: retuned to newer SCADA) --------------------
MORNING_PEAK_H, MORNING_SIG = 7.5, 1.6
EVENING_PEAK_H, EVENING_SIG = 18.0, 1.8
EVENING_AMP = 0.95
# ---------------------------------------------------------------------------


def shape(t, ev_bias=1.0):
    m = np.exp(-0.5 * ((t - MORNING_PEAK_H) / MORNING_SIG) ** 2)
    e = np.exp(-0.5 * ((t - EVENING_PEAK_H) / EVENING_SIG) ** 2)
    return 0.45 + 0.60 * m + EVENING_AMP * ev_bias * e


def main():
    out = Path("data/raw"); out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(SEED)
    steps = int(24 * 60 / STEP_MIN)
    mins = np.arange(steps) * STEP_MIN
    t = mins / 60.0
    n = 0
    for d in range(N_DAYS):
        day = START + timedelta(days=d)
        for st, (kw, base, area, ev) in STATIONS.items():
            demand = base * shape(t, ev) * rng.normal(1, 0.05, steps).clip(0.75, 1.25)
            frac = (demand / (base * 1.3)).clip(0, 1)
            power = (kw * (0.15 + 0.85 * frac ** 2.6)
                     * rng.normal(1, 0.03, steps).clip(0.85, 1.15)).clip(0, kw * 1.05)
            level = (4.0 + np.cumsum((frac * base * 1.4 - demand) * (STEP_MIN / 60)) / area).clip(1, 8)
            ts = [datetime(day.year, day.month, day.day) + timedelta(minutes=int(m)) for m in mins]
            hrs = np.array([x.hour for x in ts])
            pd.DataFrame({
                "timestamp": [x.isoformat() for x in ts],
                "station": st,
                "flow_m3ph": np.round(demand, 2),
                "power_kw": np.round(power, 2),
                "tank_level_m": np.round(level, 3),
                "tariff_usd_per_kwh": [tariff_for_hour(h) for h in hrs],
            }).to_csv(out / f"{st}_{day.isoformat()}.csv", index=False)
            n += 1
    print(f"simulate: wrote {n} CSVs to data/raw/")


if __name__ == "__main__":
    main()
