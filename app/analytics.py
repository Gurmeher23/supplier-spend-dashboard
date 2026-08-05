"""Spend aggregation + supplier-risk signals: concentration, price anomaly, late delivery."""
from __future__ import annotations

from collections import defaultdict

from .data import LINES, Line

CONCENTRATION_THRESHOLD = 0.50     # a supplier over 50% of a category's spend is a risk
LATE_DAYS_THRESHOLD = 10
PRICE_ANOMALY_RATIO = 1.4          # a line >1.4x the supplier's median unit price


def spend_by_supplier(lines: list[Line] = LINES) -> dict[str, float]:
    out: dict[str, float] = defaultdict(float)
    for l in lines:
        out[l.supplier] += l.amount
    return dict(sorted(out.items(), key=lambda kv: -kv[1]))


def spend_by_category(lines: list[Line] = LINES) -> dict[str, float]:
    out: dict[str, float] = defaultdict(float)
    for l in lines:
        out[l.category] += l.amount
    return dict(out)


def concentration_flags(lines: list[Line] = LINES) -> list[dict]:
    cat_total: dict[str, float] = defaultdict(float)
    pair: dict[tuple[str, str], float] = defaultdict(float)
    for l in lines:
        cat_total[l.category] += l.amount
        pair[(l.category, l.supplier)] += l.amount
    flags = []
    for (cat, sup), amt in pair.items():
        share = amt / cat_total[cat]
        if share >= CONCENTRATION_THRESHOLD:
            flags.append({"type": "concentration", "category": cat, "supplier": sup,
                          "share": round(share, 3)})
    return sorted(flags, key=lambda f: -f["share"])


def late_delivery_flags(lines: list[Line] = LINES) -> list[dict]:
    return [{"type": "late-delivery", "supplier": l.supplier, "category": l.category,
             "days_late": l.days_late}
            for l in lines if l.days_late >= LATE_DAYS_THRESHOLD]


def price_anomaly_flags(lines: list[Line] = LINES) -> list[dict]:
    prices: dict[str, list[float]] = defaultdict(list)
    for l in lines:
        prices[l.supplier].append(l.unit_price)

    def median(xs: list[float]) -> float:
        s = sorted(xs)
        n = len(s)
        return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2

    flags = []
    for l in lines:
        med = median(prices[l.supplier])
        if med > 0 and l.unit_price >= med * PRICE_ANOMALY_RATIO:
            flags.append({"type": "price-anomaly", "supplier": l.supplier,
                          "category": l.category, "unit_price": l.unit_price,
                          "median": round(med, 3)})
    return flags


def all_flags(lines: list[Line] = LINES) -> list[dict]:
    return concentration_flags(lines) + price_anomaly_flags(lines) + late_delivery_flags(lines)
