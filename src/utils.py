"""Shared helpers for the Tri-County Water lab.

Started by Woody. Touch with care -- three other analyses import this.
"""

# Time-of-use electricity tariff window (hour of day). The whole lab's idea of
# "when is peak" lives HERE, so changing it quietly changes everyone's results.
PEAK_START, PEAK_END = 16, 21

TARIFF_PEAK, TARIFF_MID, TARIFF_OFFPEAK = 0.28, 0.14, 0.07


def tariff_for_hour(h: int) -> float:
    if PEAK_START <= h < PEAK_END:
        return TARIFF_PEAK
    if h >= 22 or h < 6:
        return TARIFF_OFFPEAK
    return TARIFF_MID


def is_peak(h: int) -> bool:
    return PEAK_START <= h < PEAK_END


def peak_label() -> str:
    return f"{PEAK_START}:00-{PEAK_END}:00"
