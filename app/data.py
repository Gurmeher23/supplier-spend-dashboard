"""Synthetic but realistic procurement dataset (seeded, no external deps)."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Line:
    supplier: str
    category: str
    amount: float
    days_late: int          # delivery lateness in days (0 = on time)
    unit_price: float


# A small book of spend across two categories and five suppliers.
LINES: list[Line] = [
    Line("Acme Steel", "raw-materials", 120000, 0, 5.0),
    Line("Acme Steel", "raw-materials", 90000, 2, 5.2),
    Line("Nordwerk", "raw-materials", 30000, 0, 5.1),
    Line("Nordwerk", "raw-materials", 15000, 12, 5.0),
    Line("BoltCo", "fasteners", 40000, 0, 0.20),
    Line("BoltCo", "fasteners", 20000, 0, 0.19),   # normal-priced BoltCo lines
    Line("BoltCo", "fasteners", 15000, 0, 0.20),   # establish the supplier's price norm
    Line("BoltCo", "fasteners", 8000, 0, 0.35),    # price anomaly vs its own norm (~0.20)
    Line("FastFix", "fasteners", 12000, 1, 0.21),
    Line("FastFix", "fasteners", 6000, 20, 0.22),
]
